#!/usr/bin/env python3
"""
Create GitHub Issues for DevIdentity from .github/issues.json.

Features:
- Validates the dependency DAG (no missing IDs, no cycles).
- Idempotent: skips issues whose [Txx] prefix already exists in the repo.
- Leaves issues unassigned so either partner can pick up ready issues.
- Adds `blocked` label and `Blocked by #N` links for any issue with unmet dependencies.
- Attempts to register native GitHub issue dependencies (blocked_by) when available.
- Can render a complete human-readable GITHUB-ISSUES.md via --render-md.

Usage:
  python3 scripts/create-github-issues.py --dry-run
  python3 scripts/create-github-issues.py --render-md GITHUB-ISSUES.md
  GITHUB_TOKEN=ghp_... python3 scripts/create-github-issues.py --repo owner/devidentity
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_ISSUES_PATH = Path(__file__).resolve().parent.parent / ".github" / "issues.json"

LABEL_COLORS: dict[str, str] = {
    "phase-0": "0e8a16",
    "phase-1": "1d76db",
    "phase-2": "5319e7",
    "phase-3": "006b75",
    "phase-4": "fbca04",
    "phase-5": "d93f0b",
    "phase-6": "c2e0c6",
    "phase-7": "bfdadc",
    "phase-8": "0052cc",
    "docs": "0075ca",
    "contracts": "5319e7",
    "frontend": "a2eeef",
    "backend": "d4c5f9",
    "infra": "ededed",
    "testing": "bfd4f2",
    "security": "b60205",
    "priority:high": "d93f0b",
    "blocked": "e11d48",
}


def load_issues(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as f:
        issues = json.load(f)
    if not isinstance(issues, list) or not issues:
        raise ValueError(f"Expected non-empty list in {path}")
    return issues


def validate_dag(issues: list[dict[str, Any]]) -> tuple[dict[str, dict[str, Any]], dict[str, list[str]]]:
    by_id: dict[str, dict[str, Any]] = {}
    for issue in issues:
        tid = issue["id"]
        if tid in by_id:
            raise ValueError(f"Duplicate issue ID: {tid}")
        by_id[tid] = issue

    blocks: dict[str, list[str]] = {tid: [] for tid in by_id}
    for issue in issues:
        tid = issue["id"]
        for dep in issue.get("depends_on", []):
            if dep not in by_id:
                raise ValueError(f"{tid} depends on unknown issue {dep}")
            blocks[dep].append(tid)

    # Cycle detection (Kahn's algorithm)
    in_degree = {tid: len(by_id[tid].get("depends_on", [])) for tid in by_id}
    queue = [tid for tid, deg in in_degree.items() if deg == 0]
    visited = 0
    while queue:
        cur = queue.pop(0)
        visited += 1
        for nxt in blocks[cur]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)
    if visited != len(by_id):
        raise ValueError("Dependency cycle detected in issues.json")

    return by_id, blocks


def compute_waves(issues: list[dict[str, Any]], by_id: dict[str, dict[str, Any]]) -> list[list[str]]:
    """Compute topological execution waves (issues in the same wave can run in parallel)."""
    depth: dict[str, int] = {}

    def get_depth(tid: str) -> int:
        if tid in depth:
            return depth[tid]
        deps = by_id[tid].get("depends_on", [])
        d = 0 if not deps else 1 + max(get_depth(dep) for dep in deps)
        depth[tid] = d
        return d

    max_d = max(get_depth(issue["id"]) for issue in issues)
    waves: list[list[str]] = [[] for _ in range(max_d + 1)]
    for issue in issues:
        waves[depth[issue["id"]]].append(issue["id"])
    return waves


def format_issue_body(
    issue: dict[str, Any],
    blocks: dict[str, list[str]],
    id_to_gh_number: dict[str, int] | None = None,
) -> str:
    tid = issue["id"]
    deps = issue.get("depends_on", [])
    downstream = blocks.get(tid, [])

    def fmt_ref(ref_id: str) -> str:
        if id_to_gh_number and ref_id in id_to_gh_number:
            return f"#{id_to_gh_number[ref_id]} (`{ref_id}`)"
        return f"`{ref_id}`"

    lines: list[str] = []
    lines.append(f"**Phase:** {issue['phase']}  ")
    lines.append(f"**Priority:** {issue['priority']} | **Estimate:** {issue['estimate']} | **Assignee:** Unassigned")
    lines.append("")

    # Strict dependency section
    lines.append("## Dependencies")
    if deps:
        lines.append("- **Blocked by (must be merged first):** " + ", ".join(fmt_ref(d) for d in deps))
    else:
        lines.append("- **Blocked by:** None — ready to start immediately.")
    if downstream:
        lines.append("- **Blocks:** " + ", ".join(fmt_ref(b) for b in downstream))
    else:
        lines.append("- **Blocks:** None (terminal task).")
    lines.append("")

    lines.append("## Summary")
    lines.append(issue["summary"])
    lines.append("")

    if issue.get("docs"):
        lines.append("## Reference Docs")
        for doc in issue["docs"]:
            lines.append(f"- `{doc}`")
        lines.append("")

    lines.append("## Acceptance Criteria")
    for ac in issue.get("acceptance_criteria", []):
        lines.append(f"- [ ] {ac}")
    lines.append("")

    lines.append("## Test Expectations")
    for te in issue.get("test_expectations", []):
        lines.append(f"- [ ] {te}")
    lines.append("")

    lines.append("---")
    lines.append("_Branch naming: `feat/<issue-number>-short-description` (or `docs/`, `fix/`, `test/`, `chore/`). Requires PR + peer review before merging to `main`._")
    return "\n".join(lines)


def render_markdown(issues: list[dict[str, Any]], by_id: dict[str, dict[str, Any]], blocks: dict[str, list[str]]) -> str:
    waves = compute_waves(issues, by_id)
    out: list[str] = []
    out.append("# DevIdentity — GitHub Issues Backlog (T01–T69)")
    out.append("")
    out.append("All issues are derived from `PROJECT-VISION.md`, `TECHNICAL-AGREEMENT.md`, `API-CONTRACT.md`, and `TASK-ROADMAP.md`.")
    out.append("Issues are **unassigned** so either partner can claim the next ready issue.")
    out.append("")
    out.append("## Dependency & Parallelism Rules")
    out.append("- **Do not bypass dependencies:** An issue with a non-empty `Blocked by` list cannot be started until all listed prerequisite issues are merged into `main`.")
    out.append("- **Work in parallel when unblocked:** Any issues whose prerequisites are already merged (see execution waves below) can be worked on simultaneously by both partners.")
    out.append("")
    out.append("## Parallel Execution Waves")
    out.append("")
    for idx, wave in enumerate(waves):
        out.append(f"- **Wave {idx}:** " + ", ".join(f"`{tid}`" for tid in wave))
    out.append("")
    out.append("---")
    out.append("")

    current_phase = None
    for issue in issues:
        if issue["phase"] != current_phase:
            current_phase = issue["phase"]
            out.append(f"## {current_phase}")
            out.append("")
        out.append(f"### [{issue['id']}] {issue['title']}")
        out.append("")
        out.append(f"**Labels:** {', '.join(f'`{l}`' for l in issue['labels'])}")
        out.append("")
        out.append(format_issue_body(issue, blocks))
        out.append("")
    return "\n".join(out)


class GitHubClient:
    def __init__(self, repo: str, token: str) -> None:
        self.repo = repo
        self.token = token
        self.base = f"https://api.github.com/repos/{repo}"

    def request(self, method: str, path: str, data: dict[str, Any] | None = None) -> Any:
        url = f"{self.base}{path}"
        body = json.dumps(data).encode("utf-8") if data is not None else None
        req = urllib.request.Request(
            url,
            data=body,
            method=method,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "Content-Type": "application/json",
                "User-Agent": "devidentity-issue-importer",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"GitHub API {method} {path} failed ({e.code}): {err_body}") from e

    def paginate(self, path: str) -> list[Any]:
        results: list[Any] = []
        page = 1
        sep = "&" if "?" in path else "?"
        while True:
            items = self.request("GET", f"{path}{sep}per_page=100&page={page}")
            if not items:
                break
            results.extend(items)
            if len(items) < 100:
                break
            page += 1
        return results


def sync_to_github(
    repo: str,
    token: str,
    issues: list[dict[str, Any]],
    blocks: dict[str, list[str]],
) -> None:
    gh = GitHubClient(repo, token)

    # 1. Ensure labels exist
    existing_labels = {lbl["name"] for lbl in gh.paginate("/labels")}
    needed_labels = {lbl for issue in issues for lbl in issue["labels"]} | {"blocked"}
    for lbl in sorted(needed_labels):
        if lbl not in existing_labels:
            gh.request("POST", "/labels", {"name": lbl, "color": LABEL_COLORS.get(lbl, "ededed")})
            print(f"Created label: {lbl}")

    # 2. Ensure milestones exist
    existing_milestones = {m["title"]: m["number"] for m in gh.paginate("/milestones?state=all")}
    for issue in issues:
        phase = issue["phase"]
        if phase not in existing_milestones:
            created = gh.request("POST", "/milestones", {"title": phase})
            existing_milestones[phase] = created["number"]
            print(f"Created milestone: {phase} (#{created['number']})")

    # 3. Map any already-created [Txx] issues
    existing_issues = gh.paginate("/issues?state=all")
    id_to_number: dict[str, int] = {}
    id_to_node_id: dict[str, int] = {}
    for ex in existing_issues:
        m = re.match(r"^\[(T\d{2})\]", ex["title"])
        if m:
            id_to_number[m.group(1)] = ex["number"]
            id_to_node_id[m.group(1)] = ex["id"]

    # 4. Create issues in topological/order T01 -> T69
    for issue in issues:
        tid = issue["id"]
        if tid in id_to_number:
            print(f"Skipping {tid} (already exists as #{id_to_number[tid]})")
            continue

        labels = list(issue["labels"])
        if issue.get("depends_on"):
            labels.append("blocked")

        title = f"[{tid}] {issue['title']}"
        body = format_issue_body(issue, blocks, id_to_number)
        payload = {
            "title": title,
            "body": body,
            "labels": labels,
            "milestone": existing_milestones[issue["phase"]],
        }
        created = gh.request("POST", "/issues", payload)
        id_to_number[tid] = created["number"]
        id_to_node_id[tid] = created["id"]
        print(f"Created {tid} -> #{created['number']}: {title}")

        # Best-effort native GitHub issue dependency registration
        for dep in issue.get("depends_on", []):
            dep_id = id_to_node_id.get(dep)
            if dep_id:
                try:
                    gh.request("POST", f"/issues/{created['number']}/dependencies/blocked_by", {"issue_id": dep_id})
                except RuntimeError:
                    # Native dependencies may not be enabled on all plans; markdown + label still enforces it
                    pass

    print(f"Done! {len(id_to_number)} issues synced to {repo}.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate, render, or import DevIdentity GitHub issues.")
    parser.add_argument("--issues-file", type=Path, default=DEFAULT_ISSUES_PATH)
    parser.add_argument("--render-md", type=Path, help="Write human-readable markdown backlog to this path.")
    parser.add_argument("--dry-run", action="store_true", help="Validate DAG and print summary without calling GitHub.")
    parser.add_argument("--repo", help="Target GitHub repository in owner/name format.")
    args = parser.parse_args()

    issues = load_issues(args.issues_file)
    by_id, blocks = validate_dag(issues)
    waves = compute_waves(issues, by_id)

    if args.render_md:
        md = render_markdown(issues, by_id, blocks)
        args.render_md.write_text(md, encoding="utf-8")
        print(f"Wrote {len(issues)} issues to {args.render_md}")

    if args.dry_run or not args.repo:
        print(f"Validated {len(issues)} issues across {len(waves)} parallel waves (0 cycles, 0 missing deps).")
        if not args.repo and not args.render_md:
            print("Pass --repo owner/name with GITHUB_TOKEN set to create issues on GitHub.")
        return 0

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Error: GITHUB_TOKEN environment variable is required when --repo is set.", file=sys.stderr)
        return 1

    sync_to_github(args.repo, token, issues, blocks)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

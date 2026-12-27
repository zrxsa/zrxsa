#!/usr/bin/env python3
"""Update gelenmedya/rustyfiles contribution stats and merged PR table in README.md.

Inputs:
    - Reads README.md in the repository root (expects RUSTYFILES_STATS and RUSTYFILES_PRS markers).
    - Optional environment variable `GITHUB_TOKEN` for authenticated GitHub API requests.
    - Optional CLI flag `--dry-run` to print summary without modifying README.md.

Outputs:
    - Updates README.md in-place (UTF-8, LF) only when all GitHub API queries succeed and content changes.
    - Exits non-zero without touching README.md if any API request fails or returns invalid data.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OWNER = "gelenmedya"
REPO = "rustyfiles"
AUTHOR = "zrxsa"
API_BASE = "https://api.github.com"

STATS_START = "<!-- RUSTYFILES_STATS:START -->"
STATS_END = "<!-- RUSTYFILES_STATS:END -->"
PRS_START = "<!-- RUSTYFILES_PRS:START -->"
PRS_END = "<!-- RUSTYFILES_PRS:END -->"

RETRY_202_DELAYS = (3, 5, 8, 10, 12, 15)


def fetch_json(url: str, token: str | None, *, retry_202: bool = False) -> object:
    """Fetch JSON from GitHub REST API, retrying on HTTP 202 when requested.

    Args:
        url: Full GitHub API URL.
        token: Optional GitHub bearer token.
        retry_202: Whether to retry when GitHub responds with 202 Accepted (stats computing).

    Returns:
        Parsed JSON payload.

    Raises:
        RuntimeError: If the request fails, times out, returns non-200, or exhausts 202 retries.
    """
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "zrxsa-profile-stats-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    max_attempts = len(RETRY_202_DELAYS) + 1 if retry_202 else 2
    for attempt in range(max_attempts):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                status = resp.status
                body = resp.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            if exc.code in (500, 502, 503, 504) and attempt + 1 < max_attempts:
                time.sleep(3)
                continue
            detail = exc.read().decode("utf-8", errors="replace")[:300]
            raise RuntimeError(f"GitHub API HTTP {exc.code} for {url}: {detail}") from exc
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt + 1 < max_attempts:
                time.sleep(3)
                continue
            raise RuntimeError(f"Network error for {url}: {exc}") from exc

        if status == 202 and retry_202:
            if attempt < len(RETRY_202_DELAYS):
                delay = RETRY_202_DELAYS[attempt]
                print(f"GitHub stats computing (HTTP 202), retrying in {delay}s...", file=sys.stderr)
                time.sleep(delay)
                continue
            raise RuntimeError(f"GitHub API returned HTTP 202 after {max_attempts} attempts for {url}")

        if status != 200:
            raise RuntimeError(f"Unexpected HTTP {status} for {url}")

        try:
            return json.loads(body)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"Invalid JSON from {url}: {exc}") from exc

    raise RuntimeError(f"Exhausted retries for {url}")


def fetch_prs(qualifier: str, token: str | None) -> tuple[int, list[dict[str, object]]]:
    """Fetch PR count and items matching `is:pr is:<qualifier> author:<AUTHOR>`.

    Args:
        qualifier: GitHub search qualifier (`merged` or `open`).
        token: Optional GitHub bearer token.

    Returns:
        Tuple of `(total_count, items)` where each item has `number` and `title`.
    """
    q = urllib.parse.quote(f"repo:{OWNER}/{REPO} is:pr is:{qualifier} author:{AUTHOR}")
    page = 1
    items: list[dict[str, object]] = []
    total_count = 0

    while True:
        url = f"{API_BASE}/search/issues?q={q}&sort=created&order=desc&per_page=100&page={page}"
        data = fetch_json(url, token)
        if not isinstance(data, dict) or "items" not in data or "total_count" not in data:
            raise RuntimeError(f"Unexpected search payload for is:{qualifier}")

        total_count = int(data["total_count"])
        batch = data["items"]
        if not isinstance(batch, list):
            raise RuntimeError(f"Unexpected items list for is:{qualifier}")

        for entry in batch:
            if isinstance(entry, dict) and "number" in entry and "title" in entry:
                items.append({"number": int(entry["number"]), "title": str(entry["title"]).strip()})

        if len(batch) < 100 or len(items) >= total_count or page >= 10:
            break
        page += 1

    # Deduplicate and sort newest PR number first.
    by_num = {int(it["number"]): it for it in items}
    ordered = [by_num[n] for n in sorted(by_num.keys(), reverse=True)]
    return total_count, ordered


def fetch_contributor_stats(token: str | None) -> tuple[int, int, int, int]:
    """Fetch contributor rank, commit count, additions, and deletions from `/stats/contributors`.

    Args:
        token: Optional GitHub bearer token.

    Returns:
        Tuple of `(rank, commits, additions, deletions)` for `AUTHOR`.
    """
    url = f"{API_BASE}/repos/{OWNER}/{REPO}/stats/contributors"
    data = fetch_json(url, token, retry_202=True)
    if not isinstance(data, list) or not data:
        raise RuntimeError("Empty or invalid /stats/contributors response")

    ranked = sorted(
        (c for c in data if isinstance(c, dict) and int(c.get("total", 0)) > 0),
        key=lambda c: int(c.get("total", 0)),
        reverse=True,
    )

    for idx, entry in enumerate(ranked, start=1):
        author = entry.get("author")
        if isinstance(author, dict) and str(author.get("login", "")).lower() == AUTHOR.lower():
            commits = int(entry.get("total", 0))
            weeks = entry.get("weeks", [])
            additions = sum(int(w.get("a", 0)) for w in weeks if isinstance(w, dict))
            deletions = sum(int(w.get("d", 0)) for w in weeks if isinstance(w, dict))
            if commits <= 0:
                raise RuntimeError(f"Contributor {AUTHOR} reported 0 commits")
            return idx, commits, additions, deletions

    raise RuntimeError(f"Contributor {AUTHOR} not found in /stats/contributors")


def parse_existing_areas(readme_text: str) -> dict[int, str]:
    """Extract existing `{pr_number: area}` mappings from the current README PR table.

    Args:
        readme_text: Current contents of README.md.

    Returns:
        Dictionary mapping PR number to its existing Area cell text.
    """
    pattern = re.compile(
        rf"^\|\s*\[#(\d+)\]\(https://github\.com/{OWNER}/{REPO}/pull/\d+\)\s*\|.*?\|\s*([^|\r\n]+?)\s*\|$",
        re.MULTILINE,
    )
    return {int(m.group(1)): m.group(2).strip() for m in pattern.finditer(readme_text)}


def classify_area(title: str) -> str:
    """Assign a concise Area label for a newly merged PR based on its title.

    Args:
        title: Pull request title.

    Returns:
        Human-readable Area string matching the README table style.
    """
    t = title.lower()
    is_perf = any(
        k in t
        for k in (
            "cache",
            "off the ui thread",
            "polling",
            "poller",
            "timer only",
            "per frame",
            "per-frame",
            "twice per frame",
            "without opening",
            "instead of statting",
            "hash only",
            "via arc",
            "avoid per-frame",
            "atlas",
            "settled",
            "faster",
            "skips repeated",
            "stops early",
            "trims",
            "batches",
            "sequence number",
        )
    )

    if is_perf:
        if "dock" in t or "clock" in t or "language" in t:
            return "Performance / Dock"
        if "bookmark" in t:
            return "Performance / Bookmarks"
        if "clipboard" in t:
            return "Performance / Clipboard"
        if "settings" in t:
            return "Performance / Settings"
        if "add-on" in t or "addon" in t or "theme" in t:
            return "Performance / Add-ons"
        if "archive" in t or "command bar" in t:
            return "Performance / Command Bar"
        if "folder" in t or "watcher" in t or "selection" in t:
            return "Performance / Folder View"
        if "directlook" in t:
            return "Performance / DirectLook"
        if "workspace" in t or "tab" in t or "badge" in t:
            return "Performance / Workspace"
        return "Performance"

    if "directlook" in t:
        return "DirectLook"
    if "preview" in t:
        return "Preview Pane"
    if "notification" in t or "toast" in t:
        return "Dock / Notifications"
    if "dock" in t:
        return "Dock / Win32"
    if "tray" in t:
        return "Shell / Tray Host"
    if "sync" in t or "storageprovider" in t or "cloud" in t:
        return "Cloud Sync / COM"
    if "clipboard" in t:
        return "Clipboard / Win32"
    if "desktop" in t or ".url" in t or "wallpaper" in t:
        return "Desktop / Icons"
    if "arabic" in t or "rtl" in t or "hebrew" in t:
        return "i18n / RTL"
    if "drag" in t or "drop" in t:
        return "Drag & Drop"
    if "settings" in t:
        return "Settings"
    if "sidebar" in t:
        return "Sidebar / UI"
    if "tab" in t or "workspace" in t:
        return "Workspace / Tabs"
    if "folder" in t or "columns" in t:
        return "Folder View / UX"
    return "Core / Win32"


def escape_md_cell(text: str) -> str:
    """Escape characters that could break a Markdown table cell.

    Args:
        text: Raw cell text.

    Returns:
        Sanitized single-line Markdown cell text.
    """
    return text.replace("\r", " ").replace("\n", " ").replace("|", r"\|").strip()


def replace_block(content: str, start_marker: str, end_marker: str, body: str) -> str:
    """Replace text strictly between `start_marker` and `end_marker`.

    Args:
        content: Full file text.
        start_marker: Opening HTML comment marker.
        end_marker: Closing HTML comment marker.
        body: Replacement body placed between the markers.

    Returns:
        Updated file text.

    Raises:
        RuntimeError: If either marker is missing or out of order.
    """
    start_idx = content.find(start_marker)
    end_idx = content.find(end_marker)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise RuntimeError(f"Markers not found or malformed: {start_marker} .. {end_marker}")

    prefix = content[: start_idx + len(start_marker)]
    suffix = content[end_idx:]
    return f"{prefix}\n{body}\n{suffix}"


def main() -> int:
    """Run the stats update and write README.md only when valid data changes it."""
    dry_run = "--dry-run" in sys.argv[1:]
    repo_root = Path(__file__).resolve().parent.parent
    readme_path = repo_root / "README.md"

    if not readme_path.is_file():
        print(f"README.md not found at {readme_path}", file=sys.stderr)
        return 1

    original = readme_path.read_text(encoding="utf-8")
    existing_areas = parse_existing_areas(original)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None

    try:
        merged_count, merged_prs = fetch_prs("merged", token)
        open_count, _ = fetch_prs("open", token)
        rank, commits, additions, deletions = fetch_contributor_stats(token)
    except RuntimeError as exc:
        print(f"Aborting README update without changes: {exc}", file=sys.stderr)
        return 1

    if merged_count <= 0 or not merged_prs:
        print("Aborting README update: merged PR list came back empty.", file=sys.stderr)
        return 1

    if existing_areas and merged_count < len(existing_areas):
        print(
            f"Aborting README update: API reported {merged_count} merged PRs, fewer than existing {len(existing_areas)}.",
            file=sys.stderr,
        )
        return 1

    stats_line = (
        f"**{merged_count} merged PRs ({open_count} open)** | "
        f"**Top #{rank} contributor** on `main` "
        f"(**{commits:,} commits**, **{additions:,}++ / {deletions:,}--** lines changed)"
    )

    pr_rows = [
        f"<details>",
        f"<summary><b>View all {merged_count} merged Pull Requests on {OWNER}/{REPO}</b></summary>",
        "<br />",
        "",
        "| PR | Title | Area |",
        "|---|---|---|",
    ]
    for pr in merged_prs:
        num = int(pr["number"])
        title = escape_md_cell(str(pr["title"]))
        area = escape_md_cell(existing_areas.get(num) or classify_area(title))
        pr_rows.append(f"| [#{num}](https://github.com/{OWNER}/{REPO}/pull/{num}) | {title} | {area} |")
    pr_rows.extend(["", "</details>"])
    prs_block = "\n".join(pr_rows)

    try:
        updated = replace_block(original, STATS_START, STATS_END, stats_line)
        updated = replace_block(updated, PRS_START, PRS_END, prs_block)
    except RuntimeError as exc:
        print(f"Aborting README update: {exc}", file=sys.stderr)
        return 1

    if updated == original:
        print(f"No changes needed ({merged_count} merged, {open_count} open, Top #{rank}, {commits} commits).")
        return 0

    if dry_run:
        print(f"[dry-run] Would update README.md: {stats_line}")
        return 0

    # Normalize to LF when writing to avoid CRLF churn across Windows and Linux runners.
    with readme_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(updated.replace("\r\n", "\n"))
    print(f"Updated README.md: {stats_line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

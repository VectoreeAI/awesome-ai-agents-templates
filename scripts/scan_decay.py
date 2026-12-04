#!/usr/bin/env python3
"""Weekly decay scan. Flags entries. Never edits the list.

A listed upstream repository is flagged when it is gone (HTTP 404), archived,
or dormant. Dormant means the commit at the tip of the default branch has had
no push for 12 months (365 days). GitHub's pushedDate is used when it is
present; otherwise the committer date of that commit is used.

Findings are written to one open tracking issue on THIS repository
(GITHUB_REPOSITORY). The script never closes that issue, and it never writes
data files, READMEs, or any git ref.

    GITHUB_TOKEN=... GITHUB_REPOSITORY=owner/repo python3 scripts/scan_decay.py
    GITHUB_TOKEN=... python3 scripts/scan_decay.py --dry-run
    python3 scripts/scan_decay.py --dry-run --limit=5
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import entries  # noqa: E402

DORMANT_DAYS = 365
ISSUE_TITLE = "Decay scan: entries that need review"
# Above this share of inconclusive repos, do not replace the tracking issue.
INCONCLUSIVE_FRACTION = 0.05
META_BATCH = 40
USER_AGENT = "awesome-ai-agents-templates-decay-scan"


def _token() -> str:
    return os.environ.get("GITHUB_TOKEN", "").strip()


def _headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
    }
    token = _token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _sleep_backoff(attempt: int, retry_after: str | None) -> None:
    if retry_after and retry_after.isdigit() and int(retry_after) > 0:
        time.sleep(int(retry_after))
        return
    time.sleep(5 * (2**attempt))


def api_json(method: str, url: str, body: dict | None = None) -> tuple[int, dict | list | None]:
    data = None if body is None else json.dumps(body).encode()
    last_status = 0
    for attempt in range(6):
        request = urllib.request.Request(url, data=data, headers=_headers(), method=method)
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                raw = response.read().decode()
                parsed = json.loads(raw) if raw else None
                return response.status, parsed
        except urllib.error.HTTPError as exc:
            last_status = exc.code
            retryable = exc.code in (403, 429) or exc.code >= 500
            if not retryable or attempt >= 5:
                return exc.code, None
            _sleep_backoff(attempt, exc.headers.get("Retry-After") if exc.headers else None)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            if attempt >= 5:
                return last_status or 0, None
            _sleep_backoff(attempt, None)
    return last_status or 0, None


def graphql(query: str) -> dict | None:
    status, payload = api_json(
        "POST",
        "https://api.github.com/graphql",
        {"query": query},
    )
    if status != 200 or not isinstance(payload, dict):
        return None
    return payload


def parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def rest_repo(full: str) -> dict | None:
    """Confirm a GraphQL miss. 404 is gone. A 200 after a rename redirect is not.

    The date is the default-branch tip, not repo.pushed_at (any branch can move that).
    """
    status, body = api_json("GET", f"https://api.github.com/repos/{full}")
    if status == 404:
        return {"gone": True}
    if status != 200 or not isinstance(body, dict):
        return None
    branch = body.get("default_branch") or "HEAD"
    dated = commit_date(full, branch)
    return {
        "gone": False,
        "archived": bool(body.get("archived")),
        "branch": branch,
        "pushed_at": dated,
        "date_is_push": False,
    }


def commit_date(full: str, branch: str) -> str | None:
    status, body = api_json(
        "GET",
        f"https://api.github.com/repos/{full}/commits/{urllib.request.quote(branch, safe='')}",
    )
    if status != 200 or not isinstance(body, dict):
        return None
    commit = body.get("commit") or {}
    committer = commit.get("committer") or {}
    return committer.get("date")


def fetch_meta(repos: list[str]) -> dict[str, dict | None]:
    found: dict[str, dict | None] = {}
    for start in range(0, len(repos), META_BATCH):
        chunk = repos[start : start + META_BATCH]
        fields = []
        for index, full in enumerate(chunk):
            owner, name = full.split("/", 1)
            fields.append(
                f"r{index}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) "
                "{ isArchived defaultBranchRef { name target { ... on Commit { pushedDate committedDate } } } }"
            )
        payload = graphql("query {\n" + "\n".join(fields) + "\n}")
        not_found: set[str] = set()
        if payload is None:
            # GraphQL missed this batch. REST still distinguishes 404 from a live repo.
            for full in chunk:
                found[full] = rest_repo(full)
            print(f"  metadata {min(start + META_BATCH, len(repos))}/{len(repos)} (GraphQL failed; used REST)")
            continue
        for error in payload.get("errors") or []:
            path = error.get("path")
            if isinstance(path, list) and path:
                not_found.add(str(path[0]))
        data = payload.get("data") or {}
        for index, full in enumerate(chunk):
            node = data.get(f"r{index}")
            if isinstance(node, dict):
                ref = node.get("defaultBranchRef") or {}
                target = ref.get("target") or {}
                pushed = target.get("pushedDate")
                committed = target.get("committedDate")
                found[full] = {
                    "gone": False,
                    "archived": bool(node.get("isArchived")),
                    "branch": ref.get("name") or "HEAD",
                    "pushed_at": pushed or committed,
                    "date_is_push": bool(pushed),
                }
            elif f"r{index}" in not_found or node is None:
                found[full] = rest_repo(full)
            else:
                found[full] = None
        print(f"  metadata {min(start + META_BATCH, len(repos))}/{len(repos)}")
    return found


def classify(meta: dict) -> tuple[str, str] | None:
    if meta.get("gone"):
        return ("gone", "repository returns 404")
    when = parse_time(meta.get("pushed_at"))
    branch = meta.get("branch") or "HEAD"
    if meta.get("date_is_push"):
        when_label = f"last push {when.date().isoformat()}" if when else "last push unknown"
    elif when:
        when_label = f"tip commit dated {when.date().isoformat()} (committer date; no push timestamp)"
    else:
        when_label = "no default-branch date"
    if meta.get("archived"):
        return ("archived", f"archived; default branch `{branch}` {when_label}")
    if when is None:
        return None
    days = (datetime.now(timezone.utc) - when).days
    if days >= DORMANT_DAYS:
        if meta.get("date_is_push"):
            detail = (
                f"no push to the default branch `{branch}` since {when.date().isoformat()} "
                f"({days} days; threshold {DORMANT_DAYS})"
            )
        else:
            detail = (
                f"default branch `{branch}` tip commit is dated {when.date().isoformat()} "
                f"({days} days; threshold {DORMANT_DAYS}; committer date, no push timestamp)"
            )
        return ("dormant", detail)
    return None


def issue_repo() -> tuple[str, str]:
    full = os.environ.get("GITHUB_REPOSITORY", "").strip()
    parts = full.split("/")
    if len(parts) != 2 or not all(parts):
        raise SystemExit(
            "GITHUB_REPOSITORY must be owner/repo. The scan only opens issues on the repository that runs it."
        )
    return parts[0], parts[1]


def find_open_issue(owner: str, repo: str) -> int | None:
    page = 1
    while page <= 20:
        status, body = api_json(
            "GET",
            f"https://api.github.com/repos/{owner}/{repo}/issues?state=open&per_page=100&page={page}",
        )
        if status != 200 or not isinstance(body, list):
            raise SystemExit(f"could not list issues (HTTP {status})")
        for item in body:
            if item.get("pull_request"):
                continue
            if item.get("title") == ISSUE_TITLE:
                return int(item["number"])
        if len(body) < 100:
            return None
        page += 1
    return None


def publish(body: str, findings: int) -> None:
    owner, repo = issue_repo()
    number = find_open_issue(owner, repo)
    if number is not None:
        status, _payload = api_json(
            "PATCH",
            f"https://api.github.com/repos/{owner}/{repo}/issues/{number}",
            {"body": body},
        )
        if status != 200:
            raise SystemExit(f"failed to update issue #{number} (HTTP {status})")
        print(f"updated issue #{number} without closing it")
        return
    if findings == 0:
        print("no findings and no open tracking issue; not opening one")
        return
    status, payload = api_json(
        "POST",
        f"https://api.github.com/repos/{owner}/{repo}/issues",
        {"title": ISSUE_TITLE, "body": body},
    )
    if status != 201 or not isinstance(payload, dict):
        raise SystemExit(f"failed to open the tracking issue (HTTP {status})")
    print(f"opened issue #{payload.get('number')}")


def render_issue(
    findings: list[dict],
    unchecked: list[str],
    scanned: int,
    skipped_no_repo: int,
    inconclusive: int,
) -> str:
    stamp = datetime.now(timezone.utc).date().isoformat()
    sections = [
        (
            "gone",
            "Repository gone (404 or removed)",
        ),
        (
            "archived",
            "Archived",
        ),
        (
            "dormant",
            f"Dormant (no push to the default branch in 12 months / {DORMANT_DAYS} days)",
        ),
    ]
    lines = [
        f"Weekly scan of listed upstream repositories, {stamp}. "
        "**Nothing on the list was removed or edited.** "
        "Each item below needs a human decision. To remove one, delete its file under "
        "`data/templates/`, run `python3 scripts/generate_readmes.py`, and open a pull request.",
        "",
        "This issue is not closed by the scan. Closing it is a maintainer action after review. "
        "The next scan updates this issue while it stays open.",
        "",
    ]
    for kind, label in sections:
        rows = [item for item in findings if item["kind"] == kind]
        if not rows:
            continue
        lines.append(f"### {label} ({len(rows)})")
        lines.append("")
        for item in rows:
            lines.append(
                f"- [ ] **{item['name']}** ({item['category']}) — {item['url']} — {item['detail']} (`{item['file']}`)"
            )
        lines.append("")
    if not findings:
        lines.append("_Nothing to review this week._")
        lines.append("")
    if unchecked:
        lines.append(f"<details><summary>Not checked ({len(unchecked)}) — no verdict, not flagged</summary>")
        lines.append("")
        lines.extend(f"- {url}" for url in unchecked)
        lines.append("")
        lines.append("</details>")
        lines.append("")
    lines.append(
        f"<sub>{scanned} upstream repositories scanned, {skipped_no_repo} entries skipped because they have no `repo`, "
        f"{inconclusive} inconclusive and not flagged. "
        f"Dormancy threshold is {DORMANT_DAYS} days. Generated by `scripts/scan_decay.py`.</sub>"
    )
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    dry = "--dry-run" in argv
    limit_arg = next((arg for arg in argv if arg.startswith("--limit=")), "")
    limit = int(limit_arg.split("=", 1)[1]) if limit_arg else 0
    loaded = entries.load_entries()
    problems = entries.validate_entries(loaded)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    if limit:
        loaded = loaded[:limit]
    targets = [entry for entry in loaded if entry.get("repo")]
    skipped = len(loaded) - len(targets)
    repos = list(dict.fromkeys(entry["repo"] for entry in targets))
    print(f"scanning {len(targets)} entries across {len(repos)} repositories ({skipped} without repo)")
    if not repos:
        print("nothing to scan")
        return 0
    meta = fetch_meta(repos)
    findings = []
    unchecked = []
    order = {name: index for index, name in enumerate(entry["name"] for entry in loaded)}
    for entry in targets:
        info = meta.get(entry["repo"])
        if not info:
            unchecked.append(f"https://github.com/{entry['repo']}")
            continue
        result = classify(info)
        if result is None and not info.get("gone") and not info.get("archived") and not info.get("pushed_at"):
            unchecked.append(f"https://github.com/{entry['repo']}")
            continue
        if result is None:
            continue
        kind, detail = result
        findings.append(
            {
                "kind": kind,
                "name": entry["name"],
                "category": entry["category"],
                "url": f"https://github.com/{entry['repo']}",
                "detail": detail,
                "file": entry["file"],
            }
        )
    findings.sort(key=lambda item: order.get(item["name"], 0))
    inconclusive = len(unchecked)
    print(f"{len(findings)} finding(s), {inconclusive} inconclusive, {skipped} without repo")
    for kind in ("gone", "archived", "dormant"):
        rows = [item for item in findings if item["kind"] == kind]
        if not rows:
            continue
        print(f"\n## {kind} ({len(rows)})")
        for item in rows:
            print(f"- {item['name']} — {item['detail']}")
    allowed_inconclusive = max(1, math.ceil(len(repos) * INCONCLUSIVE_FRACTION))
    if inconclusive > allowed_inconclusive:
        print(
            f"\nERROR: {inconclusive} of {len(repos)} repositories could not be checked "
            f"(limit {allowed_inconclusive}). Not updating the tracking issue.",
            file=sys.stderr,
        )
        return 1
    body = render_issue(findings, unchecked, len(repos), skipped, inconclusive)
    if dry:
        print("\n--dry-run; not writing an issue\n")
        print(body)
        return 0
    if not _token():
        print("GITHUB_TOKEN is required to write the tracking issue.", file=sys.stderr)
        return 1
    publish(body, len(findings))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

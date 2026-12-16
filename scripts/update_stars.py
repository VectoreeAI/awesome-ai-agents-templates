"""Record public GitHub star totals. README generation itself stays offline."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from urllib.parse import urlencode

import entries
from scan_decay import api_json


def fetch_counts(repos: list[str]) -> dict[str, int]:
    counts = {}
    # Batch exact repository qualifiers. Never match by project name alone.
    for start in range(0, len(repos), 20):
        group = repos[start:start + 20]
        requested = {repo.casefold(): repo for repo in group}
        query = urlencode({"q": " ".join(f"repo:{repo}" for repo in group), "per_page": 30})
        status, result = api_json("GET", f"https://api.github.com/search/repositories?{query}")
        if status == 422:
            # A single missing repo can invalidate a group. Check these individually.
            continue
        if status != 200 or not isinstance(result, dict):
            raise RuntimeError(f"GitHub repository search failed ({status}); keeping previous snapshot")
        for item in result["items"]:
            repo = requested.get(item["full_name"].casefold())
            if repo and entries.is_int(item.get("stargazers_count")):
                counts[repo] = item["stargazers_count"]
        print(f"Read {len(counts)} of {len(repos)} repositories", flush=True)
    # Search may omit forks, recent additions and renamed repositories.
    for repo in sorted(set(repos) - counts.keys()):
        status, item = api_json("GET", f"https://api.github.com/repos/{repo}")
        if status == 200 and isinstance(item, dict) and entries.is_int(item.get("stargazers_count")):
            counts[repo] = item["stargazers_count"]
        else:
            print(f"Skipping {repo} (HTTP {status}); no estimate substituted", flush=True)
    return counts


def main() -> None:
    rows = entries.load_entries()
    problems = entries.validate_entries(rows)
    if problems:
        raise SystemExit("\n".join(problems))
    repos = sorted({row["repo"] for row in rows}, key=str.casefold)
    counts = fetch_counts(repos)
    if not counts or len(counts) < 0.95 * len(repos):
        raise SystemExit("Below 95% coverage; leaving last good snapshot untouched")
    day = datetime.now(timezone.utc).date()
    history = entries.read_stars()
    updated = entries.record_stars(history, day, counts)
    entries.STARS_FILE.write_text(json.dumps(updated, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{day}: {len(counts)}/{len(repos)} GitHub star totals")


if __name__ == "__main__":
    main()

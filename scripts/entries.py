"""Load and validate data/templates/*.yml and render the README cards.

One YAML file per template. README.md and README.zh.md are generated from
these files so an add-entry pull request is a new file, not an edit to a
shared list.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.stderr.write(
        "PyYAML is required. Install it with: pip install -r requirements.txt\n"
    )
    raise SystemExit(1)

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = ROOT / "data" / "templates"
STARS_FILE = ROOT / "data" / "stars.json"
GET_STARTED_URL = "https://vectoree.ai/dashboard/templates"

# English heading, Chinese heading. Order is the README section order.
# Getting Started stays on the list, after the other categories.
CATEGORIES: list[tuple[str, str]] = [
    ("Coding Agents", "编程 Agent"),
    ("Coding Agent Workspaces", "编程 Agent 工作台"),
    ("Desktop Cowork", "桌面协作"),
    ("Personal Assistants", "个人助手"),
    ("Chat and Web UI", "对话与 Web 界面"),
    ("Agent Platforms", "Agent 平台"),
    ("Workflow and Automation", "工作流与自动化"),
    ("RAG and Knowledge", "RAG 与知识库"),
    ("Research and Briefing", "研究与简报"),
    ("Browser Agents", "浏览器 Agent"),
    ("Voice", "语音"),
    ("Video and Media", "视频与媒体"),
    ("Design and Office", "设计与办公"),
    ("Team Workspaces", "团队工作区"),
    ("Model Gateways", "模型网关"),
    ("Finance and Trading", "金融与交易"),
    ("Education", "教育"),
    ("Security", "安全"),
    ("Career", "职业"),
    ("Social and Scheduling", "社交与排期"),
    ("General Agents", "通用 Agent"),
    ("Getting Started", "入门"),
]

CATEGORY_ZH = dict(CATEGORIES)
ALLOWED_TAGS = ("AI", "Auth", "Database", "Storage", "Functions")

# Known vectoree.en sentences. When vectoree.zh is set, it must use this wording.
# The sentence stays in the data file and is not printed on the card.
VECTOREE_ZH = {
    "Vectoree provides the backend for model serving and related agent capabilities.": "Vectoree 提供模型服务及相关 Agent 能力的后端。",
    "Vectoree provides the backend for model serving, authentication, and related agent capabilities.": "Vectoree 提供模型服务、身份认证及相关 Agent 能力的后端。",
    "Vectoree provides the backend for model serving, authentication, database, and related agent capabilities.": "Vectoree 提供模型服务、身份认证、数据库及相关 Agent 能力的后端。",
    "Vectoree provides the backend for model serving, authentication, database, and storage.": "Vectoree 提供模型服务、身份认证、数据库与存储的后端。",
    "Vectoree provides the backend for model serving, database, and related agent capabilities.": "Vectoree 提供模型服务、数据库及相关 Agent 能力的后端。",
    "Vectoree provides the backend for model serving, search, and related agent capabilities.": "Vectoree 提供模型服务、搜索及相关 Agent 能力的后端。",
    "Vectoree provides the backend for model serving, search, authentication, database, and storage.": "Vectoree 提供模型服务、搜索、身份认证、数据库与存储的后端。",
    "Vectoree provides the backend for model serving, storage, and related agent capabilities.": "Vectoree 提供模型服务、存储及相关 Agent 能力的后端。",
}

ENTRY_KEYS = {
    "name",
    "category",
    "order",
    "repo",
    "edition",
    "description",
    "license_line",
    "note",
    "tags",
    "vectoree",
    "get_started",
    "added",
    "file",
}
LOCALE_KEYS = {"en", "zh"}
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
ADDED_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RECENTLY_ADDED_LIMIT = 8
PLAIN_LICENSE_CORES = {
    "mit",
    "apache-2.0",
    "mit or apache-2.0",
    "mit/apache-2.0",
}
ZH_PLAIN_CORES = {"MIT", "Apache-2.0", "MIT OR Apache-2.0", "MIT/Apache-2.0"}


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug


def anchor(heading: str) -> str:
    """GitHub-style heading anchor for the headings this list uses."""
    text = heading.lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", "-", text)
    return text


def is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def is_plain_license_line(text: str) -> bool:
    """True when a license line is only plain MIT, Apache-2.0, or MIT OR Apache-2.0.

    Those three do not get a license line. A line that names a different
    license, adds restrictions, or says which part of a mixed repo is which
    is not plain.
    """
    stripped = text.strip().rstrip("。.").strip()
    stripped = re.sub(r"\s+", " ", stripped)
    low = stripped.lower().replace("apache 2.0", "apache-2.0")
    core = low
    for prefix in (
        "upstream license is ",
        "upstream license: ",
        "license is ",
        "license: ",
    ):
        if core.startswith(prefix):
            core = core[len(prefix) :]
            break
    core = core.removeprefix("plain ").strip()
    if core in PLAIN_LICENSE_CORES:
        return True
    if re.fullmatch(r"(the )?(mit|apache-2\.0)( license)?", core):
        return True
    zh = stripped
    for prefix in ("上游许可证为", "上游许可证是", "许可证为"):
        if zh.startswith(prefix):
            zh = zh[len(prefix) :].strip()
            break
    zh = zh.removeprefix("普通的").removeprefix("普通").strip()
    return zh in ZH_PLAIN_CORES


def license_rule_self_check() -> list[str]:
    """Fixed cases so the plain-license rule cannot drift silently."""
    rejected = [
        "Upstream license is MIT.",
        "Upstream license is Apache-2.0.",
        "Upstream license is MIT OR Apache-2.0.",
        "MIT",
        "Apache-2.0",
        "上游许可证为 MIT。",
        "上游许可证为 Apache-2.0。",
        "上游许可证为 MIT OR Apache-2.0。",
    ]
    accepted = [
        "Upstream license is AGPL-3.0.",
        "Upstream license is GPL-3.0.",
        "Upstream license is Apache-2.0; third-party components retain their own licenses.",
        "Upstream license is Apache-2.0; attribution is requested in user-facing documentation.",
        "Upstream license is Apache-2.0 with additional restrictions.",
        "Upstream license is modified Apache-2.0 with additional restrictions.",
        "Upstream license is custom with branding restrictions.",
        "Upstream license is mixed: MIT for the desktop app, with a source-available commercial license for the `ee/` directory.",
        "Upstream license is mixed: Apache-2.0 for the core, with the OpenMausBot Enterprise License for the `enterprise/` directory.",
        "Upstream license is mixed: MIT for the core, with the Onyx Enterprise License for the `ee/` directories.",
        "Upstream is mixed — MIT for much of the repo; `autogpt_platform/` uses Polyform Shield (additional commercial restrictions).",
        "Core is MIT; packages/ee is separately licensed.",
        "Upstream license is Sustainable Use License (fair-code) with additional commercial restrictions.",
        "Upstream license is Apache-2.0 with additional commercial restrictions for derivatives.",
        "上游许可证为 AGPL-3.0。",
        "上游许可证为 Apache-2.0；第三方组件保留其各自的许可证。",
        "核心为 MIT；`packages/ee` 另行授权。",
        "上游为混合授权——仓库大部分为 MIT；`autogpt_platform/` 使用 Polyform Shield（另有商业限制）。",
    ]
    problems = []
    for line in rejected:
        if not is_plain_license_line(line):
            problems.append(f"license rule should reject {line!r}")
    for line in accepted:
        if is_plain_license_line(line):
            problems.append(f"license rule should allow {line!r}")
    return problems


def _yaml_error(path: Path, exc: yaml.YAMLError) -> str:
    hint = ""
    text = path.read_text(encoding="utf-8")
    if re.search(r"^\s+\w+:\s.*:\s", text, re.MULTILINE):
        hint = "\nA value that contains ': ' must be quoted."
    return f"{path}: invalid YAML — {exc}{hint}"


def load_entries(directory: Path = TEMPLATES_DIR) -> list[dict]:
    if not directory.is_dir():
        raise SystemExit(f"missing {directory}")
    entries = []
    unexpected = []
    for path in sorted(directory.iterdir()):
        if path.name.startswith("."):
            continue
        if path.suffix != ".yml":
            unexpected.append(f"{path}: data/templates/ only holds .yml files")
            continue
        try:
            doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            raise SystemExit(_yaml_error(path, exc))
        if not isinstance(doc, dict):
            raise SystemExit(f"{path}: file must be a YAML mapping")
        doc["file"] = str(path.relative_to(ROOT))
        entries.append(doc)
    if unexpected:
        raise SystemExit("\n".join(unexpected))
    return entries


def _locale_block(entry: dict, key: str, *, require_en: bool) -> list[str]:
    problems = []
    at = entry.get("file", entry.get("name", "(unknown)"))
    value = entry.get(key)
    if value is None:
        if require_en:
            problems.append(f"{at}: {key!r} is required")
        return problems
    if not isinstance(value, dict):
        problems.append(f"{at}: {key!r} must be a mapping with 'en' and optional 'zh'")
        return problems
    extra = [k for k in value if k not in LOCALE_KEYS]
    if extra:
        problems.append(
            f"{at}: {key} has {extra}; only 'en' and 'zh' are rendered"
        )
    en = value.get("en")
    if require_en and (not isinstance(en, str) or not en.strip()):
        problems.append(f"{at}: {key}.en is required")
    elif en is not None and (not isinstance(en, str) or not en.strip() or "\n" in en):
        problems.append(f"{at}: {key}.en must be one non-empty line")
    zh = value.get("zh")
    if zh is not None and (not isinstance(zh, str) or not zh.strip() or "\n" in zh):
        problems.append(f"{at}: {key}.zh must be one non-empty line, or omit it")
    return problems


def validate_entries(entries: list[dict]) -> list[str]:
    problems = license_rule_self_check()
    seen_names: dict[str, str] = {}
    seen_slugs: dict[str, str] = {}
    edition_slugs: set[str] = set()
    for entry in entries:
        at = entry.get("file", "(unknown)")
        extra = [k for k in entry if k not in ENTRY_KEYS]
        if extra:
            allowed = ", ".join(sorted(ENTRY_KEYS - {"file"}))
            problems.append(f"{at}: unknown field(s) {extra}; an entry may only have {allowed}")
        name = entry.get("name")
        if not isinstance(name, str) or not name.strip() or "\n" in name:
            problems.append(f"{at}: 'name' must be one non-empty line")
            continue
        if name in seen_names:
            problems.append(f"{at}: duplicate name {name!r}, already in {seen_names[name]}")
        seen_names[name] = at
        slug = slugify(name)
        if not slug:
            problems.append(f"{at}: 'name' does not make a filename")
        else:
            expected = f"data/templates/{slug}.yml"
            if entry.get("file") and entry["file"] != expected:
                problems.append(f"{at}: filename must be {expected}")
            if slug in seen_slugs:
                problems.append(f"{at}: slug {slug!r} collides with {seen_slugs[slug]}")
            seen_slugs[slug] = at
        category = entry.get("category")
        if category not in CATEGORY_ZH:
            problems.append(
                f"{at}: 'category' must be one of {', '.join(en for en, _ in CATEGORIES)} "
                f"(got {category!r})"
            )
        if "order" in entry and not is_int(entry["order"]):
            problems.append(f"{at}: 'order' must be an integer")
        elif "order" in entry and entry["order"] < 1:
            problems.append(f"{at}: 'order' must be 1 or greater")
        if "added" in entry:
            added = entry.get("added")
            if isinstance(added, date) and not isinstance(added, datetime):
                entry["added"] = added.isoformat()
            elif isinstance(added, datetime):
                entry["added"] = added.date().isoformat()
            elif not isinstance(added, str) or not ADDED_RE.fullmatch(added.strip()):
                problems.append(
                    f"{at}: 'added' must be an ISO date YYYY-MM-DD (got {added!r})"
                )
            else:
                entry["added"] = added.strip()
                try:
                    date.fromisoformat(entry["added"])
                except ValueError:
                    problems.append(f"{at}: 'added' is not a real calendar date")
        repo = entry.get("repo")
        if not isinstance(repo, str) or not REPO_RE.fullmatch(repo):
            problems.append(f"{at}: 'repo' must be owner/repo (got {repo!r})")
        if "edition" in entry:
            edition = entry["edition"]
            if not isinstance(edition, dict) or set(edition) != {"slug", "order", "task"}:
                problems.append(f"{at}: 'edition' must contain slug, order and task")
            else:
                page = edition["slug"]
                if not isinstance(page, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", page):
                    problems.append(f"{at}: invalid edition.slug")
                elif page in edition_slugs:
                    problems.append(f"{at}: duplicate edition.slug {page!r}")
                else:
                    edition_slugs.add(page)
                if not is_int(edition["order"]) or edition["order"] < 1:
                    problems.append(f"{at}: edition.order must be a positive integer")
                task = edition["task"]
                if not isinstance(task, dict) or set(task) != LOCALE_KEYS or any(
                    not isinstance(s, str) or not s.strip() or re.search(r"[\r\n|]", s)
                    for s in task.values()
                ):
                    problems.append(f"{at}: edition.task needs single-line en and zh labels without pipes")
        problems.extend(_locale_block(entry, "description", require_en=True))
        description = entry.get("description") if isinstance(entry.get("description"), dict) else {}
        for loc, text in description.items():
            if not isinstance(text, str):
                continue
            if "https://github.com/" in text or "](https://github.com/" in text:
                problems.append(
                    f"{at}: description.{loc} must not include the upstream link; set 'repo' and leave the 'based on' ending to the generator"
                )
        if repo and isinstance(description.get("en"), str):
            if description["en"].rstrip().endswith(" based on"):
                problems.append(f"{at}: description.en must not end with 'based on'; the generator adds that ending")
        problems.extend(_locale_block(entry, "license_line", require_en=False))
        problems.extend(_locale_block(entry, "note", require_en=False))
        license_line = entry.get("license_line")
        if isinstance(license_line, dict):
            if not isinstance(license_line.get("en"), str) or not license_line.get("en", "").strip():
                problems.append(f"{at}: license_line.en is required when license_line is set")
            else:
                if is_plain_license_line(license_line["en"]):
                    problems.append(
                        f"{at}: license_line.en is plain MIT, Apache-2.0, or MIT OR Apache-2.0; omit license_line"
                    )
            zh_line = license_line.get("zh")
            if isinstance(zh_line, str) and is_plain_license_line(zh_line):
                problems.append(
                    f"{at}: license_line.zh is plain MIT, Apache-2.0, or MIT OR Apache-2.0; omit license_line"
                )
        tags = entry.get("tags")
        if not isinstance(tags, list) or not tags or not all(isinstance(t, str) for t in tags):
            problems.append(f"{at}: 'tags' must be a list of tag names")
        else:
            if tags[0] != "AI":
                problems.append(f"{at}: 'tags' must start with AI")
            if len(tags) != len(set(tags)):
                problems.append(f"{at}: 'tags' has a duplicate")
            unknown = [t for t in tags if t not in ALLOWED_TAGS]
            if unknown:
                problems.append(
                    f"{at}: unknown tag(s) {unknown}; use only {', '.join(ALLOWED_TAGS)}"
                )
        vectoree = entry.get("vectoree")
        problems.extend(_locale_block(entry, "vectoree", require_en=True))
        if isinstance(vectoree, dict) and isinstance(vectoree.get("en"), str):
            en_sentence = vectoree["en"]
            if en_sentence in VECTOREE_ZH:
                zh_sentence = vectoree.get("zh")
                if zh_sentence is not None and zh_sentence != VECTOREE_ZH[en_sentence]:
                    problems.append(
                        f"{at}: vectoree.zh does not match the Chinese wording for that English sentence"
                    )
            elif not (isinstance(vectoree.get("zh"), str) and vectoree["zh"].strip()):
                problems.append(
                    f"{at}: vectoree.en is not one of the known sentences; provide vectoree.zh"
                )
        if entry.get("get_started") != GET_STARTED_URL:
            problems.append(
                f"{at}: 'get_started' must be {GET_STARTED_URL}"
            )
    return problems


def sort_key(entry: dict) -> tuple:
    order = entry.get("order")
    if is_int(order):
        return (0, order, entry["name"].casefold())
    return (1, 0, entry["name"].casefold())


def entries_by_category(entries: list[dict]) -> list[tuple[str, list[dict]]]:
    grouped = []
    for en, _zh in CATEGORIES:
        rows = [e for e in entries if e.get("category") == en]
        rows.sort(key=sort_key)
        if rows:
            grouped.append((en, rows))
    return grouped


def _description_line(entry: dict, lang: str) -> str:
    description = entry["description"]
    repo = entry["repo"]
    if lang == "zh" and not description.get("zh"):
        # Maintainer fills description.zh later. Keep the English sentence,
        # including its "based on" ending, so the claim is not dropped.
        return _description_line(entry, "en")
    text = description["zh"] if lang == "zh" else description["en"]
    if lang == "zh" and description.get("zh"):
        return f"{text}，基于 [{repo}](https://github.com/{repo})。"
    if lang == "en":
        return f"{text} based on [{repo}](https://github.com/{repo})."
    return text


def _second_paragraphs(entry: dict, lang: str) -> list[str]:
    lines = []
    for key in ("license_line", "note"):
        block = entry.get(key)
        if not isinstance(block, dict):
            continue
        text = block.get(lang) or block.get("en")
        if isinstance(text, str) and text.strip():
            lines.append(text)
    return lines


def read_stars() -> dict[str, dict[str, int]]:
    if not STARS_FILE.exists():
        return {}
    history = json.loads(STARS_FILE.read_text(encoding="utf-8"))
    for day, totals in history.items():
        if date.fromisoformat(day).isoformat() != day or not totals:
            raise ValueError(f"Invalid star snapshot: {day}")
        for repo, total in totals.items():
            if not REPO_RE.fullmatch(repo) or not is_int(total) or total < 0:
                raise ValueError(f"Invalid star total for {repo} on {day}")
    return history


def record_stars(history: dict, day: date, totals: dict[str, int]) -> dict:
    """Bound history and allow a same-day retry without losing earlier successes."""
    key = day.isoformat()
    if history and max(history) > key:
        raise ValueError("Refusing to replace a newer snapshot")
    cutoff = (day - timedelta(days=13)).isoformat()
    result = {d: row for d, row in history.items() if d >= cutoff}
    result[key] = {**history.get(key, {}), **totals}
    return result


def weekly_gains(entries: list[dict], history: dict) -> tuple[list[tuple[int, str]], int]:
    """Rank positive net changes only for repos seen on both exact UTC dates."""
    end = max(history)
    start = (date.fromisoformat(end) - timedelta(days=7)).isoformat()
    before, after = history.get(start, {}), history[end]
    names = {e["repo"]: e["name"] for e in entries}
    paired = names.keys() & before.keys() & after.keys()
    gains = [(after[r] - before[r], names[r]) for r in paired if after[r] > before[r]]
    gains.sort(key=lambda row: (-row[0], row[1].casefold()))
    return gains[:5], len(paired)


def render_weekly(entries: list[dict], lang: str, history: dict) -> str:
    zh = lang == "zh"
    title = "本周增长" if zh else "Trending this week"
    lines = ['<a id="weekly"></a>', "", f"## {title}", ""]
    if not history:
        lines.append("暂无 GitHub Star 快照。" if zh else "No GitHub star snapshots yet.")
        return "\n".join(lines)
    end = max(history)
    gains, paired = weekly_gains(entries, history)
    if not paired:
        lines.append(
            f"数据截至 {end} UTC。周榜需要两次间隔 7 天的记录。"
            if zh else
            f"Snapshot: {end} UTC. Weekly gains need two readings seven days apart."
        )
        totals = history[end]
        top = sorted((e for e in entries if e["repo"] in totals),
                     key=lambda e: (-totals[e["repo"]], e["name"].casefold()))[:3]
        if top:
            label = "当前累计 Star 前三（非周增量）" if zh else "Most starred overall (not weekly gains)"
            links = [f"[{e['name']}](#{anchor(e['name'])}) ★ {totals[e['repo']]:,}" for e in top]
            lines.extend(["", f"**{label}** — " + " · ".join(links)])
    else:
        start = date.fromisoformat(end) - timedelta(days=7)
        label = f"{paired} 个项目可比，按 GitHub Star 净增量排序" if zh else f"Net GitHub stars gained across {paired} comparable projects"
        lines.extend([f"{start} → {end} UTC · {label}", ""])
        for index, (gain, name) in enumerate(gains, 1):
            lines.append(f"{index}. [{name}](#{anchor(name)}) · **+{gain:,}** ★")
        if not gains:
            lines.append("本期没有项目净增长。" if zh else "No positive net gains this week.")
    return "\n".join(lines)


def render_card(entry: dict, lang: str, stars: int | None = None) -> str:
    text = _description_line(entry, lang)
    if stars is not None:
        text += f" <sub>★ {stars:,}</sub>"
    parts = [f"### {entry['name']}", "", text, ""]
    for paragraph in _second_paragraphs(entry, lang):
        parts.extend([paragraph, ""])
    parts.append("---")
    return "\n".join(parts)


def render_body(entries: list[dict], lang: str, totals: dict[str, int]) -> str:
    sections = []
    for category, rows in entries_by_category(entries):
        heading = category if lang == "en" else CATEGORY_ZH[category]
        cards = "\n\n".join(render_card(row, lang, totals.get(row["repo"])) for row in rows)
        if category == "RAG and Knowledge" and {"RAGFlow", "AnythingLLM", "FastGPT"} <= {r["name"] for r in rows}:
            guide = (
                "Start with [RAGFlow](#ragflow) for complex documents and citations, "
                "[AnythingLLM](#anythingllm) for a local-first workspace, or "
                "[FastGPT](#fastgpt) to build visual workflows around a knowledge base."
                if lang == "en" else
                "需要解析复杂文档、核对引用，先看 [RAGFlow](#ragflow)；"
                "想在本地管理知识库，先看 [AnythingLLM](#anythingllm)；"
                "想把知识库接入可视化工作流，先看 [FastGPT](#fastgpt)。"
            )
            if {"Mem0", "Graphiti", "Cognee"} <= {r["name"] for r in rows}:
                guide += (
                    " To keep what an agent has already learned, use [Mem0](#mem0) for facts from a chat, "
                    "[Graphiti](#graphiti) when those facts change over time, or "
                    "[Cognee](#cognee) to search that memory on this computer."
                    if lang == "en" else
                    "想记下 Agent 已经学过的内容：对话里的事实看 [Mem0](#mem0)，"
                    "事实会变看 [Graphiti](#graphiti)，"
                    "想在本机检索看 [Cognee](#cognee)。"
                )
            cards = f"{guide}\n\n{cards}"
        sections.append(f"## {heading}\n\n{cards}")
    return "\n\n".join(sections)


def render_toc(entries: list[dict], lang: str) -> str:
    lines = []
    for en, rows in entries_by_category(entries):
        heading = en if lang == "en" else CATEGORY_ZH[en]
        lines.append(f"- [{heading}](#{anchor(heading)}) ({len(rows)})")
    return "\n".join(lines)


def _git_output(args: list[str]) -> str:
    try:
        return subprocess.check_output(
            args,
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def first_readme_heading_dates() -> dict[str, str]:
    """Map card name -> YYYY-MM-DD when ### Name first appeared in README.md.

    This is the factual list-membership date. The YAML migration added almost
    every data/templates/*.yml on one day, so the README history is the source
    of truth for older entries. Optional YAML `added:` overrides this.
    """
    log = _git_output(
        ["git", "log", "--reverse", "--format=COMMIT %cI", "-p", "--", "README.md"]
    )
    first: dict[str, str] = {}
    current_date: str | None = None
    for line in log.splitlines():
        if line.startswith("COMMIT "):
            current_date = line[7:17]
            continue
        if current_date and line.startswith("+### ") and not line.startswith("+++"):
            name = line[5:].strip()
            if name and name not in first:
                first[name] = current_date
    return first


def first_yml_add_date(slug: str) -> str | None:
    path = f"data/templates/{slug}.yml"
    out = _git_output(
        ["git", "log", "--diff-filter=A", "--reverse", "--format=%cI", "--", path]
    )
    if not out:
        return None
    return out.splitlines()[0][:10]


def resolve_added_date(entry: dict, readme_dates: dict[str, str]) -> str | None:
    raw = entry.get("added")
    if isinstance(raw, str) and ADDED_RE.fullmatch(raw):
        return raw
    name = entry.get("name")
    if isinstance(name, str) and name in readme_dates:
        return readme_dates[name]
    if isinstance(name, str):
        yml_date = first_yml_add_date(slugify(name))
        if yml_date:
            return yml_date
    return None


def recently_added_entries(
    entries: list[dict], *, limit: int = RECENTLY_ADDED_LIMIT
) -> list[tuple[str, dict]]:
    """Return up to `limit` (date, entry) pairs, newest first.

    Undated working-tree entries (not yet in git history) sort as UTC today so
    a local regenerate before commit still matches same-day CI.
    """
    readme_dates = first_readme_heading_dates()
    today = datetime.now(timezone.utc).date().isoformat()
    rows: list[tuple[str, str, dict]] = []
    for entry in entries:
        added = resolve_added_date(entry, readme_dates) or today
        rows.append((added, entry["name"].casefold(), entry))
    rows.sort(key=lambda row: row[1])
    rows.sort(key=lambda row: row[0], reverse=True)
    return [(added, entry) for added, _name, entry in rows[:limit]]


def render_recently_added(entries: list[dict], lang: str) -> str:
    rows = recently_added_entries(entries)
    if not rows:
        return ""
    by_date: dict[str, list[str]] = {}
    for added, entry in rows:
        name = entry["name"]
        by_date.setdefault(added, []).append(f"[{name}](#{anchor(name)})")
    body = "\n".join(f"- {day} · {' · '.join(links)}" for day, links in by_date.items())
    if lang == "en":
        return f"## Recently Added\n\n{body}"
    return f"## 最近收录\n\n{body}"


def render_related_lists(lang: str) -> str:
    if lang == "en":
        return """## Related lists

Other curated lists in the same neighborhood — agents, skills, and templates people already use. Complementary reading, not a ranking.

- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) — classic awesome list of AI agents and agent frameworks
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) — Claude Code resources, commands, and workflows
- [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) — installable agent skills
- [mergisi/awesome-openclaw-agents](https://github.com/mergisi/awesome-openclaw-agents) — OpenClaw-oriented agent templates
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) — Model Context Protocol servers
- [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) — Claude Code subagents
- [kaushikb11/awesome-llm-agents](https://github.com/kaushikb11/awesome-llm-agents) — LLM agents and multi-agent frameworks"""
    return """## 相关列表

同一片邻域里的其他精选列表——人们已经在用的 Agent、技能与模板。互补阅读，不是排名。

- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) — 经典的 AI Agent 与 Agent 框架 awesome 列表
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) — Claude Code 资源、命令与工作流
- [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) — 可安装的 Agent 技能
- [mergisi/awesome-openclaw-agents](https://github.com/mergisi/awesome-openclaw-agents) — 偏 OpenClaw 的 Agent 模板
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) — Model Context Protocol 服务器
- [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) — Claude Code 子 Agent
- [kaushikb11/awesome-llm-agents](https://github.com/kaushikb11/awesome-llm-agents) — LLM Agent 与多智能体框架"""


# Curated shortcuts refer to existing cards, never additional catalog entries.
PICKS = (
    ("DeerFlow", "Research a topic", "多步骤调研"),
    ("OpenClaw", "Chat across apps", "跨平台个人助手"),
    ("RAGFlow", "Ask your documents", "文档问答"),
    ("TrendRadar", "Track industry news", "行业热点追踪"),
    ("Presenton", "Draft a slide deck", "生成演示稿"),
    ("Meetily", "Summarize a meeting", "整理会议纪要"),
)

EXAMPLES = (
    ("pricing", "Compare two quotes", "比较两份报价"),
    ("policy", "Check policy citations", "核对新旧政策"),
    ("meeting", "Extract action items", "提取会议待办"),
    ("python", "Review two lines of Python", "审查两行 Python"),
)

TASKS = (
    ("research", "Research", "市场调研", (
        ("Vane", "Web Q&A", "搜索问答"),
        ("GPT-Researcher", "Cited reports", "带引用的报告"),
        ("DeerFlow", "Delegate subtasks", "多 Agent 分工"),
    )),
    ("monitor", "Monitoring", "追踪动态", (
        ("TrendRadar", "Keyword alerts", "关键词提醒"),
        ("Horizon", "Bilingual digest", "中英双语日报"),
    )),
    ("video", "Short video", "制作短视频", (
        ("AutoClip", "Cut long footage", "长视频切片"),
        ("MoneyPrinterTurbo", "Start from a topic", "从选题生成视频"),
        ("Toonflow", "Storyboard a short", "短剧分镜"),
    )),
    ("slides", "Slides", "演示稿", (
        ("Presenton", "Prompt to PowerPoint", "提示词生成 PPT"),
        ("GenOffice", "Work across Office files", "处理多种办公文件"),
    )),
    ("documents", "Document processing", "文档处理", (
        ("MarkItDown", "Office files to Markdown", "办公文件转 Markdown"),
        ("Docling", "Scanned PDFs and tables", "扫描件和表格解析"),
        ("PageIndex", "Search long PDFs by section", "按章节检索长篇 PDF"),
    )),
    ("knowledge", "Document Q&A", "文档问答", (
        ("RAGFlow", "Trace citations", "核对引用"),
        ("AnythingLLM", "Local workspace", "本地工作区"),
        ("FastGPT", "Visual RAG workflows", "可视化知识库流程"),
    )),
    ("memory", "Agent memory", "Agent 记忆", (
        ("Mem0", "Facts from a chat", "记住对话里的事实"),
        ("Graphiti", "Facts that change", "事实会随时间变化"),
        ("Cognee", "Search on this computer", "在本机检索记忆"),
    )),
    ("meetings", "Speech to text", "语音转写", (
        ("Meetily", "Meeting recordings", "整理会议录音"),
        ("Handy", "Offline dictation", "离线听写"),
    )),
    ("coding", "Coding", "编程", (
        ("Cline", "VS Code", "VS Code 扩展"),
        ("Codex", "CLI", "终端"),
        ("OpenCode", "Desktop app", "桌面应用"),
        ("OpenHands", "Self-hosted agents", "自托管"),
    )),
    ("automation", "Automation", "工作流自动化", (
        ("n8n", "Mix code and visual steps", "可视化流程加代码"),
        ("Activepieces", "MCP integrations", "MCP 集成"),
        ("Coze Studio", "Visual agent builder", "可视化搭建 Agent"),
    )),
)


def render_picks(entries: list[dict], lang: str) -> str:
    names = {e["name"] for e in entries}
    cells = []
    for name, en, zh in PICKS:
        if name not in names:
            continue
        image = f"assets/picks/{slugify(name)}.webp"
        if not (ROOT / image).is_file():
            raise ValueError(f"Missing preview for {name}: {image}")
        label = escape(zh if lang == "zh" else en)
        cells.append(
            f'<td width="33%" align="center"><a href="#{anchor(name)}">'
            f'<img src="{image}" alt="{escape(name)}: {label}"><br>'
            f'<strong>{escape(name)}</strong></a><br>{label}</td>'
        )
    if not cells:
        return ""
    title = "编辑精选" if lang == "zh" else "Editor’s picks"
    credit = "截图来源" if lang == "zh" else "Image credits"
    rows = ["<tr>\n" + "\n".join(cells[i:i + 3]) + "\n</tr>" for i in range(0, len(cells), 3)]
    return "\n".join(['<a id="picks"></a>', "", f"## {title}", "", "<table>", *rows,
                      "</table>", "", f"[{credit}](assets/picks/README.md)"])


def render_examples(lang: str) -> str:
    zh = lang == "zh"
    suffix = ".zh.md" if zh else ".md"
    links = [f"[{cn if zh else en}](examples/{slug}{suffix})" for slug, en, cn in EXAMPLES]
    # Keep the copyable homepage challenge identical to its standalone version.
    sample = (ROOT / "examples" / f"{EXAMPLES[0][0]}{suffix}").read_text(encoding="utf-8")
    block = re.search(r"^```text\n.+?\n```$", sample, re.M | re.S)
    if not block:
        raise ValueError("Missing introductory prompt in the first example")
    title = "用同一道题对比 AI 助手" if zh else "Try the same prompt in two assistants"
    summary = ("试一道：每月 8 美元一定比 12 美元便宜吗？" if zh else
               "Try one here: is the lower monthly rate always cheaper?")
    answer = "查看计算过程和参考答案" if zh else "Check the math and see the answer"
    return "\n\n".join([
        '<a id="examples"></a>', f"## {title}", " · ".join(links),
        f"<details>\n<summary>{summary}</summary>", block.group(),
        f"[{answer}](examples/{EXAMPLES[0][0]}{suffix})", "</details>",
    ])


def render_tasks(entries: list[dict], lang: str) -> str:
    names = {e["name"] for e in entries}
    zh = lang == "zh"
    title = "同类工具怎么选？" if zh else "Which tool fits your task?"
    columns = "| 任务 | 按需求选工具 |" if zh else "| Task | Choose by use case |"
    lines = ['<a id="tasks"></a>', "", f"## {title}", "", columns, "| --- | --- |"]
    for slug, en, cn, projects in TASKS:
        links = [
            (f"{use_zh}：[{name}](#{anchor(name)})" if zh else f"{use_en}: [{name}](#{anchor(name)})")
            for name, use_en, use_zh in projects if name in names
        ]
        if links:
            lines.append(f'| <a id="task-{slug}"></a>**{cn if zh else en}** | {" · ".join(links)} |')
    return "\n".join(lines)


def _quickstart(entries: list[dict], lang: str) -> str:
    editions = sorted(
        (e for e in entries if "edition" in e),
        key=lambda e: (e["edition"]["order"], e["name"]),
    )
    if lang == "en":
        title = "Optional: start with Vectoree"
        heading = f"These {len(editions)} projects have editions you can clone and connect to Vectoree. The upstream source is available separately."
        docs = "Connect a template with Cursor, Claude Code or Codex"
        columns = "| I want to… | Vectoree edition | Upstream source |"
    else:
        title = "可选：从 Vectoree 适配版开始"
        heading = f"以下 {len(editions)} 个项目有 Vectoree 适配版，可以克隆到本地并关联你的项目。也可以直接使用右栏的上游源码。"
        docs = "用 Cursor、Claude Code 或 Codex 接入模板"
        columns = "| 我想做什么 | Vectoree 适配版 | 上游源码 |"
    if not editions:
        return ""
    lines = ['<a id="start"></a>', "", f"## {title}", "", heading, "", columns, "| --- | --- | --- |"]
    for entry in editions:
        edition = entry["edition"]
        slug = edition["slug"]
        url = (
            f"https://vectoree.ai/templates/{slug}?utm_source=github&utm_medium=referral"
            f"&utm_campaign=awesome_ai_agents&utm_content=readme_{lang}_{slug}"
        )
        repo = entry["repo"]
        lines.append(
            f"| {edition['task'][lang]} | [{entry['name']}]({url}) | [{repo}](https://github.com/{repo}) |"
        )
    lines.extend(["", f"[{docs}](https://docs.vectoree.ai/templates)"])
    if any(e["repo"] == "VectoreeAI/vectoree-starter" for e in editions):
        summary = "Run Vectoree Starter locally" if lang == "en" else "在本地运行 Vectoree Starter"
        requirements = (
            "You'll need Git, Node.js 20+ and a Vectoree account with a project."
            if lang == "en" else "准备好 Git、Node.js 20+ 和一个已创建项目的 Vectoree 账号。"
        )
        steps = (
            "1. Open `http://127.0.0.1:5173`, sign in to Vectoree and select **Link** for your project.\n"
            "2. Sign up or sign in to the local app. Ask `What is 12 × 7?` and look for `84` in the reply."
            if lang == "en" else
            "1. 打开 `http://127.0.0.1:5173`，登录 Vectoree，选中项目并点击 **Link**。\n"
            "2. 在本地应用中注册或登录，发送 `12 × 7 等于多少？`，检查回复中是否包含 `84`。"
        )
        lines.extend(["", f"""<details>
<summary>{summary}</summary>

{requirements}

```sh
git clone https://github.com/VectoreeAI/vectoree-starter.git
cd vectoree-starter
npm install
npm run dev
```

{steps}

</details>"""])
    return "\n".join(lines)


def _front(lang: str, entries: list[dict], history: dict) -> str:
    badge = (
        f"[![Projects](https://img.shields.io/badge/projects-{len(entries)}-blue)](#templates)"
    )
    badges = "\n".join(
        [
            "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
            f"[![Prompt examples](https://img.shields.io/badge/examples-{len(EXAMPLES)}-green)](#examples)",
            "[![License: MIT](https://img.shields.io/github/license/VectoreeAI/awesome-ai-agents-templates)](https://github.com/VectoreeAI/awesome-ai-agents-templates/blob/main/LICENSE)",
            badge,
        ]
    )
    picks = render_picks(entries, lang)
    tasks = render_tasks(entries, lang)
    weekly = render_weekly(entries, lang, history)
    recently = render_recently_added(entries, lang)
    categories = len(entries_by_category(entries))
    toc = render_toc(entries, lang)
    jump = " · [Vectoree](#start)" if any("edition" in e for e in entries) else ""
    if picks:
        jump = (" · [编辑精选](#picks)" if lang == "zh" else " · [Picks](#picks)") + jump
    snapshot = f"★ GitHub · {max(history)} UTC · " if history else ""
    if lang == "en":
        return f"""# Awesome AI Agents & Templates

{badges}

English | [中文](README.zh.md)

Choose from **{len(entries)} AI projects across {categories} categories**. Compare tools by task, then try {len(EXAMPLES)} prompts with worked answers. No installation needed for the examples.

[Choose a tool](#tasks) · [All categories](#templates) · [Weekly gains](#weekly) · [New arrivals](#recently-added){jump}

{render_examples(lang)}

{tasks}

{picks}

Star this repository to keep the examples and tool comparisons handy.

{weekly}

{recently}

<a id="templates"></a>

## Contents

{snapshot}Counts are for the upstream repositories. [How the rankings work](contributing.md#star-counts)

A listing is not a security review. Read the upstream repository before you deploy one.

<details>
<summary>What it takes to be listed</summary>

An entry is added when the project is real, maintained, working code that people already recognize and use, the one-line description matches the upstream source, and the category matches what the project actually does. Being listed is not a quality ranking and is not permanent. Repositories that are gone, archived, or long dormant are removed after review.

The full rules, card format, and categories are in [contributing.md](contributing.md).

</details>

{toc}
"""
    return f"""# AI Agent 与模板精选

{badges}

[English](README.md) | 中文

这里有 **{len(entries)} 个 AI 项目，分为 {categories} 类**。先按任务选工具，再用 {len(EXAMPLES)} 道附答案的样题试效果。样题可以直接复制到对话框里，无需安装项目。

[同类工具怎么选](#tasks) · [全部分类](#templates) · [本周增长](#weekly) · [最近收录](#最近收录){jump}

{render_examples(lang)}

{tasks}

{picks}

点右上角的 **Star**，下次选工具时可以直接回来用这些样题和对照表。

{weekly}

{recently}

<a id="templates"></a>

## 目录

{snapshot}星标数来自各项目的上游仓库。[统计口径](contributing.md#star-counts)

收录不是安全审查。部署之前请先阅读上游仓库。

<details>
<summary>怎样才会被收录</summary>

一条模板被收录，是因为它是真实、仍在维护、可以工作的代码，而且已经有人认得它、实际在用它；一句话描述与上游仓库相符；分类按它实际做的事来定。收录不是质量排名，也不是永久的。仓库消失、已归档或长期停更的条目，会在复核后移除。

完整规则、卡片格式与分类见 [contributing.md](contributing.md)。

</details>

{toc}
"""


def _back(lang: str) -> str:
    if lang == "en":
        return """## Contributing

Star the list to save it, [share the task guide](https://github.com/VectoreeAI/awesome-ai-agents-templates#tasks), or [suggest a project](https://github.com/VectoreeAI/awesome-ai-agents-templates/issues/new?template=propose-template.md).

Read [contributing.md](contributing.md) first. It is the maintenance guide for this list: what gets listed, how a card is written, which category it belongs in, and the limit of three new entries in one pull request. The same file includes the Chinese guide.

## About Vectoree

[Vectoree](https://vectoree.ai/) provides infrastructure for building and running AI agents, including model access, authentication, database, storage, and other backend capabilities.

Official starter docs are at [docs.vectoree.ai/templates](https://docs.vectoree.ai/templates). Templates in the dashboard are at [vectoree.ai/dashboard/templates](https://vectoree.ai/dashboard/templates).

Blog: [blog.vectoree.ai](https://blog.vectoree.ai) · [VectoreeAI/blog](https://github.com/VectoreeAI/blog)

## Disclaimer

A listing is not a quality ranking, not a security review, and not permanent. These templates are third-party projects. Read the upstream repository before you deploy one.

Listed projects may show a badge that points back at this list:

[![Listed on Awesome AI Agent Templates](https://img.shields.io/badge/listed%20on-awesome%20ai%20agent%20templates-blue)](https://github.com/VectoreeAI/awesome-ai-agents-templates)

> Generated from [`data/templates/`](data/templates/), [`examples/`](examples/) and [`scripts/entries.py`](scripts/entries.py). Run `python3 scripts/generate_readmes.py` instead of editing this file.
"""
    return """## 贡献

点 **Star** 收藏清单，也可以[分享中文任务导航](https://github.com/VectoreeAI/awesome-ai-agents-templates/blob/main/README.zh.md#tasks)，或[推荐新项目](https://github.com/VectoreeAI/awesome-ai-agents-templates/issues/new?template=propose-template.md)。

请先阅读 [contributing.md](contributing.md)。其中有本列表的维护与投稿规则（中英对照）：怎样才会被收录、卡片怎么写、归到哪个分类，以及一个 pull request 最多新增三条。

## 关于 Vectoree

[Vectoree](https://vectoree.ai/) 为构建和运行 AI Agent 提供基础设施，包括模型访问、身份认证、数据库、存储以及其他后端能力。

官方入门文档在 [docs.vectoree.ai/templates](https://docs.vectoree.ai/templates)。控制台里的模板在 [vectoree.ai/dashboard/templates](https://vectoree.ai/dashboard/templates)。

博客：[blog.vectoree.ai](https://blog.vectoree.ai) · [VectoreeAI/blog](https://github.com/VectoreeAI/blog)

## 声明

收录不是质量排名，不是安全审查，也不是永久资格。这些模板是第三方项目。部署之前请先阅读上游仓库。

已收录的项目可以使用一枚指向本列表的徽章：

[![Listed on Awesome AI Agent Templates](https://img.shields.io/badge/listed%20on-awesome%20ai%20agent%20templates-blue)](https://github.com/VectoreeAI/awesome-ai-agents-templates)

> 根据 [`data/templates/`](data/templates/)、[`examples/`](examples/) 和 [`scripts/entries.py`](scripts/entries.py) 生成。请勿手改本文件，修改来源后运行 `python3 scripts/generate_readmes.py`。
"""


def render_readme(entries: list[dict], lang: str) -> str:
    history = read_stars()
    front = _front(lang, entries, history).rstrip("\n")
    body = render_body(entries, lang, history[max(history)] if history else {})
    quickstart = _quickstart(entries, lang)
    related = render_related_lists(lang).rstrip("\n")
    back = _back(lang).rstrip("\n")
    return "\n\n".join(part for part in (front, body, quickstart, related, back) if part) + "\n"


def check_contributing_docs() -> list[str]:
    path = ROOT / "contributing.md"
    if not path.is_file():
        return ["contributing.md is missing"]
    text = path.read_text(encoding="utf-8")
    problems = []
    if "没有单独的数据文件" in text or "no separate data file" in text:
        problems.append("contributing.md still says there is no data file")
    for required in (
        "data/templates/",
        "python3 scripts/generate_readmes.py",
        "12 months",
        "365 days",
    ):
        if required not in text:
            problems.append(f"contributing.md is missing {required!r}")
    for en, zh in CATEGORIES:
        row = f"| {en} | {zh} |"
        if row not in text:
            problems.append(f"contributing.md category table is missing {row}")
    return problems


def dump_entry(entry: dict) -> str:
    doc: dict = {
        "name": entry["name"],
        "category": entry["category"],
    }
    if "order" in entry:
        doc["order"] = entry["order"]
    if entry.get("repo"):
        doc["repo"] = entry["repo"]
    if "edition" in entry:
        doc["edition"] = entry["edition"]
    if entry.get("added"):
        doc["added"] = entry["added"]
    doc["description"] = {k: v for k, v in entry["description"].items() if k in LOCALE_KEYS}
    if entry.get("license_line"):
        doc["license_line"] = {k: v for k, v in entry["license_line"].items() if k in LOCALE_KEYS}
    if entry.get("note"):
        doc["note"] = {k: v for k, v in entry["note"].items() if k in LOCALE_KEYS}
    doc["tags"] = list(entry["tags"])
    doc["vectoree"] = {k: v for k, v in entry["vectoree"].items() if k in LOCALE_KEYS}
    doc["get_started"] = entry["get_started"]
    return yaml.safe_dump(
        doc,
        allow_unicode=True,
        sort_keys=False,
        width=10000,
    )

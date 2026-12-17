"""Offline regression tests for the bilingual discovery sections."""

import re
import unittest
from datetime import date
from unittest.mock import patch

import entries
import update_stars


class StarsTest(unittest.TestCase):
    rows = [{"repo": f"org/{name}", "name": name} for name in "ABCDEFGH"]

    def test_net_gains_ignore_missing_counts_and_removed_projects(self):
        history = {
            "2026-12-09": {"org/A": 100, "org/B": 0, "org/C": 5, "org/D": 10,
                           "org/E": 50, "org/Z": 0},
            "2026-12-10": {"org/F": 0},
            "2026-12-16": {"org/A": 102, "org/B": 2, "org/C": 4, "org/D": 10,
                           "org/F": 900, "org/Z": 1000},
        }
        self.assertEqual(entries.weekly_gains(self.rows, history), ([(2, "A"), (2, "B")], 4))
        for lang in ("en", "zh"):
            block = entries.render_weekly(self.rows, lang, history)
            self.assertIn("2026-12-09 → 2026-12-16", block)
            self.assertIn("[A](#a)", block)
            self.assertNotIn("[F]", block)

    def test_first_week_does_not_imply_growth(self):
        history = {"2026-12-16": {"org/A": 2400}}
        for lang in ("zh", "en"):
            block = entries.render_weekly(self.rows, lang, history)
            self.assertNotIn("+", block)
            self.assertIn("2,400", block)

    def test_limit_and_order(self):
        before = {e["repo"]: 0 for e in self.rows}
        after = {repo: i for i, repo in enumerate(before)}
        gains, _ = entries.weekly_gains(self.rows, {"2026-12-09": before, "2026-12-16": after})
        self.assertEqual([name for _, name in gains], list("HGFED"))

    def test_retries_and_retention(self):
        history = {"2026-12-02": {"org/A": 1}, "2026-12-03": {"org/A": 2},
                   "2026-12-16": {"org/A": 4, "org/B": 2}}
        updated = entries.record_stars(history, date(2026, 12, 16), {"org/A": 5})
        self.assertEqual(set(updated), {"2026-12-03", "2026-12-16"})
        self.assertEqual(updated["2026-12-16"], {"org/A": 5, "org/B": 2})

    @patch("update_stars.api_json")
    def test_case_matching_and_missing_search_results(self, api):
        api.side_effect = [
            (200, {"items": [{"full_name": "Org/a", "stargazers_count": 0},
                             {"full_name": "Other/A", "stargazers_count": 100}]}),
            (200, {"stargazers_count": 17}),
            (404, None),
        ]
        counts = update_stars.fetch_counts(["org/A", "org/B", "org/C"])
        self.assertEqual(counts, {"org/A": 0, "org/B": 17})

    @patch("update_stars.fetch_counts", return_value={})
    @patch("update_stars.entries.record_stars")
    def test_no_publish_on_incomplete_fetch(self, record, fetch):
        with self.assertRaises(SystemExit):
            update_stars.main()
        record.assert_not_called()


class PageTest(unittest.TestCase):
    def test_examples_and_return_links(self):
        rows = entries.load_entries()
        for lang, suffix in (("en", ".md"), ("zh", ".zh.md")):
            page = entries.render_readme(rows, lang)
            for index, (slug, _, _) in enumerate(entries.EXAMPLES):
                path = entries.ROOT / "examples" / (slug + suffix)
                self.assertIn(f"](examples/{path.name})", page)
                sample = path.read_text(encoding="utf-8")
                prompt = re.search(r"^```text\n.+?\n```$", sample, re.M | re.S)
                self.assertIsNotNone(prompt, path)
                self.assertIn("<details>", sample[prompt.end():])
                if index == 0:
                    self.assertIn(prompt.group(), page)
                self.assertIn(f"](../README{suffix}#examples)", sample)
                for link in re.findall(r"\]\(([^)]+)\)", sample):
                    filename, _, fragment = link.partition("#")
                    if filename.startswith("../README"):
                        self.assertEqual(filename, f"../README{suffix}")
                        self.assertIn(f'id="{fragment}"', page)
                    elif not filename.startswith("https://"):
                        self.assertTrue((path.parent / filename).is_file(), link)

    def test_task_comparisons(self):
        rows = entries.load_entries()
        for lang in ("en", "zh"):
            section = entries.render_tasks(rows, lang)
            for slug, _, _, options in entries.TASKS:
                self.assertEqual(section.count(f'id="task-{slug}"'), 1)
                for name, en, zh in options:
                    self.assertIn(f"[{name}](#{entries.anchor(name)})", section)
                    self.assertIn(zh if lang == "zh" else en, section)

    def test_links_assets_and_counts(self):
        rows = entries.load_entries()
        history = entries.read_stars()
        totals = history[max(history)]
        for lang in ("en", "zh"):
            page = entries.render_readme(rows, lang)
            targets = {entries.anchor(h) for h in re.findall(r"^#+ (.+)$", page, re.M)}
            targets.update(re.findall(r'<a id="([^"]+)"', page))
            links = set(re.findall(r'(?:\]\(|href=")#([^")]+)', page))
            self.assertEqual(links - targets, set())
            for image in re.findall(r'<img src="([^"]+)"', page):
                self.assertTrue((entries.ROOT / image).is_file(), image)
            self.assertEqual(page.count("<sub>★ "), sum(row["repo"] in totals for row in rows))
            self.assertEqual(page.count("https://vectoree.ai/templates/"), sum("edition" in row for row in rows))
            self.assertLess(page.index('id="tasks"'), page.index('id="weekly"'))
            self.assertEqual(page.count("\n### "), len(rows))


if __name__ == "__main__":
    unittest.main()

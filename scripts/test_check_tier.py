"""Public, synthetic Git records and events only. No network or credentials."""
import json
import os
import subprocess
import unittest
from unittest.mock import patch

from check_tier import classify, select_tier


def edit(path):
    return f":100644 100644 1111111 2222222 M\0{path}\0"


class TierTests(unittest.TestCase):
    def test_draft_edits(self):
        docs = edit("README.md") + edit("README.zh-CN.md") + edit("AGENTS.md")
        static = edit("robots.txt") + edit("sitemap.xml")
        self.assertEqual(classify(docs), "docs")
        self.assertEqual(classify(static + docs), "static")
        for path in ("presentation/index.html", "tms-skills/index.html", "i18n/en.json",
                     "assets/css/home.css", "assets/img/work/kanban-dsh.webp"):
            self.assertEqual(classify(docs + edit(path) + static), "browser", path)

    def test_full_takes_precedence(self):
        for path in ("index.html", "assets/js/main.js", "scripts/check_public.py",
                     ".github/workflows/check.yml", "tools/test.py", "nested/README.md",
                     "README.md\nrobots.txt", "unknown"):
            self.assertEqual(classify(edit(path) + edit("README.md")), "full", path)
        for change in ("", "truncated", ":100644 000000 1111111 0000000 D\0README.md\0",
                       ":000000 100644 0000000 2222222 A\0AGENTS.md\0",
                       ":100644 100644 1111111 1111111 R100\0README.md\0AGENTS.md\0",
                       ":100644 120000 1111111 2222222 T\0README.md\0",
                       ":100644 100755 1111111 1111111 M\0README.md\0"):
            self.assertEqual(classify(change), "full", change)

    @patch.dict(os.environ, GITHUB_EVENT_NAME="pull_request", GITHUB_SHA="merge", GITHUB_EVENT_PATH="event")
    def test_events_and_baseline(self):
        pr = {"draft": True, "head": {"sha": "head"}, "base": {"sha": "base"}}

        def select(action, parents=b"merge base head", diff=edit("README.md").encode()):
            event = json.dumps({"action": action, "pull_request": pr}).encode()
            with patch("pathlib.Path.read_bytes", return_value=event), \
                    patch("subprocess.check_output", side_effect=[parents, diff]):
                return select_tier()

        for action in ("opened", "reopened", "synchronize"):
            self.assertEqual(select(action), "docs")
        self.assertEqual(select("ready_for_review"), "full")
        self.assertEqual(select("synchronize", b"merge stale head"), "full")
        self.assertEqual(select("synchronize", b"merge"), "full")
        self.assertEqual(select("synchronize", b"merge base stale"), "full")
        with patch("sys.stderr"):
            self.assertEqual(select("synchronize", diff=subprocess.CalledProcessError(1, "git")), "full")
        with patch.dict(os.environ, GITHUB_EVENT_NAME="push"):
            self.assertEqual(select("opened"), "full")
        pr["draft"] = False
        self.assertEqual(select("synchronize"), "full")


if __name__ == "__main__":
    unittest.main()

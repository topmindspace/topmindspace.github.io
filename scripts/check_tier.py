"""Select a cheaper check only for a verified draft PR merge."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys

DOCS = {"README.md", "README.zh-CN.md", "AGENTS.md"}
STATIC = {"robots.txt", "sitemap.xml"}
VISUAL = {
    "assets/css/home.css", "i18n/zh.json", "i18n/en.json", "presentation/index.html",
    "tms-skills/index.html", "tms-skills/showcase.html", "tms-skills/style-gallery.html",
}


def classify(raw):
    # --no-renames makes a move a deletion plus an addition. Only plain edits qualify.
    if not raw or not raw.endswith("\0"):
        return "full"
    fields = raw[:-1].split("\0")
    tier = "docs"
    for meta, path in zip(fields[::2], fields[1::2], strict=True):
        if not re.fullmatch(r":100644 100644 [0-9a-f]+ [0-9a-f]+ M", meta):
            return "full"
        if path in DOCS:
            continue
        if path in STATIC:
            if tier == "docs":
                tier = "static"
        elif path in VISUAL or re.fullmatch(r"assets/img/[\w./-]+\.(jpg|png|svg|webp)", path):
            tier = "browser"
        else:
            # Includes index.html (DSH destinations), JavaScript and all tooling.
            return "full"
    return tier


def select_tier():
    if os.environ.get("GITHUB_EVENT_NAME") != "pull_request":
        return "full"
    try:
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
        pr = event["pull_request"]
        if pr["draft"] is not True or event["action"] not in ("opened", "reopened", "synchronize"):
            return "full"

        # Compare the tested merge with its base, covering every commit in the PR.
        parents = subprocess.check_output(["git", "rev-list", "-1", "--parents", "HEAD"])
        if parents.decode().split() != [os.environ["GITHUB_SHA"], pr["base"]["sha"], pr["head"]["sha"]]:
            return "full"
        diff = subprocess.check_output([
            "git", "diff", "--raw", "-z", "--no-renames", "--no-ext-diff", "HEAD^1", "HEAD", "--",
        ])
        return classify(diff.decode())
    except (KeyError, TypeError, ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"Cannot verify draft diff ({error}), running full checks", file=sys.stderr)
        return "full"


if __name__ == "__main__":
    print(select_tier())

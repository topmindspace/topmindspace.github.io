# TopMindSpace · AI tools and 3D experiments

[Visit the lab](https://topmindspace.github.io/) · [GitHub profile](https://github.com/topmindspace) · [简体中文](README.zh-CN.md)

## [Super Kanban](https://github.com/topmindspace/dsh-super-kanban) · A personal AI project board

[![Super Kanban in DeepSeek Harness and MiniMax Code](https://raw.githubusercontent.com/topmindspace/dsh-super-kanban/main/docs/cover.en.png)](https://topmindspace.github.io/dsh-super-kanban/#demo)

**[Watch the 50-second demo](https://topmindspace.github.io/dsh-super-kanban/#demo)** · [DSH plugin](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/INSTALL.md#deepseek-harnessdsh) · [MiniMax Code mini app](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/INSTALL.md#minimax-code-轻应用) · [Source](https://github.com/topmindspace/dsh-super-kanban)

Change a homepage in Claude Code and test it in Codex. Keep both updates on one card, copy a handoff and review the deliverables against a checklist. Manual tasks, checklists and acceptance work without a model.

**Which sessions can it find?** Both apps look up local **Codex, Claude Code, OpenCode, WorkBuddy and Antigravity** sessions by project folder. DSH can also look up MiniMax Code sessions and vice versa.

**pi and Grok Build** require opt-in. Grok Build 2.x exposes metadata only, so paste the reply to use its text. Legacy Cursor CLI requires manual import of a compatible log. Some integrations are experimental. [Check the requirements for each tool](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/LOCAL-TOOLS.md)

The apps install independently and keep data separate by default. New DSH boards scan workspace sessions using local rules. MiniMax Code tracking is off by default and read permission covers all conversations. [Tracking, project reviews and pairing](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/WORKFLOWS.md)

## More open-source projects

| What you want to do | Start here |
| --- | --- |
| Compare AI-built 3D models | [Take a mechanical octopus apart](https://topmindspace.github.io/awesome-ai-recreations/cases/oc8/models/gpt-6-1-sol/index.html) · [Compare implementations](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/oc8) |
| Keep notes and drafts in local Markdown | [Topmind Desktop](https://github.com/topmindspace/topmind/releases) · [Obsidian desktop plugin](https://github.com/topmindspace/topmind-obsidian) |
| Continue work in another agent | [Topmind Handoff](https://github.com/topmindspace/topmind-handoff) · [Note skills](https://github.com/topmindspace/topmind-skills) |
| Turn sources into something to share | [Research](https://github.com/topmindspace/topmind-research) · [Writing](https://github.com/topmindspace/topmind-writing-skills) · [Slides and installation](https://topmindspace.github.io/presentation/) |
| Replay X activity or explore a topic | [Both editions of X Pulse](https://topmindspace.github.io/#bots) · [Renderer source](https://github.com/topmindspace/x-pulse-bot) |

## Preview and checks

The site uses static HTML, CSS and JavaScript. Chinese is the default language. The theme switches to light at 06:00 and dark at 18:00 on the visitor’s local clock. No location access is needed. The browser remembers manual language and theme choices. Choose “Local time” to resume automatic switching.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open the [local preview](http://127.0.0.1:8000/). The commands below test check selection, static content, browser interactions and anonymous links in turn. The browser test starts its own server and uses installed Chrome or Chromium from `CHROME_BIN`.

```sh
python3 -B scripts/test_check_tier.py
python3 scripts/check_no_versions.py
python3 scripts/check_site.py
python3 -m pip install -r scripts/requirements.txt
python3 -B scripts/check_browser.py
python3 -B scripts/check_public.py
```

## Maintenance

- Keep [home](index.html) and [presentation](presentation/index.html) copy in sync with [Chinese](i18n/zh.json), [English](i18n/en.json) and the [sitemap](sitemap.xml). Shared styles live in [home.css](assets/css/home.css). Preserve legacy anchors and the redirects under `/tms-skills/`.
- `Site checks / check` always tests selection. Drafts use the highest tier required by the entire PR. Plain edits confined to root `README.md`, `README.zh-CN.md` and `AGENTS.md` run `git diff --check` (`docs`). Changes to `robots.txt` or `sitemap.xml` run translation, link and version checks (`static`). Presentation, legacy pages, translations, styles and images also run browser tests (`browser`).
- Homepage edits, JavaScript, workflows, scripts, tools, additions, deletions, renames, unknown files and uncertain baselines run everything (`full`), including anonymous checks of DSH links on the homepage. So do `ready_for_review`, all non-draft PRs and pushes to `main`. Only superseded draft runs for the same PR are cancelled.
- Browser tests cover boards, session sources, gallery, navigation, language, theme and presentation controls on mobile and desktop. Set `PREVIEW_DIR` to keep screenshots. CI retains `site-previews` for seven days.
- GitHub Pages automatically publishes the root of `main`. Before merging, obtain release approval and complete review. Manually confirm that the latest `full` run since marking the PR ready passed and its summary lists the current `main` and PR head as parents. Repeat if either changes. After deployment, check home, changed pages and links signed out. Product repositories maintain installation and version details.

## Artwork

The [app icons](https://github.com/topmindspace/dsh-super-kanban/tree/main/docs/media) and [screenshots](https://github.com/topmindspace/dsh-super-kanban/tree/main/docs/screenshots) come from the public Super Kanban demo. Riverside Night Market is fictional. Verify session support against `docs/LOCAL-TOOLS.md` at the released tags.

[Awesome AI Recreations concept banner](https://github.com/topmindspace/awesome-ai-recreations/blob/main/assets/covers/awesome-ai-recreations-cover.jpg) · [Ember Signal](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/optimus-prime-2007/models/gpt-6-2-sol) · [Super Kanban](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/cover.png) · [Topmind Handoff](https://github.com/topmindspace/topmind-handoff/blob/main/assets/cover.jpg)

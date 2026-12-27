# TopMindSpace · AI tools and 3D experiments

[Visit the lab](https://topmindspace.github.io/) · [GitHub profile](https://github.com/topmindspace) · [简体中文](README.zh-CN.md)

[![Ji Qi Mao’s AI Lab and the OC-8 mechanical octopus](assets/img/work/lab-card.jpg)](https://topmindspace.github.io/)

What happens when several AI models build the same machine? [Take a mechanical octopus apart](https://topmindspace.github.io/awesome-ai-recreations/cases/oc8/models/gpt-6-1-sol/index.html), then [compare the implementations](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/oc8).

| What you want to do | Start here |
| --- | --- |
| Track work across AI conversations | [Super Kanban demo](https://topmindspace.github.io/dsh-super-kanban/#demo) · [Install for DeepSeek Harness or MiniMax Code](https://github.com/topmindspace/dsh-super-kanban#安装与升级) |
| Keep notes and drafts in local Markdown | [Topmind Desktop](https://github.com/topmindspace/topmind/releases) · [Obsidian desktop plugin](https://github.com/topmindspace/topmind-obsidian) |
| Continue work in another agent | [Topmind Handoff](https://github.com/topmindspace/topmind-handoff) · [Note skills](https://github.com/topmindspace/topmind-skills) |
| Turn sources into something to share | [Research](https://github.com/topmindspace/topmind-research) · [Writing](https://github.com/topmindspace/topmind-writing-skills) · [Slides and installation](https://topmindspace.github.io/presentation/) |
| Replay X activity or explore a topic | [Both editions of X Pulse](https://topmindspace.github.io/#bots) · [Renderer source](https://github.com/topmindspace/x-pulse-bot) |

## Preview and checks

The site uses static HTML, CSS and JavaScript. Chinese is the default language. The theme follows the system until you change it. Both preferences persist in the browser.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open the [local preview](http://127.0.0.1:8000/). Run the following checks in a second terminal. The browser test can use an installed Chrome or a Chromium executable specified by `CHROME_BIN`.

```sh
python3 scripts/check_site.py
python3 scripts/check_no_versions.py
python3 scripts/check_public.py
python3 -m pip install -r scripts/requirements.txt
python3 -B scripts/check_browser.py
```

## Maintenance

- Keep [home](index.html) and [presentation](presentation/index.html) copy in sync with [Chinese](i18n/zh.json), [English](i18n/en.json) and the [sitemap](sitemap.xml). Shared styles live in [home.css](assets/css/home.css). Preserve legacy anchors and the redirects under `/tms-skills/`.
- Browser checks cover the octopus views, mobile menu, language, theme, covers and presentation controls. Set `PREVIEW_DIR` to keep screenshots. CI retains previews for seven days and checks plugin links without signing in.
- GitHub Pages serves the root of `main`. Review the PR and CI before merging and verify the deployed pages signed out. Product repositories maintain version and installation details.

## Artwork

[OC-8](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/oc8/models/gpt-6-1-sol/stills) · [Ember Signal](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/optimus-prime-2007/models/gpt-6-2-sol) · [Super Kanban](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/cover.png) · [Super Mind public cover](assets/img/work/super-mind-cover.webp) · [Topmind Handoff](https://github.com/topmindspace/topmind-handoff/blob/main/assets/cover.jpg)

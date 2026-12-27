# AI · Tech · Knowledge

The topmindspace portfolio shares workflows, methods, skills, and experiments in AI / SI, technology, and knowledge. GitHub Pages serves the root of `main`. [Visit the site](https://topmindspace.github.io/)

[中文文档](README.zh-CN.md)

## Site structure

- **Selected work** features Topmind Desktop (with links to the Obsidian plugin, Agent Skills, and VS Code extension) and Awesome AI Recreations in a balanced two-column layout.
- **DSH Plugin Ecosystem** links to Super Kanban’s public documentation and a full-size copy of the Super Mind cover hosted on this site.
- **Methods and skills** highlights `topmind-handoff` in a horizontal feature card with its repository cover and three-step flow, followed by a three-column row for Topmind Writing Skills, Topmind Presentation, and `topmind-research`, plus a link to `topstream`.
- **Grok Bots** links to X Pulse Personal for 7-day account replays and X Pulse Public for 24-hour topic activity.
- **Presentation** shows real samples, themes, slide redesigns, shortcuts, and an install command. The old `/tms-skills/` URLs redirect to `/presentation/`.

The site uses static HTML, CSS, and JavaScript. Chinese is the default language and the theme follows the system. Manual preferences are stored in the browser.

## Preview and checks

```sh
python3 -m http.server 8000
python3 scripts/check_site.py
python3 scripts/check_no_versions.py
python3 scripts/check_public.py
python3 -m pip install -r scripts/requirements.txt
python3 -B scripts/check_browser.py
```

The public check loads DSH project links anonymously. Browser tests use Chrome and Playwright to exercise both languages and themes at desktop and mobile widths. Set CHROME_BIN to select an installed Chromium executable. CI retains preview images for seven days.

Open the [local preview](http://localhost:8000/). CI checks translation coverage, local links, legacy anchors and redirects, external link behavior, and the DSH covers and their destinations. Project releases and install guides are the source of truth for versions and compatibility.

## Maintenance

- Edit page copy, links, and metadata in `index.html` or `presentation/index.html`. Keep translated fields in sync with `i18n/zh.json` and `i18n/en.json`.
- Shared styles live in `assets/css/home.css`. Update the page's date in `sitemap.xml` after a content change.
- Homepage visuals live in `assets/img/work/`. The atlas artwork was generated with ImageGen. The project visuals include the [GPT-6.2 Sol Optimus Prime production still](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/optimus-prime-2007/models/gpt-6-2-sol) and the repository cover artwork for [Super Kanban](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/cover.png), [Super Mind](assets/img/work/super-mind-cover.webp), and [topmind-handoff](https://github.com/topmindspace/topmind-handoff/blob/main/assets/cover.jpg).

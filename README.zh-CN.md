# AI · Tech · Knowledge

topmindspace 的个人项目站，公开分享对 AI / SI、科技与知识的探索。由 GitHub Pages 从 `main` 根目录发布。[打开站点](https://topmindspace.github.io/)

[English](README.md)

## 信息架构

- **首页**从个人方向进入。**开源代表作**采用双列展示 Topmind Desktop（内含 Obsidian 插件、Agent 技能与 VS Code 笔记助手入口）和 Awesome AI Recreations。
- **DSH 插件生态**提供 Super Kanban 的公开文档和 Super Mind 的站内高清封面预览。
- **方法与技能**顶部用横向精选卡展示 `topmind-handoff` 仓库封面图与三步交接流程，下方三列并排展示写作技能、Topmind Presentation 与 `topmind-research`（支持展开细节），底部补充 `topstream` 入口。
- **Grok Bots** 介绍 X Pulse 的 7 日个人动态回放与 24 小时公共话题热度，两个入口直达各自的 x.ai 页面。
- **演示详情**保留样张、风格矩阵、PPT 美化对照、快捷键与可复制的安装命令。`/tms-skills/`、`showcase.html` 和 `style-gallery.html` 继续跳转到 `/presentation/`。

首屏使用深色面板、青柠色操作入口和线框主视觉。项目区使用公开作品、演示截图及仓库封面，手机上改为单列。站点以 HTML、CSS 和原生 JavaScript 交付。默认中文，主题跟随系统，手动偏好保存在当前浏览器。

## 本地预览和检查

```sh
python3 -m http.server 8000
python3 scripts/check_site.py
python3 scripts/check_no_versions.py
python3 scripts/check_public.py
python3 -m pip install -r scripts/requirements.txt
python3 -B scripts/check_browser.py
```

外链检查匿名访问 DSH 项目入口。浏览器检查使用 Chrome 和 Playwright，在手机和桌面宽度切换中英文与深浅主题。可用 CHROME_BIN 指定 Chromium 路径。CI 中的预览截图保留七天。

访问 [本机预览](http://localhost:8000/)。CI 检查双语覆盖、站内资源、旧锚点与跳转、外链行为，以及 DSH 封面和目标链接。产品版本与安装兼容性以各仓库的 Releases 或安装文档为准。

## 内容维护

- `index.html` 和 `presentation/index.html` 保存中文正文、链接及社交分享元数据。编辑带 `data-i18n` 的文案时，同步 `i18n/zh.json` 与 `i18n/en.json`。
- `assets/css/home.css` 保存主题、布局和公共组件。修改页面内容后，更新 `sitemap.xml` 对应日期。
- `assets/img/work/` 保存首页素材。线框主视觉由 ImageGen 生成，`optimus-ember-signal.webp` 来自 [GPT-6.2 Sol 擎天柱《余烬信号》剧照](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/optimus-prime-2007/models/gpt-6-2-sol)，`super-kanban-cover.webp`、`super-mind-cover.webp` 与 `handoff-cover.webp` 分别来自 [Super Kanban 封面](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/cover.png)、[Super Mind 封面](assets/img/work/super-mind-cover.webp) 与 [topmind-handoff 封面](https://github.com/topmindspace/topmind-handoff/blob/main/assets/cover.jpg)。

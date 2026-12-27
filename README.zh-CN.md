# 鸡骑猫的 AI 实验室 · TopMindSpace

[逛实验室](https://topmindspace.github.io/) · [个人主页](https://github.com/topmindspace) · [English](README.md)

[![鸡骑猫的 AI 实验室与 OC-8 机械章鱼](assets/img/work/lab-card.jpg)](https://topmindspace.github.io/)

想看不同的 AI 怎么做出同一台机器？先[拆一只机械章鱼](https://topmindspace.github.io/awesome-ai-recreations/cases/oc8/models/gpt-6-1-sol/index.html)，再看[各个模型的实现](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/oc8)。

| 想做什么 | 可以从这里开始 |
| --- | --- |
| 整理散在多条 AI 会话里的任务 | [Super Kanban 双端演示](https://topmindspace.github.io/dsh-super-kanban/#demo) · [安装到 DSH 或 MiniMax Code](https://github.com/topmindspace/dsh-super-kanban#安装与升级) |
| 在本机记笔记和写文章 | [Topmind Desktop](https://github.com/topmindspace/topmind/releases) · [Obsidian 桌面插件](https://github.com/topmindspace/topmind-obsidian) |
| 换个 AI 工具接着做 | [Topmind Handoff](https://github.com/topmindspace/topmind-handoff) · [笔记技能](https://github.com/topmindspace/topmind-skills) |
| 从资料做到成稿 | [研究](https://github.com/topmindspace/topmind-research) · [写作](https://github.com/topmindspace/topmind-writing-skills) · [幻灯片样张与安装](https://topmindspace.github.io/presentation/) |
| 回看 X 动态或话题热度 | [X Pulse 两个版本](https://topmindspace.github.io/#bots) · [渲染器源码](https://github.com/topmindspace/x-pulse-bot) |

## 预览和检查

本站是静态 HTML、CSS 和 JavaScript。默认中文，自动跟随系统主题。手动选定的语言和主题保存在当前浏览器。

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

打开[本机预览](http://127.0.0.1:8000/)。在另一个终端运行以下命令。浏览器检查可使用已安装的 Chrome，或通过 `CHROME_BIN` 指定 Chromium 路径。

```sh
python3 scripts/check_site.py
python3 scripts/check_no_versions.py
python3 scripts/check_public.py
python3 -m pip install -r scripts/requirements.txt
python3 -B scripts/check_browser.py
```

## 维护

- 修改 [首页](index.html) 或 [演示页](presentation/index.html) 时同步更新 [中文](i18n/zh.json)、[英文](i18n/en.json) 和 [站点地图](sitemap.xml)。共享样式在 [home.css](assets/css/home.css)。保留旧锚点和 `/tms-skills/` 跳转。
- 浏览器检查覆盖首屏视角、移动菜单、语言、主题、封面和演示页操作。用 `PREVIEW_DIR` 指定截图目录。CI 截图保留七天，插件链接按匿名访客验证。
- GitHub Pages 从 `main` 根目录发布。合并前检查 PR 和 CI，部署后匿名打开线上页面。安装和版本信息以各产品仓库为准。

## 素材来源

[机械章鱼](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/oc8/models/gpt-6-1-sol/stills) · [《余烬信号》](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/optimus-prime-2007/models/gpt-6-2-sol) · [Super Kanban](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/cover.png) · [Super Mind 公开封面](assets/img/work/super-mind-cover.webp) · [Topmind Handoff](https://github.com/topmindspace/topmind-handoff/blob/main/assets/cover.jpg)

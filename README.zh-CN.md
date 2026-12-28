# 鸡骑猫的 AI 实验室 · TopMindSpace

[逛实验室](https://topmindspace.github.io/) · [个人主页](https://github.com/topmindspace) · [English](README.md)

## [Super Kanban](https://github.com/topmindspace/dsh-super-kanban) · 个人 AI 项目看板

[![Super Kanban · DeepSeek Harness 插件和 MiniMax Code 轻应用双端演示](https://raw.githubusercontent.com/topmindspace/dsh-super-kanban/main/docs/cover.png)](https://topmindspace.github.io/dsh-super-kanban/#demo)

**[看 50 秒双端演示](https://topmindspace.github.io/dsh-super-kanban/#demo)** · [装 DSH 插件](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/INSTALL.md#deepseek-harnessdsh) · [装 MiniMax Code 轻应用](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/INSTALL.md#minimax-code-轻应用) · [源码](https://github.com/topmindspace/dsh-super-kanban)

用 Claude Code 改首页，再交给 Codex 复测。按项目目录把两段会话里的进展记回原卡，复制交接稿继续做，最后按清单核对交付物。手动建卡、拆清单和验收都不需要模型。

**能找回哪些会话？** 两端都能按项目目录查找 **Codex、Claude Code、OpenCode、WorkBuddy 和 Antigravity** 的本机会话。DSH 可以选查 MiniMax Code，轻应用也可以查 DSH。

**pi 和 Grok Build** 需要主动勾选。Grok Build 2.x 只能列出会话信息，正文需粘贴。旧版 Cursor CLI 支持手动导入兼容日志。部分来源仍在实验中。[逐个查看读取条件](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/LOCAL-TOOLS.md)

两端独立安装，数据默认分开。DSH 新看板默认用本机规则扫描工作区会话。MiniMax Code 跟踪默认关闭，读取授权覆盖全部对话。[跟进会话、项目复盘与配对同步](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/WORKFLOWS.md)

## 更多开源项目

| 想做什么 | 可以从这里开始 |
| --- | --- |
| 对比 AI 做出的 3D 作品 | [拆一只机械章鱼](https://topmindspace.github.io/awesome-ai-recreations/cases/oc8/models/gpt-6-1-sol/index.html) · [比较各模型](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/oc8) |
| 在本机记笔记和写文章 | [Topmind Desktop](https://github.com/topmindspace/topmind/releases) · [Obsidian 桌面插件](https://github.com/topmindspace/topmind-obsidian) |
| 换个 AI 工具接着做 | [Topmind Handoff](https://github.com/topmindspace/topmind-handoff) · [笔记技能](https://github.com/topmindspace/topmind-skills) |
| 从资料做到成稿 | [研究](https://github.com/topmindspace/topmind-research) · [写作](https://github.com/topmindspace/topmind-writing-skills) · [幻灯片样张与安装](https://topmindspace.github.io/presentation/) |
| 回看 X 动态或话题热度 | [X Pulse 两个版本](https://topmindspace.github.io/#bots) · [渲染器源码](https://github.com/topmindspace/x-pulse-bot) |

## 预览和检查

本站是静态 HTML、CSS 和 JavaScript。默认中文。主题按访客设备的当地时间切换，06:00 起为日间，18:00 起为夜间，无需定位。浏览器会记住手动选择的语言和主题。选择「按当地时间」可恢复自动切换。

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

打开[本机预览](http://127.0.0.1:8000/)。提交前运行核心检查。推送前用 `git diff --check origin/main HEAD --` 检查整批提交。

```sh
python3 scripts/check_site.py
python3 scripts/check_no_versions.py
git diff --check HEAD --
```

页面或交互改动在发布前跑手机和桌面浏览器检查，外链改动在发布前匿名打开受影响的目标。以下命令可分别运行浏览器和 DSH 外链检查。浏览器脚本自启本地服务，使用已安装的 Chrome、Chromium 或 `CHROME_BIN` 指定的浏览器。用 `PREVIEW_DIR` 保存截图。

```sh
python3 -m pip install -r scripts/requirements.txt
python3 -B scripts/check_browser.py
python3 -B scripts/check_public.py
```

`Site checks / check` 在推送 `main` 或向 `main` 提交 PR 时运行核心检查。需要整套检查时，在 GitHub Actions 的 `Site checks` 手动选择要检查的分支并运行。手动运行还会跑浏览器和匿名 DSH 外链检查，并将 `site-previews` 截图保留七天。

## 维护

- 修改 [首页](index.html) 或 [演示页](presentation/index.html) 时同步更新 [中文](i18n/zh.json)、[英文](i18n/en.json) 和 [站点地图](sitemap.xml)。共享样式在 [home.css](assets/css/home.css)。保留旧锚点和 `/tms-skills/` 跳转。
- 由用户选定在本机或本仓专用 Codex Cloud 工作，一次只在一端改站。开工或换端先核对 `origin`，执行 `git fetch origin main` 获取 GitHub 最新 `main`。仅在工作区干净、本地 `main` 与远端一致或仅落后时，在本地 `main` 上执行 `git merge --ff-only FETCH_HEAD`。遇到未提交改动、领先或分叉时先保留现状并核对。
- 修改、提交、推送和发布都按用户授权执行。仓库保护允许时，日常直接推送 `main`，PR 按需使用。现行审核和必需检查仍须满足。
- 推送 `main` 会立即触发现有 GitHub Pages 发布 `main` 根目录。推送前确认本次上线已获明确授权，内容可公开，媒体已获公开授权。上线后匿名查回首页、变更页和外链。需要回退时用新提交恢复，例如 `git revert`，按同一授权和检查流程发布并复核。安装和版本信息以各产品仓库为准。

## 素材来源

Super Kanban 的[客户端图标](https://github.com/topmindspace/dsh-super-kanban/tree/main/docs/media)和[双端截图](https://github.com/topmindspace/dsh-super-kanban/tree/main/docs/screenshots)来自项目公开演示。「河畔夜市」为虚构项目。更新会话范围时对照正式发布标签下的 `docs/LOCAL-TOOLS.md`。

[Awesome AI Recreations 概念横幅](https://github.com/topmindspace/awesome-ai-recreations/blob/main/assets/covers/awesome-ai-recreations-cover.jpg) · [《余烬信号》](https://github.com/topmindspace/awesome-ai-recreations/tree/main/cases/optimus-prime-2007/models/gpt-6-2-sol) · [Super Kanban](https://github.com/topmindspace/dsh-super-kanban/blob/main/docs/cover.png) · [Topmind Handoff](https://github.com/topmindspace/topmind-handoff/blob/main/assets/cover.jpg)

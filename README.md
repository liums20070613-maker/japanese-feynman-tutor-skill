# Japanese Feynman Tutor Skill（日语费曼五步学习与网页笔记工坊）

[![License: MIT](https://img.shields.io/badge/License-MIT-4a82f2.svg)](./LICENSE)
[![Platform: Win & macOS](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-22bfa0.svg)](#-windows--macos-安装与使用)
[![Skill Format: SKILL.md](https://img.shields.io/badge/Agent%20Skill-SKILL.md-1c89d9.svg)](#-skill-目录结构)

> 把**任意日语教材**变成一套可接力、可交互、可沉淀的费曼五步法学习流：单步直白讲解 + 蓝绿自然 Y2K 半调风 HTML 教学页（全汉字 `<ruby>` 注音 + 7 枚侧边轮换贴纸）+ Obsidian 四件套自动归档 + 跨平台确定性校验。

---

## 🖼️ 网页效果预览（基于《大家的日本语》材料制作）

下面这张预览页使用《大家的日本语（初级Ⅰ）》第 1 课语法材料框架（配合原创例句演示，不含任何商业教材原文）生成，完整呈现蓝绿自然 Y2K 半调圆点底纹、非对称 `3+2` 首屏入口卡、花括弧四态对照、全汉字 `<ruby>` 注音及 7 枚固定侧边几何贴纸：

![日语费曼教学网页预览（基于《大家的日本语》第 1 课材料框架）](./preview/preview-jp.png)

- **可交互完整网页源码**：[preview/minna-no-nihongo-preview.html](./preview/minna-no-nihongo-preview.html)（下载后用浏览器直接打开，或在 GitHub 开启 Pages 后即可在线点击各步骤导航与悬停提示）
- **两侧贴纸**：可以自行下载喜欢的贴纸让agent进行轮换。

---

## ✨ 为什么做这个 Skill？

学日语时如果只靠普通聊天提示词，经常遇到三个痛点：
1. **每次开新窗口都要重新交代规矩**：讲到哪一课、用什么术语体系、网页怎么排版、笔记放哪儿，每次都要粘贴几百字。
2. **AI 容易“一口气讲完”或用难懂的术语绕弯子**：没有严格交互节奏，用户还没消化完就直接跳到下一章。
3. **换行换电脑容易失效**：写死绝对路径、漏掉 Windows 中日文字体、或者换了一本新教材规则就过期。

这个 Skill 采用**引擎与教材解耦**的设计：Skill 本身是一套稳定的教学与交付引擎，具体教材、考纲范围、术语体系和学习进度全部放在你的工作区档案里——**换任何教材都不需要改 Skill**。

---

## 🎯 核心能力

- **费曼五步法严格单步推进**：
  1. `步骤 1：简单解释`（直白讲清规则骨架，不过度堆砌类比）
  2. `步骤 2：困惑检查`（先答疑 + 点出 3 个易混坑 + 出 3 道盲区短题）
  3. `步骤 3：改进循环`（逐题批改 + 核心对照 + 3 步做题动作 + 2 句实操）
  4. `步骤 4：理解难点`（五维直白体检，定位个人真实卡点）
  5. `步骤 5：教学片段`（30 秒口播版 + 考场 5 步 SOP + 收官四件套落盘）
- **新教材冷启动 / 换教材 4 步建档 SOP**：支持《大家的日语》《新标日》《TRY!》或任意高校二外教材、JLPT N5–N1 备考资料，放进工作区即可自动扫描目录并初始化进度。
- **蓝绿自然 Y2K 半调贴纸风 HTML 生成**：
  - 纯白底 `#ffffff` + `#d6eeff` 错位圆点半调底纹（矢车菊蓝 `#4a82f2` + 晴空蓝 `#1c89d9` + 水绿 `#22bfa0`）
  - 所有日语汉字强制 `<ruby>漢字<rt>かんじ</rt></ruby>` 注音
  - 完整专题页带首屏非对称入口卡、sticky 导航、顿帧滑入（`steps(6, end)`）、`proximity` 滚动吸附、悬停 Tips 与 `lg+` 7 枚侧边轮换贴纸
  - 自带原创极简 SVG 几何贴纸，零第三方图片依赖即可直接运行
- **Win + macOS 双持原生兼容**：全相对 POSIX 路径、UTF-8 编码、同时覆盖 `PingFang SC / Hiragino Sans GB` 与 `Microsoft YaHei / Segoe UI` 字体栈，内置纯 Python 标准库离线校验脚本。

---

## 📂 Skill 目录结构（渐进式三层加载）

```text
japanese-feynman-tutor/
├── SKILL.md                                   # L1 触发入口 + L2 薄契约工作流（<100 行）
├── references/                                # L3 按阶段按需加载的细则
│   ├── feynman-workflow-and-style.md          # 费曼五步协议、直白表达红线与新教材 4 步建档 SOP
│   ├── html-design-spec-jp.md                 # 蓝绿 Y2K 半调风 CSS、7 贴纸槽位与双端字体规范
│   └── obsidian-and-closing-sop.md            # 步骤 5 四件套落盘、相对双链与 Markdown 表格规范
├── scripts/
│   └── check_jp_delivery.py                   # 离线确定性校验脚本（Ruby/配色/字体/路径/表格）
└── assets/
    ├── sample-step5-note.md                   # 原创日语笔记格式样例
    ├── sticker-rotation-presets.json          # 贴纸轮换配置模板
    └── default-stickers/                      # 原创零版权极简 SVG 贴纸
        ├── sticker-clover.svg
        ├── sticker-spark.svg
        └── sticker-star.svg
```

> 仓库根目录另附带展示目录 `preview/`（含 `minna-no-nihongo-preview.html` 与 `preview-jp.png`），用于在 GitHub 首页直观预览基于《大家的日本语》框架生成的网页效果；轻量 Release 安装包 `japanese-feynman-tutor-v1.0.0.zip` 不打包该展示目录。

---

## 🖥️ Windows & macOS 安装与使用

### 方式一：直接导入 Release ZIP（WorkBuddy / Claude Desktop & Web）
1. 前往本仓库 **Releases** 页面下载 `japanese-feynman-tutor-v1.0.0.zip`（ZIP 根目录直接包含 `SKILL.md`，未多套一层文件夹）。
2. 在客户端技能面板中选择**导入技能 / 上传 ZIP**即可生效。

### 方式二：OpenAI Codex 解压安装（Win + macOS）
Codex 遵循开放 Agent Skills 标准，优先读取全局 `~/.agents/skills/` 与项目级 `.agents/skills/`（同时兼容旧版 `~/.codex/skills/`）。由于本仓库的 Release ZIP 根目录直接是 `SKILL.md`（未套外层文件夹），解压时**务必指定目标子目录**：

- **macOS / Linux**：
  ```bash
  mkdir -p ~/.agents/skills/japanese-feynman-tutor
  unzip japanese-feynman-tutor-v1.0.0.zip -d ~/.agents/skills/japanese-feynman-tutor
  # 如需兼容旧版 Codex 路径，也可同步解压到 ~/.codex/skills/japanese-feynman-tutor
  ```
- **Windows（PowerShell）**：
  ```powershell
  Expand-Archive -Path .\japanese-feynman-tutor-v1.0.0.zip -DestinationPath "$env:USERPROFILE\.agents\skills\japanese-feynman-tutor" -Force
  # 旧版兼容路径："$env:USERPROFILE\.codex\skills\japanese-feynman-tutor"
  ```
- 解压后确认 `japanese-feynman-tutor/SKILL.md` 存在，重启 Codex 或新开会话即可自动识别。

### 方式三：目录安装（Claude Code / Antigravity / Codex 项目级）
将本仓库内的 `SKILL.md`、`references/`、`scripts/`、`assets/` 放入以下任意目录（推荐项目级目录以便 Win/Mac 云盘或 Git 同步）：

| 工具平台 | macOS 路径 | Windows (PowerShell) 路径 |
| :--- | :--- | :--- |
| **Codex（全局标准路径）** | `~/.agents/skills/japanese-feynman-tutor/` | `$env:USERPROFILE\.agents\skills\japanese-feynman-tutor\` |
| **Codex（旧版兼容路径）** | `~/.codex/skills/japanese-feynman-tutor/` | `$env:USERPROFILE\.codex\skills\japanese-feynman-tutor\` |
| **Codex / Antigravity（项目级）** | `<你的学习仓库>/.agents/skills/japanese-feynman-tutor/` | `<你的学习仓库>\.agents\skills\japanese-feynman-tutor\` |
| **Claude Code（全局）** | `~/.claude/skills/japanese-feynman-tutor/` | `$env:USERPROFILE\.claude\skills\japanese-feynman-tutor\` |
| **Claude Code（项目级）** | `<你的学习仓库>/.claude/skills/japanese-feynman-tutor/` | `<你的学习仓库>\.claude\skills\japanese-feynman-tutor\` |
| **Antigravity（全局）** | `~/.gemini/config/skills/japanese-feynman-tutor/` | `$env:USERPROFILE\.gemini\config\skills\japanese-feynman-tutor\` |

---

## 🚀 换任意新教材的 3 步“换卡带”用法

1. **放入你的教材或大纲**：将你自己的日语教材目录、笔记或 PDF 放到工作区 `日语学习/教材/`。
2. **冷启动建档**：在对话中发送：
   > `使用 japanese-feynman-tutor 为新教材做冷启动建档，生成目录、重点排序与进度，并从知识块 1 步骤 1 开始`
3. **单步推进与收官**：每轮按提示回复答案或疑惑；走到步骤 5 时，Skill 会自动帮你写入 Obsidian 笔记、更新主页看板、合并完整专题 HTML 并推进进度。

---

## 🎨 使用自备无版权贴图（可选）

仓库内默认附带 3 枚原创极简 SVG 贴纸，零外部图片也能直接渲染网页。如果你有自己绘制或获得授权的透明 PNG 贴纸与浅色背景图，可放入 `日语学习/教学/html/assets/` 并按 `assets/sticker-rotation-presets.json` 的中性命名（`sticker-set-a-01.png` ~ `07.png`、`bg-clouds.jpg`、`bg-sky.jpg`）替换，不同知识块会自动轮换展示。

---

## ✅ 本地确定性校验脚本

每次生成网页或步骤 5 笔记后，可离线运行脚本自检（Python 3.8+ 纯标准库，零外部依赖）：

```bash
# macOS / Linux
python3 scripts/check_jp_delivery.py --html path/to/第01块-完整专题页.html --note path/to/01-主题.md

# Windows (PowerShell / CMD)
python scripts/check_jp_delivery.py --html path\to\第01块-完整专题页.html --note path\to\01-主题.md
```

---

## 📄 开源协议与免责声明

- 本项目代码、提示词架构与原创 SVG 资产采用 [MIT License](./LICENSE) 开源。
- **版权说明**：本仓库不包含任何第三方商业教材原文、音频文件或受版权保护的角色插画；使用者自行导入本地工作区的学习材料与装饰素材，请遵守各自来源的版权与授权条款。

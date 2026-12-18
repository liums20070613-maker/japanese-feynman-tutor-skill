# 日语教学网页设计规范（蓝绿自然 Y2K 半调贴纸风 · Win + Mac 双端兼容）

本细则仅在执行 **第 3 步：生成配套 HTML 教学网页** 时加载。

---

## 一、核心视觉基调与禁止清单

- **风格名称**：蓝绿自然 Y2K 半调贴纸风（无任何第三方 IP 角色，可搭配自备无版权透明贴纸或内置原创几何 SVG 贴纸）。
- **必须遵守**：
  1. **纯白半调圆点底纹**：纯白 `#ffffff` 底 + `#d6eeff` 实心圆点（半径 `19px` 即直径 `38px`，`150px × 150px` 错位网格，第二层偏移 `75px 75px`）。
  2. **限定配色**：矢车菊蓝 `#4a82f2`、晴空蓝 `#1c89d9`、水绿 `#22bfa0`、柔薄荷 `#dcfaf1` / `#eefcf7`、浅冰蓝 `#f0f8ff`、高亮柠檬黄 `#fff3b0`、深海墨字 `#18324e`、板岩灰 `#506f84`、描边 `#9cd3f8` / `#95e5d3`。
  3. **贴纸卡片质感**：`border-radius: 26px`、`border: 3px solid`、硬阴影 `6px 7px 0`、胶带装饰 `.tape`；重要模块（如核心对照、5 步 SOP）加 `.glow-key` 边缘柔光。
  4. **非对称布局**：使用大小主次网格（如 `1.28fr 0.92fr`、`1.12fr 0.96fr 1.12fr`、`3+2` 首屏入口卡）。
  5. **完整注音**：所有日语汉字使用 `<ruby>漢字<rt>かんじ</rt></ruby>`；中文悬停提示内的汉字也需注音。
  6. **交互与动效**：顿帧滑入 `.reveal`（`transition: opacity 0.42s steps(6, end), transform 0.42s steps(6, end)`，仅触发一次）、`prefers-reduced-motion: reduce` 降级、悬停/聚焦浮现 `.tip-trigger` + `.tip-popover`。
- **绝对禁止**：
  - 禁止使用任何粉色系（如 `#ff69b4`、`#ffc0cb`、`#f472b6`、`pink`、`hotpink`、`rose`）。
  - 禁止使用等宽对称两栏（如 `grid-template-columns: 1fr 1fr` 作为页面主骨架）。
  - 禁止使用 AI 生成插图或外部网络图片 URL。
  - 禁止塞入无用的 A–Z 词汇表。
  - 禁止硬编码本机绝对路径（必须使用 `./assets/...` 或内联原创 SVG）。

---

## 二、Win + Mac 双端兼容 CSS 模板片段

```css
:root {
  --bg-white: #ffffff;
  --dot-sky: #d6eeff;
  --cornflower: #4a82f2;
  --sky-title: #1c89d9;
  --aqua: #22bfa0;
  --mint-soft: #dcfaf1;
  --mint-wash: #eefcf7;
  --leaf: #6bd15c;
  --lemon-soft: #fff3b0;
  --ice-blue: #f0f8ff;
  --ink: #18324e;
  --slate: #506f84;
  --border-sky: #9cd3f8;
  --border-aqua: #95e5d3;
}

body {
  margin: 0;
  color: var(--ink);
  background-color: var(--bg-white);
  background-image:
    radial-gradient(circle, var(--dot-sky) 19px, transparent 19.6px),
    radial-gradient(circle, var(--dot-sky) 19px, transparent 19.6px);
  background-size: 150px 150px;
  background-position: 0 0, 75px 75px;
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Segoe UI", sans-serif;
  line-height: 1.7;
  overflow-x: hidden;
}

.en { font-family: Georgia, "Times New Roman", serif; letter-spacing: 0.03em; }
.jp { font-family: "Hiragino Mincho ProN", "Yu Mincho", "MS PMincho", "Noto Serif JP", serif; font-weight: 700; }

ruby rt {
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif;
  font-size: 0.56em;
  font-weight: 600;
  color: var(--slate);
}
```

---

## 三、7 个 `lg+` (`>=1024px`) 侧边浮动贴纸锁定规则

1. **必须精确保留的 7 个槽位参数与倾角**（避免遮挡正文且 `slot-2` 避开左上角大号主贴纸 `slot-1`，`slot-3` 水平翻转）：
   - `.slot-1 { top: 1%; left: 10px; width: 144px; transform: rotate(-6deg); }`（`>=1280px` 宽 `176px`）
   - `.slot-2 { top: 30%; left: 12px; width: 80px; transform: rotate(4deg); }`（`>=1280px` 宽 `96px`）
   - `.slot-3 { top: 59%; left: 10px; width: 96px; transform: rotate(-8deg) scaleX(-1); }`（`>=1280px` 宽 `112px`）
   - `.slot-4 { top: 86%; left: 12px; width: 80px; transform: rotate(7deg); }`（`>=1280px` 宽 `96px`）
   - `.slot-5 { top: 25%; right: 8px; width: 112px; transform: rotate(3deg); }`（`>=1280px` 宽 `144px`）
   - `.slot-6 { top: 48%; right: 12px; width: 96px; transform: rotate(-7deg); }`（`>=1280px` 宽 `112px`）
   - `.slot-7 { top: 84%; right: 14px; width: 56px; transform: rotate(9deg); }`（`>=1280px` 宽 `64px`）
2. **动画类对应**：`anim-sway`、`anim-float`、`anim-swing`、`anim-twirl pixel-art`、`anim-peek`、`anim-bob`、`anim-hop`。
3. **每章轮换与零素材回退**：
   - 若工作区 `日语学习/教学/html/assets/` 中存有用户自备的无版权贴纸（按 `assets/sticker-rotation-presets.json` 的中性命名），每进入新知识块轮换一组 7 枚贴纸。
   - 若工作区尚无外部图片，使用本 Skill 自带的 `assets/default-stickers/` 原创几何 SVG（`sticker-star.svg`、`sticker-clover.svg`、`sticker-spark.svg`）或内联纯 CSS/SVG 装饰填充 7 个槽位。

---

## 四、单步 HTML vs 完整专题页结构清单

| 文件类型 | 文件命名 | 必含模块 |
| :--- | :--- | :--- |
| **单步独立 HTML** | `第0X块-步骤Y-步骤名.html` | 顶部双标签彩带（`.sky-ribbon`）+ 核心标题贴纸卡 + 本步教学内容模块 + 重要模块 `.glow-key` + 悬停自测/提示 `.tip-trigger` + 7 枚 `lg+` 侧边装饰贴纸 |
| **步骤 5 完整专题页** | `第0X块-完整专题页.html` | ① `html { scroll-behavior: smooth; scroll-snap-type: y proximity; }`；<br>② 顶部 sticky 半透明导航 `.top-nav`（含首页 + 步骤 1–5 锚点高亮脚本）；<br>③ 首屏主视觉 `.hero-stage`（`.homepage-banner` + 非对称 `3+2` 入口卡 `.launcher-top` & `.launcher-bottom`）；<br>④ `#step1` ~ `#step5` 五个 `.snap-section.reveal` 区块；<br>⑤ 底部 `.site-footer`（配浅柔底纹 + 贴纸小图标 + 下一站预告 + 返回首页按钮）；<br>⑥ 7 枚 `lg+` 侧边浮动贴纸 |

---

## 五、输出转义规则

- HTML 正文中出现日语语法公式符号（如 `<`、`>`、`&`）或解释标签语法时，必须分别转义为 `&lt;`、`&gt;`、`&amp;`，严禁裸写未闭合尖括号破坏 DOM 结构。
- 所有文件名仅使用中文、字母、数字、连字符 `-` 或下划线 `_`，严禁出现 `<>:"/\|?*` 等 Windows 非法文件名字符。

---
name: design-md
description: 设计 / 前端 UI 任务开工前的风格选择入口：先问用户要什么风格，再从内置的 134 个 DESIGN.md（源 VoltAgent/awesome-design-md）里挑 3–5 个最适合当前环境的候选让用户选；选定后读取对应 DESIGN.md 并按它的设计系统实现。任务涉及页面、组件、仪表盘、landing page、配色 / 排版 / 视觉改版时使用。
---

# design-md

本 skill 内置 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
的 134 个现成 `DESIGN.md` 设计系统（每个文件约 30KB，含配色 token、字体层级、间距、
组件样式、Do's/Don'ts、响应式与 Agent Prompt Guide）。它们是**受启发的设计语言解读**，
不是品牌官方规范。

- 索引：`INDEX.md`（按类别列出名称、目录 slug、一句话视觉特征）
- 单个风格：`design-md/<slug>/DESIGN.md`
- 来源与提交：见 `UPSTREAM.md`；许可证 `LICENSE.upstream`（MIT）

## 铁律：先问风格，再动手

**任何涉及界面外观 / 设计 / 前端视觉的任务，写第一行 UI 代码或样式之前，必须先让用户选风格。**
不要替用户默默选一个直接做；也不要跳过选择直接套默认样式。

## 流程

1. **判断环境**（读项目现状，不靠猜）：
   - 产品类型与受众（SaaS 后台 / 官网 landing / 文档站 / 消费类 App / 电商 / 金融 / 开发者工具…）
   - 现有代码库与设计资产：框架、已有 CSS / token / 主题、是否深色、品牌色
   - 使用场景与密度：信息密集型仪表盘、编辑型页面、营销页；桌面 / 移动
   - 约束：无障碍、性能、必须沿用的现有品牌
2. **筛候选**：读 `INDEX.md`，挑 **3–5 个**最适合当前环境的风格。
   - 每个候选给：中文名 + 目录 slug、一句话视觉特征（翻译 / 意译成中文）、
     **为什么适合当前环境**、明暗与密度标签（如「浅色 · 低密度 · 编辑感」）。
   - 给 1 个**推荐**（标出推荐 + 一句理由），另配 1 个气质差异较大的备选，避免全是同一挂。
   - 不局限同类产品：跨界借用（如开发者工具用 Stripe 的金融精密感）也可，但说清理由。
3. **让用户选**：用可选择的提问方式（有 `ask` 工具就用单选选项；没有就在回复里给编号列表），
   等用户选定后再继续。用户说「随便 / 你定」时，直接用推荐项，并说明选了哪个。
   没有合适的候选时直说，并提出替代：沿用项目现有风格，或让用户给参考网站。
4. **落地方案**：选定后**完整读** `design-md/<slug>/DESIGN.md`，然后：
   - 若项目根目录没有 `DESIGN.md`：复制一份过去，后续实现以它为准。
   - 已有 `DESIGN.md`：不要覆盖，先说明并询问替换或合并。
   - 用项目现有技术栈实现：把 Colors / Typography / Layout / Shapes / Elevation 落成
     CSS 变量、Tailwind theme 或组件 token；按组件与状态章节写样式。
   - 遵守该文件的 Do's and Don'ts；专有字体不可用时用文件里给的替代字体栈。
   - 不复制品牌 logo、商标、专有素材；只借用设计语言与 token。

## 示例（提问格式）

> 这个项目是开发者工具的浅色仪表盘，我建议从这几个风格里选：
> 1. **Linear**（`linear.app`，推荐）— 深色高密度、紫灰光晕、紧凑表格，适合开发者后台
> 2. **Stripe**（`stripe`）— 深蓝 + 电光紫、克制的金融精密感
> 3. **Perplexity**（`perplexity`）— 近白底 + 青灰墨色、轻量通透
> 4. **Vercel**（`vercel`）— 黑白极简、高对比大字排版
> 选哪个？也可以给参考网站或说「沿用现有风格」。

## 更新上游

上游更新不自动同步；需要时手动拉取并重建：

```bash
git clone --depth 1 https://github.com/VoltAgent/awesome-design-md /tmp/awesome-design-md
# 把 design-md/*/DESIGN.md 同步到本 skill 的 design-md/<slug>/DESIGN.md，更新 UPSTREAM.md
```

## 搭配

- 视觉实现质量与创意可叠加 `frontend-design` skill。
- 验证渲染结果用 `webapp-testing` skill（Playwright 截图）。

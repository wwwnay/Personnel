# 档案更新协议（回写）

让档案随使用一起成长。**每个读过本档案、并实际用它工作的 agent，在任务收尾时
都要跑一遍 30 秒检查。** 发现稳定增量就当场改；没有就什么都不写。

目标是：新用到的 skill、新提示词、新边界、新工具入口，下一次别的 agent 读档案时已经在了。

## 30 秒检查

1. **这次是否用到了 `skills/manifest.json` 里没有的 skill？**
   - 内容可移植、跨项目有用 → 复制到 `skills/<name>/`，在 `skills/manifest.json` 的
     `vendored` 里加一条（`name` 用 SKILL.md frontmatter 的 `name`，`path` 是
     `skills/<name>/SKILL.md`，加 `group` / `useWhen` / `source`），并把它链接到
     `~/.agents/skills/<name>` 和 `~/.claude/skills/<name>`。
2. **是否产生了可复用的新提示词 / 工作流？**
   - → 写 `prompts/<slug>.md`：`# 标题`、`> 何时用：…`、`> 添加：日期`、正文；
     在 `prompts/README.md` 的索引里加一行 `- [\`<slug>.md\`](<slug>.md) — 何时用`。
3. **是否知道了更准确的长期偏好 / 边界 / 工具入口，或发现旧内容过时？**
   - → 直接改 `core/*.md`；新事实带日期和 `[确认]` / `[观察]`。
4. **如果有改动，收尾：**

   - 自查：`skills/manifest.json` 与 `skills/` 目录一一对应、frontmatter `name` 一致；
     `prompts/` 的文件都在 `prompts/README.md` 里；全局入口仍指向本仓库。
   - 在 `CHANGELOG.md` 末尾加一条（日期 + 一句话）。
   - `git diff --stat` 看一眼，然后 `git add -A && git commit -m "profile: ..."`。

   本地 commit 即可；**不要 push**（push 要我先确认）。
5. 新 skill 还没链接到 `~/.agents/skills`、`~/.claude/skills` 时补上符号链接
   （做法见 `BOOTSTRAP.md`）。

## 什么值得写

| 信号 | 写哪 | 例子 |
|---|---|---|
| 新用到的 skill / 新装的 skill | `skills/<name>/` + `skills/manifest.json` | 好用的 PDF 表单 skill |
| 新提示词、模板、流程 | `prompts/<slug>.md` + `prompts/README.md` | 「按这个格式评审 PR」 |
| 新习惯、边界、口味 | `core/working-style.md` / `boundaries.md` / `communication.md` | “以后回复别用表格” |
| 新工具入口 | `core/tools.md` | 新 CLI 的位置和用法 |
| 修正 | 对应原文件 | 老路径失效、描述不准 |

## 什么不要写

- 密钥、token、cookie、密码、`.env` 内容、私人对话原文。
- 一次性的任务细节、临时端口 / 路径、今天的状态。
- 没验证过的推断（要写就标 `[观察]` 或 `[默认]`）。
- 跟长期偏好无关的百科。

## 格式约定

- 新事实带日期，例如 `2026-12-22：...`；标 `[确认]` / `[观察]` / `[默认]`。
- 每条尽量一句话，能被下一个 agent 直接使用。
- 改完在 `CHANGELOG.md` 末尾加一条（日期 + 一句话）。
- 只用手动 `git` 提交，不 force push；不覆盖别人未提交的改动。

## 何时做

- 每次任务收尾发现新东西时（**默认动作，不用等我提醒**）。
- 长会话可以用 `prompts/handoff.md` 做一次回顾。
- 每月花 2 分钟删掉过期条目。


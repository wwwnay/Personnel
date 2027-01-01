# skills

本目录是**可移植的精选 skill**：每个 skill 是一个普通文件夹（`<name>/SKILL.md` 加可选资源），
克隆到新机器就能用。接入时 agent 会给每个 skill 在 `~/.agents/skills` 和
`~/.claude/skills` 建符号链接（做法见 `BOOTSTRAP.md`）。

## 怎么用

1. 索引在 [`manifest.json`](manifest.json)。开始任务时先看 `useWhen`。
2. 命中就完整读 `skills/<name>/SKILL.md` 再动手；带脚本 / 参考资料的 skill 要用它自己的相对路径。
3. 新用到的 skill：把目录复制进 `skills/<name>/`，在 [`manifest.json`](manifest.json) 里加一条，
   并链接到 `~/.agents/skills/<name>`、`~/.claude/skills/<name>`。
4. 规则别只看这里：完整的回写流程在 [`core/updating.md`](../core/updating.md)。

## 收录标准

- 通用、跨项目、跨 agent 有用；
- 不依赖某台机器的专属路径、账号或秘密；
- 有清晰来源，目录自包含。

**没有收录**：Ruflo / AgentDB 自动生成的一批 swarm、memory、v3-* skill；
项目专用的 `pawprint-testing`；DSH 平台自带的 `dsh-doc`、`office`、`feishu`。
平台自带的在 `manifest.json` 的 `platform` 里有索引，不复制进仓库。

## 来源

2026-12-22 从本机 `~/.agents/skills` 与 `~/.claude/skills` 复制：

| 来源 | skill |
|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | docx, xlsx, pptx, pdf, doc-coauthoring, skill-creator, frontend-design, webapp-testing, mcp-builder |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | find-skills |
| [Tencent/AgentlyMail](https://github.com/Tencent/AgentlyMail) | agently-mail |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | design-md（134 个 DESIGN.md，2027-01-01 同步） |
| skillhub (`user_827d1ddb/requirement-to-testpoints`) | requirement-to-testpoints |
| local | personnel-profile（让 agent 发现并加载本档案的入口 skill） |

许可证文件在对应 skill 目录内。上游更新不自动同步；需要更新时手动覆盖目录并在 commit 里说明。

## 设计风格：design-md（2027-01-01 起）

涉及设计 / 前端界面时先加载 `design-md`：先问用户风格，从内置 134 个 DESIGN.md
（VoltAgent/awesome-design-md）里挑 3–5 个最匹配当前环境的候选让用户选，选定后按对应
DESIGN.md 实现。索引 `skills/design-md/INDEX.md`，上游版本见 `skills/design-md/UPSTREAM.md`。

## 工程工作流：pstack（不在本仓库，2026-12-29 起）

原先来自 obra/superpowers 的 12 个 skill（systematic-debugging, test-driven-development,
writing-plans, executing-plans, verification-before-completion, requesting-code-review,
receiving-code-review, brainstorming, using-git-worktrees, finishing-a-development-branch,
dispatching-parallel-agents, using-superpowers）已删除；工程工作流改用 poteto 的 pstack，
以 Claude Code 插件方式安装（`pstack@cursor-plugins`，源 `github cursor/plugins` 的
`harness/pstack/claude-code`），60 个 skill + 2 个 agent，命令前缀 `pstack:`，随插件更新。
同日把 60 个 skill 符号链接到 `~/.agents/skills/`（`~/.agents/docs` → 插件 `docs`），
Pi / Codex / DSH 等读该目录的 agent 也能用；依赖 subagent 的流程仅 Claude Code 完整支持。
索引在 `manifest.json` 的 `platform`。mattpocock-skills 插件同日禁用。

## 选择说明

这是 v0.1 的**建议**清单，按“通用、跨项目”精选，不代表你的真实使用频率。
请把不常用的删掉、把漏掉的加进来。

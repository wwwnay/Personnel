# Changelog

> 只记对档案的长期变更，不记一次性任务。
> 命令行：`python3 bin/personnel.py log "一句话" --kind skill`。

## 2026-12-22

- 初始化 v0.1：通用入口、core 边界 / 习惯 / 沟通 / 工具、prompts、24 个精选 skill、安装脚本并接入本机。

## 2026-12-22 09:55 · maintenance · DSH

- v0.2：加入回写协议 core/updating.md 和 bin/personnel.py（check / log / add-skill / add-prompt）；AGENTS.md、personnel-profile skill、handoff 提示词已要求任务收尾自动更新

## 2026-12-22 10:01 · maintenance · DSH

- v0.3：新增 BOOTSTRAP.md 与 bin/bootstrap.sh；只把 GitHub URL 发给 agent 即可自动克隆/更新、安装并读取全部档案。

## 2026-12-22 14:23 · skill · Claude Code

- 新增 skill `requirement-to-testpoints` — 从需求文档（PRD/设计文档/用户故事）提取结构化测试要点、测试用例、测试清单或测试覆盖分析时

## 2026-12-22 15:32 · doc · Claude Code

- 新增 core/mcp.md：常用公开 MCP 服务清单与安装命令（playwright / context7 / github / exa / sequential-thinking / filesystem / memory …）；AGENTS.md、core/tools.md、README 已引用

## 2026-12-22 16:06 · maintenance · Claude Code

- v0.4：删除 `bin/` 下全部脚本（bootstrap.sh / install.sh / install.py / personnel.py）。接入改为 agent 按 BOOTSTRAP.md 自己动手（克隆、建符号链接、写全局入口），回写维护改为直接改文件；README、AGENTS.md、core/*、prompts/*、skills/README.md、skills/personnel-profile 已同步改写。

## 2026-12-22 16:16 · fix · Claude Code

- 修复 `~/.claude/CLAUDE.md` 托管块的 `@` 导入路径：Windows 反斜杠路径（`C:\Users\...`）不会被展开、档案静默不加载，改为 `@~/Personnel/AGENTS.md`；`BOOTSTRAP.md` 补充该坑与验证方法（新会话问「授权边界文件是哪个」）。

## 2026-12-22 16:30 · boundary · Claude Code

- core/boundaries.md 记录凭据约定：git push token 由用户在每次对话里临时给、用完即弃，不写进 remote URL / .git/config / credential helper / 仓库文件。

## 2026-12-29 10:45 · skills · Claude Code

- 安装 pstack（poteto / Lauren Tan，github cursor/plugins）为 Claude Code 插件 `pstack@cursor-plugins` v0.15.51（60 skill + 2 agent，前缀 `pstack:`）；禁用 mattpocock-skills 插件。
- 删除 obra/superpowers 的 12 个 skill（systematic-debugging, test-driven-development, writing-plans, executing-plans, verification-before-completion, requesting-code-review, receiving-code-review, brainstorming, using-git-worktrees, finishing-a-development-branch, dispatching-parallel-agents, using-superpowers），从 `skills/`、manifest 与 `~/.claude/skills`、`~/.agents/skills` 链接中移除；AGENTS.md、core/tools.md、skills/README.md、BOOTSTRAP.md 计数同步更新；manifest `platform` 加 pstack 条目。

## 2026-12-29 11:10 · docs · Claude Code

- README 新增「资源总览（2026-12-29）」：core/ 7 个文件、prompts/ 3 个、skills/ 13 个（作用 / 分组 / 来源）、平台能力与插件（pstack、claude-bughunter、DSH feishu / dsh-doc / office、inspire-platform）；版本号 v0.4 → v0.5。

## 2026-12-29 11:40 · skills · Claude Code

- pstack 的 60 个 skill 符号链接进 `~/.agents/skills/`（另 `~/.agents/docs` → 插件 `docs`），Pi / Codex / DSH 等也能用；依赖 subagent 的流程（poteto-mode 委派 / swarm / arena / interrogate）仅 Claude Code 完整支持。
- BOOTSTRAP.md 加第 5 步（新机如何装 pstack 并建这些链接）；README、core/tools.md、skills/README.md、skills/manifest.json 同步。

## 2027-01-01 · skills / design · DeepSeek Harness

- 新增 vendored skill `design-md`：内置 VoltAgent/awesome-design-md 的 134 个 DESIGN.md（同步上游 990a5dc），带 `INDEX.md` 与 `UPSTREAM.md`。
- 新偏好（core/working-style.md）：设计 / 前端任务先问风格，给 3–5 个最匹配当前环境的候选（含推荐）供选择，选定后再实现。
- manifest、AGENTS.md、README、BOOTSTRAP.md、skills/README.md 同步；skill 链接到 `~/.agents/skills/design-md` 与 `~/.claude/skills/design-md`。

## 2027-01-01 · tools · omp

- 安装 rtk（Rust Token Killer）v1.4.0 到 `~/.local/bin/rtk`；接入 OMP（`~/.omp/agent/extensions/rtk.ts`）与 Claude Code（`--hook-only`，`~/.claude/settings.json` PreToolUse hook）。
- `core/tools.md` 新增「省 token：rtk」小节：安装、各 agent 接入方式、符号链接入口的注意事项、常用命令；本机备注记录备份位置与未接 Codex 的原因。

## 2027-01-02 · tools / mcp · omp

- 安装 `gh` 2.108.0 到 `~/.local/bin/gh`，OAuth 登录 wwwnay 并 `gh auth setup-git`（git push 不再需要粘贴 token）。
- 安装官方本地 GitHub MCP server v2.4.2 到 `~/.local/bin/github-mcp-server`；写 `~/.local/bin/github-mcp-launch`（`gh auth token` 注入）。
- OMP：`~/.omp/agent/mcp.json` 加 `github`（stdio，48 tools）；Claude Code：user scope 加 `github`（stdio，移除连接失败的 remote 条目）。
- `core/boundaries.md` 更新 GitHub 认证约定（不再让用户粘 token，改 gh OAuth + credential helper）；`core/mcp.md` 新增 GitHub MCP 小节；`core/tools.md` 加 GitHub 行；备份在 `~/.personnel-backups/20270102-001934/`。

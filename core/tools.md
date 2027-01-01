# 工具与入口

只记录常用入口，具体用法交给对应 skill。

| 工具 | 入口 / 约定 |
|---|---|
| DSH | 桌面版 DeepSeek Harness；配置 `~/.dsh`；profile 在 `~/.dsh/profiles/<name>`。改插件 / preset / 设置前加载 `dsh-doc` skill。 |
| Claude Code | 全局指令 `~/.claude/CLAUDE.md`；用户 skills `~/.claude/skills`；设置在 `~/.claude/settings.json`。 |
| Codex CLI | 全局指令 `~/.codex/AGENTS.override.md`（优先于 `AGENTS.md`）；共享 skills `~/.agents/skills`。 |
| 共享 skills | `~/.agents/skills` 是 DSH 等共享的通用目录；本仓库 `skills/` 是长期来源。2026-12-29 起 pstack 的 60 个 skill 也符号链接在这里（另 `~/.agents/docs` → 插件 docs），Pi / Codex / DSH 可读。 |
| 飞书 / Lark | 任何飞书任务先加载 `feishu` skill（DSH 自带）；用 `lark-cli`，不装第二个、不 `lark-cli update`、不打印 token。 |
| 邮件 | 先加载 `agently-mail` skill，再用 `agently-cli`。 |
| 文档 | `.docx` → `docx`，`.xlsx` → `xlsx`，`.pptx` → `pptx`，`.pdf` → `pdf`；正式长文可先看 `doc-coauthoring`。 |
| 找 / 造 skill | 找 → `find-skills`；写 → `skill-creator`。 |
| 前端 / 测试 | 做 UI 先看 `frontend-design`；验网页用 `webapp-testing`（Playwright）。 |
| 省 token（命令输出压缩） | `rtk`（Rust Token Killer，`rtk-ai/rtk`）：把 100+ 命令（git / 测试 / 构建 / ls / grep / docker / kubectl…）输出在进上下文前压缩，跨 agent 通用。先 `rtk gain` 看节省；`rtk init -g --agent <agent>` 接入 hook。见下方「省 token」小节。 |
| GitHub / GitHub MCP | `gh` CLI（2.108.0，已登录 wwwnay；`gh auth status`，token 自动刷新）＋ `gh auth setup-git`（git HTTPS 凭据 helper，push 不再要 token）。GitHub MCP 用本地 `github-mcp-server` v2.4.2：OMP 配在 `~/.omp/agent/mcp.json`（`!gh auth token`），Claude Code 用 `~/.local/bin/github-mcp-launch`。**不要再向我要 token**；没登录就 `gh auth login` 走浏览器。详见 `core/mcp.md`。 |
| 调试 / 质量 | 2026-12-29 起用 pstack（Claude Code 插件 `pstack@cursor-plugins`）：主入口 `pstack:poteto-mode`；TDD → `pstack:tdd`；并行分派 → `pstack:swarm`；对抗 review → `pstack:interrogate`；收尾核验 → `pstack:principle-prove-it-works`。原 superpowers 那套（systematic-debugging / test-driven-development / verification-before-completion 等）已移除。 |
| MCP 服务 | 常用公开 MCP（playwright / context7 / github / exa / sequential-thinking …）与安装命令见 `core/mcp.md`。 |

## 省 token：rtk（跨 agent，2027-01-01 起）

- **是什么**：`rtk`（Rust Token Killer，<https://github.com/rtk-ai/rtk>）是本地 CLI 过滤器 + agent hook，
  把命令输出压缩后再给模型读（官方称最高约 90% 命令输出缩减；只影响命令输出这一部分 token）。
  Apache-2.0（引擎 `rtk-engine` 与可选 `rtk-proxy` 为 BUSL-1.1，个人/生产使用免费）。
- **安装**（Linux / macOS / WSL）：`curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/refs/heads/master/install.sh | sh`
  → 校验 SHA-256 后装到 `~/.local/bin/rtk`；macOS 也可 `brew install rtk`。
  注意 crates.io 上同名包是另一个项目（Rust Type Kit）；`rtk gain` 必须显示节省面板才对。
- **接入 agent**（18 个工具支持；hook / 插件 / rules 三种方式）：
  - `rtk init -g --agent omp`（Oh My Pi，与 Pi 共用 `~/.omp/agent/extensions/rtk.ts`）
  - `rtk init -g --agent claude --hook-only --auto-patch`（Claude Code，只改 `~/.claude/settings.json`）
  - `rtk init -g --codex`（Codex CLI，写 `~/.codex/RTK.md` + `hooks.json`，并往 `AGENTS.md` 加 @RTK.md）
  - 其他：`cursor`、`copilot`、`gemini`、`opencode`、`droid`、`trae`、`vibe`、`hermes`、`pi` 等；
    规则文件型（windsurf / cline / kilocode / kimi / antigravity）要让模型自己用 `rtk <cmd>`。
    命令：`rtk init -g`（交互菜单）或 `rtk init -g --agent <name>`；`--dry-run` 先预览。
  - **注意**：若 `~/.claude/CLAUDE.md` 或 `~/.codex/AGENTS.md` 是指向 `~/Personnel/AGENTS.md` 的
    符号链接，不要用默认模式（会往仓库文件里写机器路径 `@RTK.md` / `@/~/.codex/RTK.md`）；
    Claude Code 用 `--hook-only`。Codex 需要给 `~/.codex/AGENTS.md` 独立文件或先接受该改动，
    否则跳过。DSH 目前不在 rtk 支持列表内。
- **日常**：hook 自动把 `git status` 改写成 `rtk git status`，无需手动调用。
  - `rtk gain` 看节省统计（`--daily` / `--history` / `--format json`）
  - `rtk bypass <cmd>` 跑原样命令（仍记账）；`rtk recall <hash>` 取回被截断的完整输出
  - `rtk discover` 找漏掉的节省机会；`rtk init --show` 查 hook 状态；`rtk verify` 校验 hook
  - 三个保证：filter 失败回退原始输出；永不比原始输出更长；exit code 原样透传。

## 本机备注（换设备可能不同，勿照抄）

- `lark-cli` 的绝对路径以当前 runtime context 给出的为准。本机是
  `~/.dsh/profiles/desktop/node_modules/@larksuite/cli/bin/lark-cli`。
- DSH 会话的默认工作目录不一定是本仓库；全局入口安装后，任何目录的 DSH 会话都会加载本档案。
- 不要长期保存 API key、token、端口；运行时再获取。
- rtk 1.4.0（2027-01-01 装）：本机已接 `omp`（`~/.omp/agent/extensions/rtk.ts`）与
  Claude Code（`--hook-only`，hook 在 `~/.claude/settings.json`）；Codex 未安装故未接；
  `~/.claude/settings.json` 备份在 `~/.personnel-backups/20270101-221717/`。

## 安装 / 检查

仓库不带脚本：接入由 agent 按 `BOOTSTRAP.md` 做（克隆 / 更新到 `~/Personnel`、建符号链接、
写全局入口）。日常检查：

- 全局入口：`~/.claude/CLAUDE.md`、`~/.dsh/AGENTS.md`、`~/.codex/AGENTS.md` 是否指向
  `~/Personnel/AGENTS.md`（或含 `<!-- personnel:start -->` 托管块）；
- `~/.agents/skills/`、`~/.claude/skills/` 里本仓库 skill 的链接是否齐；
- `skills/manifest.json` 与 `skills/` 目录一一对应、`prompts/` 文件都在 `prompts/README.md` 里。

新增 / 修改内容直接改文件；完整协议见 `core/updating.md`。

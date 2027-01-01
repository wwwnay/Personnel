# 常用公开 MCP 服务

> 只收**公开、跨项目有用**的 MCP 服务，换设备 / 换 agent 时照这里配。
> `mcp-builder` skill 是「自己写 MCP server」用的；这里只管现成的。
> 配置方式因 agent 而异（Claude Code 用 `claude mcp add` / `~/.claude.json`，
> Codex 写 `~/.codex/config.toml`，DSH 在自身设置里配）；下面的命令以 Claude Code 为准。

## 常用清单

| 名称 | 用途 | 启动方式 |
|---|---|---|
| `playwright` | 浏览器自动化、网页测试、截图 | `npx @playwright/mcp@latest` |
| `chrome-devtools` | Chrome DevTools：性能、网络、控制台调试 | `npx chrome-devtools-mcp@latest` |
| `context7` | 查库 / 框架的**最新**官方文档与用法 | remote `https://mcp.context7.com/mcp` |
| `github` | GitHub 仓库 / issue / PR / Actions | remote `https://api.githubcopilot.com/mcp/`（OAuth） |
| `exa` | 语义搜索、代码搜索 | remote `https://mcp.exa.ai/mcp` |
| `deepwiki` | 开源仓库的 wiki 问答 | remote `https://mcp.deepwiki.com/mcp` |
| `sequential-thinking` | 分步推理草稿 | `npx -y @modelcontextprotocol/server-sequential-thinking` |
| `filesystem` | 受控目录读写 | `npx -y @modelcontextprotocol/server-filesystem <dir>` |
| `memory` | 跨会话知识图谱记忆 | `npx -y @modelcontextprotocol/server-memory` |
| `fetch` | 抓网页转 markdown | `uvx mcp-server-fetch` |
| `time` | 时区 / 当前时间 | `uvx mcp-server-time` |
| `everything` | 官方演示 / 测试用 server | `npx -y @modelcontextprotocol/server-everything` |

需要账号或 key 的（按需装，通常是 remote + OAuth）：
Notion `https://mcp.notion.com/mcp`、Linear `https://mcp.linear.app/mcp`、
Figma `https://mcp.figma.com/mcp`、Sentry `https://mcp.sentry.dev/mcp`、
Supabase `https://mcp.supabase.com/mcp`、Tavily `https://mcp.tavily.com/mcp`。

## 怎么装（Claude Code）

```bash
# stdio（本地进程）
claude mcp add playwright -- npx @playwright/mcp@latest
claude mcp add sequential-thinking -- npx -y @modelcontextprotocol/server-sequential-thinking
claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem "$HOME"

# http（远程）
claude mcp add --transport http context7 https://mcp.context7.com/mcp
claude mcp add --transport http github https://api.githubcopilot.com/mcp/   # 首次在 /mcp 里 OAuth
claude mcp add --transport http exa https://mcp.exa.ai/mcp

claude mcp list           # 看已装
claude mcp remove <name>  # 移除
```

- 作用域：默认是 local（仅当前项目）；加 `--scope user` 写全局、`--scope project` 写项目内
  `.mcp.json`（随仓库分享，**不能含键名 / token**）。
- 需要 key 的用环境变量传（如 `GITHUB_PERSONAL_ACCESS_TOKEN`），不要把 key 写进仓库或长期配置。
- 装之前先想「这次任务真的需要吗」；MCP 越多工具列表越长、模型选错工具的几率越高，常用的几个就够。

## GitHub MCP（本地 server + gh 认证，2027-01-02 起）

- **不要手动粘 token**：认证统一走 `gh` CLI。本机已装 `gh` 2.108.0 到 `~/.local/bin/gh`，
  已 `gh auth login`（OAuth，账号 wwwnay，token 自动刷新）并 `gh auth setup-git`
  （global git config 里 github.com / gist 都走 `gh auth git-credential`）。换设备：
  `gh auth login -h github.com -p https -s workflow,notifications,read:project`，
  然后 `gh auth setup-git`。
- **GitHub MCP server**：官方本地 stdio server `github-mcp-server` v2.4.2
  （<https://github.com/github/github-mcp-server>）装到 `~/.local/bin/github-mcp-server`；
  默认工具集 48 个 tool（context / copilot / issues / pull_requests / repos / users）。
  需要更多：加 `--toolsets default,actions,gists,notifications` 等；只读加 `--read-only`。
- **token 注入方式**（都不把 token 写进配置）：
  - OMP：`~/.omp/agent/mcp.json` 里 `"env": { "GITHUB_PERSONAL_ACCESS_TOKEN": "!gh auth token" }`
    （OMP 会把 `!` 开头的值当 shell 命令执行，重连时重新取值；`${HOME}` 也会展开）。
  - Claude Code：`claude mcp add --scope user github -- ~/.local/bin/github-mcp-launch`
    （wrapper 调 `gh auth token`，再 `exec github-mcp-server stdio`）。
  - 为什么不用 remote `https://api.githubcopilot.com/mcp/`：2027-01-02 在 Claude Code 上报
    `Incompatible auth server: does not support dynamic client registration`；本地 server
    用同一份 gh 凭据更稳，也能被 OMP / Claude / Codex / DSH 复用。
- 验证：`github-mcp-launch` 走完 initialize + tools/list 返回 48 个 tool，
  `get_me` 返回 wwwnay；OMP `omp render-system` 显示 `mcp-github`（48 tools as subcommands）；
  `claude mcp get github` 显示 User config stdio 配置。
- 备份：`~/.personnel-backups/20270102-001934/`（改前的 `~/.claude.json` 与 settings）。

## 本机记录（换设备可能不同，勿照抄）

- 2026-12-22：本机 `~/.claude.json` 的 `mcpServers` 里已有 `playwright`（stdio，`npx @playwright/mcp@latest`）。
- 2027-01-02：GitHub MCP 已装本地 server 并按上文配置；之前的 remote `github` 条目
  （`https://api.githubcopilot.com/mcp/`）连接失败已移除。旧 `rtk` 1.4.0 与 `gh` 都在
  `~/.local/bin`。

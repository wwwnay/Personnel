# 工具与入口

只记录常用入口，具体用法交给对应 skill。

| 工具 | 入口 / 约定 |
|---|---|
| DSH | 桌面版 DeepSeek Harness；配置 `~/.dsh`；profile 在 `~/.dsh/profiles/<name>`。改插件 / preset / 设置前加载 `dsh-doc` skill。 |
| Claude Code | 全局指令 `~/.claude/CLAUDE.md`；用户 skills `~/.claude/skills`；设置在 `~/.claude/settings.json`。 |
| Codex CLI | 全局指令 `~/.codex/AGENTS.override.md`（优先于 `AGENTS.md`）；共享 skills `~/.agents/skills`。 |
| 共享 skills | `~/.agents/skills` 是 DSH 等共享的通用目录；本仓库 `skills/` 是长期来源。 |
| 飞书 / Lark | 任何飞书任务先加载 `feishu` skill（DSH 自带）；用 `lark-cli`，不装第二个、不 `lark-cli update`、不打印 token。 |
| 邮件 | 先加载 `agently-mail` skill，再用 `agently-cli`。 |
| 文档 | `.docx` → `docx`，`.xlsx` → `xlsx`，`.pptx` → `pptx`，`.pdf` → `pdf`；正式长文可先看 `doc-coauthoring`。 |
| 找 / 造 skill | 找 → `find-skills`；写 → `skill-creator`。 |
| 前端 / 测试 | 做 UI 先看 `frontend-design`；验网页用 `webapp-testing`（Playwright）。 |
| 调试 / 质量 | 有 bug 先 `systematic-debugging`；改代码用 `test-driven-development`；收尾用 `verification-before-completion`。 |
| MCP 服务 | 常用公开 MCP（playwright / context7 / github / exa / sequential-thinking …）与安装命令见 `core/mcp.md`。 |

## 本机备注（换设备可能不同，勿照抄）

- `lark-cli` 的绝对路径以当前 runtime context 给出的为准。本机是
  `~/.dsh/profiles/desktop/node_modules/@larksuite/cli/bin/lark-cli`。
- DSH 会话的默认工作目录不一定是本仓库；全局入口安装后，任何目录的 DSH 会话都会加载本档案。
- 不要长期保存 API key、token、端口；运行时再获取。

## 安装 / 检查

```bash
bash ~/Personnel/bin/install.sh --check      # 只检查
bash ~/Personnel/bin/install.sh              # 安装 / 修复链接
bash ~/Personnel/bin/install.sh --uninstall  # 撤销

python3 ~/Personnel/bin/personnel.py check   # manifest / skill / prompt 索引一致吗
```

新增内容用 `add-skill` / `add-prompt`，并在收尾时 `log`；完整协议见 `core/updating.md`。

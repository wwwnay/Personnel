# Personnel · 个人 AI 档案

> 新设备、新 agent 的第一站：克隆一次，就获得同一套工作习惯、授权边界、沟通方式和常用 skill。

> **你是 agent，用户只给了本仓库 URL？** 立刻读 [BOOTSTRAP.md](BOOTSTRAP.md) 并照做，
> 不要只做总结。有 shell 就自己克隆、建链接、写全局入口（步骤在 BOOTSTRAP.md 里）；
> 没有 shell 就直接读 `AGENTS.md`、`core/` 和 `skills/manifest.json`。

**版本**：v0.5（2026-12-29：加「资源总览」；工程工作流改用 pstack）
**入口**：[AGENTS.md](AGENTS.md) · Claude Code 读 [CLAUDE.md](CLAUDE.md)（同一份内容）

## 它解决什么

每换一台设备、每换一个 agent（Claude Code、Codex、DeepSeek Harness……），都要重新解释
“我一般怎么工作、什么可以直接做、我在意什么”。这个仓库把这些稳定信息集中起来，变成
一个可以版本管理、可以备份、复制一次就能接入的个人档案。

它不是聊天记录库，也不是提示词收藏夹。只收**长期有效**的东西：

| 目录 | 内容 |
|---|---|
| `core/` | 我是谁、怎么工作、边界在哪、怎么跟我说话、常用工具入口 |
| `prompts/` | 可直接粘贴的「开场 / 边界 / 收尾」提示词 |
| `skills/` | 精选的可移植 skill，克隆即用 |

不存：密钥、token、私人会话原文、一次性任务细节。

## 目录

```text
Personnel/
├── BOOTSTRAP.md               # 给 agent 的 URL 接入协议
├── AGENTS.md                  # 通用入口：任何 agent 先读这个
├── CLAUDE.md -> AGENTS.md     # Claude Code 的入口（同一份内容）
├── README.md
├── CHANGELOG.md               # 档案的长期变更记录
├── core/
│   ├── profile.md             # 背景与环境
│   ├── working-style.md       # 工作习惯（标注证据级别）
│   ├── boundaries.md          # 授权边界：最重要
│   ├── communication.md       # 沟通方式
│   ├── tools.md               # 常用工具与入口
│   ├── mcp.md                 # 常用公开 MCP 服务与安装命令
│   └── updating.md            # 回写协议：任务收尾怎么更新档案
├── prompts/
│   ├── README.md              # prompts 索引
│   ├── bootstrap.md           # 新 agent 开场提示词
│   ├── boundaries.md          # 关键边界提示词（可直接粘贴）
│   └── handoff.md             # 会话收尾回写档案
├── skills/
│   ├── personnel-profile/     # 让 agent 自动发现并加载本档案的 skill
│   ├── ...                    # 精选 skill
│   ├── manifest.json
│   └── README.md
```

## 资源总览（2026-12-29）

### 长期档案 · `core/`（7 个）

| 文件 | 作用 |
|---|---|
| [boundaries.md](core/boundaries.md) | 授权边界：哪些直接做、哪些必须先确认（最重要） |
| [working-style.md](core/working-style.md) | 工作习惯与偏好，每条标「已确认 / 观察 / 默认」 |
| [communication.md](core/communication.md) | 回复语言、格式、汇报方式 |
| [profile.md](core/profile.md) | 背景与稳定的环境事实 |
| [tools.md](core/tools.md) | 常用工具与入口（DSH / Claude Code / Codex / 飞书 / 邮件 …） |
| [mcp.md](core/mcp.md) | 常用公开 MCP 服务（playwright、context7、github、exa …）与安装命令 |
| [updating.md](core/updating.md) | 回写协议：任务收尾怎么更新这份档案 |

### 提示词 · `prompts/`（3 个）

| 文件 | 作用 |
|---|---|
| [bootstrap.md](prompts/bootstrap.md) | 新 agent / 新设备开场：让它先读档案 |
| [boundaries.md](prompts/boundaries.md) | 给单个会话贴的授权边界（可直接粘贴） |
| [handoff.md](prompts/handoff.md) | 会话收尾：让它把新习惯写回档案 |

### 随仓库分发的 skill · `skills/`（14 个）

索引在 [skills/manifest.json](skills/manifest.json)。命中就完整读 `skills/<name>/SKILL.md` 再动手。

| skill | 作用（何时用） | 分组 | 来源 |
|---|---|---|---|
| `personnel-profile` | 新会话入口：发现并加载本档案；判断某个动作要不要先确认 | profile | local |
| `docx` | 创建 / 读取 / 编辑 / 转换 Word `.docx` | docs | anthropics/skills |
| `xlsx` | 表格 `.xlsx` / `.xlsm` / `.csv` / `.tsv` | docs | anthropics/skills |
| `pptx` | PowerPoint `.pptx` 幻灯片 | docs | anthropics/skills |
| `pdf` | 读取 / 提取 / 合并 / 拆分 / 填写 / 生成 PDF | docs | anthropics/skills |
| `doc-coauthoring` | 合写提案、规格、决策文档等结构化长文 | docs | anthropics/skills |
| `find-skills` | 回答「有没有能做 X 的 skill / 怎么做到 X」 | meta | vercel-labs/skills |
| `skill-creator` | 新建 / 修改 / 评测 / 优化 skill | meta | anthropics/skills |
| `mcp-builder` | 设计和实现 MCP server（Python FastMCP 或 TypeScript） | meta | anthropics/skills |
| `design-md` | 设计 / 前端任务先问风格并给 3–5 个候选；内置 134 个 DESIGN.md（awesome-design-md） | design | VoltAgent/awesome-design-md |
| `frontend-design` | 做页面 / 组件 / 仪表盘等前端界面 | design | anthropics/skills |
| `webapp-testing` | 用 Playwright 驱动 / 验证本地 web app（截图、日志） | design | anthropics/skills |
| `agently-mail` | 通过 agently-cli 收发 / 搜索 / 读邮件、管附件 | automation | Tencent/AgentlyMail |
| `requirement-to-testpoints` | 从需求文档（PRD / 设计文档 / 用户故事）提取测试要点、用例、覆盖分析 | quality | skillhub (`user_827d1ddb`) |

### 平台能力 / 插件（不在仓库里，随环境提供）

| 资源 | 在哪 | 作用 |
|---|---|---|
| **pstack**（poteto / Lauren Tan，60 skill + 2 agent） | Claude Code 插件 `pstack@cursor-plugins`（源 github `cursor/plugins` 的 `harness/pstack/claude-code`），命令前缀 `pstack:`；60 个 skill 同时符号链接在 `~/.agents/skills/`（`~/.agents/docs` → 插件 docs），Pi / Codex / DSH 可读（依赖 subagent 的 `poteto-mode` / `swarm` / `arena` / `interrogate` 仅 Claude Code 完整支持） | 工程工作流。主入口 `pstack:poteto-mode`（读请求 → 选 playbook → 调其他 skill）。常用：`pstack:architect` 先设计类型/签名再写码、`pstack:tdd`、`pstack:swarm` 并行 fan-out、`pstack:arena` 多方案对撞、`pstack:interrogate` 对抗式多模型 review、`pstack:figure-it-out` 大型/无先例任务的审计式 playbook、`pstack:blast-radius` 改动影响面、`pstack:no-comments` `pstack:no-prose` `pstack:unslop` 去废话、`pstack:technical-writing`、`pstack:benchmark-checklist`、`pstack:show-me-your-work` 决策日志、`pstack:create-verification-skill` `pstack:maintain-verification-skill` 项目级验证 skill、`pstack:statechart` TLA+/Lean 检查、`pstack:recall` `pstack:ketchup` 回顾上下文、`pstack:how` `pstack:why` `pstack:teach` 讲解，以及 24 个 `pstack:principle-*` 原则（如 `principle-fix-root-causes`、`principle-prove-it-works`、`principle-type-system-discipline`）。`pstack:setup-pstack` 配置模型档位到 `~/.claude/rules/pstack-models.md` |
| **claude-bughunter**（85 skill + 16 命令） | Claude Code 插件 `claude-bughunter@elementalsouls`（源 github `elementalsouls/Claude-BugHunter`） | 漏洞赏金 / 外部红队：`hunt-*` 各类漏洞与框架打法、`recon` / `scope` / `validate` / `report`、企业身份与 VPN 攻击链等 |
| `feishu` | DSH 的 feishu 插件自带 | 飞书 / Lark 操作（用运行时给的 `lark-cli` 绝对路径） |
| `dsh-doc` | DSH 内置 | DSH 自身配置 / 插件 / preset / 工具 / 技能问题 |
| `office` | DSH 内置 | 通用 Office 文档创建 / 编辑 / 渲染 / 转换（Word、PPT、Excel、PDF） |
| 项目专用 skill | `~/.claude/skills/inspire-platform` → `D:/skill/inspire-platform` | 光语启智 / QZ Cloud 平台手册（不在本仓库） |

**2026-12-29 变更**：pstack 取代原 obra/superpowers 的 12 个 skill（brainstorming、writing-plans、
executing-plans、systematic-debugging、test-driven-development、verification-before-completion、
requesting-code-review、receiving-code-review、dispatching-parallel-agents、using-git-worktrees、
finishing-a-development-branch、using-superpowers）——它们已从仓库、manifest 与 `~/.claude/skills`、
`~/.agents/skills` 链接中移除；mattpocock-skills 插件同日禁用。详见 [skills/README.md](skills/README.md)。

## 30 秒接入

### 只把 GitHub URL 发给 agent（推荐）

把 **https://github.com/wwwnay/Personnel** 直接发给 agent 即可。仓库根的
[BOOTSTRAP.md](BOOTSTRAP.md) 就是给 agent 执行的协议：克隆 / 更新到 `~/Personnel`、
自己建符号链接和全局入口、读档案、验证，然后开始按它工作。没有 shell 的 agent 会退化为
直接读取档案与 skill。

### 接入时 agent 会做这些（没有安装脚本，直接动手）

| 位置 | 改动 |
|---|---|
| `~/.claude/CLAUDE.md` | 不存在 → 符号链接到 `AGENTS.md`；已存在 → 末尾追加托管块（`@` 导入 `AGENTS.md`） |
| `~/.dsh/AGENTS.md` | 不存在 → 符号链接到 `AGENTS.md` |
| `~/.codex/AGENTS.override.md`（没有则 `AGENTS.md`） | 不存在 → 符号链接到 `AGENTS.md` |
| `~/.agents/skills/<name>` | 给缺失的 skill 建符号链接（DSH 与其他共享 agent 会扫描） |
| `~/.claude/skills/<name>` | 给缺失的 skill 建符号链接（Claude Code 会扫描） |

- 动全局文件前先备份到 `~/.personnel-backups/<时间戳>/`。
- 只动 `<!-- personnel:start/end -->` 托管块和指向本仓库的符号链接；重复做是幂等的。
- 本机已有的同名 skill 目录不会被覆盖。

如果不支持全局配置（网页版 chat、别的机器），把 [prompts/bootstrap.md](prompts/bootstrap.md)
里的提示词贴到新会话即可。

## 怎么用

安装之后，正常开新会话就行。想明确确认 agent 读到了，或者换一个新 agent：

> 先读 `~/Personnel/AGENTS.md`，之后按我的个人档案工作。

需要让某个会话特别守边界时，贴 [prompts/boundaries.md](prompts/boundaries.md)。
会话结束想让它把新习惯写回来时，贴 [prompts/handoff.md](prompts/handoff.md)。

## 让它随使用更新

**读这份档案、并实际用它工作的 agent，在任务收尾要负责回写。** 规则在
[core/updating.md](core/updating.md)：每次任务结束做一遍 30 秒检查——用了 manifest 里
没有的新 skill？出现了可复用的新提示词？知道了更准的边界、习惯或工具入口？有就当场写回来；
没有就什么都不写。

写回就是直接改文件（仓库不带管理脚本）：

- 新 skill → 目录放进 `skills/<name>/`（含 `SKILL.md`），在 `skills/manifest.json` 加一条
  `name` / `path` / `group` / `useWhen` / `source`，并链接到 `~/.agents/skills/` 和
  `~/.claude/skills/`。
- 新提示词 → 写 `prompts/<slug>.md`，在 [prompts/README.md](prompts/README.md) 索引里加一行。
- 改完在 `CHANGELOG.md` 记一条，本地 `git commit -m "profile: ..."`；**不要自行 push**。

这条要求同时写在 [AGENTS.md](AGENTS.md)、[skills/personnel-profile/SKILL.md](skills/personnel-profile/SKILL.md)
和 [prompts/handoff.md](prompts/handoff.md) 里：无论 agent 是通过全局入口加载、
通过 skill 自动发现，还是收到手动的 handoff 提示词，都会被要求更新。

### 我想改什么，改哪里

| 想改的 | 文件 |
|---|---|
| 工作方式 / 协作偏好 | `core/working-style.md` |
| 什么能做、什么必须确认 | `core/boundaries.md` |
| 回复语言、格式、汇报方式 | `core/communication.md` |
| 常用工具和路径 | `core/tools.md` |
| 常用 MCP 服务 | `core/mcp.md` |
| 新增 / 删除 skill | `skills/<name>/SKILL.md` + `skills/manifest.json` |
| 新增提示词 | `prompts/<slug>.md` + `prompts/README.md` |
| 档案更新规则 | `core/updating.md` |
| 档案改了什么 | `CHANGELOG.md` |
| 一个新设备怎么装 | 本 README 的「30 秒接入」 |

改完自查：`skills/manifest.json` 与 `skills/` 目录一一对应、frontmatter `name` 一致；
`prompts/` 里的文件都在 `prompts/README.md` 里有链接；全局入口仍指向本仓库。
有稳定增量就按 [core/updating.md](core/updating.md) 本地提交（不 push）。

## 证据级别

`core/working-style.md` 里的每条内容都有标记：

- **[已确认]**：你明确说过或反复出现过的事实。
- **[观察]**：从本机历史 / 配置里看到的情况，只能说明“现在是这样”。
- **[默认]**：本档案给出的建议默认值，还没有经你确认。

这份档案从本机状态整理而来：请直接把不对的改成对的。**档案是给你用的，不是给 AI 看的教条。**

## 设计约定

1. **一个入口**：`AGENTS.md` 是通用入口，`CLAUDE.md` 指向同一份内容，避免多处维护。
2. **能从任何目录生效**：通过全局入口安装，而不是依赖打开本仓库。
3. **权限分级而不是逐事确认**：可逆的自己判断；不可逆 / 对外 / 花钱 / 动系统才确认。
4. **能力跟着档案走**：skill 是普通文件夹，随仓库复制，并链接进各 agent 的标准目录。
5. **可回滚**：托管块、符号链接、备份目录；不覆盖已有 skill。
6. **不锁定 agent**：只用通用的 AGENTS.md / SKILL.md 约定，Claude、Codex、DSH 都能读。
7. **会自我更新**：「回写」写进 AGENTS.md 的必做收尾；新 skill / 提示词 / 变化直接改文件并记录。
8. **URL 自举**：[BOOTSTRAP.md](BOOTSTRAP.md) 让“只发一个 GitHub URL”就能完成接入（agent 自己克隆、建链接）。

## 待确认

- 这份档案目前主要来自本机状态推断；`core/working-style.md` 的「默认」部分请过一遍。
- 你实际最常用的 skill 清单是哪些？现在是按“通用、跨项目”选的，不代表真实用量。
- 是否愿意把本仓库公开？目前 remote 已指向 `wwwnay/Personnel`，内容里没有密钥，但会含个人工作偏好。

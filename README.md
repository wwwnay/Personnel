# Personnel · 个人 AI 档案

> 新设备、新 agent 的第一站：克隆一次，就获得同一套工作习惯、授权边界、沟通方式和常用 skill。

**版本**：v0.1（2026-12-22 初稿，从本机现有配置与使用记录整理）
**入口**：[AGENTS.md](AGENTS.md) · Claude Code 读 [CLAUDE.md](CLAUDE.md)（同一份内容）

## 它解决什么

每换一台设备、每换一个 agent（Claude Code、Codex、DeepSeek Harness……），都要重新解释
“我一般怎么工作、什么可以直接做、我在意什么”。这个仓库把这些稳定信息集中起来，变成
一个可以版本管理、可以备份、可以一键安装的个人档案。

它不是聊天记录库，也不是提示词收藏夹。只收**长期有效**的东西：

| 目录 | 内容 |
|---|---|
| `core/` | 我是谁、怎么工作、边界在哪、怎么跟我说话、常用工具入口 |
| `prompts/` | 可直接粘贴的「开场 / 边界 / 收尾」提示词 |
| `skills/` | 精选的可移植 skill，克隆即用 |
| `bin/` | 把档案接到 DSH、Claude Code、Codex 的安装脚本 |

不存：密钥、token、私人会话原文、一次性任务细节。

## 目录

```text
Personnel/
├── AGENTS.md                  # 通用入口：任何 agent 先读这个
├── CLAUDE.md -> AGENTS.md     # Claude Code 的入口（同一份内容）
├── README.md
├── core/
│   ├── profile.md             # 背景与环境
│   ├── working-style.md       # 工作习惯（标注证据级别）
│   ├── boundaries.md          # 授权边界：最重要
│   ├── communication.md       # 沟通方式
│   └── tools.md               # 常用工具与入口
├── prompts/
│   ├── bootstrap.md           # 新 agent 开场提示词
│   ├── boundaries.md          # 关键边界提示词（可直接粘贴）
│   └── handoff.md             # 会话收尾回写档案
├── skills/
│   ├── personnel-profile/     # 让 agent 自动发现并加载本档案的 skill
│   ├── ...                    # 精选 skill
│   ├── manifest.json
│   └── README.md
└── bin/
    ├── install.sh
    └── install.py
```

## 30 秒接入

```bash
git clone git@github.com:wwwnay/Personnel.git ~/Personnel
cd ~/Personnel
bash bin/install.sh --check   # 只检查，不改任何文件
bash bin/install.sh           # 写入全局入口 + 链接 skills
```

`install.sh` 做两类事：

| 位置 | 改动 |
|---|---|
| `~/.dsh/AGENTS.md` | 不存在 → 符号链接到本仓库 `AGENTS.md`；已存在 → 追加托管块 |
| `~/.claude/CLAUDE.md` | 不存在 → 符号链接；已存在 → 追加托管块（`@` 导入 `AGENTS.md`） |
| `~/.codex/AGENTS.override.md`（没有则 `AGENTS.md`） | 不存在 → 符号链接；已存在 → 追加托管块，要求先读 `AGENTS.md` |
| `~/.agents/skills/<name>` | 给缺失的 skill 建符号链接（DSH 与其他共享 agent 会扫描） |
| `~/.claude/skills/<name>` | 给缺失的 skill 建符号链接（Claude Code 会扫描） |

- 修改前会备份到 `~/.personnel-backups/<timestamp>/`。
- 只动 `<!-- personnel:start/end -->` 托管块和本脚本建的符号链接；重复执行是幂等的。
- 本机已有的同名 skill 目录不会被覆盖。
- `bash bin/install.sh --uninstall` 撤销本脚本加的东西。

如果不支持全局配置（网页版 chat、别的机器），把 [prompts/bootstrap.md](prompts/bootstrap.md)
里的提示词贴到新会话即可。

## 怎么用

安装之后，正常开新会话就行。想明确确认 agent 读到了，或者换一个新 agent：

> 先读 `~/Personnel/AGENTS.md`，之后按我的个人档案工作。

需要让某个会话特别守边界时，贴 [prompts/boundaries.md](prompts/boundaries.md)。
会话结束想让它把新习惯写回来时，贴 [prompts/handoff.md](prompts/handoff.md)。

### 我想改什么，改哪里

| 想改的 | 文件 |
|---|---|
| 工作方式 / 协作偏好 | `core/working-style.md` |
| 什么能做、什么必须确认 | `core/boundaries.md` |
| 回复语言、格式、汇报方式 | `core/communication.md` |
| 常用工具和路径 | `core/tools.md` |
| 新增 / 删除 skill | `skills/<name>/SKILL.md` + `skills/manifest.json` |
| 一个新设备怎么装 | 本 README 的「30 秒接入」 |

改完运行 `bash bin/install.sh --check`，确认全局入口仍指向本仓库；再决定是否提交。

## 证据级别

`core/working-style.md` 里的每条内容都有标记：

- **[已确认]**：你明确说过或反复出现过的事实。
- **[观察]**：从本机历史 / 配置里看到的情况，只能说明“现在是这样”。
- **[默认]**：本档案给出的建议默认值，还没有经你确认。

这份 v0.1 是初稿：请直接把不对的改成对的。**档案是给你用的，不是给 AI 看的教条。**

## 设计约定

1. **一个入口**：`AGENTS.md` 是通用入口，`CLAUDE.md` 指向同一份内容，避免多处维护。
2. **能从任何目录生效**：通过全局入口安装，而不是依赖打开本仓库。
3. **权限分级而不是逐事确认**：可逆的自己判断；不可逆 / 对外 / 花钱 / 动系统才确认。
4. **能力跟着档案走**：skill 是普通文件夹，随仓库复制，并链接进各 agent 的标准目录。
5. **可回滚**：托管块、符号链接、备份目录；不覆盖已有 skill。
6. **不锁定 agent**：只用通用的 AGENTS.md / SKILL.md 约定，Claude、Codex、DSH 都能读。

## 待确认（v0.1）

- 这份档案目前主要来自本机状态推断；`core/working-style.md` 的「默认」部分请过一遍。
- 你实际最常用的 skill 清单是哪些？现在是按“通用、跨项目”选的，不代表真实用量。
- 是否愿意把本仓库公开？目前 remote 已指向 `wwwnay/Personnel`，内容里没有密钥，但会含个人工作偏好。

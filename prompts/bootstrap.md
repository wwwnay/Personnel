# 开场提示词（新 agent / 新设备）

> **最省事：只把仓库 URL 发给 agent** —— <https://github.com/wwwnay/Personnel>。
> 它会读 `BOOTSTRAP.md`，自动克隆、安装、读档案。

## 最短版（一行）

> 先读 `~/Personnel/AGENTS.md`，之后按我的个人档案工作。

## 完整版（推荐复制到新会话）

> 你是我的 coding agent。开始前请先读取我的个人 AI 档案：
> `~/Personnel/AGENTS.md`
> 再按它的指引读 `core/working-style.md`、`core/boundaries.md`、`core/communication.md`
> 和 `skills/manifest.json`。
> 之后所有工作都按这份档案的偏好与边界进行；与本会话直接指令冲突时，以直接指令为准。
> 如果 `~/Personnel` 不存在，先告诉我，不要猜路径。

## 新设备顺序

1. 把仓库 URL 发给 agent —— 它会按 `BOOTSTRAP.md` 克隆到 `~/Personnel` 并自己完成接入
   （建符号链接、写全局入口）。
2. 或者自己在 shell 里 `git clone https://github.com/wwwnay/Personnel.git ~/Personnel`，
   再把上面的完整版提示词发给 agent。
3. 开新会话，粘贴上面最短版，确认它能读到。

> 全局安装后，DSH / Claude Code / Codex 不需要每次粘贴。

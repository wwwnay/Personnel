# prompts 索引

可直接读取 / 复制粘贴的提示词。每个文件开头写明何时使用。

| 文件 | 什么时候用 |
|---|---|
| [bootstrap.md](bootstrap.md) | 新 agent / 新设备开始工作前，让它先读档案 |
| [boundaries.md](boundaries.md) | 只想让某一个会话按授权边界行事时 |
| [handoff.md](handoff.md) | 会话收尾，让它把新的长期信息写回档案 |

## 新增提示词

新建 `prompts/<slug>.md`（kebab-case）：开头 `# 标题`，接着 `> 何时用：…` 和 `> 添加：日期`，
再写正文；然后在上面「什么时候用」表里加一行链接。

只收可复用、不含隐私的提示词；一次性的就留在会话里。


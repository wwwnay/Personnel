# prompts 索引

可直接读取 / 复制粘贴的提示词。每个文件开头写明何时使用。

| 文件 | 什么时候用 |
|---|---|
| [bootstrap.md](bootstrap.md) | 新 agent / 新设备开始工作前，让它先读档案 |
| [boundaries.md](boundaries.md) | 只想让某一个会话按授权边界行事时 |
| [handoff.md](handoff.md) | 会话收尾，让它把新的长期信息写回档案 |

## 新增提示词

<!-- prompt-index:start -->
<!-- prompt-index:end -->

加新提示词：

```bash
python3 bin/personnel.py add-prompt <slug> --title "标题" --use-when "什么时候用" <<'EOF'
正文……
EOF
```

只收可复用、不含隐私的提示词；一次性的就留在会话里。


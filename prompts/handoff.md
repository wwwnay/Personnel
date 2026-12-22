# 可粘贴提示词：会话收尾 / 回写档案

> 会话结束、或我让你「更新我的档案」时粘贴。

---

请回顾本次会话，只检查有没有**长期有效**的新信息：

- 我有没有明确表达新的长期偏好、沟通方式、授权边界？
- 有没有值得复用的新流程，应该写成 skill？
- 有没有纠正 `~/Personnel` 里已经过时的内容？

如果有：

1. 按 `~/Personnel/core/updating.md` 回写：
   - 新 skill → `python3 bin/personnel.py add-skill <name> --use-when "..."`
   - 新提示词 → `python3 bin/personnel.py add-prompt <slug> --title "..." --use-when "..."`
   - 其他 → 直接改 `~/Personnel/core/*.md` 或 `prompts/`；
2. 新事实标注 [确认] / [观察] 和日期；
3. `bash bin/install.sh --check` 和 `python3 bin/personnel.py check`；
4. `python3 bin/personnel.py log "..."`，然后本地
   `git commit -m "profile: ..."`，不要 push；
5. 不写密钥、token、私人会话原文，也不写一次性任务细节；
6. 最后用 3 行以内给出「改了什么 / 为什么」。

如果没有，就不要改任何文件，直接说「没有需要回写的稳定信息」。

---

## 日常维护（自己做）

- 每 1-2 个月看一遍：还有效吗？有没有互相矛盾？
- 只改本仓库；改完 `bash bin/install.sh --check` 和 `python3 bin/personnel.py check`。
- 提交前先 `git diff`，确认没有带进秘密或只属于某台机器的路径。

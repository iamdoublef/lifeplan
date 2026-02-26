# CLAUDE.md

## 项目规则（Claude Code）

本仓库遵循 Index-First 规范（已在 user 级别全局生效，见 `~/.claude/rules/common/index-first.md`）。

硬规则：
- 研究资料必须放在 `research/<project>/...`（临时兜底：`research/<project>/_inbox/`）。
- 保存阶段节点时，必须更新 `research/<project>/INDEX.md`：一行摘要 + 至少一个指针。
- 回忆/复盘/总结时，必须沿指针读取源文件（优先 `git:<commit>:<path>`），禁止猜测与编造。
- **证据驱动，保持中立**：研究报告中，没有数据支撑的结论不能写入。估算值必须标注⚠️。禁止使用"显然""毫无疑问"等绝对化措辞。数据不足时写明"数据不足，暂无法得出结论"，不勉强给出判断。

自然语言触发：
- 用户说"保存阶段节点"（或类似表达）时，按 Index-First 规范的"阶段保存"流程执行。
- 用户说"检查合规/目录是不是乱了"（或类似表达）时，按 Index-First 规范的"合规检查"流程执行。

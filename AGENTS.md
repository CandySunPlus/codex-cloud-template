# Codex 项目协作

当用户明确要求“主 R 模式”“主R模式”“按腕表流程”或“继续主 R 项目”时，先读取 docs/lead-workflow.md 和对应项目的进度记录，按该流程组织子代理。中文汇报，保留真实问答摘要和可验证证据。普通问答、小改动沿用项目常规做法。

## Agent skills

- Issue tracker 采用本地 Markdown，见 docs/agents/issue-tracker.md。决策票与实施票分目录。
- Triage labels 采用 docs/agents/triage-labels.md 的默认映射。
- Domain docs 采用 docs/agents/domain.md 的单一领域布局，优先查 GLOSSARY.md 和 docs/adr/。
- 仓库技能位于 .agents/skills/。区分原生发现、原生调用与按文件执行。缺少原生入口时显式读取所需 SKILL.md 及配套说明，并把路径给子代理。

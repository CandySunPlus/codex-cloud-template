# 项目协作

- 用户要求主 R 模式或继续主 R 项目时，由主 R 在派工前按 [调度流程](docs/lead-workflow.md) 检查初始化。新仓库首次使用 Matt 工程技能前，主 R 亲自执行 `setup-matt-pocock-skills`。
- 需要 Matt Skills 时优先用当前会话的原生入口。缺少入口时读取 `.agents/skills/<name>/SKILL.md` 和它引用的相关文件，报告为按文件执行。缺文件时按 [安装指南](START-HERE.md) 排查。
- 新项目首次实现功能时，若 README.md 含 `project-readme-starter`，保留用户内容，填入项目名、用途及验证过的启动和测试步骤，删除标记。

# Codex Cloud 主 R 工作流

主 R 统筹决策、分工和验收，子代理按依赖关系并行开发。仓库内置 39 个固定版本的 Matt Pocock Skills，默认使用本地 Markdown 跟踪决策和工单。

## 开始使用

1. 点击 **Use this template → Create a new repository** 创建项目副本。如果没有模板按钮，也可以下载 ZIP，按 [接入指南](START-HERE.md) 导入。
2. 在 Codex Cloud 中选择新项目仓库和包含这些文件的分支。
3. 将下面的目标替换成自己的项目，发给 Codex。

> 主 R 模式。目标是【填写项目目标】。请委派子代理按 Wayfinder → to-spec → to-tickets → implement-spec 执行，向我同步真实的关键问答和决策。安排无阻塞工单并行开发，完成独立审查、修复和集成验收，交付可复现的成果。使用本地工单，未经授权不要推送或对外发布。

模拟项目可以补充“你可以作为模拟产品负责人代答可逆的产品问题，并标注代答内容”。

## 验证与恢复

运行 `python3 docs/check-kit.py` 检查文件完整性。另行检查当前会话的原生技能清单。原生入口不可用时，可让代理直接阅读仓库中的技能说明。多代理执行取决于当前会话的工具支持。

跨会话续做前，把实现、工单与[恢复记录](docs/status-template.md)保存在下一次任务能读取的分支或交接包里。公开仓库的提交对所有人可见，请勿提交凭据和私密项目资料。

## 导航

- [主 R 入口](AGENTS.md) · [调度与交付规程](docs/lead-workflow.md)
- [技能目录](.agents/skills/) · [锁定版本](skills-lock.json)
- [本地工单](docs/agents/issue-tracker.md) · [领域文档](docs/agents/domain.md)

第三方技能来自 [Matt Pocock Skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b)，遵循 [MIT 许可](third-party/matt-skills-LICENSE.txt)。

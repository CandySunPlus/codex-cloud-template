# Codex Cloud 主 R 工作流

## 一次接入

新仓库可直接把本包解压到根目录，保留隐藏的 .agents 文件夹。在已有项目中，先对比同名文件，将 AGENTS.md 中的触发规则合并进去，保留原有指令和项目工单约定，技能及 lockfile 按名称合并。不要覆盖已有修改。检查已有 AGENTS.override.md 或子目录指令是否影响启动。运行 python3 docs/check-kit.py 仅检查文件存在性。确认文件纳入 Git 并进入云端任务实际使用的分支。新建 Codex Cloud 任务时选中该仓库和分支。运行环境不需要单独安装本包的技能，业务项目依赖仍按项目要求配置。

没有绑定仓库时，把 ZIP 附到新会话，要求先解压到可写空子目录，再显式读取 AGENTS.md 和 docs/lead-workflow.md。只切换 shell 目录未必刷新会话技能清单。若想延续旧项目，请使用已包含工作进度的项目快照，空模板只带方法。

## 首次只读检查

请检查项目根的 AGENTS.md 和 docs/lead-workflow.md，运行 python3 docs/check-kit.py，列出当前会话是否原生发现 wayfinder、to-spec、to-tickets、implement-spec，区分文件存在和原生发现。只做检查，不改文件。

## 启动新项目（替换方括号）

主 R 模式。目标是[项目目标]。请你担任主 R，委派子代理按 Wayfinder → to-spec → to-tickets → implement-spec 推进到验收交付。可自行决定可逆的实现细节，向我同步实际关键问答和决策。使用本地 Markdown 工单。不要推送或对外发布。

如果是模拟项目，可追加“你可以作为模拟产品负责人代答产品问题，并标注代答内容”。

## 恢复旧项目

继续主 R 项目 [slug]。先读取 .scratch/[slug]/status.md、决策地图和工单，核对 Git 与实际文件，简述恢复点，再从未完成的无阻塞票继续。不要重做已验证的工作。

## 来源与范围

主 R 工作流程为本次项目协作经验整理。随包技能来自 [Matt Pocock Skills](https://github.com/mattpocock/skills)，具体提交见 [skills-lock.json](skills-lock.json)，许可见 third-party/matt-skills-LICENSE.txt。附带脚本仅供审阅，解压不会执行。该模板不含任何过去项目源码，也不更改用户账号设置。文档见 https://developers.openai.com/codex/guides/agents-md/ 与 https://developers.openai.com/codex/skills/ 。

## 模板与项目

[从模板创建新仓库](https://github.com/CandySunPlus/codex-cloud-template/generate)，再在 Codex Cloud 选择新仓库和分支。首次开发时用实际项目信息填写根 README。工作流见 [主 R 调度指南](docs/lead-workflow.md)，交接见 [进度记录](docs/status-template.md)。

## 更新 Matt Skills

模板和由它生成的新仓库各自运行 GitHub Actions 的 **Refresh Matt Skills**。每天 UTC 02:23 检查上游默认分支，也可在 Actions 页面选择默认分支并点 Run workflow。需要启用 Actions。公开仓库连续 60 天没有活动时 GitHub 可能停用定时任务。

发现技能变化后，工作流会推送到独立的 matt-skills/提交号 分支并尝试创建 PR。若 GitHub 限制 Actions 创建 PR，打开运行摘要里的比较链接自行创建。审阅新增指令、脚本及锁文件后合并才会生效。多个待处理版本只需审阅最新分支，旧 PR 可关闭。模板更新不会回填已有项目。

本地也可在干净的项目根目录运行以下命令，需要 Python 3.10+、Git 和网络。脚本只复制文件，不执行上游脚本。遇到本地定制、同名冲突、删除或许可变更会停止，需人工核对。请把自己的技能放在独立目录名下。

```sh
python3 docs/refresh-skills.py
python3 docs/check-kit.py
git status --short
```

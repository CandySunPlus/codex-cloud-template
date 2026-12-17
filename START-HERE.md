# 配置 Codex Cloud

在使用模板创建的**项目仓库**中配置一次。打开 [Codex 环境](https://chatgpt.com/codex/settings/environments)，选择对应环境，将下面的命令分别加入 **Setup script** 和 **Maintenance script**。保留已有配置，确保执行目录是仓库根目录。

```sh
python3 scripts/install-skills.py && python3 docs/check-kit.py
```

[首次检出执行 Setup，缓存恢复检出后执行 Maintenance](https://developers.openai.com/codex/cloud/environments/)。GitHub 模板只复制文件，环境设置需要单独保存。仅克隆仓库不会自动执行仓库代码。

## 安装和排查

- 需要 Python 3.10+、Git、Node.js 22+、npx、可写的项目 `.agents/` 和到 GitHub、npm 的网络。安装前确认信任 [上游技能](https://github.com/mattpocock/skills)。自动跟随上游意味着技能指令可能变化。
- 每次检查上游默认分支 HEAD。版本相同且文件校验通过时跳过安装。否则用固定版本的 skills CLI 在临时目录安装全部最新技能，仅启用 Codex。校验提交一致且必需技能齐全后，更新 `.agents/skills/` 与 `.agents/matt-skills.json`。两者均为本地生成物。项目自有技能请另行纳入版本控制。
- 安装失败时查看报错。网络失败保留已有文件，本地修改或同名冲突需先备份并处理后重试。离线检查用 `python3 docs/check-kit.py`。它只验证本地完整性。请在新会话核对原生技能清单，运行中安装未必热加载。
- 已从旧模板生成的项目需要单独迁移。先备份自定义技能，移除旧版定时工作流和 Git 中跟踪的 Matt 技能快照，再引入新版脚本、忽略规则及文档。

## 本地 Git

在可信仓库首次克隆后，从根目录运行上面的安装命令。需要随拉取更新时，先用 `git config --get core.hooksPath` 并检查 `.git/hooks/`。如果已有钩子，将安装命令合并到现有流程。没有自定义钩子时可启用本仓库的钩子。

```sh
git config --local core.hooksPath .githooks
```

合并或快进后执行 post-merge，变基重写提交后执行 post-rewrite。钩子失败不会撤销拉取。没有新提交时 Git 可能跳过钩子，需要强制检查时直接运行安装命令。用 `git config --local --unset core.hooksPath` 撤销上述设置。

## 首次使用工程技能

环境脚本只安装和校验技能。首次使用时，主 R 会运行 `setup-matt-pocock-skills`，与你确认工单系统、适用的分诊标签和领域文档布局。确认草稿后，主 R 才会创建 `docs/agents/` 并更新仓库指令。把这两项一起保存在后续会话使用的分支或交接包中，后续会话和子代理即可复用。

## 开始或继续

- 新建任务时发送「主 R 模式。目标是【项目目标】。请委派子代理执行 Wayfinder → to-spec → to-tickets → implement-spec，同步关键问答，完成审查与验收。」
- 续做时发送「继续主 R 项目【跟踪 Issue 链接、工单标识或本地恢复记录路径】」。使用 GitHub Issues 时，提供记录项目进度的 Issue 链接。使用本地 Markdown 时，将恢复记录和代码一起交接。

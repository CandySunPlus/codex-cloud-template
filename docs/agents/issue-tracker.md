# 本地 Markdown 工单

发布和查询都在 `.scratch/` 内完成。按路径或标题引用工单，评论追加在 `## Comments`。每张票单独保存，从 01 起编号。

## 实施

- 规格写入 `<slug>/spec.md`，实施票写入 `<slug>/issues/NN-title.md`。每票链接故事，列出验收条件与依赖。
- 分诊用 [状态映射](triage-labels.md)。仅认领依赖已解决的 `ready-for-agent` 票。认领时写入 `Status: claimed` 和负责人，验收后附证据并改为 `Status: resolved`。

## Wayfinding operations

- 地图写入 `<slug>-decisions/map.md`，含 Destination、Notes、Decisions so far 和 Fog。决策票放在地图同级的 `issues/NN-title.md`。
- 每票写出问题，标明 `Type:`（research、prototype、grilling 或 task）、`Status: open` 和 `Blocked by:`（逗号分隔的前置票号，无依赖时留空）。
- 按编号选第一张依赖均已 resolved 的 open 票。先保存 `Status: claimed` 和负责人，再开始工作。
- 在 `## Answer` 下记录答案及来源，改为 `Status: resolved`。在地图的 `## Decisions so far` 下添加一句摘要和以票名为文字的链接。

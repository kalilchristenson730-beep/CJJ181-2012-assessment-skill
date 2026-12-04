---
name: cjj181-defect-grading
description: Use when reviewing individual CCTV sewer defects against CJJ 181-2012, especially tree roots (SG) and obstacles (ZW), or when a cloud model needs reproducible grades from measured cross-section loss.
---

# CJJ 181 排水管道缺陷辅助分级

用于单个 CCTV 缺陷的辅助分级。首版覆盖表 8.2.4 的树根 SG 和障碍物 ZW。

1. 保留原始视频或帧引用、管段号、里程及模型候选。确认缺陷代码后，从经人工复核的测量记录取过水断面损失百分数和测量引用。检测框、置信度和图像占比只能协助定位证据，禁止代填断面损失。
2. 按 [输入输出契约](references/contract.md) 准备单条 JSON，运行 `python scripts/grade.py <input.json>`（替换占位符，传入文件参数）。让云端大模型引用程序结果、说明依据及下一步复核内容。阈值、等级和分值以程序结果为准。
3. 保存输入、程序结果、规则版本、条款与复核意见。对于 `needs_review`，列出要补录的证据；对于 `invalid_input`，修正输入；对于 `unsupported`，转人工查阅标准。不得自行补值或出具正式评估结论。

规则源为 [CJJ 181-2012 发布公告](https://www.mohurd.gov.cn/gongkai/zc/wjk/art/2012/art_17339_211724.html) 所列标准的表 8.2.4。变更 [规则数据](references/rules.json) 时同步更新版本，并重跑边界测试。验收时逐一核对两类在 15%、25%、50% 及各阈值上方的等级，同级分值差异、证据缺失和非法输入均须覆盖。

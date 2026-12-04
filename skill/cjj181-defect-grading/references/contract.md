# 输入输出契约

输入为一个 UTF-8 JSON 对象。三项输入分别是已确认缺陷类型 `defect_code`（`SG` 或 `ZW`）、复核后的过水断面损失 `section_loss_pct`（十进制字符串，单位 %），以及 `evidence`（`kind` 为 `reviewed_measurement`，`ref` 为可回溯的非空测量标识）。例如 `"25"` 代表 25%。缺失测量使用 `null`。引入上下游标识时，将原始 `event_id`、管段、里程和录像引用保留在巡检事件中。

引擎返回 `status`、`reason` 和 `rule_version`。当 `status` 为 `suggested` 时，另有 `standard_ref`、`defect_code`、`section_loss_pct`、`evidence_ref`、整数 `grade` 与十进制字符串 `score`。其余结果没有等级与分值。其中 `0%` 归为待复核，用于防止把零值占位误作已确认缺陷的有效测量。这是本项目的输入约定。超过 100%、负数和格式异常为非法输入。

云端应先鉴别测量来源，再调用引擎。引擎只检查输入契约，无权验证引用真实存在。向模型传递原始输入和结构化结果，以便解释和复核。单点等级与分值的接口独立于后续的管段评估。

# CJJ 181 缺陷辅助分级与巡检演示

首版用 CJJ 181-2012 表 8.2.4 处理树根 SG 和障碍物 ZW。规则引擎计算等级与分值，云端模型通过结构化结果解释依据并提示复核。示例数据为合成数据。

在本仓库根目录运行，Python 3.10 或更高版本即可，使用标准库。

```text
python cjj181-defect-grading/scripts/grade.py examples/tree-root.json
python -B -m unittest discover -s tests
```

示例在 25% 边界返回 2 级、2 分。将 `section_loss_pct` 改成 `null` 可复现待复核流程。把 `cjj181-defect-grading` 整个文件夹放进支持 Agent Skills 的客户端技能目录即可使用。

现场演示步骤见 [巡检运行说明](demo.md)。

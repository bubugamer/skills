# PRD 深度评审

2026-12-05。用户比较现有工程审查和产品需求评审后，明确要求安装 prd-review 并更新个人技能仓库。本次仅批准该项。

## 收录范围

归入 productivity。评审对象是已有需求及其业务规则，纯文本可以独立阅读。工程方案与代码变更分别交给 plan-eng-review 和 review。未纳入其他候选。

[固定上游版本](https://github.com/yihannangua/prd-review-skill/tree/2968f7dac1a741ade8574efd0deb4db539dfad99/prd-review)由 yihannangua 以 MIT 许可发布。保留英文方法和全部七份参考文档，追加中文回复要求。将原有中文展示信息映射到 Codex 配置，默认提示词使用明确的技能名。详见[来源记录](../../skills/productivity/prd-review/ORIGIN.json)和[使用页](../productivity/prd-review.md)。

## 验证范围

[五个场景](../../skills/productivity/prd-review/evals/evals.json)分别覆盖规则冲突、重复提交、附件缺失、只翻译和已实施代码审查。实际检查另见[验证记录](verification.md)。尚未对真实业务 PRD 做效果评测。

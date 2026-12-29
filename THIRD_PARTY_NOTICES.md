# 来源与许可

目录与文档维护方法参考 [Matt Pocock skills](https://github.com/mattpocock/skills)，研究快照为 49dd158d1076134a641b33efb035946536778336。

经用户确认纳入的 teach，以及原有 wait-what 的公开改写保留 Matt 原 MIT 许可，各自目录有 LICENSE.txt 与 ORIGIN.json。domain-modeling、diagnosing-bugs 当前只在上游候选审查文档记录链接，未经用户逐项确认不收录实现。分类和治理文档为本体系的适配，不冒称原作者的发布版。

个人本地定制仅记录当前来源，初始作者未独立核验；此仓库没有给全部内容统一重设许可。外部依赖不复制实现，使用时遵守上游许可。公开可见不等于许可统一为 MIT。

deep-research 的方法参考 [199-biotechnologies/claude-deep-research-skill](https://github.com/199-biotechnologies/claude-deep-research-skill)。经用户确认，本仓库为 Codex 重新编写入口、三篇参考、记录工具与测试，未复制上游脚本、模板或正文段落；该目录记录为有明确方法出处的 local-customization，不声明为上游发行版，不改变本仓库其余内容的许可。上游 README 声明 MIT；本轮未从上游复制实现或重设全库许可。

ui-ux-pro-max 的资料与检索引擎来自 [NextLevelBuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)，继续作为外部运行依赖。本仓库保留用户累积的个人规则，独立编写 Codex 入口、参考说明、搜索与保存适配及测试；不复制上游引擎或 CSV 数据，不声明为上游原版。原技能指纹及实际测试过的引擎指纹保存在 ORIGIN.json。

skill-creator 的创建及评测方法参考 [Anthropic skills](https://github.com/anthropics/skills/tree/main/skills/skill-creator) 和本地 Codex 改写。按用户最终决定保留创建、维护、评测的一体入口；本仓库独立重写入口、四篇参考、评测工具与测试，不复制系统内置技能、旧上游脚本、打包器或嵌套下载技能包。该目录为有方法出处的 local-customization，不声明为 Anthropic 发行版，不改变其他内容的许可。

2026-10-21 用户确认纳入 Matt 的 writing-fragments、writing-shape、writing-beats、writing-for-agents，采用已讨论的 49dd158d1076134a641b33efb035946536778336 快照。四项目录均保留原作者 MIT 许可（LICENSE.txt）及入口指纹；英文 description 与正文原样保留，末尾追加中文回复要求，调用字段映射为 Codex 设置。writing-for-agents 的配套 SKILL-MECHANICS.md 仅修改调用机制与路由段以对应 Codex；原文和改后指纹均记录在 ORIGIN.json。不声明为上游原版或改写其余内容的许可。

2026-10-29 用户确认纳入并安装 Matt 的 grilling，采用本次讨论的 59db609eb1e18aaf59b63284d0e52255aff0c63c 固定提交。目录保留 MIT、原作者版权、原文与适配指纹；英文 description 与访谈方法保留，仅改代理授权一句并追加 Reply in Chinese.，不是未经修改的上游发行版。未一并复制其他入口。

2026-11-02 用户确认安装 [garrytan/gstack plan-eng-review](https://github.com/garrytan/gstack/tree/1a22ae96520b99d3119ce9d3e5c76b43e60ccc3c/plan-eng-review)，固定版本 1.92.68。个人仓库保留 MIT（Copyright 2026 Garry Tan）、ORIGIN.json 及上游 NOTICE 来源资料；完整上游 Codex 生成内容、共享工具及依赖许可在外部运行目录维护。本仓库仅提供个人集合加载和运行环境适配，不声称为未经修改的上游发行版，不复制发布其他 gstack 技能。

2026-11-04 用户确认接入 [Matt Pocock 的 handoff](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/productivity/handoff)。保留 MIT、原作者版权及英文交接流程。调用设置映射到 Codex，技能选择表述适配接收方所在环境，末尾追加 Reply in Chinese.。

2026-11-25 用户批准接入 [garrytan/gstack review](https://github.com/garrytan/gstack/tree/719b1f59f03e8490abc2c7f727128c96c3ed4fe6/review)，固定版本 1.103.3.0。保留 MIT（Copyright 2026 Garry Tan）、原入口与运行文档指纹；完整 Codex 英文审查、QA 参考、脚本及依赖许可在私有固定运行目录。个人入口适配 report-only、中文回复、显式基线与完整计划覆盖，并复用既有 launcher；不声称未经修改的上游发行版，不发布其他 gstack 技能。

2026-11-29 用户批准引入 [Superpowers subagent-driven-development](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development)。固定版本 7.0.2，保留作者 Jesse Vincent 的 MIT 许可。完整英文流程与配套文件保存在私有上游 checkout，公共仓库提供 Codex 入口和适配。

make-deck 为本仓库独立编写。方法参考 Matt Pocock 的 grilling、Polished Presentations、PPT Master 和 Frontend Slides，制作时直接使用当前环境提供的 Presentations。逐项取舍及固定版本见[来源记录](skills/productivity/make-deck/ORIGIN.json)。

[prd-review](https://github.com/yihannangua/prd-review-skill/tree/2968f7dac1a741ade8574efd0deb4db539dfad99/prd-review) 由 yihannangua 发布，Copyright (c) 2026 yihannangua。保留[MIT 许可](skills/productivity/prd-review/LICENSE.txt)、英文评审流程和七份参考文档。中文回复和 Codex 配置调整见[来源记录](skills/productivity/prd-review/ORIGIN.json)。

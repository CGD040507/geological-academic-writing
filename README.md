# GRAWS v1.5

这是面向地质资源与地质工程学科的可移植科研写作 Skill 指令包，不是独立执行程序，也未安装到当前账户或任何客户端。

- `SKILL.md`：核心入口与五步工作流；
- `references/source-mapping.md`：原报告方法溯源与迁移说明；
- `references/discipline-protocols.md`：学科专项证据校验；
- `references/writing-toolkit.md`：章节模板、图文审查、术语、演示案例及验收测试用例。

使用：解压并保留目录结构；在支持本地 Agent Skills 的工具中按其当前规则添加整个 `geological-academic-writing` 目录，或在普通 ChatGPT 对话上传 SKILL.md 和相关参考文件，明确要求按此规范处理论文。不同客户端支持方式可能不同，安装需自行验证。单独上传 SKILL.md 可使用核心规则，但完整能力需要配套文件。

示例调用：
“使用 geological-academic-writing Skill，研读我提供的论文和全部项目图件，先构建1–2页核心框架及证据矩阵，再给出章节调整建议。保持地质事实不变，不补造数据；指出每条主要结论需要的验证证据。”

来源：用户提供的宇波老师2026-11-26报告。学科协议为适配扩展，并非正式学科标准。v1.5尚未经过真实同行审阅与跨客户端安装测试；后续可结合目标刊物和具体稿件迭代。


## v1.5 Codex 工程化适配

显示名称 **GRAWS v1.5**，稳定调用名仍为 `$geological-academic-writing`。保留 v1.4 的12个专业参考文件（47篇既有文献、18篇写作样本），不重复统计。新增界面元数据 `agents/openai.yaml`、本地安装/更新工具、8项工程单元测试、8项 Codex 写作端到端待测任务。普通写作无需运行任何安装脚本。

完整说明：[INSTALL.md](INSTALL.md)。首次安装可在 Codex 请求 `$skill-installer` 安装本仓库根目录，指定名称 geological-academic-writing 及用户级 .agents/skills 路径；Windows 可从独立源码目录执行 `py -3 scripts/manage_skill.py install`，升级使用 `--update` 保留原版本备份。安装源包检查：`py -3 scripts/manage_skill.py validate`；工程测试：`py -3 -m unittest discover -s tests -v`。

验证边界：8项工程测试在临时目录执行通过；没有在实际 Windows Codex 中安装或执行真实模型盲测。核心元数据和文件结构可检查，真实触发与写作表现需依 [tests/writing-evals.md](tests/writing-evals.md) 验证。未确认开放许可证，不新增许可证，不上传原始论文。

## v1.4 推荐调用：中文论文写作与地质语言

本版重新平衡写作与研究方法：论文写作/润色默认加载 `references/chinese-geological-prose.md`，优先交付可直接使用的中文正文；专业证据协议按需调用。新增 `references/chinese-core-writing-corpus-2019-2026.md`，复用2019—2026年16篇正式期刊论文及2篇网络首发补充样本，学习篇章结构、地质句式、专业用语、图件叙事、讨论和结论。选刊参考2023年版中文核心目录，未逐年核定资格；为定性抽样细读，不是全文词频分析。累计文献仍为47篇不同题名。

示例：“按 GRAWS v1.4 的中文地质语言规范，直接改写以下构造特征段落。保留地层、断层、方位、图号和数据，将工作汇报式表达改为地质认识式表达；不添加任何未证实事实，不输出研究方案。”

另有20项V14写作验收用例，尚待真实稿件和模型测试。原始文献不随Skill发布。版本记录见CHANGELOG.md。

## v1.1 新增：地学成稿实践

本版保留 v1.0 建筑式五步法，在八篇2025—2026年地学论文研读基础上加入七类论文成稿路由、图件故事板、过程耦合、认识型标题、论文段落组织器以及全文一致性审查。新增 `references/corpus-study-2025-2026.md`、`references/manuscript-playbook.md`、`references/validation-and-examples.md`。版本变更见 `CHANGELOG.md`。语料主要为石油地质；不复制原文、图表，不将案例结论直接移植。没有新增许可证或公开发布授权。


## v1.2 新增：构造—断裂—沉积—成藏专题

本版在v1.1基础上增加20份1996—2021年专题文献的研读档案，强化扭张构造识别、断层活动性量化、构造—沉积耦合、断层输导与封闭、烃源岩评价和油气成藏模式等证据协议。

新增文件：
- `references/corpus-study-1996-2021-tectonics.md`：20份专题文献阅读卡、跨文献比较、方法冲突及使用边界。
- `references/fault-tectonics-petroleum-protocol.md`：扭张构造四级证据、断层活动性指标、SSR/SER口径、构造—沉积耦合和输导封闭评价。
- 更新 `references/discipline-protocols.md`、`references/manuscript-playbook.md` 和 `references/validation-and-examples.md`。

本轮原始PDF仅用于本次阅读和提炼，未上传至仓库。部分长篇论文采取摘要、目录、关键方法、结论和代表性页面的重点阅读；扫描/OCR异常处以页面图像核对。案例中的断层阈值、应力方向和成藏模式均为特定研究区认识，不是通用常数。版本变更见 `CHANGELOG.md`。

## v1.3 新增：构造动力学与综合成藏

本批20份PDF（491页），同DOI异版去重后19篇（478页）；按历批题名核对累计47篇不同文献，非47个独立数据集。新增竞争性地质假说审查、断裂生长/连接、多期变形、古地貌与厚度产品区分、薄互层及损伤带预测、古压力和全油气系统方法。新增 `references/corpus-study-2021-2025-dynamics.md` 和 `references/dynamics-and-integrated-petroleum-protocol.md`；同步更新核心规则、写作路线及24条V13验收用例。未上传原始PDF、图件或项目资料。案例阈值和模式不跨区套用；真实模型回归、同行审阅及跨客户端安装仍待验证。

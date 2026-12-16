# GRAWS v1.81

**Geological Research & Academic Writing Skill · 地质资源与地质工程学科“建筑式”科研写作技能**

[![Version](https://img.shields.io/badge/GRAWS-v1.81-0F4C81?style=flat-square)](SKILL.md)
[![Skill ID](https://img.shields.io/badge/Skill_ID-geological--academic--writing-2E7D32?style=flat-square)](SKILL.md)
[![Discipline](https://img.shields.io/badge/Domain-Geosciences_%26_Geo--Engineering-8D5524?style=flat-square)](references/discipline-protocols.md)
[![Evals](https://img.shields.io/badge/Evals-E01--E22_%7C_V11--V15-6A1B9A?style=flat-square)](tests/writing-evals.md)
[![Python](https://img.shields.io/badge/Validator-Python_3.9%2B_stdlib-3776AB?style=flat-square)](scripts/manage_skill.py)

> 先弄清作者要让读者看见哪一项地质差异，找到能核查它的图、表、剖面或样品，再决定用什么顺序和语气写。  
> 让科学问题、可核查观测、跨尺度推理与最终结论环环相扣、全程可追溯。

---

## 核心定位

`GRAWS`（`geological-academic-writing`）是一套面向**地质资源与地质工程及相关地球科学**的专业写作与证据审查技能包，适用于中文核心期刊与英文 SCI 论文构思、正文成稿与润色、看图写结果与讨论、地质图件编绘与图注、中英双语口径核对、审稿意见逐点回复、学位论文及基金/工程报告。

| 维度 | GRAWS v1.81 解决什么问题 |
|---|---|
| **地质写作语言** | 去除“工作汇报腔”与泛化套话，以具体地层、断裂、矿物和地质过程作主语，覆盖**地震—测井/FMI—露头/岩心—薄片/CL—微区测试**五级跨尺度表达与专业搭配 |
| **建筑式行文框架** | 提供 **7 类论文主线、5 类章节先后关系、8 类交叉验证矩阵**，并落地构造断裂、造山带混杂岩、碎屑物源与热年代、超深层/碳酸盐岩/火山岩控储、高精度层序与老区突破等专题路线 |
| **证据边界与克制** | 严格区分直接观测（O）、解释/计算（I）、待检假说（H）与结论（C）；守住统计分母、样品配对、最小改写复核与跨学科高频红线，绝不编造数据、层位或文献 |
| **图文闭环与双语** | 配套可编辑矢量示例、10 类地学高频图组编绘与示范图注，以及 28 组中英地学高频术语对读核查表 |
| **工程可校验交付** | 零外部依赖的 Python 标准库安装/校验器与 18 项自动化单元测试，确保版本、链接、SVG 结构与回归编号零漂移 |

---

## 整体工作流

```mermaid
flowchart LR
    A["输入资料 / 图表 / 草稿"] --> B["任务速查路由<br/>SKILL.md"]
    B --> C{"按需加载参考模块"}
    C --> C1["行文框架与验证<br/>manuscript-playbook.md"]
    C --> C2["地质语言与跨尺度<br/>chinese-geological-prose.md"]
    C --> C3["三大专题证据协议<br/>discipline / fault / dynamics"]
    C --> C4["图件设计与双语返修<br/>figure-design / writing-toolkit"]
    C1 & C2 & C3 & C4 --> D["五步法成稿与最小改写复核<br/>+ 高频红线硬校验"]
    D --> E["直接交付正文 / 图注 / 修订稿<br/>待核实项独立单列"]
```

---

## 实战微示例：从图表到克制精准的地质结果段

**用户指令：**
> 请使用 `$geological-academic-writing`，根据这两处露头的位置图和岩性柱写一个结果段。对齐标志层，比较砂岩层数与累计厚度。

**输入图件（包内可编辑矢量合成示例）：**

![两处露头的位置与岩性柱对比（合成示例）](assets/outcrop-correlation.svg)

**GRAWS 输出结果段：**
> 在标志层底以下 12 m 内，西露头见两层砂岩，厚度分别为 3 m 和 4 m，累计厚 7 m；东露头仅见一层砂岩，厚 2 m。该层段的砂岩层数和累计厚度均以西露头较大。

**为什么这样写（证据边界说明）：**
- 只使用图中可直接核查的基准面（标志层底）、厚度窗（12 m）与定量对比；
- 仅有这两条柱状记录时，**无法判定**东露头 2 m 砂岩究竟与西露头哪一层连续对比——若进入讨论段，才可提出候选对比方案并说明待追踪的实测界面。

---

## 知识库与专题协议导航

所有模块按需读取，避免上下文冗余：

| 你想解决的问题 | 推荐查阅文件 | 核心内容速览 |
|---|---|---|
| **如何调度任务与把控底线？** | [SKILL.md](SKILL.md) | 任务速查路由、A/B/C/U 证据评级、最小改写复核、5 条跨学科高频红线、建筑式五步法 |
| **怎么定主线、排章节与做交叉验证？** | [成稿方法库](references/manuscript-playbook.md) | 7 类论文路由、5 类章节先后关系、8 类交叉验证、断裂与 5 套跨学科新专题完整章节链 |
| **怎么把地震、测井、岩心、薄片和微区写顺？** | [中文地质写作规范](references/chinese-geological-prose.md) | 五级跨尺度表达要素、23 类专题术语搭配表、11 类段落生成器（含辩证反差段）、逐轮改写示例 |
| **造山带、物源、层序、超深层储层与 AI 有何硬判据？** | [分学科专项协议](references/discipline-protocols.md) | 混杂岩四重定年约束、锆石 U–Pb/Hf 与热年代、力学层与地应力、烃源岩古环境四维互锁、AI 按井盲测 |
| **扭张/走滑断裂、多滑脱与断控缝洞怎么论证？** | [断裂与成藏协议](references/fault-tectonics-petroleum-protocol.md) | 四级判识体系、SSR/SER 口径辨析、斜向伸展 vs 张扭涡度 $W_k$、前陆多滑脱层、克拉通板内小位移走滑雕刻 |
| **热史、脉体定年、超压与全油气系统怎么控边界？** | [动力学与综合成藏协议](references/dynamics-and-integrated-petroleum-protocol.md) | 竞争假说矩阵、团簇同位素与定年子集、脉体 U–Pb vs 原生/次生包裹体、岩浆热传导尺度、超压拆段与 DBTs 示踪 |
| **图组怎么搭配，图题图注怎么写？** | [地质图件设计与图注](references/geological-figure-design.md) | 构造平剖、露头柱、反演对比、演化分期、PPL–CL 配对、锆石谱/热史、力学层/FMI 综合柱、压力与生产响应示范图注 |
| **中英互译、返修与一页式立论用什么模板？** | [可执行写作工具箱](references/writing-toolkit.md) | 一页式立论表、审稿返修工作表、28 组中英地学高频术语对读表、分类与统计口径检查 |
| **如何做回归自检与实际调用评测？** | [学科回归题](references/validation-and-examples.md) · [端到端评测](tests/writing-evals.md) | V11–V15 全套学科回归用例（含 V15-01..16）与 E01–E22 端到端盲测任务（配 [测试剖面图](tests/e03-section.svg)） |

---

## 快速开始

### 1. 对话调用示例

安装启用后，在支持 Agent Skills 的客户端（如 Codex 等）中使用 `$geological-academic-writing` 显式调用，或直接发起地学写作任务自然触发：

```text
# 局部润色（不扩写、不编造）
请使用 $geological-academic-writing 润色下面这段结果，保留全部层位、数值和统计分母，仅指出科学硬伤。

# 看图写结果与讨论
请使用 $geological-academic-writing 对照附图撰写结果段与讨论段，区分图上直接可见特征与需要补充的验证条件。

# 整篇立论与目录重组
请使用 $geological-academic-writing 围绕“塔里木超深层断控缝洞型储层主控因素”设计认识导向的二级目录与图件闭环。
```

### 2. 离线校验与安装

无需任何第三方依赖，仅需 Python 3.9+ 标准库。完整安装、项目级部署、备份更新与回滚步骤请参阅 [安装与验收指南](INSTALL.md)。

```powershell
# 在包含 SKILL.md 的目录中运行契约校验与 18 项单元测试
python -B scripts/manage_skill.py validate
python -B -m unittest discover -s tests -v

# 安装到当前用户目录（~/.agents/skills/geological-academic-writing）
python -B scripts/manage_skill.py install

# 更新已有安装（自动完整备份旧版至 skill-backups）
python -B scripts/manage_skill.py install --update
```

---

## 发布包目录结构（17 个核心文件）

```text
geological-academic-writing/
├── SKILL.md                                           # 技能主入口（路由、底线、高频红线、五步法）
├── README.md                                          # 项目概览与使用导航（本文件）
├── INSTALL.md                                         # 离线校验、安装、更新与回滚手册
├── agents/
│   └── openai.yaml                                    # 界面元数据与默认调用提示
├── assets/
│   └── outcrop-correlation.svg                        # 可编辑露头岩性柱对比合成示例
├── references/
│   ├── chinese-geological-prose.md                    # 中文核心地质语言、跨尺度表达与段落生成器
│   ├── manuscript-playbook.md                         # 论文主线、章节先后、交叉验证与跨学科路线
│   ├── discipline-protocols.md                        # 多学科专项证据协议（构造/物源/层序/储层/AI）
│   ├── fault-tectonics-petroleum-protocol.md          # 扭张走滑断裂、多滑脱层与输导封闭协议
│   ├── dynamics-and-integrated-petroleum-protocol.md  # 竞争假说、温压热史、脉体定年与全油气系统
│   ├── geological-figure-design.md                    # 地质选图、编绘规范与示范图题图注
│   ├── writing-toolkit.md                             # 立论/返修模板与 28 组中英地学术语对读
│   └── validation-and-examples.md                     # V11–V15 学科回归验收用例与示例
├── scripts/
│   └── manage_skill.py                                # 零依赖本地校验与安全安装/更新脚本
└── tests/
    ├── e03-section.svg                                # E03 看图写结果评测用合成剖面图
    ├── test_manage_skill.py                           # 18 项安装/回滚/契约负向单元测试
    └── writing-evals.md                               # E01–E22 端到端写作盲测任务集
```

---

## 版本演进

- **v1.81（当前完善版）**：在 `v1.8` 精炼工程架构基础上完成跨学科深度补全——新增入口任务速查表与 5 条跨学科高频红线；强化五级跨尺度顶刊描述要素、5 大专题术语库与 K 类辩证反差段；落地 5 套跨学科专题成稿路线；补齐造山带混杂岩定年、锆石 U–Pb/Hf、力学层与地应力、烃源岩古环境四维互锁、斜向伸展 vs 张扭涡度、克拉通小位移走滑雕刻、脉体/包裹体年龄层级及 `DBTs` 示踪硬判据；补全图组示范图注、28 组中英术语、`E21–E22` 与 `V15-13..16`，并将校验与单元测试加固至 18 项全通过。
- **v1.8**：精炼入口并新增最小改写复核、多尺度与统计口径案例、强契约校验脚本、`E12–E20` 及 `V15-01..12`。
- **v1.7**：确立“建筑式”五步法写作框架、中文地质语言规范、构造—断裂—成藏专项协议与基础校验安装器。

---

## 声明与使用边界

- 本技能包仅包含纯文本规则、示范图例与标准库校验测试代码；**不包含任何未发表论文原件、涉密工区资料或个人研习原始文件**。
- 工程单元测试通过仅表示发布包结构与契约完整，不替代真实稿件的专家同行评议与实测数据复算。

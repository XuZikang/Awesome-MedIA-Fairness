# 医疗算法公平性文献摘要 · 2026-12-26

机器整理的候选与收录建议；未代表人工审核或实验复现。

候选库：811 篇；当日发现、更新或完成分析：146 篇。

已有有效中文分析：571 篇；待分析或缺少摘要证据：240 篇。

## 检索覆盖

- arxiv / 查询 4d95054412d0：3 条；完整
- arxiv / 查询 1d928560eb85：7 条；完整
- arxiv / 查询 1bb76ffa3406：6 条；完整
- arxiv / 查询 ab649b821460：6 条；完整
- arxiv / 查询 889f8ece294d：9 条；完整
- europepmc / 查询 d71eee65c043：3 条；完整
- europepmc / 查询 0013545bb3c4：3 条；完整
- europepmc / 查询 c227ae0068a5：2 条；完整
- europepmc / 查询 98f731ea147a：0 条；完整
- europepmc / 查询 f392a780813e：46 条；完整
- europepmc / 查询 4fbe2719fd72：28 条；完整
- pubmed / 查询 6d3220d57721：3 条；完整
- pubmed / 查询 a53b390db83d：4 条；完整
- pubmed / 查询 76fa0a7789bf：2 条；完整
- pubmed / 查询 4e705cd230bc：0 条；完整
- pubmed / 查询 12b1793035a0：58 条；完整
- pubmed / 查询 77caa6b8d3e4：32 条；完整
- medrxiv / 查询 027a22a01175：79 条；完整
- conference / 查询 18b18ca38cd4：0 条；完整
- conference / 查询 a2e11e536501：5 条；完整
- conference / 查询 693f34183ea2：4 条；完整

模型分析失败 7 次，保留候选并等待重试。

## 当日候选

### [Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)

- 标识：`p-0abdc4d1cad06ce3734f`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究对美国熟练护理机构（SNF）中用于早期干预的临床风险预测模型开展公平性审计，基于Cherian & Candès统计公平框架，在性别、种族和地区剥夺指数（ADI）分层上认证机会均等（召回率），并同时在实时部署数据与训练后留出数据上检验；还提出审计应按住院类型分层，报告未发现任何亚组被判定为不公平，并公开源代码。

限制：仅有摘要，无法获知样本量、事件数、置信区间细节与具体模型结构；审计结论为阴性且受试客户范围限定；未评估任何缓解方法，ADI等社会经济属性的具体编码方式亦未说明。

判断：摘要明确给出临床风险预测（SNF恶化预测）任务、被审计的AI模型、显式公平性问题（跨性别/种族/ADI的召回率机会均等认证）、定义的受保护属性亚组，以及在部署与留出数据上实施的实证审计测量，五项标准均有原文证据；属于任务特异性公平性审计（阴性结果），符合纳入范围。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)；模型：qoder-cn/dfmodel。

### [An Interpretable Machine-Learning Framework for Prioritizing Management-Reviewed Outpatient Feedback: Development and Temporal Validation](https://europepmc.org/article/PPR/PPR1402876)

- 标识：`p-e730f648d625ab682f04`；发表：2026-12-25；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于结构化门诊满意度问卷（开发集18,056份、时间验证集23,451份），比较逻辑回归、LASSO、Elastic Net、随机森林、XGBoost、LightGBM与CatBoost在固定复核容量下优先识别需质量管理复核的负性事件的能力。XGBoost开发集AP最高（0.797），时间验证AP 0.626、AUC 0.870；5%容量下捕获48.9%事件，优于简单规则，但优势随容量变化。

限制：摘要仅报告判别力、校准与捕获率，未涉及任何按人群分层的公平性评估；公平性仅在结论中作为“未来应关注”的事项被顺带提及。无亚组指标、编码/差异机制或缓解方法，亦无代码或数据可得性信息。

判断：该工作为门诊反馈优先级排序的操作性预测模型开发与时间验证，属医疗运营任务，但通篇无算法公平性问题：公平性仅在结尾“prospective evaluation should address workflow impact, fairness…”中顺带一提，缺乏亚组指标、偏倚机制或缓解方法等实质分析，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1402876)；模型：qoder-cn/dfmodel。

### [Fair-LoRA: A Unified LoRA Framework for Fairness-Aware Medical Vision-Language Model Fine-Tuning](https://arxiv.org/abs/2612.29898)

- 标识：`p-771fb1856a3d1f2d92d8`；发表：2026-12-18；发现：2026-12-26
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出Fair-LoRA统一框架，通过LoRA低秩适配在医学视觉-语言模型微调中嵌入多种公平性目标（GroupDRO-LoRA、公平正则化FR-LoRA及混合HF-LoRA），并用可微的soft accuracy优化子组准确率差距。在青光眼检测（族裔分组）和心脏扩大检测（种族分组）上，仅更新不足0.5%参数即缩小子组准确率差距。

限制：仅基于摘要：未说明数据来源、样本量、具体影像模态及基线模型；公平性仅在两个任务的族裔/种族分组上验证，缺乏年龄、性别等其他属性及交叉分组评估；未报告精确差距数值、方差或与全模型微调的完整对比，亦无代码或数据链接信息。

判断：摘要明确涉及医学诊断任务（青光眼、心脏扩大检测）、被评估的算法（LoRA微调的视觉-语言模型）、显式算法公平性问题（子组准确率差距）、定义的敏感属性分组（族裔、种族）以及实证实验结果，五项标准均有直接证据。属于面向医学任务的原创性预处理/训练阶段公平性缓解方法贡献。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.29898)；模型：qoder-cn/dfmodel。

### [From Local Predictors to a Hybrid EuroSCORE II: Development and Validation of an Adapted Risk Model for Isolated Coronary Artery Bypass Grafting in Algeria](https://www.medrxiv.org/content/10.64898/2026.12.15.26370524v1)

- 标识：`p-018b66f38c6dfddff35c`；发表：2026-12-17；发现：2026-12-19
- 主题：Mitigation with Unverified Stage
- 状态：机器建议排除，待抽查

该研究在阿尔及利亚单中心252例孤立性冠脉搭桥患者中评估EuroSCORE II、Logistic EuroSCORE与STS-PROM的校准度，发现国际模型均低估院内死亡率，并用Firth惩罚回归构建本地模型及融合EuroSCORE II的混合模型，混合模型AUC达0.919且校准改善。

限制：仅摘要，单中心小样本回顾性队列；未按种族、性别、社会经济地位等群体进行公平性分层评估，也未报告亚组差异或公平性指标；所谓“非西方人群校准差”仅以观察/期望比描述。

判断：研究对象为风险模型更新与校准改进，属于临床预测模型的本地化验证；文中未提出明确的算法公平性/差异/编码/缓解问题，未定义受保护群体或亚组发现方案，也未实施公平性测量。地域间校准差异属于站点/人群迁移导致的稳健性问题，按规则不足以构成算法公平性研究，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370524v1)；模型：qoder-cn/dfmodel。

### [MedBiasBench: Medical Question Benchmark for LLM Bias Estimation](https://arxiv.org/abs/2612.32087)

- 标识：`p-046ab497e0abe7909708`；发表：2026-12-19；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models
- 状态：建议纳入，待审核

提出MedBiasBench基准，包含261条专家撰写的临床提示，覆盖性别、年龄、种族、残障等六类偏置；两名临床专家对4个LLM的5,220条回答进行有偏/无偏/不确定标注，并将偏置检测构建为三分类任务，采用留一LLM协议评估自动检测器，最佳宏F1为0.74，并在GPT-5与Gemini 2.5 Flash上生成偏置画像。

限制：仅基于摘要；未提供提示构建、检测器特征、分组别性能或真实临床数据验证细节，基准为专家编写提示而非患者数据；亦未涉及去偏干预。

判断：摘要明确给出临床任务、LLM算法评估、社会人口偏置问题、六类受保护/社会属性以及专家标注与基准实验，五项标准均满足，故建议纳入；属于基准与评估类方法学贡献。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.32087)；模型：qoder-cn/dfmodel。

### [Clinical trajectories in acute decompensation of cirrhosis: Applicability of the early decompensation phenotypic classification in an Indian cohort.](https://pubmed.ncbi.nlm.nih.gov/43230010/)

- 标识：`p-28dfc26e037f2d1559cc`；发表：2026-12-22；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该前瞻性观察研究在105例印度急性失代偿期肝硬化患者中验证PREDICT表型分类（SDC/UDC/pre-ACLF）的适用性，并评估基线炎症标志物（如hs-CRP）与ACLF发生及6个月死亡的关联。

限制：仅摘要层面；样本量小、结局事件少，作者自述存在残余混杂；未涉及任何算法公平性、亚组差异或偏见评估。

判断：研究为临床表型分类验证与生物标志物预后分析，采用常规回归与生存分析，未评估AI/ML算法，也无公平性、差异或缓解措施问题，不满足公平性标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43230010/)；模型：qoder-cn/dfmodel。

### [Assessing Bias in AI-Mediated Radiology Resident Selection: A Discrete Choice Experiment.](https://pubmed.ncbi.nlm.nih.gov/43241145/)

- 标识：`p-2ced0f3e15b4503b456a`；发表：2026-12-24；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Mitigation with Unverified Stage
- 状态：机器建议排除，待抽查

利用1900对放射科住院医师申请者的离散选择实验，比较GPT-4与教师面试选择，并测试基础、群体引导与忽略种族/性别提示对属性权重及学业-种族权衡的影响。

限制：仅见摘要，缺少完整提示设计、样本构成、权衡数值及模型复现信息；未涉及临床结局或患者层面影响。

判断：研究对象是放射科住院医师面试筛选中的GPT-4决策与提示干预，虽有种族/性别属性与统计评估，但并非生物医学或临床任务，属于招生/用人决策公平性，超出医学算法公平性范围。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43241145/)；模型：qoder-cn/dfmodel。

### [Pre-pregnancy human papillomavirus-related diagnoses, vaccination, and postpartum cardiovascular risk: a retrospective cohort study](https://europepmc.org/article/PPR/PPR1401328)

- 标识：`p-30a25802663be0a00a36`；发表：2026-12-23；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

基于IQVIA PharMetrics Plus行政索赔数据的回顾性队列研究，纳入约245万名活产女性，分析孕前HPV相关诊断（低危或高危HPV、宫颈不典型增生）及HPV疫苗接种与产后80周内复合心血管事件的关联。多因素logistic回归显示HPV相关诊断与风险无显著升高，HPV疫苗接种与风险轻度降低相关（aOR 0.931）。文中仅提及使用Microsoft Copilot进行语言编辑。

限制：仅为摘要，无全文；行政索赔数据依赖编码记录，可能存在残余混杂；暴露与结局均为观察性关联，不能推断因果；摘要未涉及任何算法或公平性分析。

判断：该研究为临床流行病学队列，考察HPV诊断或疫苗与产后心血管风险的关联；摘要中未评估任何AI或ML算法，也未提出算法公平性、偏差、亚组差异或缓解措施等问题。唯一涉及AI的表述是用Copilot做语言编辑，与算法公平性无关，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1401328)；模型：qoder-cn/dfmodel。

### [Offline, explainable chest radiograph decision support for resource-limited clinics: development and benchmark evaluation of SYPA](https://www.medrxiv.org/content/10.64898/2026.12.14.26370489v1)

- 标识：`p-4f738d50e616520b42df`；发表：2026-12-16；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

开发离线可解释胸片决策支持系统SYPA，评估儿童肺炎及CheXpert多标签分类性能，报告阈值敏感性与年龄相关域偏移。

限制：仅基于摘要；基准数据复用选型与阈值，缺乏独立外部验证，且未开展明确的公平性分组评估或缓解。

判断：属于胸片AI基准评价，仅提及年龄域偏移、阈值失败和资源受限场景，未提出明确算法公平性问题、公平性指标或缓解方法，按规则排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.14.26370489v1)；模型：qoder-cn/dfmodel。

### [A coronary artery disease polygenic risk score modestly improves five-year risk prediction and clinical utility at guideline thresholds in an Australian cohort](https://www.medrxiv.org/content/10.64898/2026.12.18.26370936v1)

- 标识：`p-543a128fea8f7d851015`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Cross-Institutional Validation of Type 2 Diabetes Risk Models: Evaluating Local Feature Attribution Stability and Demographic Subgroup Calibration Across Two Clinical Cohorts](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1)

- 标识：`p-5d412620c5844799faea`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Deep Learning of SEEG High-Frequency Oscillations Predicts Postsurgical Seizure Outcomes Best in Lesional Epilepsy](https://www.medrxiv.org/content/10.64898/2026.12.16.26370483v1)

- 标识：`p-6c86e749f2dc7b1a0f85`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究构建并外部验证三支卷积神经网络，利用立体定向脑电图（SEEG）非快速眼动睡眠期高频振荡与棘波特征预测难治性局灶性癫痫术后持续发作，并按MRI病灶可见性、病理类型等临床亚组比较AUROC、AUPRC、F1等表现。

限制：摘要仅报告按病变特征分层的临床预后效能差异，未涉及受保护人群属性的公平性问题、偏差机制或缓解方法，也未提供公平性指标或亚组发现协议。

判断：研究为临床预后模型的准确性评价，按MRI病灶/病理类型进行亚组比较，属临床稳健性/异质性分析；缺乏算法公平性问题、受保护属性或公平性测量框架，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.16.26370483v1)；模型：qoder-cn/dfmodel。

### [Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)

- 标识：`p-8489ba4f4ef26b228c2a`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究在997名50-80岁初级保健成人中比较自报与电子健康记录（EHR）吸烟包年数对肺癌筛查资格判定的一致性，并按年龄、性别和种族分层。结果显示总体一致性中等（κ=0.46），27.2%被不同数据源分类不一致；黑人参与者κ=0.28、白人0.63，黑人资格判定不一致的校正比值比为2.34。

限制：仅有摘要，未提供具体校正变量、EHR完整性定义及缺失处理细节；为单一 pragmatic 试验的横断面分析，未实施或评估任何缓解策略；结论不能推断临床获益，阶段与标签需全文核实。

判断：摘要明确评估肺癌筛查包年资格算法在不同数据源间的一致性，并按种族等亚组报告一致性和不一致资格风险，属于针对具体临床任务的算法公平性审计；五条标准均有摘要原文支持。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)；模型：qoder-cn/dfmodel。

### [Individualised evoked response detection based on the spectral noise colour](https://www.medrxiv.org/content/10.64898/2026.04.11.26350685v4)

- 标识：`p-86aea50caf402c08ed52`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Endogenous negative controls resolve missing-control bias in human atlases](https://arxiv.org/abs/2612.40173)

- 标识：`p-8bbfc26cfdfcdb8f5b02`；发表：2026-12-24；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Impact of L3 landmark selection on CT-derived psoas muscle measurements and sarcopenia classification: a methodological variability analysis.](https://pubmed.ncbi.nlm.nih.gov/43216067/)

- 标识：`p-edf0e745ec818b141595`；发表：2026-12-19；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Preserving a decade of machine-learning validity across a ground-up: a five-tier automated validation of RCT-Reviewer, an independent modernization of RobotReviewer](https://www.medrxiv.org/content/10.64898/2026.09.08.26362546v2)

- 标识：`p-f233c426953cc3b54158`；发表：2026-12-19；发现：2026-12-19
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

该文提出五层自动化验证框架，用于检验现代化重写的RCT-Reviewer（RobotReviewer续作）在风险偏倚评估上是否保持原版数学有效性，包括比特级一致性、集成组件消融与外部人标注一致性验证。

限制：摘要仅涉及实现保真与预测性能验证，未提出任何公平性/差异性问题，也未定义受保护人群属性或亚组分析方案。

判断：研究聚焦旧版临床NLP工具现代化的可复现性与性能保真验证，摘要中无算法公平性、亚组差异、偏倚机制或缓解措施的表述，也未定义任何人群分组属性，不符合公平性入选条件。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.09.08.26362546v2)；模型：qoder-cn/dfmodel。

### [Obstructive sleep apnea in male infertility and hypogonadism: a large-scale study in the &lt;i&gt;All of Us&lt;/i&gt; Research Program.](https://europepmc.org/article/MED/43230417)

- 标识：`p-f48f2c001499065ea523`；发表：2026-12-22；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [A Method for Analyzing Public Centers for Medicare & Medicaid Services Deficiency Narratives with Natural Language Processing](https://www.medrxiv.org/content/10.64898/2026.12.15.26370580v1)

- 标识：`p-fa22ff2af9e2860792bd`；发表：2026-12-17；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Post-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [A national platform for postoperative morbidity and mortality risk estimation](https://www.medrxiv.org/content/10.64898/2026.12.21.26371151v1)

- 标识：`p-152b6104abbdf7896629`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

基于新西兰国家最小数据集开发ASSURE机器学习平台，用11项术前指标预测24种术后结局，并在时间/地理验证中报告判别与校准，同时对族裔、性别、手术急迫度和年龄组进行公平性分析，称性能偏倚很小。

限制：仅为摘要；公平性结果仅一句结论，未给出指标、分组样本量、置信区间或具体数值，且手术急迫度非典型敏感属性；方法阶段需全文确认。

判断：摘要明确涉及术后风险预测的临床任务、机器学习平台、对族裔/性别/手术急迫度/年龄组的公平性分析及其实施结果，五条标准均有直接证据；但公平性仅简要报告为阴性/极小偏倚结论。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.21.26371151v1)；模型：qoder-cn/dfmodel。

### [BridgeJEV: Decoupling Causal Bias and Bridging Pathology Vision for Unified Histopathology Classification](https://arxiv.org/abs/2612.34670)

- 标识：`p-4e78072e6a91dd7b9a84`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

提出BridgeJEV：将冻结的Virchow2病理特征经零初始化残差分支注入MedGemma-4B，并用共享位置起点与等变集合头对候选选项独立打分，解决统一多器官组织病理分类中细粒度形态缺失与选项顺序偏置问题。在6个基准、4个器官、37类上达67.93%平均平衡准确率，选项反转下预测翻转降至0.21%。

限制：仅有摘要；所述“causal bias”实为因果注意力导致的选项显示顺序偏置，并非人群或敏感属性层面的算法公平性问题，亦无亚组指标或人口学属性定义；未提供代码或数据链接。

判断：摘要聚焦组织病理视觉-语言模型的表征桥接与选项顺序鲁棒性，报告的是平衡准确率与预测翻转率等总体性能指标，未涉及任何敏感属性、亚组差异或公平性测量/缓解问题；顺序偏置属于鲁棒性问题而非算法公平性，故不满足公平性与分组证据标准。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.34670)；模型：qoder-cn/dfmodel。

### [Cardiovascular Outcomes After Transition From Tamsulosin to 5-Alpha-Reductase Inhibitor Therapy Following a Cardiovascular Event in Men With Benign Prostatic Hyperplasia: A Propensity-Matched TriNetX Study.](https://europepmc.org/article/MED/43223436)

- 标识：`p-77754725a043150d74f1`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用TriNetX美国协作网络，对良性前列腺增生合并心血管事件后继续使用坦索罗辛或换用非那雄胺/度他雄胺的男性进行1:1倾向性评分匹配，比较90-730天内心肌梗死、心衰、心脏骤停、脑梗死的复合结局及死亡。

限制：仅为摘要，未涉及任何AI/ML算法或算法公平性评估；倾向性评分匹配属统计因果推断方法，不构成公平性指标或差异分析；结论亦提示开放暴露分类、残余混杂与编码局限。

判断：研究为药物流行病学观察性比较，未评估AI/ML算法，也无公平性、差异、编码或缓解问题，仅用倾向性评分匹配控制混杂，不符合医学算法公平性纳入范围。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43223436)；模型：qoder-cn/dfmodel。

### [Signal or Spurious? The Diagnostic Trade-off of Debiasing Medical Vision Foundation Models](https://arxiv.org/abs/2612.41059)

- 标识：`p-cad42c162485ecb5ebbf`；发表：2026-12-24；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking、In-processing Mitigation
- 状态：建议纳入，待审核

提出一种区分“捷径”与“生物学代价”的检验：在年龄、性别匹配的患病/健康配对样本上再次擦除人口学特征，并减去随机重分配人口学特征的擦除代价。在视网膜照片和胸片上评估六个医学视觉基础模型，显示匹配后擦除的AUC代价不超过0.005。

限制：仅基于摘要，无全文；未报告代码或数据链接；测试的分辨率、匹配样本规模、模型与数据集来源、以及“已知答案实验”的具体设置均需全文确认；结论可推广性未验证。

判断：摘要明确给出医学影像（眼底照片、胸片）基础模型上的算法公平干预（擦除年龄/性别特征），提出新的公平性测量/评估检验，定义年龄与性别分组并报告实证AUC结果，五项标准均有直接证据。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.41059)；模型：qoder-cn/dfmodel。

### [Assessing the analytic readiness of routinely collected disease registries for prognostic research: a tiered framework illustrated in a national interstitial lung disease registry.](https://pubmed.ncbi.nlm.nih.gov/43223493/)

- 标识：`p-e4fda328dfd33bf3968a`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

提出分层“分析就绪度”框架（队列定义与描述、基线预测因子、结局模块），并在英国国家间质性肺病登记库中示例应用，报告各分析可用的分母（如70.2%具备关键基线变量，仅6.4%有9–15个月随访FVC），并指出HRCT完成率随登记年代变化。未拟合任何模型。

限制：仅摘要，无全文与代码/数据链接；为单一登记库的可行性示例，作者自述未验证有效性；未涉及算法公平性、亚组差异或缓解方法。

判断：该文关注登记库数据完整性与分析就绪度（缺失原因、代表性、可用分母），虽涉及预测模型数据准备，但未提出或评估任何算法公平性问题：无按敏感属性的性能差异、编码偏差或缓解措施，也没有明确的公平性测量问题，因此不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43223493/)；模型：qoder-cn/dfmodel。

### [Sensitivity Analysis for Treatment Effect Varieties with Application to Difference-in-Differences](https://arxiv.org/abs/2612.31299)

- 标识：`p-03120bc928e5bb4d08df`；发表：2026-12-18；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

本文提出因果推断中治疗效应变体（ATE/ATT/ATU）的敏感性分析方法，给出准高斯校准、堆叠构造与Neyman正交得分，用于交错采纳双重差分设计下的平行趋势违背界定，并应用于住院对自付医疗支出影响的实证分析。

限制：摘要仅提供方法概览与一项卫生经济学应用，未涉及任何算法公平性、亚组差异、敏感属性或缓解措施；也无公平性指标或分组评估证据。

判断：该文属于因果推断/卫生经济学统计方法论文，讨论未观测混杂的敏感性参数与双重差分界，全文摘要中没有任何算法公平性、偏差测量、亚组差异或缓解的问题设定，与医学算法公平性综述主题无关。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.31299)；模型：qoder-cn/dfmodel。

### [When a Tertiary-Center EHR Cannot Support Its Own Protocol: Methodologic Lessons for Making Real-World Data Usable for Causal Inference](https://www.medrxiv.org/content/10.64898/2026.12.21.26371123v1)

- 标识：`p-1bebdfb1abe1956b0819`；发表：2026-12-22；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在单中心电子病历数据仓库上检验预注册因果推断协议（TMLE、超级学习器、阴性对照校准）的可行性，针对炎症性肠病相关女性特异性癌症累积发病率风险差。结果主估计量无法估计，约束从事件稀缺转为正性违背、再到连续协变量退化；作者提出暴露泄漏协变量审计、可行性门槛、失败模式分类与双约束诊断等方法学工具。

限制：仅为摘要级证据，无全文方法细节、队列构建与代码资源；研究焦点为因果估计可行性，未涉及算法公平性、亚组差异或偏倚缓解。

判断：摘要讨论的是EHR单中心因果推断的估计可行性（事件稀缺、正性违背、协变量退化），未提出任何算法公平性/差异/编码/缓解或公平性测量问题，也未界定受保护群体或亚组发现协议；女性特异性癌症为结局而非公平属性，因此不满足公平性核心标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.21.26371123v1)；模型：qoder-cn/dfmodel。

### [Translating Whole-Blood Bulk Transcriptomics into a Monocyte Single-Cell-Type Transcript Abundance Assay (Direct LS-TA Bioassay) for Active Tuberculosis](https://www.medrxiv.org/content/10.64898/2026.12.21.26371190v1)

- 标识：`p-1ea25db07c99703e5c8d`；发表：2026-12-23；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究提出直接白细胞单细胞类型转录本丰度（Direct LS-TA）检测方法，通过比值型标志物（RBB）在不清分选的情况下从全血中定量单核细胞特异性基因表达，用于活动性肺结核诊断，并在六个转录组数据集上以ROC和机器学习与其他基因集比较。

限制：摘要仅报告诊断性能（AUC&gt;90%），未涉及任何公平性、亚组差异或偏差分析；数据来源、样本量与外部验证细节均未说明。

判断：论文仅为结核病宿主反应生物标志物的诊断性能研究，摘要中未提出任何算法公平性、群体差异或缓解/测量问题，属于明确的非公平性主题。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.21.26371190v1)；模型：qoder-cn/dfmodel。

### [Visual Dependence and Answer-Order Bias in Vision-Language Models for Echocardiographic Question Answering](https://arxiv.org/abs/2612.31439)

- 标识：`p-2b300708732f88d364a5`；发表：2026-12-18；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该研究在MIMICEchoQA上系统评估两个视觉-语言模型（Qwen2.5-VL-7B、LLaVA-OneVision-7B）对超声心动图问答的视觉依赖性与作答选项顺序偏差，通过文本基线、单帧、八帧、异体患者帧、空白帧和彩色多普勒阳性对照，发现图像帧并未提升准确率，且选项顺序可反转表面图像效应。

限制：仅摘要级证据，未涉及人群公平性、亚组指标或受保护属性；所谓偏差为基准测试的选项顺序与位置伪影，不构成算法公平性问题，且未报告代码或数据。

判断：研究主题为视觉-语言模型在超声心动图问答基准上的视觉依赖与答案顺序（位置）偏差，属于鲁棒性与评测可靠性问题；摘要未提出任何算法公平性/差异/敏感属性问题，也未定义人群分组或子群发现协议，故不满足fairness与groups两项必需要件，应排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.31439)；模型：qoder-cn/dfmodel。

### [From Awareness to Mitigation: A Needs Assessment of Cross-Cultural Competency and Implicit Bias Education Across Medical Training](https://www.medrxiv.org/content/10.64898/2026.12.15.26370602v1)

- 标识：`p-344b581254ecc7fdb2c9`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

单中心横断面问卷调查（216名预科生、医学生及住院医师）评估其跨文化能力与隐性偏见教育培训现状与需求，发现培训满意度中等、自感准备不足，偏好短时课程并愿参与IAT。

限制：摘要仅报告问卷设计与自评结果，未涉及任何人工智能或机器学习算法、临床预测模型及算法公平性测量；样本来自单一机构，无算法偏差或缓解干预数据。

判断：该文为医学教育需求评估调查，关注医务人员自身的隐性偏见与跨文化培训需求，既未评估任何算法，也无算法公平性、分组差异或缓解措施的实证内容，属离题研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370602v1)；模型：qoder-cn/dfmodel。

### [Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping](https://arxiv.org/abs/2612.26318)

- 标识：`p-4a4e5a5470bd06d7ee20`；发表：2026-12-16；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：相关，待核实是否纳入

提出概念不变微调（CIFT），在内部表征中定位混杂概念并惩罚预测对其的依赖，在222个自然混杂胸片分类任务上提升平衡诊断判别并保持总体性能，并用于临床报告生成器。

限制：仅摘要；未报告人口学亚组或公平性指标，混杂去偏不等同于群体公平；缺少数据与代码及临床验证信息。

判断：方法针对胸片基础模型的混杂线索依赖（如胸管提示气胸），属医学影像去混杂与鲁棒性研究；摘要未提出受保护群体、亚组差异或明确公平性评估，不满足公平性入选标准，仅作相关参考。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.26318)；模型：qoder-cn/dfmodel。

### [Clinician-Induced Diagnostic Anchoring in Large Language Models: A Pre-Registered Pilot Study](https://www.medrxiv.org/content/10.64898/2026.12.23.26371350v1)

- 标识：`p-50c7814095b1a15b60f0`；发表：2026-12-23；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

一项预注册试点研究：用22个足病临床病例、三种大语言模型和四种提示框架（中性、锚定、强偏倚、魔鬼代言人），检验临床医生的诊断印象是否会影响模型识别危险替代诊断，并评估魔鬼代言人提示能否缓解该效应，主要指标为危险诊断捕获率（DDCR）与锚定指数。

限制：仅提供摘要；样本量小（22个病例、16个病例的医师评分子集），未涉及任何受保护人群分组或公平性测量，锚定/框架效应属于认知偏倚而非算法公平性问题。

判断：研究关注提示框架导致的诊断锚定偏差，未定义任何人群或敏感属性分组、未进行亚组公平性评估或缓解；属于认知/鲁棒性偏倚而非算法公平性研究，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.23.26371350v1)；模型：qoder-cn/dfmodel。

### [Endovascular Thrombectomy vs Medical Management for Acute Vertebrobasilar Tandem Artery Lesions.](https://europepmc.org/article/MED/43204811)

- 标识：`p-817d76d257ea41babdce`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为多中心前瞻性登记研究，比较急性椎基底动脉串联病变患者接受血管内取栓与单纯药物治疗的90天功能结局，采用logistic回归、IPTW和倾向性评分匹配分析，并报告死亡率与症状性颅内出血差异。

限制：仅提供摘要；属观察性研究，作者自述存在适应证混杂，无法作因果推断；未涉及任何算法公平性、亚组差异或偏倚测量。

判断：本文为治疗方式（取栓 vs 药物治疗）疗效比较的临床队列研究，虽有NIHSS严重程度亚组交互分析，但属临床预后异质性而非算法公平性问题，未评估任何AI/ML算法，亦无公平性指标、亚组发现方案或缓解方法。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43204811)；模型：qoder-cn/dfmodel。

### [Skin Disease Prediction and Classification using Deep Learning: A Comparative Study of Four Convolutional Neural Networks and a Hybrid Image–Metadata Model on the HAM10000 Dataset](https://europepmc.org/article/PPR/PPR1402581)

- 标识：`p-a7e9effab022075a7647`；发表：2026-12-24；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

该研究在HAM10000皮肤镜数据集上比较ResNet-18、ResNet-50、VGG16与InceptionV3，并构建结合年龄、性别和病灶部位的混合模型，同时用Grad-CAM解释预测；摘要还报告了按年龄分组的公平性检查，发现两个纯图像模型对70岁及以上患者准确率最低。

限制：仅有摘要；公平性仅报告年龄组准确率差异，缺少完整分组指标、样本量、置信区间或缓解措施；不能据此推断其他敏感属性或临床获益。

判断：摘要明确报告了皮肤镜分类任务中对70岁及以上患者亚组的准确率差异，构成具体的算法公平性测量，五项标准均有直接证据；但公平性分析较简略，需全文确认。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1402581)；模型：qoder-cn/dfmodel。

### [Post-Deployment Causal Monitoring of Healthcare AI](https://arxiv.org/abs/2612.32890)

- 标识：`p-bea826ce7fde3d5a38ca`；发表：2026-12-20；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

提出用于医疗AI部署后监测的近端因果推断框架，为每位使用AI的临床医生构建合成控制以估计无AI时的反事实结果，处理渐进推广、使用强度差异和未测量混杂；在密歇根医学中心的环境AI记录员数据上估计每次就诊EHR时间减少51秒。

限制：仅基于摘要；文中的“bias”指合成控制估计偏差而非公平性偏差，未涉及受保护属性分组、亚组差异或公平性指标，无法确认全文是否包含公平性分析。

判断：该工作属于部署后因果效应监测与因果推断方法，应用于医疗运营（EHR时间）场景；摘要未提出任何算法公平性、亚组差异、编码偏差或缓解问题，也未定义受保护属性分组，“evidence of bias”明确指估计量偏差，故不满足公平性判据。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.32890)；模型：qoder-cn/dfmodel。

### [Biological foundation model variant-effect predictions add to genetic support for drug targets](https://www.medrxiv.org/content/10.64898/2026.12.17.26370801v1)

- 标识：`p-c0a65b4db1906dcf90a1`；发表：2026-12-18；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

提出将生物基础模型变异效应预测整合进基因聚合检验与孟德尔随机化框架，并在UK Biobank多基因性状中评估药物靶点富集与临床试验成功率。

限制：仅有摘要；未报告公平性相关实验或亚组分析，主题为遗传学药物靶点发现而非医疗算法公平性。

判断：摘要聚焦BioFM变异效应预测辅助药物靶点发现及MR/GBT统计框架，未涉及算法公平性、群体差异、敏感属性或公平性测量/缓解问题。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.17.26370801v1)；模型：qoder-cn/dfmodel。

### [State-Level Hypertension Burden and Undiagnosed Fraction in the United States: Racial Disparities and Geographic Variation, 1999-2023](https://www.medrxiv.org/content/10.64898/2026.12.22.26371205v1)

- 标识：`p-cebb04ba1464f76e0d23`；发表：2026-12-22；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究结合NHANES实测血压与BRFSS自报诊断数据，用校准和贝叶斯时空模型估计1999-2023年美国州级高血压总患病率及未诊断比例，并报告黑人与白人及地区差异。

限制：仅为摘要；研究属于疾病负担与监测建模，未评估任何算法的公平性、偏倚机制或缓解方法。种族和地区差异是疾病负担差异，而非算法公平性差异。

判断：文章聚焦高血压流行病学监测和疾病负担差异，没有将AI/ML或算法作为公平性评估对象，也缺乏算法公平性/偏倚测量或缓解问题；虽报告种族和地理差异，但不属于医学算法公平性研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.22.26371205v1)；模型：qoder-cn/dfmodel。

### [Progressing From Association to Causation: Examining Prior Antibiotic Exposure and Antimicrobial Resistance Across Three US Health Systems Using Causal Machine Learning.](https://europepmc.org/article/MED/42878671)

- 标识：`p-ef01908a70510b22bc66`；发表：2026-10-15；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用双机器学习因果推断框架，分析三个美国医疗系统逾116万例培养记录，估计既往90天抗生素暴露与同类耐药性的因果关系，并比较经验性治疗无效比例。

限制：仅基于摘要；研究聚焦因果关系与经验性用药，未涉及算法公平性、亚组差异、偏差机制或缓解措施，缺乏公平性评估证据。

判断：研究使用双机器学习估计抗生素暴露与耐药的因果效应，但未提出或评估任何算法公平性问题、分组差异或偏差测量，属于临床因果推断而非医学算法公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42878671)；模型：qoder-cn/dfmodel。

### [Expert Evaluation of Agentic Artificial Intelligence for the Design of Target Trial Emulations](https://www.medrxiv.org/content/10.64898/2026.12.18.26370884v1)

- 标识：`p-f8600b2a9cf7a71a46aa`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该横断面多机构评估研究让基于GPT-5的多智能体系统生成25份目标试验模拟方案，由两名盲法评审者按改编TARGET清单与APPRAISE工具评分，并与6份人工撰写方案比较，发现AI方案多数要素规范但识别假设与统计分析常不完整，且全部存在至少一项潜在偏倚标记。

限制：仅有摘要，未见方案文本、评分细则或数据与代码公开信息；研究比较的是方法学规范性与偏倚标记，未涉及人群亚组或公平性差异指标。

判断：研究评估智能体AI撰写目标试验模拟方案的方法学规范性与因果推断偏倚（识别假设、统计分析等），并无算法公平性/差异问题：未定义受保护群体或亚组，未进行公平性度量或缓解，故不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.18.26370884v1)；模型：qoder-cn/dfmodel。

### [Multi-Ancestry Cis-Mendelian Randomisation and 83-Subpopulation GenomeIndia Audit of Clinical Biochemistry Biomarkers, One-Carbon/Vitamin B12 Pathways, and Erythrocytic HbA1c Diagnostic Bias](https://www.medrxiv.org/content/10.64898/2026.12.19.26371029v1)

- 标识：`p-f97fe1b8849e59d1d2de`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究对胆红素、维生素B12/叶酸及HbA1c相关的遗传位点开展多祖先cis-MR与共定位分析，并在GenomeIndia 83个亚群中做可迁移性与等位基因数加权Wahlund审计，发现红细胞相关位点强烈影响HbA1c而与血糖关联不明确，提示非血糖因素导致HbA1c判读偏倚。

限制：仅有摘要；研究属遗传流行病学/MR分析，未评估任何AI或临床算法，也无算法公平性指标、亚组性能比较或缓解方法验证；83亚群的遗传分层不等同于算法公平性评估。

判断：该工作评估的是遗传变异对临床生化标志物（尤其HbA1c）解释与诊断阈值的影响，属于遗传流行病学与生物标志物判读偏倚研究；摘要中未出现任何被评估的AI/ML或临床算法，也未提出算法公平性、差异性能或缓解措施的评价问题，故不满足算法公平性筛选的核心条件。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.19.26371029v1)；模型：qoder-cn/dfmodel。

### [Bayesian generative models can flag performance loss and bias in medical imaging.](https://europepmc.org/article/MED/43241646)

- 标识：`p-039a137941917a230f3d`；发表：2026-12-25；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出 SLUG：一种面向 VAE 的认知不确定性评分，结合拉普拉斯近似与随机迹估计，可随图像维度扩展，用于标记分布偏移与代表性不足偏差。在皮肤科临床影像与皮肤病理数据集上验证其可检测种族偏差与中心偏差，并与 MC-dropout、深度集成等五种基线比较，存储需求低数个量级。

限制：仅摘要可得：偏倚检测仅在数据集层面的皮肤影像与皮肤病理场景展示，未给出子群性能差异或阈值校准细节；与五种基线比较的具体指标数值、样本量及代码数据链接均未在摘要中报告。

判断：摘要明确给出医学任务（皮肤科临床影像与皮肤病理）、被评估算法（VAE 不确定性评分）、公平性问题（标记代表性不足偏差与种族偏差）、受保护属性（种族、中心来源）及实证比较评估，五项标准均有直接证据；属于面向医学影像公平性的原创测量方法与评估设计。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43241646)；模型：qoder-cn/dfmodel。

### [Trends and Disparities in Telehealth Use for Mental Health Treatment Among US Adults From 2022 to 2024 Using Nationally Representative Data: Repeated Cross-Sectional Study.](https://pubmed.ncbi.nlm.nih.gov/43227359/)

- 标识：`p-05e463bc2b6c0f0c9473`；发表：2026-12-22；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

基于2022—2024年NSDUH全国代表性数据，分析美国成年人远程医疗心理健康与物质使用治疗的使用趋势及差异；发现总体使用率稳定，但非都市、无保险及老年人群使用率显著更低。

限制：仅为摘要；属健康服务利用差异研究，未评估任何AI/ML算法或其公平性指标、偏差机制或缓解方法，统计模型仅为流行病学回归。

判断：该文测量的是远程医疗利用的地理、保险与年龄差异，属医疗服务可及性/健康不平等，未涉及AI或算法公平性评估，不符合算法公平性纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43227359/)；模型：qoder-cn/dfmodel。

### [Concurrent agreement between a smartphone-based and a wearable sensor system for postural sway analysis in the assessment of individuals with acute vertigo](https://www.medrxiv.org/content/10.64898/2026.12.15.26370394v1)

- 标识：`p-42575ae9ec642316a935`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究比较了基于智能手机与可穿戴传感器系统在54名健康者和28名急性前庭综合征患者中评估姿势摇摆的一致性，使用ICC与Bland-Altman分析，结果显示两类系统的摇摆幅度、速度与加速度一致性良好至优秀。

限制：仅提供摘要；研究为器械一致性验证，未涉及任何算法公平性、亚组差异或偏倚测量分析，亦无AI/ML模型被评估。

判断：摘要聚焦于智能手机与可穿戴传感器测量姿势摇摆的一致性验证，属于医疗器械一致性研究；未涉及算法、公平性/偏倚问题、受保护属性分组或公平性评估，五个纳入标准均不满足。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370394v1)；模型：qoder-cn/dfmodel。

### [Estrogen receptor as an accessible prognostic marker for endometrial carcinoma in resource-limited settings: a Chinese multicenter study within the ESGO/ESTRO/ESP risk stratification.](https://europepmc.org/article/MED/43208969)

- 标识：`p-4fc746b664c063db0f57`；发表：2026-12-07；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

研究在中国22家中心4,891例子宫内膜癌队列中评估ER状态与DFS/OS的关联，并按ESGO/ESTRO/ESP风险组分层及倾向评分匹配分析。

限制：仅为摘要，未涉及AI/ML算法或算法公平性评估；无受保护属性、亚组差异或缓解方法信息。

判断：该摘要为ER状态与子宫内膜癌预后的多中心回顾性关联研究，未评估AI/ML算法，也未提出算法公平性、差异或缓解问题；ER状态和风险分层不是受保护属性或公平性分组，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43208969)；模型：qoder-cn/dfmodel。

### [Chest X-Ray Counterfactual Generation via Linear Editing and Inversion of Foundation Model Embeddings](https://arxiv.org/abs/2612.20607)

- 标识：`p-5d5a321520799497f1ba`；发表：2026-12-13；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

提出基于MedSigLIP嵌入联合岭回归的胸片反事实生成方法，通过冻结解码器的嵌入反演实现发现增删编辑，在MIMIC-CXR上编辑强度高且混淆信息泄漏少于RadEdit，并零样本迁移至CheXpert。

限制：仅摘要；未报告敏感属性、子组差异或公平性指标；摘要虽提供代码链接，但未包含可核验的公平性实验细节。

判断：摘要仅将偏差评估列为反事实生成的用途之一，核心贡献是嵌入线性编辑与重建解码方法；未定义敏感群体/属性，也未进行公平性测量或子组差异评估。混淆信息泄漏属于生成可控性评估，不等同于算法公平性证据，故按附带提及排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.20607)；模型：qoder-cn/dfmodel。

### [KERAFound: Foundation Models for Anterior Segment Ocular Imaging](https://www.medrxiv.org/content/10.64898/2026.12.17.26370780v1)

- 标识：`p-5e8dc0486d56dad0cab0`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

对DINOv3与MAE在前节OCT及Placido地形图上进行领域自监督继续预训练，比较其在下游角膜病等任务中的AUROC与标注效率；摘要报告不同编码器间性别、族裔、年龄亚组性能差距相似。

限制：仅有摘要，未提供亚组样本量、具体差距数值、公平性定义或统计检验细节；无法确认全文中是否存在更系统的公平性分析。

判断：主要贡献为前节眼科影像基础模型预训练与下游性能评估；公平性仅为一句亚组差距结果，未提出明确的算法公平性/差异问题，也无公平性方法学或专门的审计设计，属附带提及，不足以纳入。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.17.26370780v1)；模型：qoder-cn/dfmodel。

### [Psychiatric comorbidity in dissociative identity disorder: A meta-analysis](https://www.medrxiv.org/content/10.64898/2026.10.06.26364737v2)

- 标识：`p-5ffe163dfa512f8e9e1e`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该文是一项系统综述与随机效应荟萃分析，估计成人解离性身份障碍（DID）患者23种精神科共病的合并患病率（如PTSD 87.44%、抑郁62.64%、边缘型人格障碍47.05%），并考察异质性与调节因素。

限制：仅提供摘要，未见任何算法或AI模型、公平性/偏倚测量、亚组公平性比较或缓解方法；研究内容属精神科流行病学，与医学算法公平性无关。

判断：摘要聚焦DID精神科共病患病率的荟萃分析与异质性，不含被评估的AI/ML算法，也无算法公平性、差异、编码或缓解问题，不满足纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.10.06.26364737v2)；模型：qoder-cn/dfmodel。

### [Reliability and responsiveness of digital mobility outcomes derived from remote augmented-reality rehabilitation in Parkinson's disease](https://www.medrxiv.org/content/10.64898/2026.12.21.26371182v1)

- 标识：`p-73c5e5bfa7c29fe6136e`；发表：2026-12-23；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于78名帕金森病患者6周居家增强现实（AR）眼镜康复数据，提取下蹲、转移、转身与直线行走等数字移动结局（DMO），评估其组内可靠性、最小可检测变化（MDC）及纵向变化，结果显示可靠性中等至优良且个体反应异质。全篇未涉及算法公平性或亚组差异分析。

限制：仅有摘要，缺少DMO具体算法定义、设备与数据细节；未报告任何种族、性别、年龄、社会经济地位等敏感属性或公平性指标，也未包含亚组性能比较或偏倚度量。

判断：研究主题为AR康复数据的可靠性与纵向反应性测量，属通用测量学/纵向评估，摘要中无任何算法公平性、亚组性能差异、编码偏差或缓解措施的问题设定与评估，也无可识别的受保护属性分组，故按规则排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.21.26371182v1)；模型：qoder-cn/dfmodel。

### [Real-World Pharmacovigilance Analysis of Nerandomilast-Related Adverse Event Reports Using FAERS and VigiAccess: A Cross-Database Comparison](https://europepmc.org/article/PPR/PPR1402458)

- 标识：`p-80ef071f2fea69332679`；发表：2026-12-24；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于FAERS与VigiAccess数据库，对纳朗多米司特相关不良事件报告进行比例失衡分析（ROR、PRR、BCPNN、MGPS），识别29个候选信号并比较两库报告一致性（Jaccard 0.825，Spearman ρ=0.990）。

限制：仅基于摘要，未提供报告人群的人口学分层（如年龄、性别、种族/地区）分析，也无任何算法公平性评估框架或亚组差异测量；数据为自发报告，存在报告偏倚与适应证混杂。

判断：该文属于药物警戒比例失衡与跨数据库一致性分析，研究问题为安全性信号检测，摘要中无算法公平性/偏倚/亚组差异的任何问题、分组或测量，不符合五项准入标准中的公平性要求。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1402458)；模型：qoder-cn/dfmodel。

### [Genome-wide association study of blood pressure-independent aortic stiffness identifies loci linked with cell-matrix structure](https://europepmc.org/article/PPR/PPR1400033)

- 标识：`p-89b9aea6f62ea8c37b60`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用深度学习分割心脏磁共振图像，在45,789名UK Biobank参与者中构建不依赖血压的主动脉僵硬度指标β，并进行全基因组关联分析，鉴定出17个位点（14个经血压与主动脉面积校正后仍显著），并用孟德尔随机化分析血压与β的因果方向。

限制：摘要未涉及任何算法公平性、亚组差异或偏倚评估问题；深度学习仅作为表型提取工具，未报告人群分层、公平性指标或缓解策略。仅有摘要，无法核验方法细节。

判断：这是一项遗传流行病学GWAS研究，深度学习仅用于图像分割以生成表型，全文摘要中没有任何算法公平性/差异/偏倚测量或缓解问题，也未定义受保护群体或亚组分析协议，不符合医学算法公平性纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1400033)；模型：qoder-cn/dfmodel。

### [Polygenic Risk Scores for Chronic Widespread Pain Predict Pain Severity and Clinical Subtypes in a Population-Based Depression Cohort](https://www.medrxiv.org/content/10.64898/2026.12.09.26370024v1)

- 标识：`p-90a9247fce4f79307f91`；发表：2026-12-13；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

研究利用澳大利亚抑郁症遗传队列，构建慢性广泛性疼痛多基因评分，并与疼痛严重程度、性别交互及潜类别疼痛亚型关联，属于遗传风险分层而非算法公平性研究。

限制：仅基于摘要；未提出算法公平性、群体差异或缓解措施问题，性别交互与潜类别分析为临床表型分层，不构成公平性评估。

判断：摘要聚焦多基因风险评分预测慢性广泛性疼痛及潜类别亚型，虽含性别交互分析，但无算法公平性/偏倚/缓解或公平性测量问题，不符合核心公平性标准，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.09.26370024v1)；模型：qoder-cn/dfmodel。

### [Causal relationships between weather variables can hinder model-based inference of their effects on disease transmission.](https://www.medrxiv.org/content/10.64898/2026.12.14.26370434v1)

- 标识：`p-942d574600538733bf8d`；发表：2026-12-15；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究通过模拟不同气候下的呼吸道病毒病例数据，回拟传播模型，考察天气变量间因果关系对天气效应估计的影响，发现温度、露点与相对湿度之间的关联会导致系统性偏倚和可识别性问题。

限制：仅为摘要，基于合成数据的模拟研究；不涉及算法公平性、健康差异或特定人群分组，也未报告真实临床或流行病学验证。

判断：摘要关注传染病传播模型中天气变量的因果识别与估计偏倚，未提出或评估算法公平性、差异或缓解问题；“偏倚”指因果效应估计偏倚而非人群间不公平，且无分组或亚组比较，故不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.14.26370434v1)；模型：qoder-cn/dfmodel。

### [Estimating the hospital burden of respiratory viruses after adjustment for partial virological testing](https://www.medrxiv.org/content/10.64898/2026.12.22.26370830v1)

- 标识：`p-94b45a9bdd42d62e39da`；发表：2026-12-22；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用多中心大学医院2016–2025年常规临床、实验室与行政数据，建立动态病毒清除与分类模型，对急诊就诊、住院和死亡等指标进行校正，以估计因检测不充分而被低估的呼吸道病毒住院负担。

限制：仅有摘要；未涉及任何算法公平性、亚组差异、敏感属性或缓解措施的分析；校正针对的是病毒学检测不完全造成的 ascertainment 偏倚，而非算法偏见。

判断：摘要聚焦呼吸道病毒疾病负担的统计学估计与检测不完全校正，未提出算法公平性问题，未定义受保护群体或亚组发现方案，也无公平性测量或缓解评估，属于非公平性主题的流行病学估计工作，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.22.26370830v1)；模型：qoder-cn/dfmodel。

### [Cardiac Medication Exposure and Long-Term Outcomes in Patients with Fontan Circulation: Insights from the Pediatric Heart Network Fontan Cohort](https://www.medrxiv.org/content/10.64898/2026.12.10.26370187v1)

- 标识：`p-99b53383b9a926fecaba`；发表：2026-12-13；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于Pediatric Heart Network Fontan队列（F1 N=546，F3 N=373），用Cox回归评估Fontan循环患者心脏药物暴露（利尿剂、盐皮质激素受体拮抗剂等）与死亡/移植、心室功能及峰值摄氧量的长期关联，随访中位15.5年。

限制：摘要为纯临床流行病学观察性关联分析，未涉及任何AI/ML模型、算法开发或算法公平性/偏倚评估；缺乏亚组公平性度量、编码分析或缓解方法证据。

判断：研究内容为Fontan循环患者药物暴露与长期临床结局的队列关联分析（Cox回归），既无被评估的AI/算法，也无任何算法公平性、差异、编码或缓解问题；属于明显偏离医学算法公平性主题的临床研究，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.10.26370187v1)；模型：qoder-cn/dfmodel。

### [AI scribes in primary care: a multi-country, mixed-methods deliberative workshop study.](https://europepmc.org/article/MED/43181144)

- 标识：`p-b46cf7fcafdba1284a9c`；发表：2026-12-13；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究通过多国混合方法研讨工作坊，调查54名基层医疗人员对AI环境语音技术（AVT）用于临床文书的可接受性、互操作性与实施障碍，发现其被视为可提升效率与患者中心性，但受EHR整合、语言口音多样性、安全与治理等因素影响。

限制：仅为摘要，属探索性感知调查，样本54人、单次工作坊；未报告任何算法公平性测量、亚组性能指标或缓解方法，公平性仅作为定性主题被附带提及。

判断：研究评估的是基层医生对AI文书的接受度与实施可行性，公平性仅作为语言/口音等伦理治理关切被顺带提及，缺乏明确的算法公平性问题、群体定义或实证公平性测量，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43181144)；模型：qoder-cn/dfmodel。

### [Early postoperative arthrogenic muscle inhibition is associated with worse patient-reported outcomes two years after total knee arthroplasty.](https://europepmc.org/article/MED/43216147)

- 标识：`p-be070b89bcff5cb45c6c`；发表：2026-12-19；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该观察性队列研究评估全膝关节置换术后15天关节源性肌肉抑制（AMI）与2年后患者报告结局（SKV、WOMAC、KSS）的关联，纳入180例患者，未涉及人工智能或公平性分析。

限制：仅有摘要；未涉及任何算法、模型、亚组公平性评估或缓解措施，无法提取公平性证据。

判断：研究为纯临床预后观察队列，考察术后AMI与患者报告结局的关联，既无AI/ML算法评估，也无算法公平性、偏见机制、亚组差异或缓解方法的问题，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43216147)；模型：qoder-cn/dfmodel。

### [Where Does the Alignment Lie? What Language Models and Reading Brains Actually Share](https://arxiv.org/abs/2612.28320)

- 标识：`p-c645c9f793e55fea188f`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究检验语言模型（Pythia、Gemma-3）与阅读时词语级EEG（ZuCo 2.0）预测对齐的来源，使用稀疏自编码器分解，并加入混淆控制、置换检验与无语义基线PWR。结果显示最强相关性主要来自词位置与结构特征，而非语义处理。

限制：仅有摘要，无法核查亚组定义、统计细节与数据可获得性；摘要中未出现任何公平性、差异或敏感属性相关分析。

判断：论文考察的是LLM与脑电预测对齐的混淆控制与可解释性，属于神经语言学/表征分析，未提出算法公平性、差异、亚组或缓解问题，也无受保护属性或亚组发现协议，故超出公平性筛选范围。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.28320)；模型：qoder-cn/dfmodel。

### [Culturally Tailored Interventions for Latino Youth With Type 1 Diabetes: Insights From a Multisite Approach to Bridge Gaps in Care.](https://pubmed.ncbi.nlm.nih.gov/43225054/)

- 标识：`p-d915e60dc428688692f9`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究评估了面向拉丁裔1型糖尿病青少年的文化适配、家庭为中心共享医疗预约模式（LP）的可行性与可接受性，并考察A1C、住院、DKA、严重低血糖等临床结局变化。方法为多中心前后对照的描述性统计、t检验与回归分析，非算法研究。

限制：仅有摘要；无算法/AI模型、无亚组公平性指标或偏倚测量，仅泛泛提及减少儿科糖尿病照护差异，无法支持算法公平性判断。

判断：属文化适配临床干预的可行性与结局评价，未评估任何AI/ML算法，也无算法公平性、亚组绩效差异或偏倚机制分析；结尾的减少差异表述为泛化提及，不构成算法公平性问题。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43225054/)；模型：qoder-cn/dfmodel。

### [Endpoint hierarchy in cell- and gene-based regenerative therapies for knee osteoarthritis: a translational analysis of the DMOAD portfolio](https://europepmc.org/article/PPR/PPR1392188)

- 标识：`p-dea44fc65aa16bf7f301`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究分析2006–2025年ClinicalTrials.gov注册的152项膝骨关节炎DMOAD试验、1308个结局指标，考察结构性与生物学候选终点在全部结局与主要结局中的保留率差异，并比较再生疗法与其它疗法的终点层级分布。

限制：仅有摘要，未提供完整方法学与分类信度细节；研究聚焦终点注册层级与构念一致性，不涉及任何算法性能、偏差或群体差异测量。

判断：研究主题为膝骨关节炎再生疗法/DMOAD临床试验的终点层级与结局放置，属于试验设计与结局测量分析；摘要中虽有“automated classifications”，但未评估任何AI/ML或算法，也未提出算法公平性、群体差异或缓解措施问题，明显超出本综述范围。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1392188)；模型：qoder-cn/dfmodel。

### [Primary and community care service use and hospitalisation among people with dementia in England and Wales in the last three months of life: a mixed-methods secondary analysis](https://www.medrxiv.org/content/10.64898/2026.12.15.26370438v1)

- 标识：`p-f09c171832102cbf3f26`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

一项混合方法二次分析，基于英格兰和威尔士全国代表性死亡回溯调查，考察339名痴呆逝者生命最后三个月的社区照护服务使用与住院关系，并按居住场所（居家/养老院）做亚组分析，结合自由文本访谈主题整合结果。

限制：仅提供摘要，无算法或模型评估内容；亚组仅按居住类型划分，未涉及公平性指标、敏感属性或偏倚测量。

判断：该研究为痴呆临终照护服务利用与住院关联的观察性混合方法分析，摘要中未评估任何AI/ML或算法，也未提出算法公平性、差异、编码或缓解问题，按规则属明显离题，应排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370438v1)；模型：qoder-cn/dfmodel。

### [Neighborhood Opportunity and Asthma-Related Acute Care Utilization Among Children in New York State.](https://pubmed.ncbi.nlm.nih.gov/43242746/)

- 标识：`p-f0f6ad18f76b60e04fed`；发表：2026-12-26；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该回顾性队列研究纳入纽约州57,100名2–17岁哮喘儿童，使用因果森林（doubly robust）估计社区机会指数（COI）总体及14个子域较高机会与哮喘相关急诊/住院利用的调整后差异，并按子域、种族民族亚组和县分析异质性。结果显示黑人/西班牙裔儿童及大城市县的估计降幅更大。

限制：仅摘要级证据：未提供因果森林模型设定、协变量调整细节、子组样本量与置信区间；使用行政数据库，结局依赖就诊记录；未涉及任何算法公平性度量、偏倚评估或缓解方法。

判断：该研究属于社会决定因素与健康差异流行病学分析，因果森林仅为估计工具而非被评估的AI/算法，核心问题不是算法公平性（无模型偏倚、编码、亚组性能差异或公平性度量），故不满足公平性判定标准；仅涉及医疗不平等不足以纳入。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43242746/)；模型：qoder-cn/dfmodel。

### [Disparities in Oropharyngeal Squamous Cell Carcinoma Incidence and Mortality Trends by Sex and Appalachian Status](https://www.medrxiv.org/content/10.64898/2026.12.16.26370682v1)

- 标识：`p-f67e8fa3404ab00165cc`；发表：2026-12-18；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

基于美国癌症统计与SEER数据（2005–2022），分析HPV相关口咽鳞癌发病与发病率基础死亡率在阿巴拉契亚与非阿巴拉契亚地区、性别、年龄及分期上的差异，使用率比与Joinpoint回归评估趋势。

限制：仅为摘要；属流行病学疾病负担差异分析，未涉及任何AI/ML算法或算法公平性评估，无算法开发、数据集或缓解方法信息。

判断：该研究仅描述HPV相关口咽癌的流行病学发病率与死亡率的人群差异，未评估任何AI/ML或算法系统，也未提出算法公平性、编码偏差或缓解问题，属医疗健康不平等而非医学算法公平性研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.16.26370682v1)；模型：qoder-cn/dfmodel。

### [Investigating the associations between renin-angiotensin system drugs and COVID-19 outcomes in over 6 million antihypertensive users from England and Wales](https://www.medrxiv.org/content/10.64898/2026.12.03.26369562v1)

- 标识：`p-02499f584e02d1494140`；发表：2026-12-05；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于英格兰与威尔士逾600万高血压患者的电子健康档案，采用观察性队列与固定效应Meta分析，评估肾素-血管紧张素系统药物（ACEi/ARB）与COVID-19诊断、住院、ICU、通气及死亡结局的关联，并按新用户及族裔分组进行亚组分析。

限制：仅有摘要；未涉及任何算法或AI模型，也无算法公平性、偏倚机制或缓解措施的量化评估；族裔仅作为分层因素报告，未提供分组性能或差异指标。

判断：研究主题为降压药物与COVID-19结局的药物流行病学关联，不包含被评估的AI/ML算法，也不存在明确的算法公平性、差异或缓解问题；族裔分层仅为混杂稳健性检查，不构成算法公平性研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.03.26369562v1)；模型：qoder-cn/dfmodel。

### [The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment](https://europepmc.org/article/PPR/PPR1385781)

- 标识：`p-072907431d51b9388a88`；发表：2026-12-04；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

随机对照实验（N=408）检验诱发愤怒、焦虑、厌恶或平静情绪后，受试者在8个心理健康紧急呼叫摘要中决定派遣警察还是医疗援助时，对带有种族偏置的AI建议的依赖。结果情绪未放大种族偏置，但偏置AI建议导致对黑人呈现者更倾向派警（OR=1.23）；对AI的信任与感知偏置影响依赖程度。

限制：仅摘要：偏置AI建议的具体构造、任务生态效度（模拟呼叫摘要）与样本（Prolific）细节不明；未检验任何纠偏干预的实际效果，结论属相关性分析。

判断：摘要明确给出医疗机构决策任务、被评估的偏置AI建议、种族公平问题、黑白两组及随机实验的量化结果（OR=1.23，CI），满足五项标准；属任务特定的公平性实证评估，非综述或泛泛提及。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1385781)；模型：qoder-cn/dfmodel。

### [TACO: Leveraging Trans-Ancestry Gene Co-Regulation for Transcriptome-Wide Association Studies](https://www.medrxiv.org/content/10.64898/2026.12.14.26370481v1)

- 标识：`p-0fc1469952654bb46523`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

TACO是一个基于汇总统计的跨祖先基因共调控框架，用于转录组关联研究（TWAS），在分离遗传调控表达效应与多效性的同时提升代表性不足人群的检验功效，并报告了I类错误控制与基因发现结果。

限制：摘要未涉及任何算法公平性、亚组差异或偏差测量问题；仅报告统计功效与可重复性，缺少公平性评估设计细节。

判断：该文为遗传学TWAS方法学工作，关注统计功效与多效性混淆，未提出算法公平性/差异/缓解或公平性测量问题，也未定义敏感属性或亚组分析协议，不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.14.26370481v1)；模型：qoder-cn/dfmodel。

### [Early Antibiotic Exposure in Necrotizing Pancreatitis Is Associated With Higher Mortality and Complication Rates.](https://europepmc.org/article/MED/43163999)

- 标识：`p-16d431d00ad64f002c34`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于TriNetX多中心回顾性队列（7413对倾向评分匹配患者），评估急性坏死性胰腺炎患者早期抗生素暴露与30天死亡率及并发症的关联，发现抗生素组死亡率和各类并发症发生率更高，提示抗菌药物管理的重要性。

限制：仅为摘要；无人工智能/算法干预或公平性分析，属临床流行病学观察性研究，且作者承认结果可能反映基线病情严重度差异等残余混杂。

判断：摘要研究早期抗生素暴露与坏死性胰腺炎死亡率的关联，属临床预后/抗菌药物管理主题，不涉及任何AI/ML算法、公平性评估或分组差异测量，与医学算法公平性范围无关。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43163999)；模型：qoder-cn/dfmodel。

### [MRI-based dental maturity in newborns reflects prenatal exposures and predicts timing of primary tooth eruption.](https://pubmed.ncbi.nlm.nih.gov/43153520/)

- 标识：`p-1bc548328902f33c5221`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

本研究利用新生儿脑MRI训练3D U-Net分割牙列，提取牙齿体积、矿化及牙弓几何特征，预测出生后月经龄并构建校正后的牙龄差（TAG），在1,644例扫描中评估其与产前暴露及乳牙萌出时间的关系。

限制：仅基于摘要；未报告不同性别、种族、社会经济地位等群体的算法性能差异或公平性指标，也未说明公平性缓解或亚组评估设计。

判断：论文是新生儿牙龄MRI分割与年龄预测方法研究。所谓“bias-corrected”指标和TAG的性别差异属于预测偏差校正或生物学发育差异，并未提出算法公平性问题，也未评估亚组性能差异或公平性缓解措施，因此不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43153520/)；模型：qoder-cn/dfmodel。

### [Finance and fertility forty years after Warnock.](https://pubmed.ncbi.nlm.nih.gov/41395971/)

- 标识：`p-21d7c3a938e20a6b8d8d`；发表：2025-12-15；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为观点/评论性文章，讨论出版Warnock报告四十年后私募股权与风险资本进入辅助生殖领域，重塑IVF的组织、实践与定价、劳动力、临床研究与培训，并提及AI胚胎选择、DIY生育应用等技术创新如何被金融逻辑框定，呼吁更新监管框架。

限制：摘要仅为论述性评论，未提供针对特定医疗算法的公平性定义、分组分析、指标或实证测量，也未报告任何算法性能或子群体结果数据。

判断：文章聚焦生育医学的金融化与资本影响，AI胚胎选择仅作为现象性列举出现；缺少被评估的算法、明确的公平性/差异问题、群体属性或子群发现方案，也无任何实证或测量评估，不满足五项纳入标准，属于非技术性评论。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41395971/)；模型：qoder-cn/dfmodel。

### [AI governance for West African health systems in transition.](https://pubmed.ncbi.nlm.nih.gov/43187652/)

- 标识：`p-256825a9868fe520e82a`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该文提出面向西非卫生系统的“转型适配型”AI治理框架，主张按序部署AI干预并建设监管能力，以心血管照护为例列出情境化验证、部署后监测和区域数据与采购协调三项优先事项。

限制：仅为观点/评论性文章，摘要未提供具体算法、亚组指标、实证评估或可复现的公平性测量方案；心血管照护仅作示例性提及。

判断：属于AI治理与公平性政策评论，未针对具体医学疾病或任务提供实质性算法公平性分析（无亚组指标、机制或评估框架），不满足五个证据标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43187652/)；模型：qoder-cn/dfmodel。

### [Substance Use, Mental Health, and Health care Disparities in Transgender Adolescents.](https://europepmc.org/article/MED/43102452)

- 标识：`p-280b09970b4acd990ff4`；发表：2026-11-27；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

基于TriNetX数据库的回顾性配对队列研究，比较跨性别与性别多元青少年与顺性别同龄人在物质使用障碍、精神健康障碍及医疗服务利用上的差异，采用倾向性评分匹配与比值比分析；发现跨性别组患病率与就诊率更高，抑郁介导了大部分差异（大麻与致幻剂除外）。

限制：摘要仅呈现观察性流行病学关联，未涉及任何AI/ML算法或模型评估，也无亚组性能、编码偏差、缓解方法等算法公平性测量；诊断依赖ICD编码与电子病历记录，无法支持算法公平性判断。

判断：该研究是临床流行病学层面的健康差异与医疗服务利用分析，未评估任何算法或AI模型，缺乏算法公平性/亚组性能/缓解措施等问题；属于医疗不平等描述而非医学算法公平性研究，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43102452)；模型：qoder-cn/dfmodel。

### [Clinical and molecular characteristics associated with megakaryocytic dysplasia in patients with myelodysplastic syndromes.](https://pubmed.ncbi.nlm.nih.gov/43043920/)

- 标识：`p-35e6e11c24cb884c5eeb`；发表：2026-11-17；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

研究回顾性分析169例骨髓增生异常综合征患者的骨髓形态学，比较巨核细胞发育异常阳性与阴性组的血液学、细胞遗传学及突变特征，发现EZH2突变是唯一独立相关的分子因素。

限制：摘要仅报告统计学分析，未涉及任何算法模型或公平性评估；样本量较小，结论需在更大队列中验证。

判断：该文为骨髓增生异常综合征的临床与分子相关性研究，不包含算法模型、算法公平性、亚组差异测量或缓解方法等要素，与医学算法公平性主题无关。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43043920/)；模型：qoder-cn/dfmodel。

### [Subthalamic Deep Brain Stimulation Modulates Disparity-Driven but not Blur-Driven Vergence in Parkinsons Disease](https://www.medrxiv.org/content/10.64898/2026.12.10.26370184v1)

- 标识：`p-3fabd793c0818b4df6fd`；发表：2026-12-13；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该摘要研究丘脑底核脑深部电刺激（STN DBS）对帕金森病患者双眼视差-模糊与单纯模糊聚散运动的影响，并做探索性预测分析（留一患者交叉验证），发现DBS偏向调节视差驱动聚散。

限制：仅有摘要，未涉及任何算法公平性、亚组差异或缓解方法；文中的“disparity”指双眼视差而非健康差异，预测分析无分组或公平性评估。

判断：该研究是神经生理/眼科运动功能与DBS疗效的临床研究，探索性预测分析仅为刺激后反应预测，未提出算法公平性问题，也无分组比较、亚组发现或公平性度量，故不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.10.26370184v1)；模型：qoder-cn/dfmodel。

### [Multidimensional health disparities by insurance status among adults in post-conflict Liberia: a cross-sectional study across four counties](https://www.medrxiv.org/content/10.64898/2026.12.04.26369656v1)

- 标识：`p-6ed52f2089f8a2f8cd3c`；发表：2026-12-06；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为利比里亚四县横断面调查，比较参保与未参保成年人在疼痛、功能障碍、社会参与及幸福感等PROMIS/WHODAS/WHO-5指标上的差异，并呼吁全民医保设计纳入非正规部门与心理健康福利。

限制：摘要仅涉及保险状态与患者报告结局的流行病学差异，未描述任何AI/ML模型或算法，也未提出算法公平性度量、子群发现或缓解方法；横断面设计无法推断因果。

判断：研究考察的是保险覆盖与多维健康结局的人群健康差异，属于卫生服务与健康不平等议题，不含被评估的算法/AI系统，也无算法公平性测量或缓解问题，按规则不满足algorithm与fairness两项核心标准，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.04.26369656v1)；模型：qoder-cn/dfmodel。

### [Renal function adjusted pTau217 improves diagnostic performance and cost-efficiency for detection of amyloid pathology](https://www.medrxiv.org/content/10.64898/2026.12.15.26370568v1)

- 标识：`p-72cfb9f450fa269dd043`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

研究在五个队列（HABS-HD、WRAP、ADNI、CAM、MCSA，共2780人）中评估用eGFR对血浆pTau217做残差校正以检出Aβ PET阳性淀粉样病理的效果。低eGFR与pTau217升高相关而与Aβ PET无关；校正后总体AUC提升0.8%，需确认性PET减少4.4%，成本效益提高，CKD亚组改善最明显（AUC+2.1%，假阳性减少63.2%）。

限制：仅有摘要，未提供校正模型细节、阈值设定、验证方案或代码数据；改善以诊断效能和成本为主，未做受保护属性或公平性指标的统计检验；HABS-HD虽属健康差异队列，但未报告按种族/族裔的分层结果。

判断：该研究针对肾功能（eGFR）这一生物学混杂因素校正pTau217以提升Aβ PET诊断准确性与成本效益；CKD亚组改善属诊断效能与亚组性能分析，不构成明确的算法公平性、偏倚或缓解问题。虽报告种族/族裔构成及使用健康差异队列，但未提出公平性测量、分层公平性比较或偏倚缓解设计，不符合准入公平性判据。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370568v1)；模型：qoder-cn/dfmodel。

### [Approximating full sample likelihoods from case-control rare variant summary statistics](https://www.medrxiv.org/content/10.64898/2026.12.08.26369872v1)

- 标识：`p-74c367f4a56bcae1a419`；发表：2026-12-10；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文提出渐近轮廓对数似然（APLL）方法，仅利用病例-对照罕见变异负荷检验的汇总统计量来近似全样本轮廓似然，用于跨队列荟萃分析、基因集富集分析和经验贝叶斯效应估计，并发布开源包rvlrs。

限制：仅依据摘要评估；摘要未涉及任何人群公平性、亚组差异或算法偏倚分析，也未提供公平性测量或缓解措施的证据。

判断：该文属于统计遗传学方法研究，关注罕见变异负荷检验汇总统计量的似然近似与荟萃分析精度，未提出或检验任何算法公平性、差异或偏倚问题，缺少明确分组属性与公平性评价证据，故不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.08.26369872v1)；模型：qoder-cn/dfmodel。

### [FAIR assessment of a published biomedical dataset: evaluating the impact of metadata enrichment and repository migration.](https://europepmc.org/article/MED/43148414)

- 标识：`p-8e5f85f42e21adebafb3`；发表：2026-12-06；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为一篇案例研究，评估已有药物数据集在元数据丰富与仓库迁移（Harvard Dataverse→Zenodo）后FAIR评分的变化，使用FAIR-Checker、F-UJI及人工评估比较三阶段得分。

限制：摘要仅涉及数据管理层面的FAIR（可发现、可访问、可互操作、可复用），未涉及任何临床算法、群体属性或算法公平性指标；也未给出与医疗公平性相关的机制或评估设计。

判断：文中的FAIR指数据可发现性/可访问性/互操作性/可复用性，与算法公平性（fairness）无关；摘要未出现生物医学算法、受保护群体、子组差异或公平性缓解/度量内容，属于离题数据治理研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43148414)；模型：qoder-cn/dfmodel。

### [Speech Heterogeneity and Functional Connectivity in Individuals at Clinical High Risk of Psychosis.](https://pubmed.ncbi.nlm.nih.gov/43117736/)

- 标识：`p-97256bd34bbdbfbc7fa3`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

利用AMP精神分裂症项目24个站点425名参与者（343名临床高风险者与82名对照）的开放式访谈语言特征进行共识聚类，识别出语言复杂度较低与较高的两个亚组，并关联阴性症状、认知表现与静息态fMRI功能连接改变。

限制：仅为摘要，未见任何算法公平性、受保护属性或群体差异评估；亚组为临床表型聚类而非敏感属性分组，无法判断编码或下游公平性问题。

判断：研究聚焦言语异质性分层与神经连接机制，属临床生物标志物/聚类分析；未提出算法公平性问题，无敏感属性、亚组公平性指标或缓解方法，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43117736/)；模型：qoder-cn/dfmodel。

### [What did we learn from the first prospective, randomized, double-blind, placebo-controlled study of epalrestat therapy in pediatric participants with Phosphomannomutase 2 Deficiency (PMM2-CDG)?](https://www.medrxiv.org/content/10.64898/2026.12.22.26371242v1)

- 标识：`p-9ba92ea59c108ffa298f`；发表：2026-12-23；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

一项针对PMM2-CDG儿童的随机双盲安慰剂对照试验，评估依帕司他对尿山梨醇、抗凝血酶III活性和ICARS复合终点的作用；主要终点组间无显著差异，事后基因型分层提示可能的应答亚组，并报告了肝纤维化。

限制：仅摘要，无任何机器学习或算法模型，也未报告按种族、性别、年龄等敏感属性的公平性评估、亚组差异度量或偏倚缓解证据。

判断：该文为PMM2-CDG药物随机对照试验，仅涉及临床终点与基因型分层精准医学，缺乏算法或AI模型、算法公平性问题、群体属性定义与公平性测量评价，五项标准仅医学任务成立，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.22.26371242v1)；模型：qoder-cn/dfmodel。

### [Subjective wellbeing and mortality in adults from 25 high-income, middle-income, and low-income countries: a prospective cohort study.](https://pubmed.ncbi.nlm.nih.gov/43139054/)

- 标识：`p-a614a7862e1fe1074621`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

PURE前瞻性队列研究，纳入25个国家86454名成人，用Cantril梯形量表评估主观幸福感（SWB）与全因死亡率的关系。校正混杂后SWB每升高1分死亡风险降低13%，关联随国家收入、地区和年龄而异。

限制：摘要仅报告观察性队列的关联结果，未涉及任何算法、模型或公平性评估；无亚组公平性指标、也无干预或缓解方法证据。

判断：本文为主观幸福感与死亡率的流行病学队列研究，未评估任何AI/ML算法，也无算法公平性、偏差测量或缓解问题，与医学算法公平性综述范围无关。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43139054/)；模型：qoder-cn/dfmodel。

### [The C-reactive protein to lymphocyte ratio and 28-day mortality in critically ill patients with sepsis: a retrospective propensity score-matched cohort study.](https://pubmed.ncbi.nlm.nih.gov/43011466/)

- 标识：`p-a8215224fac5c572c2b3`；发表：2026-11-11；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

基于MIMIC-IV数据库的回顾性队列研究，分析脓毒症患者C反应蛋白与淋巴细胞比值（CLR）与28天及长期全因死亡率的关联，采用倾向评分匹配、Cox回归和限制性立方样条。

限制：仅有摘要；未涉及任何算法公平性、亚组差异或偏倚机制，亚组分析仅用于检验交互效应，非公平性评估。

判断：研究为脓毒症生物标志物与死亡率的预后关联分析，无AI/ML算法公平性、群体差异测量或缓解方法，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43011466/)；模型：qoder-cn/dfmodel。

### [A Foundational Exome Resource for Jordan: Regional Ancestry, Novel Variants, and Implications for Clinical Variant Interpretation](https://www.medrxiv.org/content/10.64898/2026.05.23.26353895v2)

- 标识：`p-aafd1a9d60dd6ff1469a`；发表：2026-11-29；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究对90名约旦健康个体进行全外显子测序，分析66名无关个体的地区祖先成分与新颖变异，并比对七个群体数据库及ClinVar，讨论其对临床变异解读和VUS的影响。

限制：摘要仅描述群体数据库代表性不足与变异注释结果，未涉及任何算法、模型或亚组性能比较，也无公平性评估指标、阈值或缓解方法。

判断：属于群体基因组资源描述；虽提及中东人群在基因组数据库中代表性不足，但未评估AI/ML算法，也无算法公平性度量或缓解方案，不符合算法公平性五项标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.05.23.26353895v2)；模型：qoder-cn/dfmodel。

### [Early Postoperative NLR Change and Breast Cancer Recurrence: A Retrospective Day-30 Landmark Cohort Study.](https://europepmc.org/article/MED/43068077)

- 标识：`p-afc8f01de52bcdee3f90`；发表：2026-11-17；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

单中心回顾性队列（518例乳腺癌术后女性），评估术后第21-30天NLR相对术前变化与复发/转移的关联，Cox模型显示每标准差log NLR变化HR 2.04（95%CI 1.66-2.50），并探索性比较加入T0测量后的C统计量提升。

限制：摘要未涉及任何AI/ML算法、亚组公平性评估或偏倚机制分析；仅为单中心预后生物标志物关联研究，自身亦声明不能建立临床预测模型。

判断：研究为术后NLR变化与乳腺癌复发转移的预后关联分析，虽为临床任务且含经验性统计评估，但未评估任何AI/ML算法，也未提出算法公平性、差异、编码或缓解问题，无分组比较，属离题。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43068077)；模型：qoder-cn/dfmodel。

### [DiabetIA: A Longitudinal Electronic Health Record Dataset for Diabetes Research from Mexico](https://www.medrxiv.org/content/10.64898/2026.11.24.26368871v1)

- 标识：`p-b1fb4470bfdcf4342ee3`；发表：2026-11-26；发现：2026-11-28
- 主题：EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

该文发布墨西哥IMSS初级保健纵向电子病历数据集DiabetIA，覆盖6家家庭医学单位、136,674名成人、2005–2020年逾320万次就诊，按两年窗口整理人口学、ICD-10诊断、体测、生命体征、化验与处方，并以次年2型糖尿病诊断为预测目标，面向代表性不足人群的慢病预测研究。

限制：仅为数据集描述性摘要，未见任何算法或模型被评估，也未见按亚组（如族裔、社会经济地位、机构）开展的公平性测量、编码偏差或缓解方法；技术验证只涉及完整性、合理性、一致性、时间覆盖与调查一致性。

判断：摘要主体是电子病历数据集的构建与质量验证，虽提及服务“代表性不足人群”，但无任何明确的算法公平性/差异/编码/缓解或公平性测量问题，也未定义受保护属性或亚组发现方案，公平性仅属附带提及，故按规则排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.24.26368871v1)；模型：qoder-cn/dfmodel。

### [Development and validation of a cuff size prediction model for pediatric blood pressure measurement outside the office.](https://pubmed.ncbi.nlm.nih.gov/42207271/)

- 标识：`p-ba6fa6408cc8bbe26dd7`；发表：2026-05-28；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用NHANES数据开发并验证了基于电子健康记录（年龄、性别、身高、体重）预测儿童中臂围度及血压袖带尺寸的回归模型，推导队列34,517人，外部验证107人，袖带尺寸总体一致率83.2%。

限制：仅摘要；未涉及任何算法公平性、亚组性能差异或偏见测量分析，仅将年龄、性别等作为预测变量。

判断：研究为袖带尺寸预测模型的开发与验证，缺少明确的算法公平性/差异/编码/缓解或公平性测量问题，也无亚组分析方案，仅将人口学变量作为常规预测因子，故不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42207271/)；模型：qoder-cn/dfmodel。

### [Testing the explainers: simulation-validated attribution maps of brain age in normal aging and Alzheimer's disease](https://www.medrxiv.org/content/10.64898/2026.12.22.26371258v1)

- 标识：`p-c1f709378ba4f885bd31`；发表：2026-12-23；发现：2026-12-26
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在结构MRI上训练3D EfficientNet-B1预测脑年龄，并用半合成仿真验证七种XAI归因图的可靠性；随后比较认知正常与MCI/AD参与者的体素级归因差异。

限制：仅有摘要；未提出算法公平性问题，未报告受保护属性、公平性指标或缓解措施；临床组间归因差异不等于算法公平性评估。

判断：研究重点是脑年龄模型的XAI仿真验证及临床诊断组间归因模式比较，未明确涉及算法公平性、受保护群体差异、公平性测量或缓解方法，故不属于医学算法公平性研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.22.26371258v1)；模型：qoder-cn/dfmodel。

### [Artificial Intelligence Applications in General Surgery in the United States of America: A Bibliometric Analysis.](https://pubmed.ncbi.nlm.nih.gov/42104780/)

- 标识：`p-d329a221375326aba663`；发表：2026-05-09；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

对美国普通外科领域近五年人工智能研究进行文献计量分析，纳入59篇文献，统计作者、期刊、主题分布与资助模式，发现研究集中于手术流程识别与临床决策支持，资助偏向临床可应用方向。

限制：摘要为文献计量统计，未涉及任何算法性能评价、亚组指标或公平性测量；'equity-focused'仅作结尾倡议，无具体分析。

判断：该文为普通外科AI研究的文献计量学分析，仅统计发文量、主题、期刊与资助分布；公平性仅在结论中以'equity-focused AI development'一词被附带提及，没有针对特定疾病或任务的实质性公平性分析、亚组测量或偏倚机制探讨，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42104780/)；模型：qoder-cn/dfmodel。

### [Endovascular Thrombectomy vs Standard Medical Management for Acute Posterior Cerebral Artery Occlusion Stroke: A Multicenter Registry.](https://europepmc.org/article/MED/43191935)

- 标识：`p-d6f1b2f9fb7174237bc3`；发表：2026-12-15；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为多中心回顾性注册研究，比较急性大脑后动脉闭塞患者血管内取栓与标准药物治疗的90天功能结局，采用倾向评分加权分析。

限制：摘要未涉及任何算法或机器学习模型，也未涉及公平性、亚组差异或偏倚机制的算法层面分析。

判断：属临床治疗比较研究，无AI/ML算法被评估，也无算法公平性、差异或缓解措施问题，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43191935)；模型：qoder-cn/dfmodel。

### [Mortality and In-Hospital Costs After Surgical Treatment of Periprosthetic Femoral Fractures Following Hip Arthroplasty: A Retrospective Single-Centre Cohort Study.](https://europepmc.org/article/MED/43091652)

- 标识：`p-dae01bfbcd68295e55a8`；发表：2026-11-17；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为单中心回顾性队列，分析74例髋关节置换术后假体周围股骨骨折患者，用Cox回归评估年龄、ASA分级、Vancouver分型及手术方式与死亡率的关联，用Gamma回归分析住院费用。

限制：摘要仅涉及临床预后与费用统计，未涉及任何AI/ML算法、公平性评价或受保护人群亚组分析；样本量小（15例翻修）。

判断：主题为骨科手术结局与住院费用的观察性队列研究，属临床预后分析，不含算法公平性、亚组差异或偏倚测量问题，明显超出范围。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43091652)；模型：qoder-cn/dfmodel。

### [Racial Composition and Single-Input Dominance in the First Hospice Special Focus Program Cohort.](https://pubmed.ncbi.nlm.nih.gov/42895138/)

- 标识：`p-e2c8854d96deaa4b99ad`；发表：2026-10-19；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

横断面分析2024年全部7115家活跃临终关怀机构，检验SFP复合遴选算法与机构规模、患者种族构成及独立质量指标HVLDL的关联，并分解入选机构评分输入，发现遴选常由单一输入主导且不成比例地影响服务黑人患者的机构。

限制：仅基于摘要，缺少模型权重、阈值及完整统计细节；研究为横断面关联，不能确立因果；未说明是否调整全部混杂因素，也未提供亚组绩效或校准公平性指标。

判断：摘要明确评估了用于临终关怀监管的复合算法，并按种族构成比较遴选差异、分解评分来源，属于有实证测量的医疗运营算法公平性审计，五项标准均有直接证据。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42895138/)；模型：qoder-cn/dfmodel。

### [Transcriptomic and Genomic Sequencing of South African Colorectal Cancer Patients Reveal Population-Specific Insights and Variants](https://www.medrxiv.org/content/10.64898/2026.11.19.26368287v1)

- 标识：`p-e6b93890dd296d0551c1`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

对32例南非结直肠癌样本行转录组测序、12例行全基因组测序，鉴定肿瘤与正常组织差异基因、CMS亚型分布差异及新突变，强调非洲人群在CRC基因组研究中代表性不足，服务群体特异性精准肿瘤学。全篇未涉及算法模型或算法公平性分析。

限制：仅有摘要，样本量小（RNA测序32例、全基因组测序12例）；缺少算法模型、公平性指标、亚组性能比较或偏倚缓解设计，无法评估任何算法层面的公平性。

判断：该研究属非洲人群CRC基因组/转录组资源建设与分子标志物发现，人群代表性不足属基因组学抽样差异而非算法公平性问题；摘要中未被评估的AI/ML算法，亦无公平性定义、指标或缓解措施，故按规则排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.19.26368287v1)；模型：qoder-cn/dfmodel。

### [Analytical And Workflow Performance Of The Beckman Coulter Dxi 9000 With Lumi-Phos Pro: A 36-Assay Paired Comparison With The Dxi 800](https://www.medrxiv.org/content/10.64898/2026.12.17.26370721v1)

- 标识：`p-f5f27bb014539dd71a16`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在临床实验室中比较 Beckman Coulter DxI 800 与 DxI 9000（Lumi-Phos PRO 底物）两种免疫分析平台，纳入36个项目、757对配对样本，采用Bland-Altman与Passing-Bablok回归评估方法学一致性，属分析性能与工作流评估。

限制：摘要未涉及任何算法或AI模型，也未涉及公平性、亚组差异或偏差机制分析；仅为平台分析性能方法学比较，缺乏公平性相关设计与证据。

判断：该文为免疫分析仪器的分析性能方法学比较（配对方法学一致性评估），不含AI/ML或算法评估，也无任何算法公平性、差异、编码或缓解问题，与医学算法公平性研究范围无关。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.17.26370721v1)；模型：qoder-cn/dfmodel。

### [Good Enough to Sequence: Fluorometry-Guided Salvage of Low-Volume and Compromised Paediatric DNA in Custom Amplicon Next-Generation Sequencing.](https://pubmed.ncbi.nlm.nih.gov/43028320/)

- 标识：`p-f773c3a00472650dfad3`；发表：2026-10-22；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究回顾性分析314例儿科样本在16个自定义扩增子面板上的测序质控数据，比较Qubit与Nanoquant定量差异，按输入量与A260/280分组评估文库产出、测序深度及覆盖质控指标，并构建文库失败的ROC预测阈值。

限制：仅提供摘要；样本按DNA输入量与纯度分组，未涉及任何敏感属性或算法公平性/偏倚分析；最佳阈值在同队列中推导并验证，代表性亚组样本量小且检验效能不足。

判断：全文为儿科DNA定量与扩增子NGS文库质控的方法学评估，分组变量为DNA浓度与A260/280纯度，属于技术质控分层而非算法公平性研究；摘要中无任何人群公平性、偏倚测量或缓解问题的证据，不符合纳入的五项标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43028320/)；模型：qoder-cn/dfmodel。

### [Age moderates resting-state functional connectivity alterations in chronic low back pain](https://www.medrxiv.org/content/10.64898/2026.11.26.26369098v1)

- 标识：`p-fe0d60e55e16e2b3fbd0`；发表：2026-11-29；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

研究比较45例慢性下腰痛患者与34名年龄性别匹配健康对照的静息态功能连接与灰质体积，发现年龄与队列在注意、视觉及感觉运动网络连接上存在交互作用，提示年龄应作为效应修饰变量而非单纯混杂因素。

限制：仅摘要；为神经影像统计分析，未涉及AI/ML算法评估、算法公平性指标或缓解方法；年龄是统计效应修饰因素而非公平性敏感属性。

判断：论文研究年龄与队列对静息态功能连接和灰质体积的交互作用，属于神经影像统计与机制研究；未评估AI/ML算法，亦无算法公平性、亚组差异或缓解问题，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.26.26369098v1)；模型：qoder-cn/dfmodel。

### [Density Peak Clustering: A Systematic Survey of Methods, Applications, Challenges, and Future Research Directions](https://europepmc.org/article/PPR/PPR1352750)

- 标识：`p-21c05110656354a438ee`；发表：2026-10-27；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

系统综述密度峰值聚类（DPC）2014—2026年的方法演进、八大方法族、应用领域与挑战，仅在未来方向中顺带提及公平性，未涉及医学任务或算法公平性评估。

限制：仅为摘要级信息，无具体疾病或临床任务，无分组、公平性指标、偏差机制或实证测量证据。

判断：该文为通用无监督聚类方法综述，仅在“公平性感知”等未来方向中一笔带过，无具体医学疾病/任务，也无实质性算法公平性分析或评估，属无关提及类文献。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1352750)；模型：qoder-cn/dfmodel。

### [What Factors Influence Hospital Admission for Mandible Fractures in Emergency Departments Across the United States?](https://pubmed.ncbi.nlm.nih.gov/42235594/)

- 标识：`p-2929aa6bb236b998782c`；发表：2026-05-21；发现：2026-11-14
- 主题：EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

利用2022年美国全国急诊样本回顾性分析下颌骨骨折患者的住院预测因素，多变量logistic模型显示男性、多发骨折、合并面中部骨折和枪伤与住院相关，无保险患者住院概率较低。

限制：摘要仅报告预测因素关联，未评估算法公平性、亚组性能差异或缓解措施；无保险与住院差异属医疗可及性/社会经济因素，未构成算法公平性分析。

判断：研究为住院预测因素的流行病学/临床分析，虽涉及无保险和性别等变量，但未提出或测量算法公平性问题，也未进行公平性评估或缓解；“改善公平”仅为泛化建议。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42235594/)；模型：qoder-cn/dfmodel。

### [Promoting Just Culture: Implementing a Medication Error Reporting Process in Nursing Education.](https://pubmed.ncbi.nlm.nih.gov/42089774/)

- 标识：`p-442a05aaacc8e4189c99`；发表：2026-05-06；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

一项护理教育质量改进项目：通过标准化用药错误报告流程（含事件上报系统、复盘工具、学生行为分类算法及第二受害者支持）提升教师处理用药错误的信心，并营造公正文化。

限制：仅为摘要；项目是护理教育中的质量改进与流程实施，未涉及AI/ML算法评估，也无针对任何模型或算法的公平性、亚组差异或缓解措施的实证测量。

判断：主题为护理教育中的用药错误上报流程与公正文化，文中“算法”指学生行为分类的管理规则，而非被评估的AI/ML算法；全文未提出算法公平性问题、受保护群体或亚组评估，与医学算法公平性研究范围不符。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42089774/)；模型：qoder-cn/dfmodel。

### [Toward Clinically Trustworthy Deep Learning in Cardiology: A Unified Mathematical Synthesis of Representation, Optimization, and Reliability.](https://europepmc.org/article/MED/43028492)

- 标识：`p-4ba526797d8b268917d7`；发表：2026-11-02；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

系统综述79篇心脏病学深度学习文献，指出预测精度与临床可靠性存在落差，并提出统合表示学习、优化与可信性（含公平性）的纯理论数学审计框架。

限制：仅摘要；属理论综述，作者自述所提指标纯为理论、非实际临床指标，未报告亚组公平性测量、偏倚机制或缓解方法对比。

判断：该文为心脏病学可信深度学习综述，聚焦不确定性、鲁棒性、校准与可解释性；公平性仅作为可信性概念之一被列举，未提供针对具体疾病或任务的亚组指标、偏倚机制、评测框架或缓解方法比较，也无实证测量，属附带提及，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43028492)；模型：qoder-cn/dfmodel。

### [Contribution of artificial intelligence research to the development of inclusive applications for people with disabilities: A scoping review (2015-2025).](https://europepmc.org/article/MED/42879324)

- 标识：`p-5ff397bb1086a10ff761`；发表：2026-10-15；发现：2026-11-14
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

该范围综述（2015-2025）系统检索93项研究，评估AI在健康领域对残障人士的包容性与公平性，发现仅约12.9%研究采取具体公平措施、6.5%让残障人士参与共同设计。

限制：摘要仅提供范围综述概括；未指明具体疾病或临床任务，也未给出针对该任务的亚组指标、偏倚机制或具体公平性评估框架，证据细节不足。

判断：该文为范围综述，但未明确具体疾病或临床任务，公平性分析为跨研究比例汇总和一般性公平建议，缺少特定医疗任务下的详细算法公平性分析，按综述纳入规则排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42879324)；模型：qoder-cn/dfmodel。

### [Advancing Equitable and Trustworthy AI in Breast Cancer Detection Through Interpretable Deep Learning](https://europepmc.org/article/PPR/PPR1361567)

- 标识：`p-6c2d4e6ce2f485ff83ff`；发表：2026-11-06；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该PRISMA系统综述综合50项研究，聚焦乳腺X线摄影（mammography）深度学习检测中的公平性问题，强调黑人女性、老年及高乳腺密度人群代表性不足，提出“推理偏差”概念及基于IoU、熵和KS统计的热图偏差评估框架，并列出五项研究空白。

限制：仅基于摘要，无法核查纳入50项研究的质量、具体亚组数据与偏倚风险；所提多指标热图偏差框架为拟议方案，摘要未显示已完成实证验证；综述结论的稳健性需全文确认。

判断：摘要以乳腺X线摄影乳腺癌检测为具体任务，评估CNN/ViT深度学习模型，明确提出跨种族、年龄和乳腺密度的公平性问题，并以PRISMA系统综述50项研究作为综合证据；其“推理偏差”概念和IoU/熵/KS热图指标框架构成针对该任务的实质性公平性分析，符合综述的纳入条件。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1361567)；模型：qoder-cn/dfmodel。

### [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review and a Proposed Minimum Evaluation Checklist.](https://europepmc.org/article/MED/42933376)

- 标识：`p-8133fbf008b01c6049b4`；发表：2026-10-26；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

该范围综述梳理29项医学视觉语言模型可信度评估研究，涵盖鲁棒性、幻觉、分布偏移、视觉 grounding、可解释性、公平性等8个维度，并提出MiTEC最低评估清单；公平性仅在13.8%的研究中被评估，亚组分析少见。

限制：仅基于摘要；未给出具体疾病或任务、受保护属性、公平性定义或亚组指标，无法确认对特定医学任务有实质性公平性分析。

判断：该文是泛化的可信度评估综述，公平性仅作为8个维度之一被统计提及；摘要未提供具体医学任务、受保护属性定义或详尽的公平性分析，属于附带提及，按规则排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42933376)；模型：qoder-cn/dfmodel。

### [Explainable and Trustworthy AI for Diabetic Retinopathy: A Systematic Review and Diagnostic Meta-analysis](https://europepmc.org/article/PPR/PPR1350140)

- 标识：`p-9830d51967755c683818`；发表：2026-10-26；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

系统综述与诊断性Meta分析，评估糖尿病视网膜病变（DR）的可解释与可信AI方法：检索2022–2026年研究，10项纳入、6项提供2×2数据，合并Any-DR检测敏感度0.9842、特异度0.9760；指出可解释性验证、外部验证、校准、亚组公平性、隐私与前瞻性人机评估证据不足。

限制：摘要仅在并列局限清单中出现一次“subgroup fairness”并给出通用建议，未报告任何亚组指标、偏差机制、公平性评估框架或缓解方法比较，也未指明受保护属性或公平性结局，无法判断是否存在实质性公平性分析。

判断：该文属具体疾病任务（DR深度学习检测与分级）的综述/Meta分析，符合综述的对象条件，但公平性仅作为与校准、隐私并列的一句局限提及，并附通用“需公平性评估”建议，缺乏亚组指标、机制、框架或缓解方法比较等实质性公平性分析，属偶然提及，按规则排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1350140)；模型：qoder-cn/dfmodel。

### [Machine Learning to Assess Stimulant Therapy Risk for Stimulant Use Disorder.](https://europepmc.org/article/MED/43186166)

- 标识：`p-a604b406485c915ee207`；发表：2026-12-14；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Trustworthy multilevel information fusion for glioma prognosis: A systematic survey and meta-analysis of data, architectures, evaluation, and clinical translation.](https://europepmc.org/article/MED/43204984)

- 标识：`p-f29510fa2cdf66c12a4f`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Automated Clinical Summary Generation from interRAI Assessments Using Large Language Models: A Multi-Method Evaluation of Quality, Safety, and Equity](https://arxiv.org/abs/2612.34436)

- 标识：`p-12526c1b6245f09566df`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [A healthy food prescription incentive program did not improve glycemia in adults with diabetes and food insecurity: A pragmatic randomized controlled trial](https://www.medrxiv.org/content/10.64898/2026.12.16.26370574v1)

- 标识：`p-37da09d1af98ebc68e36`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Evaluating large language models for clinical decision support in resource-constrained settings: protocol for a multicountry prospective observational platform study with a primary healthcare use case (silentMOOVE)](https://www.medrxiv.org/content/10.64898/2026.12.16.26370656v1)

- 标识：`p-3aeba84a9a35dca53b78`；发表：2026-12-18；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Natural history and prognostic factors in adults with telomere biology disorders](https://www.medrxiv.org/content/10.64898/2026.12.06.26369786v1)

- 标识：`p-5af9b0924eb552adafc3`；发表：2026-12-08；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Sleep staging from smartphone audio: the Sleep Cycle algorithm against at-home polysomnography in a community and clinical sample](https://www.medrxiv.org/content/10.64898/2026.12.17.26370749v1)

- 标识：`p-93a4107722dfc3ba4aaa`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Long-term clinical and patient-reported outcomes after multicomponent interventions for type 2 diabetes: follow-up of the INDICA multiarm cluster randomized controlled trial](https://www.medrxiv.org/content/10.64898/2026.12.18.26370841v1)

- 标识：`p-ae8fb901cd0bb6a27b19`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Untargeted plasma metabolomic profiling of cognitive impairment in an elderly Latino community-based cohort](https://www.medrxiv.org/content/10.64898/2026.12.17.26370803v1)

- 标识：`p-c3632b532826981f9941`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Health equity was not at the forefront: Characterizing the role of Health Equity in COVID-19 to support pandemic preparedness](https://www.medrxiv.org/content/10.64898/2026.12.22.26371148v1)

- 标识：`p-e86250c2cd6cc25f1193`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Protocol for the development of sex specific population attributable risks for all-cause dementia](https://www.medrxiv.org/content/10.64898/2026.12.20.26371073v1)

- 标识：`p-ec22e81e1c65e49c6a9c`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Artificial Intelligence in the Early Recognition and Management of Neurologic Disorders: A Practical Guide for Internists and Pediatricians](https://europepmc.org/article/PPR/PPR1401912)

- 标识：`p-13a9770a881839f0c904`；发表：2026-12-23；发现：2026-12-26
- 主题：Pre-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Reassessing chronotherapy evidence in immuno-oncology: a systematic review and critical appraisal of time-of-day studies.](https://europepmc.org/article/MED/43233927)

- 标识：`p-156fd437df0eb40753a8`；发表：2026-12-23；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [A Simple Method to Estimate the Infection Rate of a Disease in the General Population from Emergency Department Data](https://www.medrxiv.org/content/10.64898/2026.12.18.26370685v1)

- 标识：`p-15b8cb4d5f2b2afeb1c7`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Age-dependent APOE associations with recorded response to the UK Biobank Sleep Questionnaire](https://www.medrxiv.org/content/10.64898/2026.12.21.26371174v1)

- 标识：`p-16c32eea5bc9feae7941`；发表：2026-12-22；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [The Effect of Combined Oral Contraception on Adolescent Mental Health: The Generation R Study](https://www.medrxiv.org/content/10.64898/2026.12.22.26371230v1)

- 标识：`p-184b854725456e1ccfc5`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Whole-genome sequencing in mitral valve prolapse: an exploratory study on genes associated with mitral valve prolapse and cardiac arrhythmias](https://www.medrxiv.org/content/10.64898/2026.09.03.26362147v2)

- 标识：`p-1f781773b765b49669e1`；发表：2026-12-22；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement、Post-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Addressing Gendered Barriers to Immunization Uptake among Zero-Dose Children in Haruka Woreda, Afar Region, Ethiopia](https://www.medrxiv.org/content/10.64898/2026.12.22.26371113v1)

- 标识：`p-1fab656ead4b52360faf`；发表：2026-12-23；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Clinical equipoise, treatment preferences and safety concerns for intravenous glucocorticoid treatment in acute intracerebral hemorrhage: a multicenter survey of healthcare professionals](https://www.medrxiv.org/content/10.64898/2026.12.17.26370774v1)

- 标识：`p-427d66ea317b9946bc80`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [More Human, Not Less: Artificial Intelligence and the Future Profession of Paediatric Surgery-A Scoping Review.](https://pubmed.ncbi.nlm.nih.gov/43223320/)

- 标识：`p-50cf38d034f9ebe03790`；发表：2026-12-21；发现：2026-12-26
- 主题：Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### ["You asked me to do this method but now you don't respect it". A Qualitative Analysis of Reproductive Coercion and Gender-Based Violence Experiences in Mauritius.](https://www.medrxiv.org/content/10.64898/2026.12.22.26370975v1)

- 标识：`p-75b4b39c6b94ee4f017a`；发表：2026-12-23；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Prioritized or Uniform? Strengthening Health Equity Considerations for Public Health Emergency Preparedness - An environmental scan](https://www.medrxiv.org/content/10.64898/2026.12.15.26370277v1)

- 标识：`p-81f89ee9086bb86ad940`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400900)

- 标识：`p-8aa908fe89ee02dd737f`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Self-rated health perception bias reveals biological and disease risk heterogeneity](https://www.medrxiv.org/content/10.64898/2026.12.16.26369929v1)

- 标识：`p-90a2cb190412486e4667`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Evidence and Applications of Artificial Intelligence in Target Trial Emulation: Scoping Review.](https://europepmc.org/article/MED/43239770)

- 标识：`p-a3bf9c4f36a67b165328`；发表：2026-12-24；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Aligning the Allergy/Immunology Workforce to Address Disparities: Past, Present, and Future.](https://pubmed.ncbi.nlm.nih.gov/43234190/)

- 标识：`p-ab39a26dbf9218424d1d`；发表：2026-12-23；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Stroke risk in pregnancy and the postpartum period: a national population-based cohort study from the COVID-19 pandemic](https://www.medrxiv.org/content/10.64898/2026.12.21.26371097v1)

- 标识：`p-ae9b7359d2966fc4e90d`；发表：2026-12-22；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Abnormal Grey Matter Volumes Associated with Pelvic Pain and Endometriosis: A Cross-Sectional and Pre-Post Surgery Longitudinal Voxel-Based Morphometric Study](https://www.medrxiv.org/content/10.64898/2026.12.23.26369063v1)

- 标识：`p-b5cc62389b6b7f189488`；发表：2026-12-25；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Bridging Vaccination Barriers for Zero-Dose Children in Urban Slums: Experiences from Implementing Human-Centered Design with Continuous learning in Addis Ababa, Ethiopia](https://www.medrxiv.org/content/10.64898/2026.12.20.26370561v1)

- 标识：`p-bb6f3cde71c2110788c7`；发表：2026-12-21；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400901)

- 标识：`p-c98e93da83055eb0a324`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Bioinformatics-driven biomarker discovery in colorectal cancer: from computational candidates to clinical evidence.](https://europepmc.org/article/MED/43217996)

- 标识：`p-db21158d6a746711ed2f`；发表：2026-12-20；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Practice heterogeneity accompanying the rising use of proton therapy for paediatric patients: a nationwide study in France, 2006-2021](https://www.medrxiv.org/content/10.64898/2026.12.15.26370119v1)

- 标识：`p-e6830a5547dabee69360`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Synthetic clinical text generated by large language models: A scoping review.](https://pubmed.ncbi.nlm.nih.gov/43223294/)

- 标识：`p-6314de3af4c5961cb981`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation、In-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [The clinical AI safety gap between diagnostic task performance and safe care.](https://pubmed.ncbi.nlm.nih.gov/43224409/)

- 标识：`p-b33d89df817d9faa885f`；发表：2026-12-21；发现：2026-12-26
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/)

- 标识：`p-c3ec381e2e5076241081`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/)

- 标识：`p-d90b6dde1219d51f66ea`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Towards Generalizable Artificial Intelligence in Ophthalmology.](https://europepmc.org/article/MED/43240627)

- 标识：`p-d9329be5b9228e07b354`；发表：2026-12-24；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [AI governance frameworks for prediction models in healthcare: A scoping review.](https://europepmc.org/article/MED/43207646)

- 标识：`p-3819c7e547349a80a5bb`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Evolution of evidence and clinical care in pleural infection: from fibrinolysis to precision medicine.](https://pubmed.ncbi.nlm.nih.gov/43139375/)

- 标识：`p-2e4bca32f8d8076cca59`；发表：2026-12-22；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Chatbots for Perinatal Depression and a Conceptual Framework for Clinical Implementation: Scoping Review.](https://pubmed.ncbi.nlm.nih.gov/43226762/)

- 标识：`p-9e4ece371b214840784f`；发表：2026-12-22；发现：2026-12-26
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Deep Learning for Treatment-Effect Estimation Using Electronic Health Records: A Narrative Review](https://europepmc.org/article/PPR/PPR1401855)

- 标识：`p-091a3ae4a14497d327ed`；发表：2026-12-23；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Machine Learning and Natural Language Processing for Mental Health Detection in Clinical Text: Scoping Review.](https://europepmc.org/article/MED/43227355)

- 标识：`p-2beb5a2e1d0b9dfc03a2`；发表：2026-12-22；发现：2026-12-26
- 主题：Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Revolutionizing colorectal cancer care: The impact of artificial intelligence on screening, diagnosis, and treatment.](https://pubmed.ncbi.nlm.nih.gov/43222489/)

- 标识：`p-3e6549c789c198391443`；发表：2026-12-16；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Telepharmacy: A New Frontier in Mycetoma Patient Care](https://europepmc.org/article/PPR/PPR1398766)

- 标识：`p-5e51c4a1353340da6165`；发表：2026-12-21；发现：2026-12-26
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Oxidative stress, nutrition, nutrigenomics and neuroprotection in glaucoma: a critical narrative review centered on mitochondrial dysfunction.](https://pubmed.ncbi.nlm.nih.gov/43192657/)

- 标识：`p-77988a32189c3e5091e8`；发表：2026-12-15；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Neuroimaging within an Evolving Stroke Care Paradigm: A Year in Review-State of Practice Updates from the March 2026 Brain Attack Coalition Meeting.](https://europepmc.org/article/MED/42288334)

- 标识：`p-ee4663997fe27a6b4ebc`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

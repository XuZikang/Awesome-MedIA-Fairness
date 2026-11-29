# 医疗算法公平性文献摘要 · 2026-11-28

机器整理的候选与收录建议；未代表人工审核或实验复现。

候选库：445 篇；当日发现、更新或完成分析：258 篇。

已有有效中文分析：369 篇；待分析或缺少摘要证据：76 篇。

## 检索覆盖

- arxiv / 查询 4d95054412d0：0 条；完整
- arxiv / 查询 1d928560eb85：2 条；完整
- arxiv / 查询 1bb76ffa3406：2 条；完整
- arxiv / 查询 ab649b821460：2 条；完整
- arxiv / 查询 889f8ece294d：1 条；完整
- europepmc / 查询 d71eee65c043：4 条；完整
- europepmc / 查询 0013545bb3c4：3 条；完整
- europepmc / 查询 c227ae0068a5：3 条；完整
- europepmc / 查询 98f731ea147a：0 条；完整
- europepmc / 查询 f392a780813e：27 条；完整
- europepmc / 查询 4fbe2719fd72：13 条；完整
- pubmed / 查询 6d3220d57721：2 条；完整
- pubmed / 查询 a53b390db83d：2 条；完整
- pubmed / 查询 76fa0a7789bf：1 条；完整
- pubmed / 查询 4e705cd230bc：0 条；完整
- pubmed / 查询 12b1793035a0：29 条；完整
- pubmed / 查询 77caa6b8d3e4：12 条；完整
- medrxiv / 查询 027a22a01175：35 条；完整
- conference / 查询 18b18ca38cd4：20 条；完整
- conference / 查询 a2e11e536501：5 条；完整
- conference / 查询 693f34183ea2：4 条；完整

## 当日候选

### [Reducing Demographic Bias in Medical Imaging Using Siamese Representation Learning.](https://europepmc.org/article/MED/43073644)

- 标识：`p-0a390b95349dfe653b38`；发表：2026-11-23；发现：2026-11-28
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出基于孪生网络与三元组损失的医学影像去偏框架，将人口学属性纳入三元组选择，在胸腔积液胸片和阿尔茨海默病脑MRI上评估，并以AUROC、TPR及equalized odds差异衡量，报告种族、年龄和性别TPR差距下降。

限制：仅基于摘要；未提供代码或数据链接、模型细节、置信区间或外部验证，结论需全文核实。

判断：摘要明确描述医学影像任务、AI去偏算法、受保护群体、公平性指标及实证评估，满足五项纳入标准；方法属训练阶段。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43073644)；模型：qoder-cn/dfmodel。

### [Implications of Image-Level Duplication in Public Glaucoma Datasets.](https://europepmc.org/article/MED/43018943)

- 标识：`p-13cc881c6ffbf754dbd7`；发表：2026-11-12；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究审计了三个哈佛青光眼公开数据集（Harvard-GDP、Harvard-GF、Harvard-FairVision）的独立性：通过记录链接与逐张图像比对，确认大量OCT视盘体积在不同数据集间重复分发（至少占Harvard-GF的31%）；并量化数据泄漏对分类器AUC的虚高影响，发现该虚高在各种族亚组中普遍存在，可能掩盖公平性差距。

限制：仅为摘要级证据：哈佛GDP无OCT，其重叠证据较弱；重叠为下界估计；未报告缓解方法或患者标识；未检验其他机构或多模态数据，公平性分析仅限种族亚组，结论需全文核实。

判断：摘要明确给出临床任务（青光眼AI）、被评估算法（跨数据集训练的AUC对比）、公平性评估问题（数据集独立性影响公平性结论）、分组（种族亚组）与实测结果（1302眼匹配、AUC虚高0.12），五项标准均有明确证据，属原创数据集审计类评估研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43018943)；模型：qoder-cn/dfmodel。

### [Applications of Fairness Training in Artificial Intelligence to Ophthalmic Disease Diagnosis using External Eye Photographs](https://europepmc.org/article/PPR/PPR1363752)

- 标识：`p-21b44eb38a70c944169c`；发表：2026-11-10；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、In-processing Mitigation、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究利用马萨诸塞眼耳医院9,878名患者的40,687张外眼照片，构建并评估深度学习与视觉语言模型（WResNet、EfficientNet、ViT、LLaVA）用于糖尿病视网膜病变、晚期AMD和青光眼的二分类诊断，以AUC衡量性能，并以公平性缩放AUC（ES-AUC）量化性别、种族和族裔差异，同时比较五种公平性训练策略的缓解效果。

限制：仅有摘要：未说明五种公平性训练策略的具体机制与干预阶段、各亚组的样本量与置信区间、公平性与总体性能的权衡细节，也未提及代码或数据可得性。

判断：摘要明确给出医学任务（外眼照片诊断眼底病）、AI模型、公平性度量（ES-AUC）与按性别/种族/族裔分组、五种公平性训练缓解策略及实测AUC与差异改善结果，五项证据齐备，属原创方法学与评测贡献。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1363752)；模型：qoder-cn/dfmodel。

### [Pixel-based skin tone estimation on dermoscopy: A dual-rater MST benchmark and feasibility study on lighter skin tones.](https://europepmc.org/article/MED/43084496)

- 标识：`p-3c38e4d1084942aeb323`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

发布MST-Derm：500张ISIC 2018皮肤镜图像的双标注者Monk肤色（MST）标注基准，并评估三种像素级MST估计流程（调色板匹配、稳健颜色统计、一维色度标量投影）。结果显示仅达中等一致性，且因皮肤镜光照压缩色域、数据集偏向浅肤色，现有方法不足以自动标注；作者指出肤色标注是皮肤科AI公平性审计与偏差缓解的前提。

限制：仅基于摘要；验证集无高于MST 5的图像，仅覆盖较浅肤色；60%图像不可评级，共识子集仅193张；未开展下游诊断模型的公平性审计或缓解实验，代码与数据可用性未在摘要中说明。

判断：摘要明确给出医学任务（皮肤镜）、被评估的算法（三种MST估计流程）、公平性审计动机与肤色属性分组，并报告了kappa、基线对比等实证测量，五项标准均有直接证据；属公平性基准与负向/受限结果，符合入选条件。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43084496)；模型：qoder-cn/dfmodel。

### [FSD-Net: A Unified Skin-Tone-Aware Framework for Fair Skin Lesion Segmentation and Classification](https://europepmc.org/article/PPR/PPR1370450)

- 标识：`p-3daf0c4282bca4f685cf`；发表：2026-11-18；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

提出FSD-Net，在皮肤病变分割与分类两阶段同时考虑肤色公平性：用连续肤色评分经FiLM调制ViT分割骨干，并以分割ROI训练Swin分类器；在ISIC、PH2和HAM10000上报告Dice、分类准确率及Equalized Opportunity差距，并做消融和统计检验。

限制：仅基于摘要；全文方法细节、外部验证、代码/数据可用性及除EOd外的公平性指标未能核实，阶段与标签需全文确认。

判断：摘要明确给出皮肤病变分割/分类任务、ViT/Swin深度学习模型、Fitzpatrick肤色分层、Equalized Opportunity差距及多数据集/消融/统计检验，五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1370450)；模型：qoder-cn/dfmodel。

### [A Benchmark Protocol and Fairness Analysis Towards Open-Set EEG Seizure Type Classification](https://arxiv.org/abs/2611.27783)

- 标识：`p-42d870d33e88b77adb87`；发表：2026-11-20；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该文针对EEG癫痫发作类型分类，提出首个开放集识别基准协议，基于TUSZ v2.0.3按临床分类学以受试者数量划分已知/未知类别，在部分微调的EEG基础模型上比较七种事后开放集评分器，采用受试者不相交的留一类协议并报告逐受试者拒绝率差异与Wilcoxon检验等公平性分析。

限制：仅为摘要级证据：受试者分组属非人口学属性，无种族、性别等敏感属性；Mahalanobis AUROC仅0.66，已知类检测接近随机，公平性结论为负向。方法、代码与数据细节及完整统计需查全文确认。

判断：摘要明确给出临床任务（EEG癫痫类型分类）、被评估算法（EEG基础模型加七种开放集评分器）、显式公平性问题（逐受试者拒绝率不均、GHOST未显著改善逐受试者公平性）、分组定义（按受试者）及实证测量（AUROC、跨种子差异、Wilcoxon检验），五项标准均有据可查，属于带公平性审计的基准评估。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.27783)；模型：qoder-cn/dfmodel。

### [Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness](https://europepmc.org/article/PPR/PPR1378235)

- 标识：`p-489c864cec1997116ea0`；发表：2026-11-24；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

该研究构建WHO对齐的多维医疗表格预测基准，在10个疾病数据集上比较四种表格基础模型与逻辑回归/XGBoost，评估预测性能、性别公平性、概率校准和稳健性，并公开数据与代码。

限制：仅基于摘要；公平性主要按性别评估，摘要未给出各数据集的具体亚组差异数值，基准构建与外部验证细节需查全文确认。

判断：摘要明确报告医疗分类任务、AI模型比较、性别公平性指标及交叉验证实证评估，符合五项纳入标准；属基准评测而非新方法。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1378235)；模型：qoder-cn/dfmodel。

### [Reliable Skin-Tone Fairness in Dermatology AI: From Lesion-Level Leakage to Tone-Adaptive Learning](https://europepmc.org/article/PPR/PPR1345750)

- 标识：`p-53d198d32447f559a258`；发表：2026-10-20；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation
- 状态：建议纳入，待审核

提出面向皮肤色调的预处理流程（选择性对比增强与风险感知增强），并在HAM10000、PAD-UFES-20和Fitzpatrick17k上评估。建立病灶分组分层评估协议，量化病灶级泄漏对性能的影响，指出亮度代理不可靠，并发布leakaudit工具。

限制：仅摘要筛查；无法核实完整实验设计、统计显著性、外部验证与代码细节，干预阶段需全文确认。

判断：摘要明确给出皮肤科AI、肤色分组、病灶级公平评估与预处理干预及定量结果，五项标准均有证据，建议纳入全文复核。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1345750)；模型：qoder-cn/dfmodel。

### [Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256)

- 标识：`p-5ca48dbd0d18fdc259a9`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

基于SEER 130,634例前列腺腺癌患者，构建离散时间竞争风险机器学习模型（四种算法及样条回归），联合预测1–10年前列腺癌特异、其他原因和全因死亡，并在交叉验证与时间划分下评估判别、校准与净获益；重点检验纳入/排除种族和族裔变量对模型公平性及各族裔亚组校准的影响。

限制：仅见摘要；回顾性单一注册库数据，未实施明确的去偏干预，公平性主要体现为纳入/排除种族变量后的校准比较；摘要未提供代码或数据链接，模型细节与亚组样本量需全文核实。

判断：摘要明确报道前列腺腺癌预后预测任务、机器学习算法、种族/族裔公平性问题（是否排除种族及亚组校准）、亚组定义以及交叉验证和时间划分的实证评估，五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1379256)；模型：qoder-cn/dfmodel。

### [Governed Auditing of Hidden Failure Slice Discovery in Emergency Department Admission Models Agnostic to Sensitive Attributes](https://europepmc.org/article/PPR/PPR1363950)

- 标识：`p-802f852b1e8f331fe15d`；发表：2026-11-10；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation
- 状态：建议纳入，待审核

提出BASiC与ASAP可审计流程，在急诊入院预测模型中不依赖敏感人口学属性，利用临床规则与折外误差信号发现失败切片，并进行候选筛选和样本加权；在Kaggle、RIPAS与NHAMCS数据上评估多种模型并做外部验证。

限制：仅基于摘要，未报告代码或数据链接；修复未带来稳定收益，作者亦明确未确立人口学公平性或临床有效性。

判断：摘要明确涉及急诊入院预测、多种机器学习模型、无敏感属性的失败切片审计与样本加权，并含嵌套及外部实证评估，五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1363950)；模型：qoder-cn/dfmodel。

### [Predicting Depression Risk Using Machine Learning Among Students](https://europepmc.org/article/PPR/PPR1362751)

- 标识：`p-8ba36d760ea51eb05928`；发表：2026-11-09；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

该研究基于Kaggle公开的27,900份匿名学生问卷数据，构建预测非临床抑郁风险的“透明且公平感知”框架，比较逻辑回归、随机森林与XGBoost（准确率约84.5%–84.8%，AUC约0.92）。研究事后评估性别公平性，发现男女学生间性能差异很小；并用SHAP/LIME识别出心理社会压力因素为主要的预测贡献因素。

限制：仅见摘要：未说明公平性指标、阈值与置信区间，“差异很小”缺少数值支撑；只考察性别单一属性，无交叉性分析；数据为自报问卷，非临床队列；未见任何缓解干预，也未见代码或数据链接，需查全文核实。

判断：摘要明确给出医学任务（学生抑郁风险预测）、被评估的机器学习模型、显式公平性问题（事后性别公平性评估）、分组属性（男/女学生）以及已实施的实证测量（跨组性能差异），属于任务特定的公平性审计且为阴性或无差异结果，符合入选条件。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1362751)；模型：qoder-cn/dfmodel。

### [Synthetic tabular healthcare data in health informatics: fixed-size substitution and incremental-value controls for predictive utility Application Paper](https://europepmc.org/article/PPR/PPR1358040)

- 标识：`p-8fc7d8cd62a109859e45`；发表：2026-11-04；发现：2026-11-14
- 主题：EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

该文针对合成表格医疗数据构建基准，用固定训练规模替代（0%–100%）与增量对照（RR-N、RB-2N、RSADD-2N）两种设计，在三个公开糖尿病相关数据集上比较高斯Copula、CTGAN、TVAE与三种分类器，发现合成数据在多数对比中AUC显著更低，未带来普遍预测效用收益。

限制：摘要明确说明结论不涉及隐私、公平性、临床等效性或部署适用性；全文仅评估预测效用与样本量/划分泄漏控制，未涉及任何算法公平性、亚组指标或偏倚机制分析。

判断：该研究聚焦合成表格数据的预测效用与样本量效应控制，属方法学基准，但摘要明确指出不确立公平性；缺乏公平性/偏倚问题、受保护群体定义与亚组评估，故不满足公平性、群体与公平性评估三项准则，判为排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1358040)；模型：qoder-cn/dfmodel。

### [Causal-Weighted Machine Learning for RRT Prediction in Acute Kidney Injury: Development, External Validation, and Clinical Decision Support](https://europepmc.org/article/PPR/PPR1367120)

- 标识：`p-9bbed0421308d7921eb5`；发表：2026-11-13；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

开发并外部验证用于预测KDIGO 3期急性肾损伤患者48小时内启动肾脏替代治疗的因果加权堆叠集成模型；报告AUC、SHAP风险因素及原型临床决策支持系统，并称公平性评估未发现具有临床意义的亚组差异。

限制：摘要仅用一句话报告公平性评估，未说明受保护群体、亚组指标、阈值或缓解措施；无法确认其是否构成任务特异性公平性审计。

判断：摘要具备临床任务和机器学习模型，但未定义任何群体或属性，也未报告亚组公平性指标；公平性仅一句带过，属于附带提及，不足以纳入。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1367120)；模型：qoder-cn/dfmodel。

### [HIV-PrivFed: Privacy-Utility-Fairness-Aware Federated Learning for HIV Risk Stratification and Testing Prioritization Under Non-IID Clinical Heterogeneity.](https://europepmc.org/article/MED/43028461)

- 标识：`p-a4d951a2b8b867906d60`；发表：2026-10-30；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

在Sialon-II（13个欧洲城市男男性行为者队列，13个自然客户端）上，比较本地训练、FedAvg、FedProx与所提出的差分隐私FedProx算法HIV-PrivFed，用于HIV风险分层与检测优先级排序，并进行客户端级公平性审计（仅审计不施加约束）。结果显示隐私预算远松于名义目标，客户端级公平性估计不确定性高，效用与有意义的隐私保证难以兼得。

限制：仅基于摘要：公平性仅为审计而非缓解，未报告各客户端具体公平性指标数值或差异幅度；队列规模小、缺乏外部验证；隐私预算未达目标，结论受限于该单一非IID队列。

判断：摘要明确给出医学任务（HIV筛查与检测优先排序）、被评估的联邦学习算法、明确的客户端级公平性审计问题、13个自然客户端分组，以及含AUROC与隐私预算数值的实证评估，五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43028461)；模型：qoder-cn/dfmodel。

### [Design-based fairness monitoring for healthcare prediction with complex survey data.](https://europepmc.org/article/MED/42914067)

- 标识：`p-afe7ffeed3546c2df3d8`；发表：2026-10-22；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究提出基于复杂抽样设计的公平性监测框架，利用2015-2023年MEPS数据预测高额医疗支出，并按性别、种族/族裔和贫困状态评估demographic parity与equalized odds，估计设计基础置信区间及时间趋势。

限制：仅见摘要，无法核对完整方法、代码与模型细节；任务为医疗支出预测而非疾病诊疗，且未提出或验证缓解干预。

判断：摘要明确涉及医疗支出预测模型、随机森林算法、公平性指标、性别/种族/贫困分组以及基于MEPS的实证测量与趋势检验，五项证据齐全。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42914067)；模型：qoder-cn/dfmodel。

### [Explainable, Uncertainty-Aware Ensemble Learning for Brain Tumor Classification from MRI with a Simulated Fairness Audit](https://europepmc.org/article/PPR/PPR1365579)

- 标识：`p-c081b58879d4f9838b0c`；发表：2026-11-12；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：待核验

该工作将五种CNN与ViT-B/16经逻辑回归元学习器集成为脑MRI肿瘤分类模型，报告准确率、AUC与校准误差，并用定位准确率、Pointing Game与AOPC对LIME/SHAP/Grad-CAM解释打分，辅以蒙特卡洛Dropout不确定性。因缺少患者元数据，作者按流行病学先验模拟年龄与性别标签开展公平性审计，报告各模型亚组差距约1%–4%。

限制：仅摘要级证据：单一公开数据集，未提供真实患者人口学属性；年龄与性别标签为流行病学先验模拟生成，所得亚组差距不能作为真实临床不公平的证据；未见具体缓解方法，也未提及代码或数据获取途径，需全文核实。

判断：摘要明确给出医学任务（脑MRI肿瘤分类）、AI模型、按年龄/性别分组的差距数值，具备五项证据的形式要件；但敏感属性系模拟生成而非真实患者元数据，公平性审计可能仅为演示，无法确立真实亚组差异。需全文确认是否存在真实属性分析，故暂置hold而非直接纳入。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1365579)；模型：qoder-cn/dfmodel。

### [Machine Learning Prediction of Unsuccessful Tuberculosis Treatment Outcomes Using National Registry Data in Malaysia, 2014-2021.](https://europepmc.org/article/MED/43089223)

- 标识：`p-c2f2fffa1501249d7695`；发表：2026-11-15；发现：2026-11-28
- 主题：EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

该研究使用马来西亚国家结核病登记系统（2014-2021年，n=193,862）构建并比较 logistic 回归、决策树、kNN、随机森林、梯度提升、XGBoost、LightGBM 与堆叠集成模型，预测结核病治疗失败结局。梯度提升在时间外部测试集上 ROC-AUC 0.753，仅比 logistic 回归高约 0.01，并用 SHAP 识别民族/公民身份、HIV、年龄、性别与胸片为重要预测因子。

限制：摘要仅提及“需要公平性评估”，未开展任何亚组公平性指标、差异测量或缓解实验；民族/公民身份仅作为 SHAP 预测因子出现，未定义受保护群体或进行公平性分析。证据仅为摘要，缺少外部验证与全部模型细节。

判断：属结核病治疗结局预测建模研究，虽涉及 ML 与算法评估，但公平性仅在结论中作为未来工作被提及一次（“fairness evaluation are required”），未定义受保护群体、未报告亚组差异或公平性度量，也无任何缓解或公平性评估实施。按规则属偶发提及，应排除；SHAP 中民族/公民身份的重要性不等于下游不公平证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43089223)；模型：qoder-cn/dfmodel。

### [Routine to Emergency: A Machine Learning Approach for Predicting ED Visits Among Patients with T2D](https://europepmc.org/article/PPR/PPR1358206)

- 标识：`p-cc9092de484d4c94f075`；发表：2026-11-04；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

基于电子健康记录的多类特征构建六种机器学习模型，预测2型糖尿病患者30/60/90天急诊就诊，比较AUC等性能并开展性别、种族和族裔亚组公平性评估，发现Hispanic/Latino及部分种族群体的召回率差异。

限制：仅见摘要；未提供亚组样本量、具体公平性指标与阈值、置信区间及是否采取缓解措施，无法核实完整实验、模型校准和公平性分析细节。

判断：摘要明确报告T2D患者急诊就诊预测模型，并对性别、种族和族裔亚组进行公平性评估，显示Hispanic/Latino及不同种族召回率差异，属于原始任务特定公平性评估，五项标准均有摘要证据。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1358206)；模型：qoder-cn/dfmodel。

### [An Open, Reproducible Implementation of the CMS Hospital-Wide Readmission Measure on MIMIC-IV](https://europepmc.org/article/PPR/PPR1347611)

- 标识：`p-d5f34822605251a88ec8`；发表：2026-10-22；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare
- 状态：待核验

该文在 MIMIC-IV 上开源、可复现地实现了 CMS 医院全因再入院（HWR）测量：采用计划性再入院算法、专科队列与排除规则，将30天事件率由17.6%校正为15.9%（n=192,879），并发布队列逻辑、编码表、合并症编码器与防泄漏特征规范；同时给出校准基线模型（AUC 0.730）。摘要称模型已做子群公平性与时间漂移评估，并报告摘要嵌入消融无增益（+0.001 AUC）的负结果。

限制：仅为摘要：未列出受保护属性或子群划分，未给出任何公平性指标、效应量或缓解步骤，公平性仅以一句“subgroup fairness”带过；无法判断全文中公平性分析的实质深度。也未提及代码或数据链接（不推测）。

判断：任务（再入院预测）、算法（校准基线模型）与经验测量（事件率、AUC、消融）均有摘要证据，但公平性仅一句“evaluated for subgroup fairness and temporal drift”，未界定分组属性、未报告指标，属证据不足的公平性线索；核心贡献是标签与基准实现而非公平性方法。全文可能含子群审计，故暂置 hold 待人工核查。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1347611)；模型：qoder-cn/dfmodel。

### [ECG foundation models share an age-related performance disparity that originates in the data, not the models](https://europepmc.org/article/PPR/PPR1357796)

- 标识：`p-e68fcceb7a02de0b9211`；发表：2026-11-02；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究在四大洲13个队列、540万份心电图上评估四种ECG基础模型的年龄、性别和种族差异，发现差异主要集中在年龄且外部可复现；后处理校正、扩大训练集和低秩微调均未消除，未训练网络与经典模型也可复现，提示差异源于数据与任务而非模型。

限制：仅基于摘要，无法核实全文方法细节、统计校正、代码或数据可用性及不同缓解策略的完整结果；干预阶段与标签需全文确认。

判断：摘要明确报告临床ECG任务、四种基础模型、年龄/性别/种族分层评估及大规模外部验证，并测试多种缓解方法与对照，符合五项纳入标准；属原创任务特异性公平性评估而非综述。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1357796)；模型：qoder-cn/dfmodel。

### [FairPneum: Improving Fairness in Pneumonia Diagnosis and Lesion Segmentation](https://papers.miccai.org/miccai-2026/0371-Paper0602.html)

- 标识：`p-fa33ff74e94399d2f0e4`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、In-processing Mitigation
- 状态：建议纳入，待审核

FairPneum 针对肺炎诊断与病灶分割中的数据集偏差，提出分层嵌入解耦与对抗训练，并结合反事实嵌入的反偏差训练，以及两个评估多敏感属性全局公平性的指标；在 COVID-19 胸片和内部肺炎 CT 数据集上报告公平性与性能提升。

限制：仅基于摘要；未列出具体敏感属性/人群及分组规模，公平性指标定义和统计细节不明，代码与数据可用性未核验。

判断：摘要明确给出肺炎诊断/分割任务、FairPneum算法、公平性目标、敏感属性维度及在两个数据集上的实证评估，符合五条筛查标准；具体属性类别待全文确认。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0371-Paper0602.html)；模型：qoder-cn/dfmodel。

### [MelanoFusion: An Explainable and Uncertainty-Aware Hybrid CNN–Transformer Framework for Dermoscopic Melanoma Detection](https://europepmc.org/article/PPR/PPR1370178)

- 标识：`p-fd455cc2a36673f35d55`；发表：2026-11-19；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

提出MelanoFusion混合CNN–Transformer框架，结合可解释性、不确定性估计与面向公平性的表征学习用于皮肤镜黑色素瘤检测，并在三个数据集上评估判别、校准、不确定性和年龄/性别亚组表现。

限制：仅摘要可审，未提供各年龄/性别亚组的完整敏感性、特异度或公平性改善幅度；外部验证和临床评估尚未完成。

判断：摘要明确为黑色素瘤皮肤镜检测AI框架，包含公平性表征学习与年龄/性别亚组敏感性分析，并报告多数据集实证评估，满足五项纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1370178)；模型：qoder-cn/dfmodel。

### [Deep Survival Analysis with Temporal Trajectory Embedding for Substandard Life Insurance Pricing: A DeepSurv Modeling Study of Type 2 Diabetes Mellitus](https://europepmc.org/article/PPR/PPR1360391)

- 标识：`p-12f4eff61a09eab3bddf`；发表：2026-11-06；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

基于约184万条2型糖尿病住院理赔记录构建DeepSurv深度生存定价框架，引入Elastic Net正则化、LSTM时序轨迹与SHAP归因，将生存概率映射为次标准体保费，并对比EM、GLM/Tweedie等传统精算模型的费率倒挂与线性假设局限。

限制：仅有摘要。文中“fairness”指精算费率合理性与年龄结构混杂校正，未按受保护属性定义分组、未报告亚组公平性指标，也无公平性评估或缓解设计，故不能作为算法公平性证据。

判断：该文属精算定价方法研究：虽提及费率倒挂、年龄系数方向偏差与“fairness”，但公平性是在费率充足/合理意义下使用，未定义敏感属性分组或亚组差异测量，也未提出公平性评价或缓解方法，属偶然提及，按规则排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1360391)；模型：qoder-cn/dfmodel。

### [A Multi-Model Framework for Explainable Sepsis Mortality Prediction With Dynamic Fairness and Drift Analysis.](https://europepmc.org/article/MED/43056270)

- 标识：`p-3f9a2ee2dec669d59e15`；发表：2026-11-19；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Mitigation with Unverified Stage
- 状态：建议纳入，待审核

该研究将算法公平性重构为随模型重训练演化的动态生命周期属性，基于MIMIC-IV构建多模型脓毒症死亡预测框架（LSTM AUC 0.884），在15轮重训练与16个交叉子群上同步监测TPR/FPR/FOR差距，比较静态重加权与动态自适应公平控制器，并在eICU做跨机构公平审计与SHAP稳定性分析。

限制：仅摘要层面：未说明16个交叉子群具体由哪些敏感属性构成，公平控制器的干预阶段（权重、阈值或重训练方式）不清楚，纵向结果为含模拟反馈的仿真，非真实部署观察；未提及代码或数据开放情况。

判断：摘要明确给出临床任务（脓毒症死亡预测）、被评估的多种机器学习模型、动态公平性/差距监测问题、16个交叉子群设定，以及在MIMIC-IV与eICU上实施的量化评估（TPR/FPR/FOR差距、Wilson区间、漂移实验），五项标准均有原文证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43056270)；模型：qoder-cn/dfmodel。

### [AEGIS: Anatomy-Embedded Group-Invariant Segmentation for Fair Medical Foundation Models](https://papers.miccai.org/miccai-2026/0036-Paper0597.html)

- 标识：`p-bc4b6d09d8998f726af9`；发表：2026；发现：2026-11-28
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出AEGIS框架，在参数高效微调下为HNSCC分割引入属性条件特征对齐与历史感知动态加权，在保持通用模型精度的同时改善亚组公平性。

限制：仅基于摘要；未给出具体亚组指标、效应量、统计检验或代码/数据链接，影像模态亦未明确，方法优劣需全文核实。

判断：摘要明确涉及HNSCC分割、SAM类基础模型适配、亚组差异与群体公平、性别/部位属性及多中心与OOD实验，五项纳入标准均有直接证据。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0036-Paper0597.html)；模型：qoder-cn/dfmodel。

### [Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis](https://papers.miccai.org/miccai-2026/0352-Paper4867.html)

- 标识：`p-c04d10cbe8d546d4a78b`；发表：2026；发现：2026-11-28
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：待核验

提出RESOLVE自监督多域功能连接组表征学习框架，双图编码器融合相关与相干连接，并用最优传输对齐亚组分布，在REST-meta-MDD上评估诊断性能与人口学偏差。

限制：仅摘要；未列明人口学属性、亚组划分及公平性指标或数值，无法确认群体公平性评估是否充分。

判断：摘要明确MDD诊断、RESOLVE算法、人口学偏差与亚组表现及REST-meta-MDD实证，但未定义具体敏感属性或亚组，群体证据不足，暂缓。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0352-Paper4867.html)；模型：qoder-cn/dfmodel。

### [FairGE: Gated Expert Routing for Intersectional Fairness in Medical Foundation Models](https://papers.miccai.org/miccai-2026/0369-Paper2301.html)

- 标识：`p-d8402c52ef989994698a`；发表：2026；发现：2026-11-28
- 主题：In-processing Mitigation、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

提出FairGE，一种面向医学基础模型的多属性门控专家适配框架，通过分布感知混合专家与多属性对抗净化，缓解交叉子群样本稀疏和敏感属性泄漏，在HAM10000与Harvard-FairVLMed上降低边缘及交叉群体差异并提升最差组性能。

限制：仅为摘要级证据；摘要未报告具体子群指标、消融实验、统计显著性及代码链接，方法细节与泛化性需全文核验。

判断：摘要明确针对医学基础模型的交叉子群公平性，提出训练期缓解方法并在两个医学基准上实证评估，五项标准均有直接证据；但结论仍需全文复核。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0369-Paper2301.html)；模型：qoder-cn/dfmodel。

### [Controllable Generation of Diverse Dermatological Imagery for Fair and Efficient Malignancy Classification](https://papers.miccai.org/miccai-2026/0203-Paper1473.html)

- 标识：`p-ecb66669bd8fa0326b87`；发表：2026；发现：2026-11-28
- 主题：Pre-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出 cgDDI 混合生成框架，合成多样化皮肤色调与部位的健康及罕见病变皮肤图像，用于提升皮肤恶性肿瘤分类的公平性与效率；在 DDI 与 Fitzpatrick17k 上验证分类准确率和公平性指标，并公开大规模合成图像、代码与生成模型。

限制：仅基于摘要；合成图像质量、公平性指标的具体定义、肤色分层结果及临床适用性需全文核实；摘要未报告外部临床验证。

判断：摘要明确给出皮肤恶性肿瘤分类、生成式算法、肤色公平性、肤色分组及 DDI/F17k 实证评估，五项标准均有证据，故建议纳入。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0203-Paper1473.html)；模型：qoder-cn/dfmodel。

### [DRLCI: Dual-view Representation Learning Framework for Predicting Drug-Gene Interactions via Causal Intervention.](https://europepmc.org/article/MED/43013439)

- 标识：`p-009e12912fe734931786`；发表：2026-11-11；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 DRLCI 双视图表示学习框架，用于药物-基因相互作用预测：关系感知图卷积自适应加权邻居贡献，引入因果干预掩码与因果去偏对比损失抑制难负样本混杂，并通过门控融合纳入外部医学先验文本知识；在 DrugBank 与 DGIdb 上取得最优性能。

限制：仅有摘要：所述“去偏”针对观测数据中的因果混杂与难负样本噪声，摘要未给出任何敏感属性、患者亚组划分、差异性指标或公平性测量结果，因此无法确认其具有算法公平性贡献。

判断：该文属药物-基因相互作用的因果去偏预测方法，虽为生物医学任务并有基准评测，但“bias”指因果混杂而非群体公平性；摘要中无敏感属性、亚组定义或公平性/差异性评估，不满足公平性、分组与公平性评测三项标准，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43013439)；模型：qoder-cn/dfmodel。

### [DINOv3-SAM: Fusing Semantic and Anatomical Foundation Models for Robust Medical Image Classification.](https://europepmc.org/article/MED/42972189)

- 标识：`p-025d4680a20363b0f28f`；发表：2026-11-02；发现：2026-11-09
- 主题：待分类
- 状态：机器建议排除，待抽查

提出DINOv3-SAM双编码器框架，融合自监督DINOv3语义特征与SAM解剖感知特征，经CBAM注意力精炼后进行胸部X线与皮肤病变分类，在五个公开数据集上验证稳健性与性能。

限制：摘要仅报告整体分类性能与稳健性，未涉及任何公平性、亚组差异或偏倚机制分析；所谓"fair evaluation"指统一的训练/验证/测试划分协议，并非算法公平性评估。

判断：该工作聚焦医学图像分类的稳健性与跨域泛化，摘要中未提出算法公平性问题，未定义受保护人群或亚组，也未开展亚组性能或偏倚测量；"dataset bias"仅作为稳健性泛泛提及，不构成公平性研究证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42972189)；模型：qoder-cn/dfmodel。

### [Multiview Integration for Robust Echocardiographic Embeddings: Accessible AI for Clinical Practice.](https://pubmed.ncbi.nlm.nih.gov/43050803/)

- 标识：`p-0aed599c7fa1f8e12a36`；发表：2026-11-18；发现：2026-11-21
- 主题：Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

该研究构建基于transformer的多视角超声心动图编码器，将多个视频整合为统一的检查级向量嵌入，并在21项二分类任务上评估。作者引入对抗学习以降低嵌入对人口学捷径（性别、种族）的依赖，并系统改变对抗权重，考察可预测性与临床性能之间的权衡，结果为仅在强权重下降低性别与种族可预测性且临床性能显著受损。

限制：仅有摘要：未给出各性别/种族亚组的性能差异指标，公平性证据限于人口学属性的可预测性；对抗训练的效果与代价、以及嵌入层面的机制细节需全文核实。

判断：摘要明确报告医学任务（超声心动图多任务分类）、AI模型（多视角transformer编码器）、公平性问题（降低性别与种族捷径依赖）、受保护属性（性别、种族）与实证评估（改变对抗权重测量可预测性与AUC）。属原创方法学工作，含阴性/权衡发现，符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43050803/)；模型：qoder-cn/dfmodel。

### [Occlusion-aware Disparity Estimation via Depth Prior Embedded Cost Volume for Stereo Endoscopic Images](https://papers.miccai.org/miccai-2026/0721-Paper4567.html)

- 标识：`p-0b739880269111f3d0bf`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出DEDENet，利用单目深度先验构建深度先验嵌入代价体，改善内窥镜立体图像在遮挡区域的视差估计，并在SCARED数据集上评估。

限制：摘要未涉及算法公平性、群体差异或偏差缓解分析；仅有视差性能评估，且文本在结尾处截断。

判断：该文为内窥镜立体视差估计方法，关注遮挡区匹配鲁棒性与精度，未提出或评估算法公平性问题，属于明显离题。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0721-Paper4567.html)；模型：qoder-cn/dfmodel。

### [Entropy Minimization without Model Collapse: Mitigating Prediction Bias in Medical Imaging](https://neurips.cc/virtual/2026/poster/149828)

- 标识：`p-13f54aea84bf39dd101a`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出DSBR偏差校正目标，用于缓解熵最小化测试时适应中的预测类别分布偏置与模型崩溃，并在四个医学影像数据集及ImageNet-C上评估适应稳定性。

限制：仅摘要；所谓预测偏置指预测类别分布偏斜，未涉及受保护人群、敏感属性分组或公平性指标，也未提供群体差异测量。

判断：该工作研究测试时适应的类别预测偏置和模型崩溃，属于鲁棒性/类别分布问题；缺乏算法公平性定义、敏感属性分组与公平性评估，故不适合作为医学算法公平性相关文献。

证据层级：abstract；[来源](https://neurips.cc/virtual/2026/poster/149828)；模型：qoder-cn/dfmodel。

### [Radiology No-Show Calculator: A Social Determinants of Health-Enriched Machine Learning Prediction Model With Financial Analysis.](https://pubmed.ncbi.nlm.nih.gov/42660476/)

- 标识：`p-1582a8a2e3798f9bf7f2`；发表：2026-08-27；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare
- 状态：待核验

该研究开发并内部验证一个纳入Area Deprivation Index等社会健康决定因素的随机森林模型，用于预测门诊放射预约爽约，并分析风险分层、经济负担及健康公平影响。

限制：摘要仅报告总体AUC、最高风险十分位捕获率和ADI相关爽约率梯度，未明确报告按社会经济或地区分组的模型性能差异、公平性指标或缓解评估；无法确认完整论文是否包含算法公平性分析。

判断：研究属于医疗运营预测且涉及SDOH与健康公平，但摘要未提供明确的算法公平性测量（如亚组性能差异或缓解），仅见结局层面的ADI梯度，故需全文核实其是否构成任务特异性公平性评估。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42660476/)；模型：qoder-cn/dfmodel。

### [A preregistered simulation study provided evidence on the appropriate use of data-driven variable selection in descriptive multivariable regression modeling.](https://pubmed.ncbi.nlm.nih.gov/42486194/)

- 标识：`p-2076a6e307f6e08acb19`；发表：2026-07-23；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该预注册模拟研究比较了后向消除法与Lasso等数据驱动变量选择方法在流行病学描述性多变量回归中的表现，以真阳性率、假阳性率、模型选择率和回归系数偏倚为评价指标，覆盖结局类型、样本量与信噪比等情景，并提出实用的选择决策框架。

限制：仅提供摘要，未涉及任何医学影像、临床预测模型或特定疾病任务；文中的“偏倚”指统计系数偏倚，而非基于人群属性的算法公平性；未定义受保护群体或亚组比较方案，无法据摘要判断全文是否包含公平性分析。

判断：本文讨论的是流行病学回归建模中数据驱动变量选择方法的统计性能与系数偏倚，属于统计方法学研究；摘要中没有针对特定临床任务或医学影像算法的公平性/差异性测量、亚组定义或缓解措施，均不满足五项纳入标准中的医学任务、公平性问题和群体定义，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42486194/)；模型：qoder-cn/dfmodel。

### [Computational Nutrition 2.0: From Static Models to Closed-Loop Agentic Systems for Personalized Nutrition.](https://pubmed.ncbi.nlm.nih.gov/42805435/)

- 标识：`p-220234c949e46cfa70a4`；发表：2026-09-28；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

本文提出“计算营养2.0”框架，主张用具备持续学习、自主感知与对话能力的AI智能体，推动个性化代谢响应预测、营养因果推断、饮食相关疾病风险动态监测与营养政策仿真四个方向从静态模型转向闭环智能体系统。文中明确承认数字孪生等设想仍属愿景，需依赖智能体技术、传感器可靠性与监管审批的进一步突破。

限制：仅为摘要级观点综述，未涉及任何具体医学算法、数据集或实证测评；公平性仅在政策权衡处一笔带过（“equity dimensions”），没有界定受保护人群、亚组指标或偏差测量，无法据此评估算法公平性贡献。

判断：摘要为营养学领域的愿景性框架综述，未针对具体疾病或临床任务开展算法公平性分析：既无敏感属性/亚组定义，也无偏差机制、公平性指标或缓解方法的实证评估。公平/公平性仅在政策多目标权衡中被顺带提及一次，属于偶发提及，按规则排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42805435/)；模型：qoder-cn/dfmodel。

### [Artificial intelligence for equitable precision in head and neck cancer care](https://europepmc.org/article/PPR/PPR1374734)

- 标识：`p-25b3f6f3cdfa6f263c8b`；发表：2026-11-23；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

致编辑信，讨论AI在头颈癌放疗自动分割、自适应放疗、口腔癌筛查及HPV分层中的应用，并笼统建议跨人群、设备和亚组验证与监测，但未提供具体公平性指标或实证评估。

限制：仅为摘要级致编辑评论；未报告具体亚组指标、偏差机制、缓解方法或公平性实证结果；公平性论述属原则性建议。

判断：文章虽涉及头颈癌放疗和口腔癌筛查等具体任务，但对算法公平性仅作泛化建议（跨人群/设备验证、亚组监测），没有提供具体亚组指标、机制分析、评估框架或比较性缓解结果，未达到评论类文章所需的详细任务特异性公平性分析标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1374734)；模型：qoder-cn/dfmodel。

### [Structure-Biased Graph Learning for Multimodal Survival on EHR](https://neurips.cc/virtual/2026/poster/155436)

- 标识：`p-2e9e35ce1c4be18c0e3a`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出M-CADENCE多模态生存预测模型，为每种EHR模态构建稀疏、无环的加权图并以跨模态图控制参数量，在五个EHR基准（ICU死亡、循环衰竭、急诊竞争风险）上取得最佳一致性指数，并用十种语言模型评估学到的边在生理上是否合理。

限制：摘要只报告预测性能与结构学习消融，未涉及任何公平性/偏倚问题、亚组指标、敏感属性或缓解方法；仅供摘要级筛选。

判断：该文属多模态图学习生存预测的方法学工作，摘要中无算法公平性、差异测量或亚组分析证据，五项准入标准中的公平性与分组证据缺失，故排除。

证据层级：abstract；[来源](https://neurips.cc/virtual/2026/poster/155436)；模型：qoder-cn/dfmodel。

### [BMR-Restormer: A transformer-based blind inpainting network for ultrasound marker removal.](https://pubmed.ncbi.nlm.nih.gov/42551183/)

- 标识：`p-3295b40be2839e3ffd5b`；发表：2026-07-25；发现：2026-11-14
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation
- 状态：建议纳入，待审核

提出BMR-Restormer用于超声图像人工标记去除，结合MGTA/MWSA与渐进学习；并评估标记造成的模型偏倚，显示含标记训练模型在无标记图像上分类、分割和检测性能显著下降。

限制：仅摘要；未涉及人口学敏感属性或群体公平指标；标记伪影偏倚不等同于患者群体公平性，需全文确认。

判断：摘要明确报告超声标记伪影导致模型关注伪特征并在下游任务出现性能差异，同时提出预处理式标记去除方法并给出实证评估；但未涉及人口学公平属性，需全文确认。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42551183/)；模型：qoder-cn/dfmodel。

### [Improving Target-Adverse Event Association Prediction via Inverse Node Frequency Transformation to Mitigate Knowledge Graph Topological Bias](https://europepmc.org/article/PPR/PPR1373652)

- 标识：`p-3f6acf4e270b22ab1a5d`；发表：2026-11-20；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该文面向治疗性蛋白靶点-不良事件关联预测，提出逆节点频率（INF）归一化方法，用于缓解知识图谱中度数偏置（少数枢纽节点主导预测信号）的问题，并在外部未使用过的关联集上验证低度靶点召回率与排序指标表现。

限制：仅有摘要证据：所述偏置是图节点度数/拓扑稀疏性问题，未涉及受保护人群属性或群体公平定义，也未报告亚组公平指标；方法细节与公平相关结论需全文核验。

判断：任务属生物医学关联预测、方法学研究且有实证评估，但其“偏置”指知识图谱节点度数拓扑偏置而非敏感属性群体公平，未定义受保护群体、亚组发现协议或个体相似性公平定义，属通用鲁棒性/稀疏性问题，不构成医学算法公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1373652)；模型：qoder-cn/dfmodel。

### [Cohort Versus Nested Case-Control Designs for Predicting Early-Onset Gastrointestinal Cancer Using Electronic Health Records](https://www.medrxiv.org/content/10.64898/2026.10.16.26365758v2)

- 标识：`p-4501774405f48d459bfb`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究比较队列设计与嵌套病例对照设计对基于电子健康档案的早发性胃肠道肿瘤（EOGIC）预测模型的影响，评估AUPRC、AUROC、等渗重校准前后的校准度以及特征排序的稳定性，并比较LASSO、XGBoost与多层感知机。结论认为队列设计更贴近真实发病率与时间关系，病例对照设计所得排序更依赖算法，模型应在发病代表性队列中重新评估与校准。

限制：摘要聚焦研究设计与模型性能（判别、校准、特征排序、时间偏倚），未涉及任何受保护人群分组、差异指标或公平性缓解方法；缺少亚组分析，也未提供数据或代码信息。

判断：摘要讨论的是抽样设计（队列与病例对照）对罕见结局预测模型判别度、校准和特征排序的影响，属于方法学与稳健性问题；文中没有按种族、性别、年龄等属性定义的群体，也没有任何算法公平性、差异测量或缓解的问题设定，因此不满足公平性分组与公平性评价两项纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.10.16.26365758v2)；模型：qoder-cn/dfmodel。

### [ARBITER: retrieval-augmented generation for automated PROBAST+AI risk-of-bias assessment of HIV, HBV and HCV prediction models: a proof-of-concept validation study](https://europepmc.org/article/PPR/PPR1351930)

- 标识：`p-48b9e5d40beb02d005ae`；发表：2026-10-28；发现：2026-11-09
- 主题：待分类
- 状态：机器建议排除，待抽查

ARBITER是一项基于检索增强生成的风险偏倚评估工具，用于HIV、HBV和HCV预测模型的PROBAST+AI评估，并与Claude Sonnet 4.6及人类统计专家比较一致性。

限制：仅摘要；未报告算法公平性、亚组差异、敏感属性或缓解措施；不能据此判断全文是否涉及公平性。

判断：摘要聚焦PROBAST+AI偏倚风险评估工具验证，未提出算法公平性、差异或受保护群体分析问题，属于偏离公平性综述主题。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1351930)；模型：qoder-cn/dfmodel。

### [Development and internal validation of a CSF-free machine-learning model to distinguish immune checkpoint inhibitor-induced encephalitis from HSV-1 and anti-LGI1 encephalitis](https://europepmc.org/article/PPR/PPR1354554)

- 标识：`p-4d243e183a986cc09be8`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

研究开发并内部验证一个不含脑脊液特征的随机森林模型，用于区分免疫检查点抑制剂相关脑炎与HSV-1脑炎及抗LGI1脑炎，比较含与不含CSF特征的判别、校准和决策曲线表现，并分析MRI等特征贡献。

限制：摘要仅报告小样本内部验证的模型性能，全文未涉及算法公平性、受保护群体或亚组差异分析；数据来源混杂风险不等同于公平性评估。

判断：摘要为临床预测模型开发与内部验证，虽含算法与实证评估，但未提出算法公平性、差异、编码或缓解问题，也无受保护群体或亚组公平性分析，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1354554)；模型：qoder-cn/dfmodel。

### [Development and validation of early warning scores predicting 24 h mortality addressing intercurrent medical interventions in Denmark: a multicentre retrospective cohort study of 2·08 million hospital encounters.](https://pubmed.ncbi.nlm.nih.gov/42988715/)

- 标识：`p-515324d349beb4aea4b7`；发表：2026-11-05；发现：2026-11-09
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare
- 状态：待核验

丹麦15家医院208万次成人就诊的回顾性队列，比较NEWS、简化NEWS、DEWS与XGBoost模型预测24小时全因死亡的临床净获益，并用倾向评分加权缓解干预偏倚；按初始NEWS风险层分析效果异质性。

限制：仅摘要可见；报告的是按NEWS风险分层的异质性，未给出按年龄、性别等受保护属性的公平性指标，也未明确公平性定义，需全文核实。

判断：摘要评估预警评分的临床效用与亚组性能异质性，并处理干预偏倚，但分层结果为风险组而非受保护属性，公平性证据不足；全文可能含人口学亚组分析，暂作保留。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42988715/)；模型：qoder-cn/dfmodel。

### [Comparative effectiveness of initiating nifedipine versus labetalol in early gestation for chronic hypertension in pregnancy.](https://europepmc.org/article/MED/43072612)

- 标识：`p-61e05492485eb59d2377`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

基于Merative MarketScan商业理赔数据库的目标试验模拟，比较妊娠23周前开始使用硝苯地平与拉贝洛尔的孕妇在妊娠丢失、早产及子痫前期风险上的差异，采用加权Aalen-Johansen估计处理混杂、信息性删失与竞争风险。

限制：摘要仅涉及药物比较效果研究，未涉及任何AI/ML模型的公平性评估、亚组公平性指标或偏倚机制分析；“算法”仅指识别妊娠的理赔算法，不属于被评估的医疗AI模型。

判断：该文为药物比较效果观察性研究，无算法公平性/偏倚/缓解或公平性测量问题，也无按群体属性的亚组公平性评估，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43072612)；模型：qoder-cn/dfmodel。

### [Development and internal validation of a CSF-free machine-learning model to distinguish immune checkpoint inhibitor-induced encephalitis from HSV-1 and anti-LGI1 encephalitis](https://europepmc.org/article/PPR/PPR1355264)

- 标识：`p-66a0131f9ccb7890785d`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在51例中开发并内部验证随机森林模型，用于区分免疫检查点抑制剂相关脑炎、HSV-1脑炎和抗LGI1脑炎，比较含与不含CSF特征的判别和校准，并报告MRI与CRP为主要贡献。

限制：仅基于摘要；未报告敏感属性、亚组公平性指标、差异分析或公平性缓解评估；样本量小且为内部验证。

判断：摘要聚焦无CSF机器学习模型的临床判别与内部验证，未提出或评估算法公平性、差异、编码或缓解问题；数据来源混杂提示不属于算法公平性分析。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1355264)；模型：qoder-cn/dfmodel。

### [Antibiotic Choice for Community-Acquired Pneumonia in Children With Medical Complexity.](https://europepmc.org/article/MED/42838530)

- 标识：`p-72d2098ba0d9a6374d16`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

本研究采用目标试验模拟的队列设计，在学术医疗系统内比较医学复杂儿童（CMC）因非重症社区获得性肺炎（CAP）住院时，初始使用广谱抗生素与窄谱抗生素的疗效差异。研究纳入847次住院记录，采用逆概率治疗加权控制混杂，并以Royston-Parmar生存模型分析出院时间，结果显示两组在出院时间、进展为重症CAP及30天再就诊方面均无显著差异。

限制：摘要仅报告临床比较效果，未涉及任何AI/机器学习模型评估，也未涉及算法公平性、亚组差异、偏倚机制或缓解方法。无法据此文判断算法公平性贡献。

判断：该文为儿童肺炎抗生素选择的临床比较效果研究，使用统计加权与生存模型，而非AI/ML算法；摘要中无任何算法公平性、偏倚测量或群体差异分析，不符合纳入的五项证据标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42838530)；模型：qoder-cn/dfmodel。

### [A multimodal CT-based machine-learning model for differentiating pulmonary sarcomatoid carcinoma from conventional non-small cell lung cancer: an internally validated study](https://europepmc.org/article/PPR/PPR1348078)

- 标识：`p-7d6abfecd7636ea459d5`；发表：2026-10-22；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于三个中心的397例患者，构建临床-CT语义、放射组学和深度学习特征的多模态融合模型，用于在病理诊断前区分肺肉瘤样癌（PSC）与普通非小细胞肺癌，并采用重复嵌套交叉验证评估判别力、校准与工作点表现。

限制：摘要仅报告模型开发与内部验证，未涉及任何按人群属性（如种族、性别、年龄、社会经济地位）的公平性分析、亚组差异测量或偏倚机制探讨；采集异质性仅作为混杂因素处理。

判断：该文为CT影像组学/深度学习诊断模型的开发与内部验证研究，研究问题为PSC与c-NSCLC的鉴别，未提出算法公平性问题，也未定义受保护群体或进行亚组公平性测量，不符合纳入所要求的公平性证据条件。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1348078)；模型：qoder-cn/dfmodel。

### [Mediterranean Diet, Physical Activity, and Sleep in Endometriosis: An Age-Comparable Case-Control Study with Exploratory Machine Learning Discrimination.](https://pubmed.ncbi.nlm.nih.gov/43030256/)

- 标识：`p-871ab9f4cc09b5f81ad5`；发表：2026-10-31；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该横断面病例对照研究比较177名女性（77例自报并经操作确诊的子宫内膜症患者与100名年龄更接近的对照）的地中海饮食、体力活动与睡眠情况，用年龄校正逻辑回归和三种机器学习算法评估自我报告数据对子宫内膜症的区分能力（最优AUC-ROC 0.933，仅用前置与饮食变量为0.67–0.73）。结论认为校正年龄与多重检验后饮食和体力活动无组间差异。

限制：摘要仅涉及病例与对照的疾病状态比较及机器学习区分性能，未涉及任何敏感属性、亚组公平性指标、偏倚机制或缓解方法，也无公平性评测设计；因此无法据摘要判断是否存在算法公平性分析。

判断：研究为子宫内膜症的病例对照生活方式比较与机器学习区分性能评估，属临床流行病学与诊断建模，全文摘要未出现算法公平性、差异表现、敏感属性亚组或偏倚缓解问题；病例/对照分组不是敏感属性分组，故五项标准中的公平性、分组与公平性评测均不成立。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43030256/)；模型：qoder-cn/dfmodel。

### [Self-report label bias in machine learning screening for undiagnosed diabetes: development, validation and offline on-device deployment of an interpretable HbA1c-anchored tool.](https://pubmed.ncbi.nlm.nih.gov/43033525/)

- 标识：`p-8e1089bbb872533b5f51`；发表：2026-11-10；发现：2026-11-21
- 主题：Bias Mechanisms and Measurement、Mitigation with Unverified Stage
- 状态：待核验

基于NHANES与BRFSS数据，量化自报糖尿病诊断标签如何改变筛查模型优先人群，发现该标签部分编码就医可及性；采用正-未标记学习校正BRFSS模型，并开发、验证可解释的HbA1c锚定筛查工具（EBM），在同等转诊率下与指南规则比较并做外部验证。

限制：仅见摘要：未报告按种族、性别、年龄或社会经济地位分组的模型性能差异，公平性证据主要体现为标签编码与特征归因；分组公平性评估及代码/数据可用性需全文确认。

判断：摘要明确给出医学任务（未诊断糖尿病筛查）、算法（EBM）、偏倚机制（自报标签编码就医可及性）与实证评估，但未定义受保护群体、亦未报告亚组性能或亚组发现流程，公平性贡献是否成立需全文核实，故暂列hold。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43033525/)；模型：qoder-cn/dfmodel。

### [Anthropometric and Psychological Variables Associated with Body Mass Index: A Sex-Stratified Evaluation of Students from a Romanian University.](https://pubmed.ncbi.nlm.nih.gov/43028626/)

- 标识：`p-923f4ac4a8b6eae7cf82`；发表：2026-10-24；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为罗马尼亚奥拉迪亚大学445名学生的横断面研究，按性别分层分析颈围、体质指数肥胖指数（BAI）、右手2D:4D指长比及生活满意度、社会支持等心理社会变量与BMI分组的关联，采用多变量线性回归与探索性ROC分析；结果颈围与BAI为主要显著正相关指标，指长比单独分类AUC在男性0.745、女性0.805。

限制：仅提供摘要，无全文方法、代码或外部验证信息；样本为便利抽样，阈值内部推导且作者自述存在数学乐观偏倚；分析为传统统计回归与ROC，未涉及算法公平性测量。

判断：研究属传统流行病学/人体测量学横断面分析，按性别分层仅为分别建模，未提出任何算法公平性、偏倚机制、子群体差异或缓解措施问题；缺乏AI/ML算法被评估的明确证据，不满足五项准入标准，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43028626/)；模型：qoder-cn/dfmodel。

### [CHARMS and PROBAST+AI: an updated template for Data Extraction and Risk of Bias Assessment in systematic reviews of prediction models](https://www.medrxiv.org/content/10.64898/2026.08.26.26361189v2)

- 标识：`p-924cebecd0e2a9924572`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该文介绍更新版CHARMS与PROBAST+AI Excel数据提取与偏倚风险评估模板，用于系统评价传统统计与AI/ML临床预测模型，新增预测变量预处理、类别不平衡处理、重校准与数据泄漏等信号问题，并自动生成汇总表与图形。

限制：仅有摘要，未见任何公平性评价指标、受保护群体定义或亚组差异分析；所述类别不平衡与重校准属通用方法学质量条目，而非算法公平性内容。

判断：属于预测模型系统评价的偏倚风险评估工具论文，聚焦方法学质量与适用性。摘要未提出算法公平性/差异/编码/缓解问题，未定义受保护群体或亚组分析方案，也无公平性实证测量，故不符合五条纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.08.26.26361189v2)；模型：qoder-cn/dfmodel。

### [Learning from Maternal Mortality Confidential Enquiries: Sociodemographic Determinants Relevant to Equitable Guideline Development](https://europepmc.org/article/PPR/PPR1359271)

- 标识：`p-97c54bcea3ab95e0c708`；发表：2026-11-05；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该综述比较高收入国家孕产妇死亡保密调查报告，提取与孕产妇死亡相关的社会人口学决定因素，并为16个国家制定公平清单以支持女性健康指南制定。

限制：仅提供摘要；未涉及AI/ML算法、模型评估、算法公平性指标或缓解措施；社会人口学因素报告差异不等同于算法公平性分析。

判断：文章是孕产妇死亡监测报告综述与公平清单开发，未评估任何AI/ML算法或算法公平性问题，不符合医学算法公平性范围。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1359271)；模型：qoder-cn/dfmodel。

### [AI-powered radiology report simplification in Arabic: A prospective evaluation of patient-perceived understandability and clinical safety.](https://pubmed.ncbi.nlm.nih.gov/42546532/)

- 标识：`p-9d65abc11d11465e0b29`；发表：2026-08-01；发现：2026-11-14
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

该研究在阿拉伯语门诊场景前瞻性评估本地部署的两阶段LLM放射报告简化系统（Qwen3-14B结构化提示做英文简化，微调Hala-1.2B做阿拉伯语翻译），98名患者按随机顺序比较传统报告与AI简化英文/阿拉伯文报告的易懂性，并由三名放射科医生按七域量表评估临床安全性与幻觉率。

限制：仅有摘要；研究未按性别、年龄、语言或社会经济地位等群体开展公平性比较，无亚组指标、偏倚机制或缓解方法。健康公平仅在结论中笼统提及，非可检验的公平性分析。

判断：该文是放射报告简化系统的可行性与临床安全性评估，虽涉及临床任务、LLM算法与实测评价，但缺少算法公平性核心问题：无群体定义与亚组比较、无偏倚或差异性测量及缓解方法，仅笼统提及服务不足人群与健康公平，按规则排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42546532/)；模型：qoder-cn/dfmodel。

### [Recoverability-Centered Trajectory Governance for Long-Horizon Clinical AI Agents.](https://europepmc.org/article/MED/43066768)

- 标识：`p-a7799d62e7ff28b673f4`；发表：2026-11-19；发现：2026-11-28
- 主题：Mitigation with Unverified Stage
- 状态：机器建议排除，待抽查

提出以“可恢复性”为中心的长程临床AI智能体轨迹治理框架，区分“可逆性”（动作属性）与“可恢复性”（演化轨迹属性），定义恢复裕度与再授权边界，并设想持续义务追踪、独立监测、权限收缩、降级运行与人工接管等机制，以及轨迹压力测试、恢复裕度指标与中断接管测试等评估手段。

限制：仅为概念框架与立场性论述，未开展任何实证测量或子群分析；公平仅以“可恢复性也是公平问题”一句泛泛提及，未定义受保护群体、未给公平指标或结果；作者自述其指标与机制仍需领域化落地与实证验证。

判断：该文讨论临床AI智能体多步轨迹的安全治理与人工接管再授权，属概念性评论；公平仅在结尾附带一句提及，缺乏明确的算法公平或差异问题、未定义受保护群体或子群发现方案，也没有实施的实证或测量评估，符合“附带提及公平”的排除标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43066768)；模型：qoder-cn/dfmodel。

### [Association between patients’ knee posture and patient satisfaction in primary care consultations](https://europepmc.org/article/PPR/PPR1365698)

- 标识：`p-b1c2ba955b21e73bf64e`；发表：2026-11-12；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为探索性观察研究，纳入东京女子医科大学综合内科门诊患者，通过对问诊录像最后30秒双膝姿势（屈曲/中立/伸展）进行人工目视分类，并以12条目患者满意度问卷评估满意度，用单因素方差分析和Bonferroni校正比较组间差异。结果显示中立膝姿势组满意度显著高于伸展组，但作者强调结果仅为探索性，不能推断因果。

限制：摘要未涉及任何AI/机器学习算法、公平性定义、受保护群体或亚组差异分析；膝姿势分类为人工目视评定，未做仪器测量；单中心、仅三名医师、样本量有限且未调整混杂因素，作者自述无法确立因果，也不能用于个体预测。

判断：研究考察门诊问诊中患者膝姿势与满意度问卷得分的关联，属于医患沟通与非言语行为观察研究，既无AI/算法被评估，也无任何算法公平性、群体差异或偏倚测量问题，五项纳入证据标准均未满足，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1365698)；模型：qoder-cn/dfmodel。

### ["Independent Predictors of Early Mortality among TB/HIV Co-infected Patients in Northern Cameroon: A Multivariate Logistic Regression and Sensitivity Analysis"](https://www.medrxiv.org/content/10.64898/2026.11.17.26368275v1)

- 标识：`p-b285bb46f70ad453d388`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究分析喀麦隆北部TB/HIV合并感染者早期死亡的危险因素，使用多变量logistic回归及地理分层敏感性分析，发现偏远地区、WHO III/IV期、依从性差和高病毒载量相关。

限制：摘要仅报告流行病学风险因素与地理差异，未评估AI/ML模型的公平性、亚组性能、偏倚机制或缓解措施；医疗可及性不平等不等同于算法公平性。

判断：研究问题是临床流行病学风险因素，而非算法公平性；未涉及模型偏倚、亚组公平性指标或缓解方法。地理/医疗可及性差异不能作为算法公平性证据，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.17.26368275v1)；模型：qoder-cn/dfmodel。

### [AI-Based Prediction of Total Porosity Volume Fraction from 3D CT Volumes: A Volumetric Regression Approach](https://europepmc.org/article/PPR/PPR1370350)

- 标识：`p-b34d58a13643bfcc986f`；发表：2026-11-18；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

提出基于3D CNN的工业CT孔隙体积分数直接回归方法，绕过分割；用合成体模和噪声水平比较Otsu与随机森林，并指出合成数据中的捷径学习问题。

限制：仅基于摘要；研究属工业无损检测，未报告公平性指标、敏感属性或缓解评估。

判断：该摘要为工业CT无损检测的孔隙率回归方法，未涉及医学/临床任务、算法公平性、受保护群体或亚组比较，故不纳入。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1370350)；模型：qoder-cn/dfmodel。

### [When multi-institutional dataset aggregation masks shortcut-like behavior in Foundation Models for medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42641372/)

- 标识：`p-b450c1e3be8d7e77257b`；发表：2026-08-22；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

研究乳腺X线摄影分类中基础模型特征在十个异质数据集聚合训练下的捷径样行为：数据集身份可从嵌入中恢复，临床标签可分性较低，并出现数据集依赖的错误率、置信度与校准差异；进一步比较对抗训练、最差组优化和平衡微调的缓解效果。

限制：仅摘要可见；未提供具体效应量、完整亚组定义、统计检验及缓解方法的实现细节，年龄相关发现属探索性，缓解阶段标签也需全文确认。

判断：摘要明确以乳腺X线摄影分类为临床任务，评估基础模型嵌入和下游分类器的数据集/年龄相关差异，报告捷径样机制并实证比较多种缓解方法，满足五项证据标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42641372/)；模型：qoder-cn/dfmodel。

### [Interpretable Probabilistic Medical Image Segmentation via Gaussian Process with Explicit Modelling of Annotation Bias and Variability](https://papers.miccai.org/miccai-2026/0506-Paper2379.html)

- 标识：`p-b856d6298dcd05b4e49b`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出基于随机变分高斯过程的logit空间概率分割框架，将预测分解为图像相关参考logit分布与标注者特定的偏置/方差扰动，从而显式刻画标注者间与标注者内变异对预测分布的影响；在多标注者医学图像数据集上校准改善而分割精度相当。

限制：摘要中的“偏置/方差”指标注者（rater）变异与标注偏置，未涉及任何受保护人群属性、亚组差异或算法公平性度量；无影像模态说明；仅摘要级证据。

判断：虽为医学影像分割算法并含实证评估，但研究问题是标注者变异建模与不确定性校准，而非算法公平性；未定义人群亚组、未报告任何公平性指标或缓解措施，属于标注偏置/鲁棒性范畴，不满足公平性判据。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0506-Paper2379.html)；模型：qoder-cn/dfmodel。

### [A deep learning model for detection and staging of osteonecrosis of the femoral head on x-ray images: a retrospective, large-scale, multicentre study in China.](https://europepmc.org/article/MED/42934014)

- 标识：`p-b93a39c7c0676b99e9b3`；发表：2026-10-26；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该回顾性多中心研究基于YOLOv8开发了OsteoAID模型，用16家中国三级医院的髋部正位X线图像实现股骨头坏死（ONFH）的自动检出与Ficat-Arlet分期，并与影像科医生、骨科医生及MRI金标准进行比较，报告了较高准确率及辅助诊断带来的提升。

限制：摘要中未涉及任何算法公平性、亚组差异或偏倚分析，也未报告按性别、年龄、医院/地区或设备等分组的性能指标；因此无法据此评估其公平性贡献。

判断：摘要聚焦于ONFH检测与分期的模型性能及与医生的对比，未提出公平性/偏倚/编码或缓解问题，也未定义分组或进行亚组评价，属于与算法公平性无关的普通诊断性能研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42934014)；模型：qoder-cn/dfmodel。

### [Explainable Classification Models for Identifying Elevated Gastrointestinal Symptom Burden in Honduran Communities: A Cross-Sectional Study.](https://pubmed.ncbi.nlm.nih.gov/43028313/)

- 标识：`p-c4d939a39c87bfe230c4`；发表：2026-10-22；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在洪都拉斯5省85个社区1838名12–49岁居民中，用人口学与生活方式数据构建可解释模型，识别同时存在多种胃肠道症状负担者。比较逻辑回归与六种机器学习分类器，采用重复嵌套交叉验证与社区分组交叉验证，评估区分度、校准、决策曲线、SHAP及亚组表现，结论为简约逻辑回归性能与复杂模型相当。

限制：摘要仅提及“亚组表现”评估，未界定任何公平性相关群体属性（如性别、年龄、族裔、社会经济地位），也未提出算法公平性、差异或不平等问题；无偏倚机制或缓解方法分析。仅摘要层面，无法判断全文是否包含公平性审计。

判断：具备医学任务（胃肠道症状负担识别）与机器学习模型评估，但摘要未确立算法公平性问题：无明确受保护属性、无差异或偏倚度量框架，亚组表现评估被泛化描述。按规则，泛化亚组表现与稳健性不足以构成公平性研究，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43028313/)；模型：qoder-cn/dfmodel。

### [Scalable frameworks for local evaluation of AI-enabled imaging devices using PACS-integrated large language models](https://www.medrxiv.org/content/10.64898/2026.11.25.26368956v1)

- 标识：`p-c7836e10749ff97a50e0`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在符合HIPAA的PACS环境中部署LLM作为评判者，构建两套可扩展框架（序列筛选、报告衍生标签生成），用于颅内出血检测设备的本地评估；在两家医院4000例平扫头颅CT上比较报告与设备输出的一致性，并按临床情境分析不一致来源。

限制：仅有摘要：不一致分析基于近期颅内手术、高密度非出血病灶等临床情境，未见受保护属性（人口学）分层指标、公平性度量或缓解方法；未报告各机构间或人群间差异比较。

判断：文章核心是AI影像设备本地化评估流程（LLM辅助序列选择与标签生成）及设备-报告一致性测量，虽提及机构间因人口学构成不同可能导致性能差异，但未开展基于受保护属性的公平性分析、亚组公平性度量或缓解研究，亚组仅为临床情境（手术史、高密度病灶），属一般鲁棒性/站点变异评估，不构成算法公平性问题。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.25.26368956v1)；模型：qoder-cn/dfmodel。

### [Anatomical and spectral foundation of skin pigmentation bias in optical oximetry](https://europepmc.org/article/PPR/PPR1376789)

- 标识：`p-dbb8ad0d041291c72225`；发表：2026-11-24；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究用深度分辨光声成像，在46名覆盖6种Fitzpatrick皮肤类型的健康志愿者中，评估41个波长下血氧测定的皮肤色素相关偏差；发现表皮信号与黑色素吸收及皮肤类型强相关，短波长偏差最大，而肌肉氧合受皮肤类型影响较小。

限制：仅摘要；样本为健康志愿者，未验证临床结局；所提解剖靶向与波长优化尚属建议，未实施干预评估。

判断：摘要明确以脉搏血氧为临床任务，按Fitzpatrick皮肤类型评估色素相关测量偏差，并用3016次光声扫描在41个波长上做实证机制分析，符合偏见机制与公平性评估的纳入条件。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1376789)；模型：qoder-cn/dfmodel。

### [Memory-guided mutual information optimization in retinal imaging for early stroke detection and subtyping.](https://europepmc.org/article/MED/43014078)

- 标识：`p-e325d3be42451c51b6cb`；发表：2026-11-09；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

提出RetCEVD框架，利用无创视网膜OCT血管成像（OCTA）辅助检测缺血性脑血管病（ICVD），通过记忆引导的互信息优化策略约束类内共享信息、抑制类间冗余依赖，学习细微视网膜微血管异常表征。在24,438张多中心图像上验证ICVD检测、病因亚型分型及症状状态分类，并提供两年随访的纵向验证与可解释性分析。

限制：摘要仅报告诊断性能与可解释性，未涉及任何公平性、亚组差异、敏感属性或偏倚分析；仅摘要可见，无法判断全文是否包含亚组评测。

判断：摘要聚焦视网膜OCTA图像上的卒中/ICVD检测与时序验证，属临床方法学研究，但全文未提及算法公平性、群体差异、敏感属性或缓解措施，缺少公平性问题的明确证据，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43014078)；模型：qoder-cn/dfmodel。

### [Machine learning for maternal risk prediction in resource- constrained antenatal care: evidence-to-implementation gaps and implications for Sustainable Development Goal 3](https://europepmc.org/article/PPR/PPR1365530)

- 标识：`p-ebc11a06a333203c74b7`；发表：2026-11-12；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究笔记梳理资源受限产前保健中的孕产妇风险机器学习预测证据，比较判别性能、外部验证、校准、亚组评估与实施转化，并以卢旺达随机森林和乌干达子痫前期模型说明准确率与召回率的落差。

限制：仅摘要可见；作为研究笔记，摘要未给出具体亚组指标或实质公平性分析，无法确认全文是否包含此类内容。

判断：摘要虽涉及孕产妇风险机器学习并笼统提到亚组评估与公平，但未定义受保护群体、未报告公平性指标或偏差机制，也未开展公平性实证测量，属偶提公平性，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1365530)；模型：qoder-cn/dfmodel。

### [CIPHER: Causal Intervention Pathways for Healthcare Equity and Robustness](https://papers.miccai.org/miccai-2026/0168-Paper2601.html)

- 标识：`p-eeaf2cb426e9dc3b77fa`；发表：2026；发现：2026-11-28
- 主题：Pre-processing Mitigation、Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出CIPHER框架，用结构因果模型刻画敏感属性影响医学影像的四条路径，并借助扩散模型与无分类器引导生成反事实样本进行多路径干预。在胸片和皮肤镜基准上，最差组差异平均降低35.8%，总体诊断准确率提升。

限制：仅有摘要：未给出敏感属性标注来源、各子组样本量、具体公平性指标及模型实现细节；干预阶段与临床有效性需全文确认。

判断：摘要明确以医学诊断深度学习为对象，针对race/sex等敏感子组差异，提出扩散生成反事实数据增强方法，并在胸片和皮肤镜基准上实证降低最差组差异35.8%，五项标准均有直接证据。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0168-Paper2601.html)；模型：qoder-cn/dfmodel。

### [A Dual-Criterion Variable Inclusion Strategy for Improved Confounder Inclusion in Small-Sample Trauma Cohorts: An Empirical Methodological Study](https://europepmc.org/article/PPR/PPR1348111)

- 标识：`p-f352228a5c9bd18d0291`；发表：2026-10-22；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在88例脑挫裂伤行去骨瓣减压术的小样本队列中，提出“双准则”变量纳入策略（基线不均衡检验或单因素结局检验取并集），与单一P值筛选对比，并用岭回归作敏感性分析、随机森林作对照，预测创伤后肺部感染。结果显示双准则可纳入更多混杂因素，减少遗漏偏倚，简约模型表观AUC 0.712、校正AUC 0.693，校准MAE 0.033。

限制：仅见摘要；未涉及任何算法公平性/差异性问题，未定义受保护群体或亚组，也无亚组性能指标；方法学贡献属统计混杂校正，非公平性评估或缓解。

判断：摘要聚焦小样本队列的混杂变量筛选与预测模型性能，属统计方法学与临床预测研究；没有算法公平性问题、未定义群体/属性、无亚组公平性度量或缓解措施，故不满足公平性相关纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1348111)；模型：qoder-cn/dfmodel。

### [Out-of-Distribution Generalization of Pretrained Multi-Label Chest X-Ray Classifiers: A Retrospective External Validation of Seven Models.](https://pubmed.ncbi.nlm.nih.gov/43088946/)

- 标识：`p-f5cf16c3a35d51ee6416`；发表：2026-11-18；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：待核验

回顾性外部验证7个预训练胸片多标签分类器在巴西BRAX 18,424例研究上的分布外表现：宏AUROC较同分布下降6.0–11.4个百分点，默认输出校准与操作点无法迁移，重校准后ECE降至0.001–0.003；另报告年龄组及前后位、后前位摄片的分层AUROC差异，并建议本地验证与分层报告。

限制：仅见摘要：研究问题为分布外泛化与校准迁移，未将公平性设为核心问题；亚组分析仅覆盖年龄与投照体位，后者不属于常规受保护属性，未报告亚组样本量、其他敏感属性或去偏方法；单中心巴西队列，外推有限。

判断：该文为胸片分类器的原创外部验证，含AUROC、校准与亚组分层测量，具备医学任务、算法对象与实证评估；但摘要未明确提出算法公平性、偏倚或缓解问题，亚组分层以站点漂移与稳健性为主线。按规则，单纯站点移位与通用稳健性不足以确立公平性，需全文核实是否存在成体系的公平性分析。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43088946/)；模型：qoder-cn/dfmodel。

### [Transforming Pixels to Phenomics-based Representations for Generalizable Medical AI: Findings from the International AID-MRI Study](https://europepmc.org/article/PPR/PPR1377424)

- 标识：`p-f601c24e9402da55151a`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

研究利用国际AID-MRI队列的cine CMR，比较原始像素与4D心脏形态/形变表型表征训练的HCM分类器，在扫描仪厂商、型号及参与者性别和种族等压力测试下评估泛化，报告表型表征保持较高AUC。

限制：仅摘要；性别和种族与扫描仪厂商/型号合并为泛化压力测试，未分别报告亚组差异或公平性指标；无法确认完整方法、代码和数据可用性。

判断：摘要给出HCM分类、AI分类器、按性别/种族及扫描仪域的压力测试与AUC结果，并用4D表型表征缓解捷径学习；五项证据均可定位，建议纳入全文复核。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1377424)；模型：qoder-cn/dfmodel。

### [Interpretable competing-risk prediction of hepatocellular carcinoma in cirrhosis from region-wide routine health data](https://www.medrxiv.org/content/10.64898/2026.11.19.26368516v1)

- 标识：`p-f7f8ebbc02fa24dd6bd1`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

研究基于安达卢西亚区域电子健康记录开发可解释三分类竞争风险模型，预测肝硬化患者12个月内HCC、死亡/移植或无事件，并与aMAP和THRI比较，显示HCC判别力更优且能区分癌症与肝衰竭信号。

限制：仅为摘要；未报告种族、性别、年龄、社会经济地位等受保护属性或亚组公平性分析；高风险组人数比较不构成算法公平性评估。

判断：摘要聚焦HCC竞争风险预测模型性能与可解释性，未涉及算法公平性、受保护群体或差异评估；“equal group size”指风险组人数而非人群公平分组。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.19.26368516v1)；模型：qoder-cn/dfmodel。

### [Robust Mitigation of Age-Dependent Confounding Effects via Sample-Difficulty Decorrelation](https://papers.miccai.org/miccai-2026/0904-Paper2145.html)

- 标识：`p-f8792168c048c56497d6`；发表：2026；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

提出针对医学影像分类中年龄混杂的稳健缓解框架：按标签条件建模样本难度并对年龄–难度趋势去相关，结合Huber加权与年龄覆盖分数，在两套放射学数据上降低年龄相关的真阳性/假阳性差异并保持AUC。

限制：仅基于摘要，未提供具体影像模态、数据集名称、年龄分组阈值、代码或完整实验细节，无法核实统计显著性与外部有效性。

判断：摘要明确涉及医学影像分类、年龄相关性能差异、训练期去相关方法及两套数据集的实证评估，五项标准均有直接证据。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0904-Paper2145.html)；模型：qoder-cn/dfmodel。

### [Simulation-Based Development, Stress Testing, and External Physiological Benchmarking of a DKA Early-Warning Framework Intended for Future Nurse-Facing Evaluation.](https://pubmed.ncbi.nlm.nih.gov/43028810/)

- 标识：`p-fc980d34ff004464f5b8`；发表：2026-11-06；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

研究用两万条合成DKA时序数据开发并压力测试早期预警框架，比较BHB规则与XGBoost，并通过表型一致化、反事实生命体征和IOBP2外部数据检验模拟器捷径与分布不匹配，发现模型优势依赖模拟器构建，仍需前瞻性临床验证。

限制：摘要仅报告合成模拟与IOBP2分布比较，未涉及按年龄、性别、种族等群体定义的算法公平性评估，也未提供公平性指标或缓解方法；外部数据不能验证DKA预测。

判断：文章评估DKA预警模型的模拟器捷径和外部生理基准，属于稳健性与基准验证；摘要未提出算法公平性问题、敏感群体或公平性指标，故不满足公平性准入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43028810/)；模型：qoder-cn/dfmodel。

### [Open World MRI Reconstruction with Bias-Calibrated Adaptation](https://papers.miccai.org/miccai-2026/0732-Paper0763.html)

- 标识：`p-ff2ba0ff3c3d599f9ad7`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 BiasRecon，一个面向开放世界 MRI 重建的“偏差校准”自适应框架：以最小干预原则，在测试时通过频率引导的先验校准变量、基于分数的去噪以及利用 SURE 的自适应正则化交替优化，仅需不到 100 个可调参数即可适应未见中心、解剖部位或采集协议，并在四个数据集上取得最优性能。

限制：摘要中“bias”指分布偏移/域偏移引起的统计偏差，而非人口学群体层面的算法公平性；未涉及任何受保护属性、亚组指标或公平性度量，也未提及代码或数据集公开情况。

判断：该工作是 MRI 重建的测试时域适应方法，其“bias-calibrated”指跨中心、跨协议的分布偏移校准，属于泛化/鲁棒性研究。摘要未定义任何人群群体（如种族、性别、年龄），也未评估亚组差异或公平性指标，因此不满足算法公平性问题的判定标准。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0732-Paper0763.html)；模型：qoder-cn/dfmodel。

### [Hierarchical detection of neonatal brain pathologies using a two-stage deep learning framework from magnetic resonance imaging.](https://pubmed.ncbi.nlm.nih.gov/43031676/)

- 标识：`p-05c60193f5811117e901`；发表：2026-10-30；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

提出基于新生儿脑MRI的两阶段层级深度学习流程：Stage-1用3-D ResNet-18回归脑龄并据脑龄差距阈值筛查髓鞘化延迟，Stage-2再用3-D ResNet-18完成正常、HIE与脑积水三分类，报告Stage-2 AUC 0.919±0.024。

限制：摘要仅给出回归R²与整体AUC等性能指标，未涉及任何公平性、偏倚、亚组或敏感属性分析，也无相关代码与数据说明。

判断：医学任务（新生儿脑病理MRI检测）与算法（两阶段深度学习）成立，但摘要未提出任何算法公平性/偏倚问题，也未定义分组或敏感属性，仅报告整体性能，故不含公平性研究要素。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43031676/)；模型：qoder-cn/dfmodel。

### [Responsible Artificial Intelligence: Guiding Principles for Orthopaedic Surgery.](https://europepmc.org/article/MED/43037611)

- 标识：`p-11142b1729015cc61ea3`；发表：2026-11-16；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为骨科领域的负责任AI原则性评论，提出透明可解释、临床可靠与价值导向、符合人类价值、算法公平、公平照护问责及临床专家监督六项指导原则，呼吁在肌肉骨骼照护中安全、公平地采用AI，未涉及具体疾病或任务的公平性实证分析。

限制：仅有摘要，且内容为原则性倡议：未指定具体骨科疾病或临床任务，未给出亚组指标、偏倚机制、评测框架或缓解方法比较，也无任何实验或量化证据。

判断：属于伦理与治理层面的通用原则评论，仅以一句话提及算法公平，未命名具体医学疾病或任务，也未提供实质性的算法公平分析（亚组指标、机制或评测框架），按纳入规则应排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43037611)；模型：qoder-cn/dfmodel。

### [ReLiF-3D: Prior-Guided Semi-supervised 3D MRI Segmentation via Robust Bias-Consistent Paired Views](https://papers.miccai.org/miccai-2026/0875-Paper1855.html)

- 标识：`p-1b9a623e479d24c96727`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 ReLiF-3D，一种基于 SAM-Med3D 先验的半监督 3D MRI 分割框架，通过 Smooth Orthogonal Bias Field 生成配对视图，并用置信度门控体素共正则化提升低标注下的分割稳健性。

限制：摘要仅报告分割性能提升；所谓 bias 指 MRI 偏置场或扫描仪强度不均，不涉及受保护群体或算法公平性。

判断：论文解决低标注 MRI 分割与扫描仪分布漂移，未定义公平性群体、差异指标或缓解不公平的评估，因此不属于医学算法公平性研究。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0875-Paper1855.html)；模型：qoder-cn/dfmodel。

### [SIGHT: A Methodological Appraisal Framework for Evaluating Large Language Models in Ophthalmology](https://arxiv.org/abs/2610.15958)

- 标识：`p-1d69c85a37b528600868`；发表：2026-10-11；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文批判性综述眼科大语言模型评估研究，提出SIGHT五域、20项方法学评价框架，关注样本来源、盲法、对照公平性、配对数据处理与透明度。其“fairness”主要指对照与方法学公平，而非群体差异或算法公平测量。

限制：摘要仅说明综述与框架构建，未给出按敏感属性分组的公平性指标、差异机制或缓解评估；无法确认全文是否包含算法公平性分析。

判断：文章聚焦眼科LLM评估的方法学质量，虽提及“comparator fairness”，但没有定义受保护群体、亚组比较或算法差异测量，不满足算法公平性核心标准。

证据层级：abstract；[来源](https://arxiv.org/abs/2610.15958)；模型：qoder-cn/dfmodel。

### [Amino acid-based formula and &lt;i&gt;Clostridioides difficile&lt;/i&gt;-associated disease in infants: concerns regarding causal interpretation.](https://europepmc.org/article/MED/43018394)

- 标识：`p-1e7d50a645f4a3f54c29`；发表：2026-11-12；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

本文是针对Wang等关于氨基酸配方奶（AAF）喂养与婴幼儿艰难梭菌相关疾病（CDAD）关联研究的评论。作者指出指征混杂、婴幼儿中定植与临床致病难以区分、年龄与辅食发育差异、粪便菌群移植供体选择偏倚，以及每变量事件数仅约4.5导致校正比值比不稳定；强调横断面菌群数据无法确定时序，建议将结果解读为关联而非因果，并提出决定性前瞻研究要素（约60例裁定CDAD病例、盲法分级诊断流程、详细AAF暴露测量）。

限制：仅有摘要级文本，未提供任何算法、模型或分组公平性指标；所讨论的偏倚属流行病学混杂与因果推断问题，不涉及算法偏倚、亚组性能差异或缓解方法，缺乏AI/ML评估证据。

判断：该文为营养与微生物组流行病学研究的评论，讨论混杂、事件数不足与诊断判定等因果推断方法学问题，未涉及任何AI/ML算法被评估，也无算法公平性、亚组差异或缓解问题，不满足算法与公平性证据标准，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43018394)；模型：qoder-cn/dfmodel。

### [Healthcare providers' use and acceptance of translation technologies in multilingual healthcare settings: a cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/42919266/)

- 标识：`p-2f7dce3877d44026419f`；发表：2026-10-21；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该横断面调查研究面向德语区（n=258）与罗马尼亚（n=185）共443名医疗与社会心理服务提供者，调查其在多语言临床环境中使用翻译技术的经验与接受度。基于技术接受模型，采用OLS回归（HC3稳健推断）分析行为意向的相关因素，发现65.0%的受访者近三个月使用过翻译工具，感知有用性与行为意向关联最强（β=0.44）。

限制：仅提供摘要，未见任何算法层面的公平性评估、分组性能指标、偏差机制或缓解方法；翻译工具本身的技术属性、语种覆盖与错误分布均未量化。公平性仅以“equitable care”泛泛提及，缺乏可核查的实证公平性证据。

判断：研究为医疗服务提供者使用翻译技术的接受度调查，虽涉及语言障碍与公平可及性，但不评估任何AI/ML算法的公平性、偏差机制或缓解措施，也未定义受保护群体并测量组间差异；属泛泛提及公平的偶然性文献，不符合五项纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42919266/)；模型：qoder-cn/dfmodel。

### [Acute Stroke Classification Using Asymmetric Data Standardization and Orthogonal-Focal Loss Optimized CNN-ViT Cross-Attention Fusion: A Multicenter External Validation Study](https://arxiv.org/abs/2610.34529)

- 标识：`p-57d9615bd4c80bff0bd7`；发表：2026-10-25；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文提出一种分层计算机辅助诊断系统：采用3通道放射学预处理，将HU窗以非对称格式输入CNN与ViT，并用正交焦点损失优化的交叉注意力融合进行急性缺血性与出血性卒中分类；内部F1为95.48%，多中心外部验证降至58-62%，缺血性卒中敏感度仅57%。

限制：摘要未涉及任何算法公平性、亚组差异或敏感属性的定义与分析；“出血过度诊断”属类别层面误差，未按人群分组检验；也未报告代码、数据或按人群分层的指标。

判断：虽为卒中分型的生物医学任务、使用深度学习并实施多中心外部验证，但聚焦域偏移、硬件噪声与类别偏倚，未提出算法公平性问题，无亚组定义或公平性测量，不符合纳入标准。

证据层级：abstract；[来源](https://arxiv.org/abs/2610.34529)；模型：qoder-cn/dfmodel。

### [LeGend: Lesion-Guided Longitudinal CXR Generation via Gaussian-Biased Causal Attention](https://papers.miccai.org/miccai-2026/0580-Paper3214.html)

- 标识：`p-65cbe518156016b7407b`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 LeGend 框架，用于基于参考影像和进展描述生成随访胸部X光片。作者识别并量化了自回归生成中此前未被发现的角落/边缘注意力偏置，即随访查询过度关注非病变周边区域；进而引入高斯偏置因果注意力（GBCA），用离线视觉语言模型预测的稀疏病变坐标构造病变条件二维高斯先验，注入因果自注意力 logits，在不改动主干的前提下软性引导解码。实验显示病变相关注意力、图像保真度与分类器评估的疾病一致性有所提升。

限制：摘要仅涉及生成质量与注意力可解释性，未涉及任何受保护人群属性、组间差异或公平性指标；所谓“偏置”指空间注意力位置偏置，而非人群层面的算法公平性问题。未提供代码、数据或临床验证信息，亦无分组基线。

判断：该工作是纵向胸片生成的方法学研究，核心“corner/edge attention bias”是空间注意力偏置机制，与种族、性别、年龄、肤色等敏感属性或组间性能差异无关；摘要中无分组定义、无公平性度量、无差异评估，不满足算法公平性问题的判定条件，属离题。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0580-Paper3214.html)；模型：qoder-cn/dfmodel。

### [Fair Curriculum Learning for Concept Bottleneck Models in Dermatology](https://papers.miccai.org/miccai-2026/0368-Paper3379.html)

- 标识：`p-675a97ae8de0bf2b708b`；发表：2026；发现：2026-11-28
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出Fair Curriculum CBM，以四阶段课程学习在训练中按公平目标排序并引入对抗去偏；在SkinCon的6个Fitzpatrick类型上，最低组F1提高63%，性能差距降低44%，总体F1提高5.3%。

限制：仅摘要筛选；未核实代码、数据划分、各组样本量、公平指标定义及完整论文中的临床验证。

判断：摘要明确给出皮肤科CBM的肤色组间差异、训练中公平干预及SkinCon分组量化结果，五项证据齐全，建议纳入。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0368-Paper3379.html)；模型：qoder-cn/dfmodel。

### [Correcting historical bias in machine learning predictions of healthcare utilization in India.](https://europepmc.org/article/MED/43050464)

- 标识：`p-7abe2e1b40324a466501`；发表：2026-11-18；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation
- 状态：建议纳入，待审核

该研究使用印度LASI队列55,698名老年人数据，分别在全人群与无未满足医疗需求子样本上训练梯度提升模型，预测门诊与住院服务利用，并按收入、种姓等社会经济亚组比较预测差异，结合SHAP解释与WHO-CHOICE单位成本估算全国费用影响，指出历史就医可及性不平等可能造成预测偏差。

限制：仅见摘要：未报告各亚组样本量、量化公平指标（如差距或比值）及组间差异的统计检验；以限制训练子样本作为纠偏手段是否真正降低偏倚缺乏验证；未提及代码或数据可用性，模型与亚组定义需全文核实。

判断：摘要明确包含：以门诊和住院服务利用预测为健康任务；使用梯度提升等机器学习模型；以历史可及性差异导致的算法偏倚为核心问题；按收入与种姓等社会经济亚组比较；并给出亚组预测差异的量化结果与全国费用外推，五项标准均有摘要证据，故建议纳入，阶段与标签待全文确认。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43050464)；模型：qoder-cn/dfmodel。

### [Interrater Reliability of Clinical Resting-State fMRI Network Classification: Comparison of Human Raters and an AI Algorithm](https://www.medrxiv.org/content/10.64898/2026.11.24.26368595v1)

- 标识：`p-903c91a4cce7ece0bc2e`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究评估5名人类评分者与1个AI算法对269例临床静息态fMRI网络分类的评分者间信度，使用百分比一致率和Kappa；发现人类-AI一致性低于人类间，尤其非典型网络和噪声成分。

限制：仅有摘要；未报告敏感属性、亚组分析或公平性指标；类别不平衡的解释不等同于公平性评估。

判断：摘要仅比较人类评分者与AI在rs-fMRI网络分类上的一致性，未涉及算法公平性、敏感属性、亚组差异或缓解措施；类别不平衡仅被提及为AI一致性低的可能原因，并非公平性分析。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.24.26368595v1)；模型：qoder-cn/dfmodel。

### [Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias](https://papers.miccai.org/miccai-2026/0094-Paper4580.html)

- 标识：`p-9cb5ea11e1ab547a2ef9`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

提出OphFM-bench全国性眼底照片基准，覆盖27省逾50万成人，评估视网膜专用、通用医学视觉语言及通用骨干三类基础模型在筛查效率、地理泛化和算法公平性（年龄、性别、居住地）上的表现，并揭示低患病率地区高AUC掩盖假阳性负担的校准差距。

限制：仅基于摘要；未提供各亚组的具体指标、置信区间或校正/缓解方法，公平性结论及干预阶段需全文核实。

判断：摘要明确给出多视网膜病变筛查任务、基础模型评估、年龄/性别/居住地公平性维度及全国基准实证评估，符合五项纳入标准；但具体亚组结果需全文确认。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0094-Paper4580.html)；模型：qoder-cn/dfmodel。

### [Group-Conditioned Representation Modulation for Fair Skin Disease Diagnosis](https://papers.miccai.org/miccai-2026/0436-Paper1968.html)

- 标识：`p-aaa2c7f2ea357cdbb78f`；发表：2026；发现：2026-11-28
- 主题：In-processing Mitigation、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

提出组条件表征调制框架，针对共享骨干下群体特定特征表达不足的问题，识别与群体缺乏稳定对齐的表征成分并选择性调制，在不改变网络结构的情况下缩小皮肤病诊断的组间性能差距，实验显示总体准确率仍具竞争力。

限制：仅依据摘要筛选；摘要未说明具体敏感属性、数据集、评价指标与统计显著性，也未给出完整实验细节；匿名代码链接无法核实。

判断：摘要同时给出皮肤病诊断任务、模型性能差异、群体条件公平干预和实证结果，五项纳入标准均有直接证据，建议进入全文复核。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0436-Paper1968.html)；模型：qoder-cn/dfmodel。

### [PVminerLLM: structured extraction of patient voice from patient-generated text using large language models.](https://europepmc.org/article/MED/42952888)

- 标识：`p-c1f95a81a24c991508ae`；发表：2026-10-27；发现：2026-11-14
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

提出PVminer基准与PVminerLLM：一个经监督微调的大语言模型，用于从患者生成文本中结构化抽取“患者声音”（社会处境、就医体验等）。在多个数据集与模型规模上显著优于提示基线，代码预测F1达84.18%，子代码81.39%，证据片段抽取88.24%，并显示小模型亦可取得良好效果。

限制：摘要仅报告总体F1，未涉及人口学或社会群体划分、亚组性能比较、公平性指标或偏差机制；仅在动机句中提及健康公平，无任何算法公平性分析或测量证据，亦无代码或数据链接信息。

判断：该文属临床自然语言处理抽取任务的基准与微调方法工作，虽为医学文本算法并有实证评测，但未提出任何算法公平性、差异、编码或缓解问题，也未定义受保护群体或亚组发现协议；“健康公平”仅为动机性一次提及，属偶发提及，按规则排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42952888)；模型：qoder-cn/dfmodel。

### [Association of Immunomodulatory Treatment with Long-Term Visual Outcomes in Behçet Uveitis: A Single-Center Retrospective Study.](https://europepmc.org/article/MED/43001002)

- 标识：`p-c2c763dae41b68b833ad`；发表：2026-11-09；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为单中心回顾性队列，描述30例白塞病相关葡萄膜炎患者的临床特征与治疗模式，并在患者层面比较免疫调节治疗暴露组与非暴露组的长期logMAR视力结局，探索性多因素回归提示IMT暴露与更好终末视力相关。

限制：摘要中未涉及任何人工智能/机器学习模型，也无算法公平性、亚组差异或偏倚机制的测量；仅为人眼临床结局的回顾性比较分析，样本量小且为探索性分析。

判断：文章主题为白塞病葡萄膜炎的免疫调节治疗与视力结局的临床回顾性研究，未构建或评估任何AI/ML算法，也未涉及算法公平性、亚组编码或缓解措施问题，不属于医学算法公平性研究范围。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43001002)；模型：qoder-cn/dfmodel。

### [Integrating CRISPRi perturbation responses and transcription-factor binding priors for regulatory network inference in triple-negative breast cancer](https://europepmc.org/article/PPR/PPR1375407)

- 标识：`p-dd9c50cf7aac7d174b20`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出整合单细胞CRISPRi扰动与转录因子结合先验的TNBC基因调控网络推断框架，重建调控网络并用SHAP和AUROC/AUPRC基准评估，提名表观遗传靶点；不涉及算法公平性。

限制：仅基于摘要；摘要未报告任何公平性定义、敏感属性、亚组指标或缓解评估。当前证据不支持其属于医学算法公平性研究。

判断：摘要聚焦TNBC的CRISPRi调控网络推断与性能基准，未提出算法公平性、差异或编码问题，也未定义受保护群体或进行亚组公平性评测，故不纳入。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1375407)；模型：qoder-cn/dfmodel。

### [Fairness Beyond Demographics: Optimizing Performance Across Appearance-Based Hidden Cohorts in Medical Imaging](https://papers.miccai.org/miccai-2026/0370-Paper4959.html)

- 标识：`p-093d51b952e8b4d0c97a`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

提出无标签隐藏队列公平性（LHCF）训练范式：按图像外观将样本聚类为K个队列，在隐藏子群上优化公平性，以缓解多人口属性组合稀疏问题；并构建HIDFairBench，报告单/多人口属性上的公平性结果。

限制：仅基于摘要；未说明具体疾病任务、影像模态、K的选择、完整指标与统计结果；隐藏队列的临床意义与可解释性需全文核实。

判断：摘要明确针对医学影像模型，提出LHCF训练范式并以图像外观聚类发现隐藏队列、优化公平性，且在HIDFairBench上评估单/多人口属性，五项标准均有明确证据；具体任务与实验细节待全文确认。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0370-Paper4959.html)；模型：qoder-cn/dfmodel。

### [Demographic Encoding is Not Exposure: Fairness and Privacy in Chest X-ray Foundation Models](https://arxiv.org/abs/2611.31014)

- 标识：`p-0d1d397a10b629728f60`；发表：2026-11-23；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models
- 状态：建议纳入，待审核

该研究在CheXpert与NIH ChestX-ray14上，用200个线性/MLP头探测BiomedCLIP、DINOv2和RAD-DINO冻结嵌入的人口学编码、诊断公平性差距与成员推断泄漏。人口学编码几乎不能解释患者脆弱性差异；擦除线性可解码人口学信息未改变泄漏，却缩小年龄相关诊断不足差距，泄漏更依赖头容量与训练时长。作者据此主张公平性与隐私应分开审计。

限制：仅见摘要；具体公平性指标、年龄亚组定义、统计方法与完整实验设置未披露，需全文核实。

判断：摘要明确给出胸片诊断任务、基础模型与分类头、人口学编码及年龄相关诊断公平性差距、年龄亚组和统计性实证评估，五项标准均有直接证据。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.31014)；模型：qoder-cn/dfmodel。

### [Augmentation Leakage in Dental Radiograph Classification: Source-Grouped Evaluation and an External Cross-Institution, Cross-Modality Output-Shift Stress Test](https://europepmc.org/article/PPR/PPR1376179)

- 标识：`p-18ce2c93c94e6fbf1c21`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究评估牙科全景X线片多标签分类中的增强图像泄漏问题：采用按源分组的五折交叉验证与受控实验，发现同源增强图像同时出现在训练/测试集时龋齿平均精度由0.558升至0.787，并在58张外部根尖片上观察到预测概率分布显著收缩。属测量效度与外部迁移研究，未开展算法公平性分析。

限制：摘要仅在结论中顺带提及fairness一词，未定义敏感属性或亚组，亦无分组公平性指标；外部根尖片无标签，无法评估诊断准确性；未报告任何人口学或机构亚组的性能差异。

判断：文章聚焦增强数据泄漏导致的性能高估与跨机构、跨模态输出漂移，属评价效度与鲁棒性问题；未提出明确的算法公平性、差异、编码或缓解问题，未定义受保护群体或亚组发现方案，公平性仅在结论中被顺带列举，符合“偶然提及即排除”的规则。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1376179)；模型：qoder-cn/dfmodel。

### [Mind the Gap: Data Completeness and Federated Medical AI for Equitable Transplant Optimization](https://europepmc.org/article/PPR/PPR1375659)

- 标识：`p-1e8fa096e2e945443db7`；发表：2026-11-24；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement
- 状态：相关，待核实是否纳入

该文以美国器官分配登记数据做回顾性描述性案例，考察在肾脏分配中纠正含种族的估算肾小球滤过率计算后的公平性变化：黑人成人等待名单候选者死亡供肾移植率从2021年每100患者年20.8升至2024年26.5，14,701例等待时间修正恢复中位1.7年。作者据此主张联邦医学AI需在隐私保护协作之外同时解决决策相关信息完整性问题。

限制：摘要为描述性观察，作者自述无法作因果归因；联邦AI仅作为架构倡议提出，未实现或评测任何模型，也未报告算法亚组性能、公平性指标或缓解方法的实证结果。

判断：文章明确指出含种族的估算肾小球滤过率这一临床算法在肾脏分配中的编码公平问题，并给出黑人候选者移植率与等待时间修正的亚组定量测量，但核心是政策描述与联邦AI架构倡议，未对AI/ML算法开展公平性实证评估，故列为相关而非建议纳入。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1375659)；模型：qoder-cn/dfmodel。

### [Beyond accuracy: fragmented safety and implementation reporting in surgical AI, 2022-2026 A pan-surgical meta-research study of 3,126 surgical AI publications across seven databases (2022-2026).](https://europepmc.org/article/MED/43085077)

- 标识：`p-4277c918fc4ccd0a55cc`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究对3126篇外科人工智能文献摘要开展横断面元研究，用十项词法规则统计外部验证、可解释性、失败分析、偏倚/公平/亚组、数据代码等主题在摘要中的可发现率（公平/偏倚语言仅5.3%），并检验匹配规则与期刊删减对估计值的影响。

限制：仅有摘要层面信息；公平/偏倚只是十项词法指标之一，未界定受保护群体，未评估任何模型的亚组性能或缓解方法，作者亦声明结果不代表全文报告质量或临床安全性。

判断：该文属文献计量式元研究，公平/偏倚仅体现为摘要关键词出现频率，未提出算法公平性问题、未定义群体属性，也未开展公平性测量或缓解评估，属于偶然提及，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43085077)；模型：qoder-cn/dfmodel。

### [Latent profiles of artificial intelligence ethical awareness and their association with professional identity among nursing interns: A multicentre cross-sectional study](https://europepmc.org/article/PPR/PPR1369288)

- 标识：`p-4e22d89fc1a2a51893ed`；发表：2026-11-17；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

研究对550名护理实习生开展多中心横断面调查，用潜在剖面分析识别其AI伦理意识的三类特征，并比较专业认同及关联因素；未评估任何医疗算法、公平性指标或受保护群体差异。

限制：仅见摘要；主题为护理实习生AI伦理意识与职业认同，未提供算法公平性评估、群体比较或缓解方法；文中“algorithmic fairness”仅作为教育建议出现。

判断：该文是护理教育调查研究，未涉及医疗AI/ML算法的公平性评估；仅结论提及算法公平教育，不符合五项纳入标准，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1369288)；模型：qoder-cn/dfmodel。

### [AI, Bias, and Inclusion: A Two-Phase Mixed-Methods Study of Gender Bias, Awareness, and Trust in Artificial Intelligence](https://arxiv.org/abs/2611.32869)

- 标识：`p-72beeced9ebb28d42abb`；发表：2026-11-24；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该研究以ChatGPT生成的四国职业叙事为对象，结合计算内容分析与学生认知调查，考察职业性别关联及对AI偏见、信任和EDI的看法；属于通用AI公平性研究，不涉及临床任务。

限制：仅有摘要；研究对象为职业叙事与学生感知，未涉及任何医疗疾病、临床任务或患者数据；无法支持医学算法公平性纳入。

判断：研究聚焦ChatGPT职业叙事中的性别偏见与用户信任，虽涉及AI公平性和性别分组，但无生物医学/临床任务或医疗算法评估，按范围应排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.32869)；模型：qoder-cn/dfmodel。

### [Advancing FAIR sharing for epidemiological, clinical and public health study data: the German National Research Data Infrastructure (NFDI4Health).](https://europepmc.org/article/MED/43037923)

- 标识：`p-85c646041c7ede02228d`；发表：2026-11-16；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该文介绍德国NFDI4Health基础设施，旨在提升流行病学、公共卫生与临床研究数据的FAIR共享，涵盖元数据互操作、数据访问、匿名化与合成数据工具及联邦分析框架，未涉及医疗算法公平性评估。

限制：仅有摘要，未提供算法公平性指标、群体比较、偏差机制或缓解评估；文中的FAIR指数据可查找、可访问、可互操作和可重用，并非算法公平。

判断：文章主题是健康研究数据共享基础设施与FAIR数据管理，不是医疗AI/算法的公平性、差异或缓解研究；无明确受保护群体或公平性测量证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43037923)；模型：qoder-cn/dfmodel。

### [Machine Learning Classification of Psychosis Using Acoustic Speech Features: Illustrating the Assessment Methodology in a Correctional Setting.](https://europepmc.org/article/MED/43079883)

- 标识：`p-8d909e34930f49d314e1`；发表：2026-11-24；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

利用监狱常规健康筛查的自然语音录音训练语音机器学习模型，区分是否被处方抗精神病药物，以筛查精神病性症状。比较多种算法与集成模型的整体性能，并对每个全样本模型在人口学子组内单独重评，作为跨组一致性公平性评估；集成模型总体准确率76.1%、AUC 0.826，各组75.2%–78.3%。SHAP显示MFCC为主要预测特征，且子组间特征排序高度一致。

限制：仅见摘要：未说明人口学子组的具体属性（种族、性别、年龄等）与阈值设定，未报告子组样本量、置信区间或差异显著性检验；仅做一致性评估，无偏差缓解或临床验证，抗精神病药处方为代理标签而非诊断。

判断：摘要明确给出临床任务（语音识别精神病性症状/抗精神病药处方）、被评估的ML模型、以子组一致性为目标的公平性评估、按人口学子组划分的分析单元，以及准确率/AUC与子组SHAP的经验性测量，五项标准均有直接证据，故建议纳入并交由人工核验全文。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43079883)；模型：qoder-cn/dfmodel。

### [fairGATE: traceable least-well-served group fairness correction of prediction models for binary and continuous outcomes](https://europepmc.org/article/PPR/PPR1376412)

- 标识：`p-f589ac782cd8ad31ebda`；发表：2026-11-24；发现：2026-11-28
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

提出 fairGATE，一种针对偏差朴素预测模型的处理中公平校正方法，以 R 包实现，聚焦服务最差群体的错误率差距，支持二分类与连续结局及任意群体或交叉群体，并在 11 项留出任务上与公平树集成方法比较；5 项以种族为保护属性的人口普查任务中，最差群体差异降低 33%–61%。

限制：仅基于摘要；评估任务为人口普查等非医疗任务，未提供具体临床或生物医学场景及医疗数据验证，无法确认医疗适用性。

判断：摘要未涉及具体疾病或临床任务，仅在动机中泛提医疗决策；方法评估于人口普查任务，属通用公平方法，不满足医疗场景准入条件。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1376412)；模型：qoder-cn/dfmodel。

### [Knowledge of antimicrobial Resistance in Bangladeshi Caregivers of School-going Children: A Cross-sectional study.](https://www.medrxiv.org/content/10.64898/2026.11.21.26368630v1)

- 标识：`p-0069413d6ec96b5c470d`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该横断面调查研究评估孟加拉国225名学龄儿童照护者对 antimicrobial resistance 的认知与抗生素使用行为，发现认知不足、自行用药及社会经济群体间的知识差异，并提出教育干预建议。

限制：摘要未涉及任何AI/ML算法、算法公平性评估、偏倚机制或缓解方法；仅为知识调查，无法支持医学算法公平性纳入。

判断：研究为AMR认知横断面调查，无算法被评估，也无算法公平性/偏倚测量问题，属于明显off-topic。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.21.26368630v1)；模型：qoder-cn/dfmodel。

### [Development and regional validation of a literacy-fair verbal cognitive screen for older adults in India.](https://europepmc.org/article/MED/43042671)

- 标识：`p-04210e1f154be8b67c44`；发表：2026-11-17；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation
- 状态：建议纳入，待审核

研究在印度LASI-DAD队列中开发并验证完全口语化、无文字依赖的认知筛查模型Verbal-4，比较其与HMSE、Mini-Cog等工具的判别力，并按识字水平及地区验证，报告识字组间AUC相近及对临床CDR标准的验证结果。

限制：仅基于摘要；样本为观察性队列，筛查模型尚需前瞻性校准；识字公平性主要依据AUC比较，未提供完整亚组误差、阈值公平性或外部验证细节。

判断：摘要明确报告了痴呆筛查算法、识字公平设计、识字亚组比较和实证AUC验证，符合五项纳入标准；原文为原创方法学/验证研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43042671)；模型：qoder-cn/dfmodel。

### [Beyond clinical symptoms: A psychosocial and machine learning approach to understanding suicidal ideation.](https://europepmc.org/article/MED/43072525)

- 标识：`p-04db38e6535b39a1fdf1`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究用心理社会量表和五种机器学习模型预测自杀意念，在人口学匹配样本及外部样本中验证，并用SHAP解释预测因子。

限制：仅摘要；未报告任何亚组公平性指标、差异评估或公平性缓解效果；人口学匹配不等同于算法公平性分析。

判断：摘要仅用人口学匹配减少混杂并提到收入残余不平衡，未提出算法公平性问题，也未报告亚组性能差异或公平性评估；属于临床预测模型研究，而非医学算法公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43072525)；模型：qoder-cn/dfmodel。

### [A Relational Framework for Artificial Intelligence-Assisted Shared Decision Making.](https://europepmc.org/article/MED/43028666)

- 标识：`p-0c8552b1982b0a8ff7f6`；发表：2026-10-28；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

本文通过定性框架综合（21 项临床、实证、概念与治理来源），提出 AI 辅助共享决策的可观察关系性框架，包含五个领域（角色与影响披露、独立核验与可质疑性、直接偏好引出、可操作的 uncertainty 与可修订性、分布式问责与连续性），并配套区分技术性能、决策过程、关系质量、公平性、安全与治理结果的测量框架。作者指出该框架尚需利益相关者与前瞻性临床验证，不确立临床有效性。

限制：摘要仅为定性框架综合，未针对具体疾病或临床任务，也未定义受保护群体或开展任何亚组/差异实证测量；公平性仅在测量框架中被列举为结果域之一，属于附带提及，无具体机制、指标或缓解方法证据，全文细节亦未报告。

判断：该文为共享决策的通用关系性/治理框架，未命名具体疾病或临床任务，也未提出算法公平性问题（仅将 equity 列为测量结果域之一），缺少定义群体、亚组发现协议或反事实公平定义，且无针对公平性的实证评估，属于附带提及公平性的综述类工作，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43028666)；模型：qoder-cn/dfmodel。

### [Automated CTA-Based Assessment of Aortic Remodeling Through Volumetric Biomarkers in Type B Aortic Dissection](https://www.medrxiv.org/content/10.64898/2026.11.23.26368738v1)

- 标识：`p-0d2b68cecb11bc3a6cff`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出AORTA-SCAN分层多阶段框架，用于CTA上B型主动脉夹层（TBAD）的主动脉、真腔与假腔自动分割，通过金属伪影感知三输入策略扩展至支架术后解剖，并结合迁移学习与部分标签学习做域适配，输出直径与灌注夹层指数（PDI）等体积生物标志物；与原方法nnU-Net比较FL分割Dice提升。

限制：仅有摘要；全文方法与外部验证情况未知。摘要未涉及任何公平性、人群亚组、差异测量或偏倚缓解内容。

判断：该文为TBAD的CTA自动分割与体积生物标志物方法学研究，未提出算法公平性、差异或偏倚问题，也无亚组或公平性测量证据，按标准排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.23.26368738v1)；模型：qoder-cn/dfmodel。

### [Leakage-Free Is Not Confounder-Free: What a Patient-Level Split Cannot Certify About a Medical Imaging Benchmark](https://arxiv.org/abs/2611.27585)

- 标识：`p-199ff41b32e4c0c6796a`；发表：2026-11-20；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

针对DMR-IR乳腺热成像公开基准提出“五问混杂审计”框架：采集日期单独预测恶性的AUROC达0.980，高于所有影像模型；采集年份可从像素中解码，并进入部分模型的诊断分数；控制该混杂后判别力大幅下降。独立第二队列以年龄为主导通道复现上述结论，说明患者级划分无法保证无混杂，基准残留判别力难以归因于病理。

限制：仅有摘要：未见代码、具体缓解实现或临床验证。基准内跨标签同日期配对仅8对（10例），组内评价受限；所审计的是采集年份与年龄等采集或临床变量，而非人口学敏感属性；缓解仅在文中作为可能性提及，未实施。

判断：摘要同时给出乳腺热成像诊断任务、被评估的影像模型、对混杂变量可解码性与诊断分数依赖的偏倚测量问题、按采集日期定义的组别，以及236例患者级实证审计，五项证据均有明确摘录，属原创的基准偏倚审计，阴性结论亦可。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.27585)；模型：qoder-cn/dfmodel。

### [Effect of a feedback loop on clinical prediction model performance](https://europepmc.org/article/PPR/PPR1378248)

- 标识：`p-1e1d6fa198f950b9d649`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该模拟研究量化了临床预测模型在指导治疗后、用受其影响患者数据更新时产生的反馈回路问题，评估治疗变量纳入与未测混杂对校准度（校准截距、校准斜率）、c统计量及风险阈值分配正确性的影响，并讨论因果推断与实施后监测的潜在价值。

限制：摘要仅报告模拟研究设计与结果，未涉及任何受保护人群分组、差异指标或公平性定义；反馈回路属于性能退化机制，而非算法公平性问题。未提供代码或数据链接。

判断：研究关注预测模型因治疗反馈回路导致的校准与判别性能退化，属于临床预测模型稳健性问题；摘要中未出现人群分组、公平性/差异/偏倚编码或缓解措施等公平性问题的任何证据，按规则不属于医学算法公平性范畴，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1378248)；模型：qoder-cn/dfmodel。

### [Are Foundational Models Less Biased Than Specialized Models? An Ultrasound Study](https://papers.miccai.org/miccai-2026/0069-Paper4565.html)

- 标识：`p-2da32ad6d26bca4e7b9c`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究在两项产前超声任务中受控比较自监督预训练基础模型与经典监督基线，利用覆盖临床与采集亚组的雷达式偏差画像，发现基础模型复现基线偏差；预训练数据与任务对齐比规模更能影响亚组公平性。

限制：仅基于摘要；亚组具体属性、样本量、偏差指标及统计不确定性未报告，预训练数据策略的公平性改善仍需全文确认。

判断：摘要明确报告产前超声任务、基础模型与监督模型对比、临床/采集亚组偏差画像及实证评估，符合五项纳入标准；属于原创任务特异性公平性评估。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0069-Paper4565.html)；模型：qoder-cn/dfmodel。

### [Improving the impact of medical student research through structured mentorship: a clinical research enterprise model.](https://europepmc.org/article/MED/42209435)

- 标识：`p-2ffcd2507b0c8b7fa267`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

本文描述一个于2019年在城市学术医学中心启动的医学生结构化临床研究培养项目：通过四年纵向导师制、标准化入组流程、多学科项目与集中式数字基础设施，培养医学生科研能力。报告2019—2025年共发表28篇同行评审论文，篇均引用5.0次，并与既往文献计量基准比较。

限制：摘要仅提供摘要级信息，未涉及任何医学影像或临床预测算法，也无亚组公平性指标、偏倚机制或缓解方法；文中“equity”仅指研究培训机会公平，与算法公平无关。

判断：该文属于医学教育项目描述与文献计量结果报告，不含被评估的AI/ML算法，也未开展算法公平性、差异或编码测量。其“公平”表述指学生科研培训可及性，不构成算法公平研究，明显超出本综述范围。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42209435)；模型：qoder-cn/dfmodel。

### [Application of Explainable Machine Learning for Individualized Risk Stratification and Surgical Optimization in Geriatric Intertrochanteric Fractures.](https://pubmed.ncbi.nlm.nih.gov/42980212/)

- 标识：`p-4403cfa217b51b32b9c0`；发表：2026-11-03；发现：2026-11-09
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于628例股骨粗隆间骨折髓内钉固定患者，构建随机森林模型预测内固定失效，并用SHAP分析内侧化进钉点与尖顶距（TAD）的非线性交互，发现内侧化进钉点在TAD超过25 mm时具有风险“缓冲”效应，测试集AUC为0.877。

限制：仅见摘要；未涉及算法公平性、人群差异或亚组指标；无受保护属性分组比较；代码与数据可用性未报告。

判断：研究属可解释机器学习临床预测建模，评估手术进钉策略与内固定失效风险，摘要中无公平性/偏倚/差异测量问题，也无受保护属性分组或亚组比较，不符合医学算法公平性入选条件，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42980212/)；模型：qoder-cn/dfmodel。

### [Context is all you need: A causal framework for governing bias in clinical AI.](https://pubmed.ncbi.nlm.nih.gov/42993732/)

- 标识：`p-4d615fab90a24703edd1`；发表：2026-11-06；发现：2026-11-09
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking、Mitigation with Unverified Stage
- 状态：相关，待核实是否纳入

文章主张用因果与规范监督区分临床AI中“临床合理”与“不公正”的群体差异：若特征经由临床合理通路起作用，差异可接受；若只是标记某群体被对待的方式，则不公。作者提出六条准则的评判框架、四种实现途径，以及同时报告临床敏感度保持与偏差下降的双侧评估方案。

限制：仅基于摘要；未指明具体疾病或临床任务，未定义具体亚组或亚组发现方案，也未报告任何实证测量结果；六准则框架、实现路径与评估方案均为提议，干预阶段无法确认。

判断：该文为立场型框架论述，聚焦临床AI偏差的因果判定与治理，但未锚定具体临床任务，缺乏实证测量评估，未满足五项证据标准，故不纳入而列为相关。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42993732/)；模型：qoder-cn/dfmodel。

### [Simple, general strategies for correcting the upward bias of calibration summaries of prediction models](https://arxiv.org/abs/2611.33846)

- 标识：`p-5a27be15b2a5218c23bc`；发表：2026-11-25；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

针对临床预测模型校准度量（如ICI）存在有限样本上偏的问题，揭示该偏倚的机理并将其量化为真实校准误差与方差的函数，提出可局部或全局应用的插件法与反演法进行偏倚校正，适用于连续、二分类、生存及反事实结局，并通过数值与案例研究验证效果。

限制：摘要未涉及任何组间公平性、子群差异或敏感属性分析；校准度量的统计偏倚属测量学问题，与算法公平性无直接关联，且全文方法与结果未在摘要中完整呈现。

判断：该文虽属临床预测模型的方法学研究并含实证数值评估，但核心是校准指标（ICI、E50、E90）的有限样本上偏校正，未提出算法公平性问题、未定义受保护群体或子群发现协议，也不涉及差异或缓解公平性措施，属统计测量学而非算法公平性研究，故排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.33846)；模型：qoder-cn/dfmodel。

### [Preconception diabetes and hypertension and severe maternal-neonatal morbidity among non-Hispanic Black women in the United States: a national retrospective cohort study of risk pathways](https://europepmc.org/article/PPR/PPR1378815)

- 标识：`p-62d32b6c83db50c5cfae`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

基于2022–2023年美国国家卫生统计中心关联出生/婴儿死亡文件的国家回顾性队列研究，聚焦非西班牙裔黑人女性（n=491,753），以白人女性为参照，评估孕前糖尿病、孕前高血压、妊娠期高血压/糖尿病及辅助生殖技术对新生儿危重疾病、严重孕产妇发病率代理指标及母婴复合结局的风险差异，并用DAG、g计算、E值、干预性中介分析和双重稳健机器学习分解通路，估计可避免病例。

限制：摘要仅涉及流行病学风险通路与健康差异分析，未涉及任何AI/ML算法或算法公平性评估；无亚组算法性能、编码偏差、公平性度量或缓解方法证据；中介与可避免病例估计为探索性且作者自述对假设敏感。

判断：该文是观察性流行病学队列研究，考察孕前代谢病与母婴不良结局的因果通路及种族健康差异，虽有机器学习估计量（双重稳健ML）用于因果推断，但并非对某个医疗AI/ML算法进行公平性评估、偏差测量或缓解；属于无算法公平性问题的医疗不平等研究，按规则不纳入。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1378815)；模型：qoder-cn/dfmodel。

### [Med3D-R1: Mitigating Narrative Bias and Enhancing Reasoning Consistency in 3D Medical Vision-Language Models](https://papers.miccai.org/miccai-2026/0627-Paper0550.html)

- 标识：`p-66b4e409684208eb53a6`；发表：2026；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

提出 Med3D-R1 框架，用于 3D CT 视觉语言模型的异常诊断。通过异常重加权（ARW）缓解标准放射报告中的位置性叙述偏差，用残差对齐机制（RAM）稳定体素特征与文本嵌入的跨模态映射，并加入带一致性奖励的推理感知强化学习。在 CT-RATE 与 RAD-ChestCT 选择题 VQA 上报告了最优性能与推理一致性提升。

限制：仅依据摘要：文中的“narrative bias”指报告结构中的位置先验/叙述偏差，不是按人口学群体定义的算法公平性问题；未见任何受保护属性分组、亚组指标或公平性度量。无法确认是否存在下游群体差异评估。

判断：该工作针对报告叙述中的位置先验偏差改进 3D 医学 VLM 的推理一致性，属于语言/数据伪影纠偏，未定义受保护群体，也未设计或测量任何公平性指标；既无分组比较，也无子群发现或反事实公平定义，故不满足群体公平性判定所需的群体与评估两项证据条件。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0627-Paper0550.html)；模型：qoder-cn/dfmodel。

### [Observed, Curated, Reused: Observation Bias in Clinical AI Evaluation](https://arxiv.org/abs/2611.27301)

- 标识：`p-6882234e6bd55e521b8e`；发表：2026-11-20；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究追踪6,503例临床病例在六个HPO版本中的来源文献收录时点，量化临床AI评测中的观察偏倚与知识库自我引用泄漏；Resnik、IC-cosine和LIRICAL诊断排序器在来源文献被HPO收录后排名显著提升，反事实移除来源断言后骤降。

限制：仅摘要可得；未报告受保护群体、组间差异或公平性指标，无法支持医学算法公平性判断；代码与数据可用性未核实。

判断：论文评估HPO知识库来源文献造成的评测泄漏与观察偏倚，虽涉及诊断排序算法，但无算法公平性、受保护群体或差异测量问题，按纳入标准应排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.27301)；模型：qoder-cn/dfmodel。

### [Prior-Anchored Debiasing for Long-Tailed Multi-Organ Pathology Report Generation](https://papers.miccai.org/miccai-2026/0809-Paper2990.html)

- 标识：`p-8a011ff9e5a9c0f95dd2`；发表：2026；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：机器建议排除，待抽查

针对多器官病理报告生成的长尾分布问题，提出PriOrGen框架：视觉原型锚定瓶颈模块抑制编码器对头类器官模式的偏好，器官特异性元报告锚定库检索文本先验以引导解码器，并在多器官病理数据集上头/尾类别报告生成均优于现有方法。

限制：仅摘要可用。文中“偏差”指器官类别长尾不平衡导致头类/尾类的表示与解码偏置，未涉及种族、性别等受保护属性，也未给出公平性亚组定义或指标，无代码/数据来源信息。

判断：该文处理病理报告生成的类别长尾问题，把头类/尾类器官的表示与解码不平衡称为偏差并加以缓解，但未定义受保护属性或公平性亚组评估；按规则，类别不平衡与鲁棒性范畴不足以构成医学算法公平性问题，故排除而非列为相关。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0809-Paper2990.html)；模型：qoder-cn/dfmodel。

### [Width Confounding in Label-Free Cross-Architecture Model Selection: Diagnosis and Subspace Correction](https://neurips.cc/virtual/2026/poster/151354)

- 标识：`p-96a4ab447d6680a981c8`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出子空间校正排序（SCR/SSR‡），用于缓解跨架构、无标签预训练编码器选择中由特征宽度导致的排序混淆，在22个池–任务单元上降低选择遗憾，并分析分数与宽度的相关性。

限制：仅有摘要，无法核验实验细节；文中混淆指统计意义上的特征宽度偏差，与人群公平性无关。

判断：该工作属通用迁移学习模型选择方法，混淆指特征宽度造成的排序统计偏差，未涉及任何医学/临床任务、患者亚组或算法公平性评估，故超出综述范围。

证据层级：abstract；[来源](https://neurips.cc/virtual/2026/poster/151354)；模型：qoder-cn/dfmodel。

### [Rethinking University Mental Health for the AI Era: From Crisis Response to Core Mission.](https://europepmc.org/article/MED/43013291)

- 标识：`p-99104d3f909768840511`；发表：2026-11-11；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为评述性综述，主张把大学生心理健康视为大学核心使命，提出由普及预防、数字导航员、低强度数字干预、精准治疗算法与明确AI治理组成的两步式分层照护体系，强调可扩展、安全与公平，但未针对具体算法开展公平性评估。

限制：摘要仅泛泛提及“equity/equitably”与AI治理护栏，未给出任何亚组指标、偏倚机制、编码证据或缓解方法的实证分析，也未针对特定疾病或临床任务评估算法公平性。

判断：属体系设计与治理类综述，公平仅作为笼统目标被提及，既无特定任务下的算法公平性测量，也无偏倚机制或缓解方案的具体分析，不满足五项纳入证据要求。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43013291)；模型：qoder-cn/dfmodel。

### [Development and external validation of SHARP-WA: A later-life dementia risk prediction model for community-dwelling older women.](https://pubmed.ncbi.nlm.nih.gov/43101943/)

- 标识：`p-99bcfb0852760853fc08`；发表：2026-11-27；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究开发并外部验证了针对社区老年女性的SHARP-WA痴呆风险预测模型，使用LASSO-Cox筛选人口学、生活方式和临床预测因子，并在ELSA队列中评估判别与校准。

限制：摘要仅报告模型开发与验证，未涉及算法公平性、亚组差异、偏倚机制或缓解评估；无法据此判断模型在不同人群中的公平性。

判断：虽为女性特异性痴呆风险预测模型，但摘要未提出算法公平性问题，也未报告组间差异、公平性指标或缓解措施，属于临床预测模型验证而非医学算法公平性研究。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43101943/)；模型：qoder-cn/dfmodel。

### [Building and Validating a Data-Governance Workflow for Artificial Intelligence-Based Tuberculosis Detection from Chest Radiographs, and Quantifying the Impact of Data Leakage.](https://europepmc.org/article/MED/42888308)

- 标识：`p-a036330c773f5ab14093`；发表：2026-10-16；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

提出七步数据治理流程（多源标准化、溯源管理、三种哈希去重、患者级划分、不变性核查、肺部分割、指纹版本冻结），在46,410张胸部X线片上构建多源结核数据集，并用配对重复实验量化重复影像与非患者级划分导致的数据泄漏对AUC的影响。

限制：仅摘要；未涉及任何敏感属性分组或算法公平性/差异度量，泄漏效应属方法学效度问题而非公平性问题；无亚组指标、也无可解释的公平性干预。

判断：摘要聚焦数据治理与数据泄漏对结核胸片AI性能指标的虚高影响，未定义受保护人群、未做亚组公平性测量或缓解，也没有个体相似性/反事实公平定义，故不满足算法公平性判据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42888308)；模型：qoder-cn/dfmodel。

### [Theoretical analysis of transfer learning for temporally dependent observations.](https://pubmed.ncbi.nlm.nih.gov/43023018/)

- 标识：`p-a3955dfee5639efddf72`；发表：2026-07-30；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文研究高维向量自回归模型下的迁移学习理论，提出利用辅助数据集的两步流程、信息辅助集选择方法，以及两种去偏（统计去偏）推断技术，并在模拟数据与EEG数据上验证。全文关注统计推断与收敛速率，不涉及算法公平性。

限制：仅有摘要：未见任何公平性定义、受保护群体、亚组指标或缓解方法；“debiasing”指参数统计去偏，与公平性无关。EEG仅作为经验示例，未描述具体临床任务或患者群体。

判断：摘要显示为迁移学习与时间序列推断的理论工作，EEG仅为示例数据，未提出任何算法公平性/差异/编码/缓解问题，也无受保护属性或亚组评价，属于脱离公平性议题的方法学研究，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43023018/)；模型：qoder-cn/dfmodel。

### [AI-Assisted Voice Analysis for Laryngeal Cancer: Primary Care Perspectives on Clinical Implementation](https://europepmc.org/article/PPR/PPR1371788)

- 标识：`p-a837a6597aee491abb27`；发表：2026-11-19；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该混合方法研究通过15次访谈和16份问卷，考察基层医生对语音AI用于喉癌风险分层的接受度、实施障碍与临床整合条件；结果显示接受度取决于准确性、工作流影响、临床监督、转诊路径及公平可及性等因素。

限制：仅基于摘要；未提供算法性能、亚组公平性指标或受保护属性分析，公平性仅作为实施考量被泛泛提及。

判断：摘要仅将公平性作为实施条件泛泛提及，未定义受保护群体，也未报告算法公平性指标、偏差机制或缓解评估，不满足五项纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1371788)；模型：qoder-cn/dfmodel。

### [Ethical guidelines for deploying artificial intelligence applications in the pathology field: Lessons learned from a prospective framework in a large tertiary care academic medical center.](https://pubmed.ncbi.nlm.nih.gov/42761742/)

- 标识：`p-a9324f28d8acd70d333c`；发表：2026-08-11；发现：2026-11-14
- 主题：Bias Mechanisms and Measurement、Mitigation with Unverified Stage
- 状态：待核验

文章指出病理AI算法存在年龄、性别、种族和民族偏见并造成不同人群性能差异，提出涵盖治理领导、预处理、处理、部署和持续监测的伦理框架，以促进病理AI公平使用。

限制：摘要仅概述病理学AI伦理框架，未明确具体疾病或任务，未报告亚组指标或实证评估；全文是否包含具体任务与详细公平性分析需人工核验。

判断：该文聚焦病理AI偏见与公平使用，符合医学、算法、公平性和群体属性；但摘要为伦理框架/评论，未命名具体疾病或任务，也未提供实证或详细亚组评估，故暂缓并需全文核验。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42761742/)；模型：qoder-cn/dfmodel。

### [Background Bias Assessment and Mitigation in Plant Disease Detection Using EfficientNet-B0 with Image Processing](https://arxiv.org/abs/2611.00049)

- 标识：`p-af26ec6de648c002a857`；发表：2026-10-10；发现：2026-11-09
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该文研究植物病害检测中的背景偏倚（shortcut bias），基于 EfficientNet-B0 提出三条件评估协议（原图、仅叶片、仅背景）量化背景依赖，并在 PlantVillage 上给出背景偏倚系数。研究对象为农业图像，非医学临床任务。

限制：仅见摘要，无法核实代码与完整实验细节；且主题为植物病理图像，缺乏医学临床任务与人群/属性分组公平性证据，不满足医学算法公平性入选标准。

判断：摘要显示研究为植物病害检测中的背景捷径偏倚评估，属农业AI，非生物医学/临床任务；亦无患者群体、敏感属性或亚组公平性分析，故按范围规则排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.00049)；模型：qoder-cn/dfmodel。

### [Distinguishing evidence of absence from absence of evidence in claims of safety: A methodological study with application to diagnostic hysteroscopy in endometrial cancer](https://www.medrxiv.org/content/10.64898/2026.11.20.26368573v1)

- 标识：`p-af57cd3d7740e887be3f`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出八步框架，用于审计“安全”声明，区分无证据与证据缺失，并在子宫内膜癌诊断性宫腔镜场景中通过模拟及18项研究进行应用评估。

限制：仅基于摘要；该研究不是AI/ML算法公平性研究，未涉及受保护群体或公平性指标；框架在应用病例上开发，仅作单例回顾性检验。

判断：文章讨论统计安全证据方法与混杂偏倚，未提出算法公平性、差异或缓解问题，也未定义受保护群体或公平性评估，故不属于医学算法公平性范围。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.20.26368573v1)；模型：qoder-cn/dfmodel。

### [Causal gradient intervention for debiased and evidence-grounded medical visual question answering.](https://pubmed.ncbi.nlm.nih.gov/42526079/)

- 标识：`p-b0b37535e71cc95770d9`；发表：2026-07-25；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 DE-CaGI 因果梯度干预框架，在优化层面构建辅助分支估计语言与视觉先验驱动的捷径梯度，并在更新主干时抑制之；同时引入多任务证据监督的视觉证据梯度与证据一致性约束。在 VQA-RAD 与 SLAKE 上提升开放式与封闭式问题表现，并改善证据对齐。

限制：仅有摘要可获取；文中“偏置”指数据分布不平衡引发的语言与视觉先验捷径，未报告任何人群属性分组、亚组指标或公平性度量，也未说明具体图像模态与数据来源构成。

判断：该文属医学视觉问答的捷径去偏与鲁棒性方法，偏置定义为语言与视觉先验捷径信号，未涉及敏感属性分组、群体间差异或公平性测量，缺少算法公平性问题与分组证据，按规则排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42526079/)；模型：qoder-cn/dfmodel。

### [Equipping the next generation: addressing the unmet need for artificial intelligence education at research performing organizations.](https://europepmc.org/article/MED/42888462)

- 标识：`p-bd98d28296dc8ae83062`；发表：2026-10-16；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文讨论科研机构中生成式人工智能教育的缺失，基于国际调查强调将AI素养纳入医学与生命科学教育，并关注学术诚信、公平获取与机构政策。

限制：摘要未涉及具体医学疾病或临床任务，也未提供算法公平性评估、分组指标、偏倚机制或缓解方法。

判断：文章属于AI教育与科研政策评论，而非医学算法公平性研究；未满足具体临床任务、算法评估、公平性问题和分组实证评价等标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42888462)；模型：qoder-cn/dfmodel。

### [Is postoperative adjuvant therapy necessary for esophageal cancer patients with pathological complete response after neoadjuvant treatment?](https://pubmed.ncbi.nlm.nih.gov/42731259/)

- 标识：`p-c2d58d64ab882a71dc49`；发表：2026-09-10；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

回顾性比较食管癌新辅助治疗后pCR患者接受辅助治疗与观察的生存差异，并基于cT4a、cN+等风险因素提出风险分层辅助治疗决策算法。

限制：摘要未涉及AI/ML模型或算法公平性；分组为临床风险亚组而非敏感属性，也未报告公平性指标、偏倚机制或缓解评估。

判断：研究为临床预后与治疗决策分析，未提出或评估医学算法公平性问题；风险亚组不等同于敏感属性分组，故不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42731259/)；模型：qoder-cn/dfmodel。

### [Evidence of limited biases in probed language-based assessments.](https://europepmc.org/article/MED/43002526)

- 标识：`p-c3083ca58bc9a9905bcc`；发表：2026-11-09；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models
- 状态：建议纳入，待审核

该研究用大语言模型嵌入和岭回归，对1,260名参与者的开放式心理健康描述进行抑郁/焦虑评估，并检验性别、年龄、教育、就业、收入及语言特征相关偏差；发现总体偏差有限，但症状严重度与更大评估误差相关，降采样训练数据可消除该偏差。

限制：仅基于摘要，无法核验具体公平性指标、各子组样本量、降采样实施细节及外部验证；抑郁/焦虑标签来自自评量表。

判断：摘要明确包含临床心理病理评估任务、LLM嵌入+岭回归算法、偏差检验问题、既定社会人口学分组及实证误差分析，并报告降采样缓解结果，五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43002526)；模型：qoder-cn/dfmodel。

### [C3E-RRG:Confounder-Aware Causal Evidence Coupling and Evolution for Chest X-Ray Report Generation.](https://europepmc.org/article/MED/42970651)

- 标识：`p-d62b2748ad6ed04dbe11`；发表：2026-11-02；发现：2026-11-09
- 主题：待分类
- 状态：机器建议排除，待抽查

提出C3E-RRG因果去偏框架用于胸片报告生成：以点互信息语言先验与疾病共现统计构建混杂变量并做混杂调整，设计跨模态证据一致性耦合模块，并用动态双向因果演化机制迭代校正语义漂移，在IU-XRay和MIMIC-CXR上验证各组件有效性。

限制：摘要仅报告整体性能与组件有效性，未定义任何受保护人群或亚组，未提供亚组公平性指标或差异分析；所述“数据偏差”指报告模板与疾病共现带来的虚假关联，属模型可靠性问题而非人群公平性问题。

判断：任务为胸片报告生成，方法为因果去偏以抑制模板与共现导致的虚假关联，但全文未涉及敏感属性、亚组划分或公平性度量，缺乏算法公平性问题与分组评估证据，按规则排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42970651)；模型：qoder-cn/dfmodel。

### [Clinical AI in Canadian Community Hospitals: A Framework for Implementation Readiness.](https://europepmc.org/article/MED/42880210)

- 标识：`p-e91c09dd8b3e74599212`；发表：2026-10-15；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

文章提出加拿大社区医院临床AI实施准备框架，围绕情境有效性、社会技术工作流整合、人机依赖校准及安全公平治理四个维度，并以CHARTwatch早期预警系统为例说明。属实施治理视角，未提供算法公平性测量或亚组分析。

限制：仅摘要级证据；公平仅作为治理维度笼统提及，缺乏具体临床任务公平分析、群体定义、亚组指标或实证评估。

判断：摘要提出社区医院AI实施准备框架，仅笼统提及公平与治理，未定义受保护群体、亚组指标或算法公平性评估，不满足公平性核心标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42880210)；模型：qoder-cn/dfmodel。

### [Left ventricular systolic dysfunction in long-term aficamten therapy for obstructive HCM is rare, transient, and well-tolerated](https://www.medrxiv.org/content/10.64898/2026.11.23.26360829v1)

- 标识：`p-e966a1624fa08c876785`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该摘要报告FOREST-HCM研究中aficamten治疗梗阻性肥厚型心肌病期间左室收缩功能障碍（LVEF&lt;50%）的发生率、可逆性及临床相关性，属药物安全性监测分析，未涉及任何AI/ML算法或算法公平性问题。

限制：仅有摘要，无全文；内容为药物安全性结局与超声心动图监测，缺少算法建模、群体公平性定义或亚组公平性度量。

判断：研究为心肌抑制剂临床试验的安全性/剂量监测分析，既无AI/ML算法被评估，也无算法公平性、偏倚机制或公平性度量问题；虽有性别比例和LVEF亚组描述，但不构成算法公平性分析。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.23.26360829v1)；模型：qoder-cn/dfmodel。

### [Is it possible to vaccinate AI against bias? An exploratory study in epilepsy.](https://europepmc.org/article/MED/43014131)

- 标识：`p-ec7c0f5cb541d6dacee9`；发表：2026-11-10；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models
- 状态：建议纳入，待审核

癫痫临床情景（诊断与治疗）中的探索性概念验证：对6个大型语言模型施加“重新考虑无关信息”的提示指令，比较富有与弱势复合人设下的应答准确率与组间差距，并用二值评分规则重新计算汇总结果，显示准确率提升与差距缩小，但个体模型结果不一致。

限制：仅见摘要，无法核验模型版本与全部运行记录；作者自述未能隔离社会经济偏倚，也未确立临床有效的去偏干预；两种人设同时改变性别与社会描述，存在混杂；干预阶段与属性标签需全文确认。

判断：摘要明确给出癫痫诊断/治疗情景的医学任务、LLM模型被评估、组间准确率差距这一显式公平性度量、富有与弱势复合人群定义，以及480次应答的实测比较，五项证据齐备；虽为探索性研究且作者承认未隔离偏倚，仍属任务特异性的公平性评估，故建议纳入。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43014131)；模型：qoder-cn/dfmodel。

### [Large Language Models' Simulation of Patient Comprehension of Discharge Summaries: Multimodel Evaluation Study.](https://pubmed.ncbi.nlm.nih.gov/42912964/)

- 标识：`p-ee8b2a7189a3d8b4887f`；发表：2026-10-22；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models
- 状态：建议纳入，待审核

该研究用4个大语言模型（GPT-4.1、GPT-5.2、Claude Sonnet 4.5、Opus 4.6）通过人格提示模拟不同教育程度、性别与就医经历患者对出院小结的理解，并与99名真实受试者的回答进行对照；以众数平均绝对误差和期望序数距离衡量模型与人类的一致性，并按亚组比较公平性。结果显示教育是最稳定的分层轴，所有模型对高教育亚组的信息类题目拟合更好；基于感知的题目与不确定性表达拟合较差，模型普遍少选“不知道”。

限制：仅见摘要：样本为Prolific普通人群99人，非真实患者；以与人类回答的一致性作为替代指标，未涉及临床结局；教育被当作社会经济地位代理，性别差异不显著；未提出或验证任何缓解方法。

判断：摘要明确给出临床任务（出院小结患者理解）、被评估算法（4个LLM）、公平性问题（模拟性能是否在人口亚组间公平）、定义的分组属性（教育、性别、就医使用）以及实际实施的量化评估（MAE与序数距离的亚组比较），五项标准均有直接证据，且属原创的亚组公平性评测设计。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42912964/)；模型：qoder-cn/dfmodel。

### [Progressing From Association to Causation: Examining Prior Antibiotic Exposure and Antimicrobial Resistance Across Three US Health Systems Using Causal Machine Learning.](https://europepmc.org/article/MED/42878671)

- 标识：`p-ef01908a70510b22bc66`；发表：2026-10-15；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究使用双机器学习因果推断框架，在三个美国医疗系统的116万余次培养发作中估计既往90天抗生素暴露对同类药物不耐药的因果效应，并比较经验性治疗无效的比例。

限制：摘要未涉及任何算法公平性、群体差异或偏见测量问题；仅以医疗系统作为站点分层，未定义公平性敏感属性或亚组比较方案。

判断：研究主题为抗生素暴露与耐药性的因果关系及经验性用药有效性，使用因果机器学习仅为控制混杂，完全不涉及算法公平性、亚组差异或缓解措施，属于明确离题。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42878671)；模型：qoder-cn/dfmodel。

### [Crossing the Divide: From AI Awareness to AI Assurance in Nursing Administration.](https://europepmc.org/article/MED/43036953)

- 标识：`p-f1ccea6d3b9e79ddd33c`；发表：2026-11-16；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为护理管理领域的评论/框架文章，主张从“AI意识”转向“AI保证”，整合国际政策、监管与技术标准，提出护理管理监督框架的五个领导力域，其中包括公平与偏见缓解，但未针对任何具体疾病、临床任务或算法开展公平性分析。

限制：摘要层面证据显示：无具体医学任务、无被评估的AI/ML算法、无分组定义或公平性度量，公平与偏见仅作为治理条目被列举一次，未提供子组指标、机制或缓解方法比较。

判断：属护理管理治理类评论，虽提及公平与偏见缓解，但缺具体疾病/任务与实质性算法公平分析，且无算法评估与实证测量，符合“偶然提及即排除”的规则。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43036953)；模型：qoder-cn/dfmodel。

### [Child Opportunity Index 3.0 and Health Care Use in Children With Complex Chronic Disease.](https://pubmed.ncbi.nlm.nih.gov/43068709/)

- 标识：`p-006bcddc9bc229bffcd6`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

单中心回顾性队列（3535例复杂慢性病患儿）发现，低社区机会指数与更长住院时间和更多门诊就诊相关，提示社区社会经济因素影响医疗服务利用。

限制：仅摘要；单中心回顾性队列，未提供算法公平性指标、亚组模型性能或干预评估，不能支持医学算法公平性结论。

判断：摘要评估社区机会指数与复杂慢性病患儿医疗服务利用的关联，属于健康服务与健康公平研究；未评估任何AI/ML算法，也无算法公平性、偏差机制或缓解措施的测量，因此不符合本综述范围。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43068709/)；模型：qoder-cn/dfmodel。

### [Deep Learning-based Semantic Segmentation of Dental Radiographs: Comparative Evaluation of PSPNet, DeepLabv3, UNet, and UNet++](https://arxiv.org/abs/2610.15061)

- 标识：`p-0a7ab584ceef7f910746`；发表：2026-10-10；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在1269张牙科X线影像上对比PSPNet、DeepLabV3、UNet与UNet++四种分割模型，在统一预处理、不同图像尺寸与批大小下进行受控实验，以DICE、IoU、准确率等指标评估，UNet++取得最佳结果。

限制：摘要中的“fair”指受控对比实验条件，未涉及任何敏感属性、亚组分析、偏倚机制或公平性指标；仅有总体分割性能结果。

判断：摘要仅报告牙科影像分割模型的受控性能比较，所谓“公平”为实验条件一致性，不含算法公平性/差异性问题、受保护群体或公平性测量，属离题。

证据层级：abstract；[来源](https://arxiv.org/abs/2610.15061)；模型：qoder-cn/dfmodel。

### [One algorithm, tenfold range: measurement non-equivalence makes cross-national dementia prevalence unidentifiable](https://www.medrxiv.org/content/10.64898/2026.11.20.26368574v1)

- 标识：`p-0af170f3b5304019a19b`；发表：2026-11-23；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement
- 状态：相关，待核实是否纳入

在美国、英国、欧洲19国和中国共66,890名≥65岁人群中，用同一Langa-Weir 27分简版认知算法估计痴呆患病率；通过1,152种设定、测量不变性与等值模型、潜类别分析及美国金标准偏倚校正，发现跨国患病率差异可达10倍，标量不变性被拒绝，绝对患病率不可识别，并提出七项最低报告标准。

限制：仅为摘要，未见模型实现、代码或数据链接；分组为国家/队列而非受保护人群属性，未以算法公平性框架设定问题或比较缓解方法；偏倚校正仅以美国金标准为参照，缺乏公平性指标。

判断：该研究揭示痴呆简版筛查算法在不同国家的测量非等价（含条目功能差异与标量不变性拒绝），属群体层面测量偏倚，与公平性基准相关；但全文未明确以算法公平性/差异问题立论，无受保护属性或缓解评估，不满足纳入的全部标准，建议列为相关。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.20.26368574v1)；模型：qoder-cn/dfmodel。

### [An LLM-assisted Pipeline for Identifying ClinicalTrials.gov Registry Changes and Their Association with Primary Endpoint Positivity](https://www.medrxiv.org/content/10.64898/2026.11.17.26368319v1)

- 标识：`p-0afc869e196236a91fb6`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该文构建了一条自动化流水线，利用确定性文本分析和大语言模型辅助分类，从ClinicalTrials.gov提取随机对照试验记录并检测相邻版本间的变更，进而分析登记变更与主要终点阳性结果之间的关联（主要终点变更OR 1.91，臂与干预变更OR 2.10），用于支持研究诚信与元研究。

限制：仅基于摘要。研究关注试验登记记录变更与报告偏倚，未涉及任何医学算法、受保护群体、亚组公平性指标或偏倚缓解措施，也无公平性定义或分组比较；因此不满足算法公平性主题的核心条件。

判断：任务为临床试验登记版本变更检测与主要终点阳性关联分析，属元研究与报告偏倚范畴；摘要未提出算法公平性/差异问题，未定义群体属性或亚组发现方案，也无公平性度量或缓解评估，故判为离题。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.17.26368319v1)；模型：qoder-cn/dfmodel。

### [Catalysing system reforms in Pakistan’s Healthcare and Health Professions Education: National Stakeholder priorities for strengthening policy and system Governance](https://europepmc.org/article/PPR/PPR1368269)

- 标识：`p-116d132a6a15a073e809`；发表：2026-11-16；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为巴基斯坦医学与口腔教育治理的定性描述研究，通过2026年全国健康与教育峰会的焦点小组访谈14名利益相关者，用框架分析法归纳出教育质量与胜任力、治理与认证、 workforce与公平三大领域九个主题，并提出以结果为导向的认证与跨机构治理平台等改革建议。

限制：摘要未涉及任何AI/ML医疗算法、亚组公平性指标或偏倚测量；全文方法细节、样本与结论强度均未在摘要中呈现，无法据此评估算法公平性证据。

判断：文章主题为卫生人力教育与监管治理，仅在AI整合处一带而过，没有评估任何医疗算法，也无群体公平性、偏倚机制或缓解措施的实证分析，不符合算法公平性研究的五项准入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1368269)；模型：qoder-cn/dfmodel。

### [Direct Effects Multiplicative Inference (DEMI): causal prediction from pairwise clinical relationships, applied to antidepressant response.](https://europepmc.org/article/MED/42892463)

- 标识：`p-1423f020303a662753a5`；发表：2026-10-17；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

提出DEMI因果算法，利用All of Us中成对医学概念关系预测15种抗抑郁药反应，并与逻辑回归比较AUC，表现相当。

限制：仅摘要；未报告种族、性别、年龄等群体公平性指标、偏倚机制或缓解措施。

判断：摘要仅报告DEMI在抗抑郁药反应预测上的AUC及其与逻辑回归的对比，未涉及算法公平性、敏感群体、差异或偏倚评估，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42892463)；模型：qoder-cn/dfmodel。

### [Connecting risk prediction to intervention: evidence from a randomized trial testing patient navigation and education to improve postpartum outcomes.](https://pubmed.ncbi.nlm.nih.gov/42705386/)

- 标识：`p-18c55d52c86dda3044c3`；发表：2026-09-07；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文报告一项试点随机对照试验：使用已验证的产品后住院使用（PHU）风险计算器，在费城一家学术医疗中心招募自述为黑人且预测风险≥5.5%的产妇，随机分组接受产后教育与患者导航干预或标准护理，评估干预可行性、参与度及30天内PHU初步效果。结果显示干预组与对照组PHU发生率无显著差异（20.0% vs 16.4%），并记录了风险计算器实时应用的困难。

限制：摘要未报告任何按种族、社会经济地位等亚组的模型性能或公平性指标，也未分析风险计算器是否存在编码偏差、校准差异或下游不平等；公平性仅作为干预资源配置的动机性表述出现。

判断：该研究是风险分层招募的干预可行性RCT，评估对象是患者导航干预而非算法公平性；摘要缺乏亚组公平性度量、偏倚机制或缓解方法证据，'equity'一词仅为背景性表述，不满足公平性研究问题与公平性评估两项标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42705386/)；模型：qoder-cn/dfmodel。

### [Anatomic Classifications and Functional Outcomes in Preaxial Polydactyly of the Hand.](https://pubmed.ncbi.nlm.nih.gov/42598942/)

- 标识：`p-1cf7f8e7a97808d0cb3c`；发表：2026-08-17；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

回顾58例（59拇指）术前轴多指畸形的手术重建，比较Wassel-Flatt与JK分型及JSSH/Rotterdam评分与术后结局的关系。未涉及AI/ML算法或算法公平性。

限制：仅有摘要；摘要已显示这是临床分型与手术结局研究，不含算法、子群公平性测量或缓解方法。

判断：研究对象为先天性拇指多指的手术分型与功能结局，没有AI/ML模型、算法公平性/偏倚分析或受保护群体比较，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42598942/)；模型：qoder-cn/dfmodel。

### [Five-year risk of cardiovascular events in women with history of pregnancy complicated by fetal growth restriction.](https://europepmc.org/article/MED/43050674)

- 标识：`p-1de4b4c47fd32c7cf15f`；发表：2026-11-18；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用TriNetX联邦健康网络回顾性队列，纳入2006—2020年单胎初产、无既往心血管疾病的孕妇，按有无胎儿生长受限（ICD-10-CM O36.5）分组，经两套倾向评分匹配后各约8.4万例，用Cox回归评估产后5年母亲复合心血管结局（心衰、急性心梗、脑梗死/缺血性卒中）风险。结果显示FGR与复合结局及各项组分风险升高相关（HR约1.3），提示FGR可能是早期心血管易感性的标志。

限制：摘要未涉及任何AI/机器学习模型或算法，也未设及算法公平性、亚组差异或偏倚测量；仅为传统流行病学关联分析，且作者自述存在残余混杂（如未测量的子痫前期时机/严重度）与基于编码的表型误分类限制。

判断：该文是FGR与产后5年母亲心血管结局的流行病学关联研究，使用倾向评分匹配与Cox回归，不涉及AI/ML算法，也无算法公平性、亚组差异或缓解措施的实证评估，五项准入标准均不满足，属明显离题。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43050674)；模型：qoder-cn/dfmodel。

### [Age, tumor size, and therapy timing are associated with survival in primary spinal Ewing sarcoma: a nationwide analysis.](https://europepmc.org/article/MED/42928284)

- 标识：`p-1f518fcb9c579e3639fe`；发表：2026-10-26；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

利用美国国家癌症数据库（2004–2017）413例原发性脊柱尤文肉瘤患者，训练五种机器学习生存模型，以Extra Survival Trees表现最佳（C-index 0.80），并用SHAP分析年龄、肿瘤大小、转移与化疗启动时机对总生存的预后意义，给出儿童与成人不同的肿瘤大小阈值。

限制：摘要未涉及任何算法公平性、亚组差异或偏倚评估问题；年龄仅作为预后因子与分层变量使用，未作为公平性属性考察；也未报告人群编码、阈值公平性或缓解方法。仅有摘要，无法判断全文是否含公平性分析。

判断：该文为脊柱尤文肉瘤的预后建模与生存分析，属临床预测研究；全文未提出算法公平性、差异或编码/缓解问题，亦无公平性测量设计。年龄分层属预后亚组比较而非公平性分析，故不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42928284)；模型：qoder-cn/dfmodel。

### [Leveraging AI-ECG Technology for Early Notification and Tracking of AF Development (LATENT): A Randomized Controlled Trial.](https://pubmed.ncbi.nlm.nih.gov/42998297/)

- 标识：`p-263284ee8b9a724f7139`；发表：2026-11-07；发现：2026-11-09
- 主题：待分类
- 状态：机器建议排除，待抽查

LATENT 是一项单中心开放标签随机对照试验，评估 AI-ECG 风险分层引导的动态心电图监测能否更早发现房颤、房扑或房前状态。14 665 名无房颤史的成人随机分为干预组与常规护理组，主要复合终点在 90 天内检测率略有升高（0.74% vs 0.48%），但结果不够稳健；研究按年龄和性别配对是为了控制监测偏倚，而非公平性分析。

限制：摘要仅报告临床试验设计与疗效结果，未涉及任何算法公平性、亚组差异、敏感属性编码或缓解措施的测量；年龄和性别配对属于试验设计中的匹配控制，不足以构成公平性证据。

判断：该文为 AI-ECG 筛查的随机对照试验，仅报告检测率终点，未提出算法公平性/偏倚问题，也没有按敏感属性分组的公平性评估或缓解方法；年龄性别配对属试验匹配设计，非公平性分析，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42998297/)；模型：qoder-cn/dfmodel。

### [Digital twin control framework uncovers individualized cross-scale links between functional connectivity deviations, communication impairment, and molecular mechanisms in autism.](https://pubmed.ncbi.nlm.nih.gov/42918437/)

- 标识：`p-28fd16540d52d28aa2c6`；发表：2026-10-23；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

提出基于深度对比学习的数字孪生对照分析框架，量化自闭症个体的功能连接偏差，并将其与ADOS沟通评分、转录组、神经递质及线粒体等跨尺度机制相关联。

限制：摘要未涉及算法公平性、敏感属性、亚组差异、公平性度量或缓解措施；研究重点是自闭症个体化神经机制，而非医疗算法公平性。

判断：该研究评估自闭症功能连接偏差与临床及分子机制的关联，没有提出或检验算法公平性问题，也缺乏受保护群体、亚组比较或公平性评价。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42918437/)；模型：qoder-cn/dfmodel。

### [Confronting the Twin Divides: Data Bias and Infrastructure Gaps in AI-Driven Nutrition for the Global South.](https://pubmed.ncbi.nlm.nih.gov/42988168/)

- 标识：`p-2e0706f35cfba2dd0a08`；发表：2026-11-05；发现：2026-11-09
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该评论讨论全球南方AI营养应用中的数据偏差与基础设施差距，涉及非多样数据集、文化不匹配的食物识别及部署不公平，并呼吁本地数据主权与治理。

限制：仅见摘要；评论未提供具体营养任务的分组指标、偏差机制分析或可操作评估框架，主要是政策呼吁，难以确认详细公平性证据。

判断：主题相关，但作为评论仅泛化列举数据偏差与基础设施问题，缺乏具体任务的分组指标或实证/框架性公平分析，不满足纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42988168/)；模型：qoder-cn/dfmodel。

### [Prediction of Systemic Lupus Erythematosus from Genotype and Gene-Expression Data: Batch Correction and Leakage-Free Evaluation](https://europepmc.org/article/PPR/PPR1349594)

- 标识：`p-3d223ee6ca3da41000e6`；发表：2026-10-23；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究用南印度30个候选SNP（n=425）与六个GEO系列的表达数据（n=642）预测系统性红斑狼疮，采用均值ComBat批次校正、训练折内重估预处理与同个体不跨折的无泄漏交叉验证，并以SHAP与标签置换检验流程；发现仅用研究标签即可达AUC 0.857，提示批次与标签强混杂。

限制：仅为摘要，未见任何按人群属性分组的公平性指标、差异分析或缓解方法；年龄与性别仅作为协变量进入模型，非公平性分组分析。

判断：摘要讨论的是批次效应校正、批次-标签混杂与数据泄漏，属于泛化性与稳健性问题，未提出算法公平性/差异/编码/缓解或公平性度量问题，也无受保护群体定义，故不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1349594)；模型：qoder-cn/dfmodel。

### [Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

- 标识：`p-3f85173155408b67cbb3`；发表：2026-11-24；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

基于HCUP马里兰州2016-2023年CKD患者数据，构建LR、随机森林、XGBoost与KNN模型预测90天可预防住院，并按黑人与白人亚组比较AuROC、AuPRC与假阴性率。结果显示模型在黑人群体略优，白人患者FNR更高，作者将其与整体利用率较低相联系，属任务特异的种族公平性审计。

限制：仅见摘要：未报告置信区间、校准或阈值选择细节；仅比较黑人与白人二元分组，无年龄、性别、交叉性分析；无任何缓解干预；数据限于马里兰州HCUP，外推性未知。摘要未提及代码或数据链接。

判断：摘要明确给出CKD可预防住院预测任务、四种ML模型、种族公平性评估问题、黑人/白人分组及分亚组AuROC与FNR实测结果，五项证据均具备，属原始任务特异公平性审计（含负向/差异发现）。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)；模型：qoder-cn/dfmodel。

### [It’s about time: Specifying time zero for target trial emulation in psychological research](https://europepmc.org/article/PPR/PPR1363496)

- 标识：`p-408fcf2c00db10ff8789`；发表：2026-11-10；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文是面向心理学研究者的教程，介绍目标试验模拟（TTE）及其核心概念“时间零点”，通过心理学实例列举时间零点各要素错配所导致的偏倚（选择偏倚、治疗后混杂、永生时间偏倚等），并给出决策框架与实践建议，示例为工作场所AI使用与员工倦怠。

限制：仅提供摘要，未见针对任何医学影像、临床预测或医疗AI算法的公平性评估内容；讨论的是因果推断设计与偏倚，而非算法公平性指标、亚组差异或缓解方法。

判断：摘要通篇为心理学观察性研究的因果推断方法学教程（TTE与时间零点），未涉及医学临床任务中的AI/ML算法、特定敏感属性分组公平性度量或偏倚缓解，也非医学任务综述，故不属于医疗算法公平性范畴。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1363496)；模型：qoder-cn/dfmodel。

### [Social work informatics: an equity framework for health informatics.](https://europepmc.org/article/MED/43081832)

- 标识：`p-478232dde0b8a8318993`；发表：2026-11-25；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

文章提出社会工作信息学（SWI）公平框架，涵盖反身性系统共同设计、健康社会决定因素数据整合、训练数据质量与代表性、AI输出语境解释、社区领导及公平问责六个领域，主张社会工作者参与健康信息学全生命周期治理。

限制：摘要仅为概念框架与文献综合，未针对具体疾病或临床算法，未报告亚组指标、偏倚机制或实证评估，无法确认具体算法公平贡献。

判断：属泛化健康信息学公平与治理建议，未命名具体疾病或任务，也未提供具体算法公平分析或测量，未满足五项纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43081832)；模型：qoder-cn/dfmodel。

### [Can LLMs Follow Medical Expert Logic? A Benchmark for Hierarchical Logical Consistency in Risk-of-Bias Assessment](https://aclanthology.org/2026.emnlp-main.1866/)

- 标识：`p-47eaf8d74b18ff04f7fb`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Adoption and perception of artificial intelligence by corresponding authors in orthopaedic research: A global cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/41825826/)

- 标识：`p-4aa4395b22cef533ddeb`；发表：2026-03-11；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为一项国际横断面问卷调查，面向2024年1月至2025年6月发表骨科研究论文的通讯作者，评估其对生成式人工智能（AI）在科研写作中的使用情况、认知、培训需求与披露实践，并用logistic回归分析职业阶段与性别等因素与积极认知的关联。

限制：仅有摘要，信息限于问卷结果；研究对象为骨科科研作者的AI使用态度，未评估任何医疗AI算法的性能或公平性，性别差异结论指向作者群体而非患者群体。

判断：本文是对骨科科研人员生成式AI使用与披露态度的调查研究，不涉及具体临床任务中的AI/ML算法评估，也没有针对明确群体的算法公平性、偏倚机制或缓解方法的实证测量；文中"AI相关偏倚担忧"与性别差异仅属态度调查，不构成算法公平性研究。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41825826/)；模型：qoder-cn/dfmodel。

### [Association between Alzheimer's disease and related dementias and postoperative outcomes after geriatric hip fracture surgery.](https://europepmc.org/article/MED/43013143)

- 标识：`p-4af28d0a37e706d529ca`；发表：2026-11-11；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

回顾性队列研究纳入3312例老年髋部骨折手术患者，按ADRD状态分组，发现ADRD与并发症、ICU入住、再入院及死亡率升高独立相关。该研究属于临床预后分析，未涉及AI/ML算法或算法公平性。

限制：仅基于摘要；未评估任何算法、公平性亚组指标或缓解措施，无法支持医学算法公平性筛选。

判断：研究比较ADRD与非ADRD患者的术后结局，属于临床流行病学分析；没有AI/ML模型、算法公平性/偏倚测量或缓解评估，因此排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43013143)；模型：qoder-cn/dfmodel。

### [International Consensus on Artificial Intelligence in Undergraduate Dental Student Assessment: A Two-Round Modified Delphi and Live Consensus Study](https://europepmc.org/article/PPR/PPR1359981)

- 标识：`p-4f82f9f44262ebd27f40`；发表：2026-11-04；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究采用两轮改良德尔菲法与现场共识投票，就本科牙科学生评估中使用生成式AI的原则与评估形式许可形成国际共识；结果显示治理原则共识度高，但复杂评估形式的统一许可标签难以达成一致。

限制：仅有摘要，未提供任何算法公平性指标、亚组比较或偏差测量数据；公平性仅在自由文本评论中被顺带提及，缺乏具体分组定义与实证评估。

判断：主题为牙科教育中生成式AI使用的治理与评估形式共识，非医学算法公平性研究；无明确受保护属性分组、无公平性度量或偏差机制的实证评估，仅在评论中泛泛提及公平性，属偶然提及，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1359981)；模型：qoder-cn/dfmodel。

### [It’s about time: Specifying time zero for target trial emulation in psychological research](https://europepmc.org/article/PPR/PPR1363497)

- 标识：`p-58c16252ff091a586ebd`；发表：2026-11-10；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

文章介绍目标试验模拟（TTE）及其“时间零点”概念，讨论观察性心理研究中时间零点错配导致的偏倚，并提出决策框架和实用建议；未涉及医学算法公平性评估或缓解。

限制：仅提供摘要；内容为心理研究因果推断方法教程，未报告算法公平性实验、亚组指标或医学任务评估。

判断：摘要聚焦观察性研究的TTE与时间零点偏倚，未评估医学AI/ML算法，也无公平性、差异、缓解或亚组测量，故不纳入。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1363497)；模型：qoder-cn/dfmodel。

### [On Length Bias in EEG-to-Text Decoding](https://neurips.cc/virtual/2026/poster/149964)

- 标识：`p-5fb04d6da8a828c6fd2c`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该文提出EEG到文本解码中的“长度偏置”：变长神经信号被填充到固定窗口，使片段时长与句子身份相关。作者用长度匹配高斯噪声基线、三个英语聆听EEG数据集和受试者留出协议，评估十个句子分类器与三个生成模型，发现解码分数被长度线索显著抬高，并考察了架构依赖与缓解方向。

限制：仅摘要级筛选。文中“偏置”是时长混淆导致的捷径学习与评测虚高，未涉及受保护属性、子群差异或公平性指标，也无任何群体比较或个体反事实公平定义，故无法按本审查标准判定为算法公平性工作。

判断：摘要确为生物医学信号（EEG）AI模型并含经验性偏置评测，但未提出任何算法公平/差异/编码层面的问题，也未定义受保护群体或属性，公平性与分组两项准入标准均缺失，属评测混杂而非公平性研究，故排除。

证据层级：abstract；[来源](https://neurips.cc/virtual/2026/poster/149964)；模型：qoder-cn/dfmodel。

### [Longitudinal AI-based home-cage monitoring of locomotor aging in C57BL/6J mice: An exploratory pilot study.](https://pubmed.ncbi.nlm.nih.gov/43052603/)

- 标识：`p-61addd093647a7caaf49`；发表：2026-11-18；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该探索性试点研究利用DOME笼内AI监测系统，对两批部分重叠的C57BL/6J小鼠进行各9个月的连续行为记录，筛选出四项跨队列一致性最高的运动学参数，并做性别特异性归一化，构建候选运动行为衰弱指数（bFI），并在27月龄亚组中与临床衰弱指数（CFI）做关联分析。

限制：仅有摘要且为动物临床前行为表型研究，仅四笼、四个独立实验单元，样本量小。文中“队列特异性偏倚”与“性别归一化”属于可重复性与性二态校正，并非算法公平性评估或缓解方法比较。

判断：研究聚焦小鼠运动行为老化轨迹与候选数字衰弱指标，属动物行为表型方法学；未提出算法公平性/差异/编码问题，未定义公平性指标或亚组公平性评估，也未比较缓解方法。跨队列一致性与性别归一化分别对应批次可重复性和性二态，不构成医学算法公平性研究。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43052603/)；模型：qoder-cn/dfmodel。

### [Medical leadership between motivation and organisational support: findings from a contemporary survey.](https://pubmed.ncbi.nlm.nih.gov/42814092/)

- 标识：`p-6e502862f36dba96cf40`；发表：2026-10-28；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文基于国际横断面调查，分析临床与非临床医疗领导者的领导动机、组织支持缺口、感知影响及压力/倦怠之间的关系，并提出共享治理对齐指数。

限制：摘要仅报告自报调查结果；未涉及任何AI/ML算法、算法公平性定义、群体比较或公平性评估，无法支持医学算法公平性筛选。

判断：研究主题为医疗领导力与组织支持，非医学算法公平性；摘要未评估AI/ML算法，也无算法公平性、差异、缓解或公平性测量证据。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42814092/)；模型：qoder-cn/dfmodel。

### [Multicentre electrophysiology reveals the limits of auditory prediction responses as biomarkers of chronic tinnitus](https://europepmc.org/article/PPR/PPR1380365)

- 标识：`p-7083d5a0c90cb677f55d`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

多中心脑电研究评估慢性耳鸣的听觉预测反应生物标志物：纳入440名成人（226例耳鸣、214例对照），比较组间电生理差异；校正人口学与听力因素后多数差异明显减弱，仅两个时间簇在未校正多重比较前显著，探索性分类交叉验证AUC为0.624（加入人口学与听力预测因子后升至0.689），但在留出验证中未复现。

限制：仅有摘要。研究围绕疾病组间差异与混杂校正展开，未涉及敏感属性（如种族、性别、社会经济地位）亚组的公平性评估、偏倚机制或缓解方法；疾病组比较与人口学混杂调整不等同于算法公平性分析。

判断：该文是耳鸣脑电生物标志物的多中心测量与验证研究，属于临床预测效能评估；全文未提出算法公平性或差异性影响问题，未定义受保护群体，也未报告任何公平性指标或缓解措施，故不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1380365)；模型：qoder-cn/dfmodel。

### [Formation of calcium oxalate kidney stones is related to consumption of some ultra-processed foods: a case-control study.](https://pubmed.ncbi.nlm.nih.gov/42470774/)

- 标识：`p-71348eabce0902da8421`；发表：2026-06-23；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为病例对照研究，分析超加工食品摄入与草酸钙肾结石的关系，未涉及人工智能、算法评估或算法公平性。

限制：仅有摘要，且研究主题为营养流行病学，未提供任何算法、分组公平性指标或缓解方法证据。

判断：研究关注饮食与肾结石的关联，不属于医学算法公平性研究；缺乏AI/ML算法、公平性问题和实证公平性评估。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42470774/)；模型：qoder-cn/dfmodel。

### [SGLT2 Inhibitors and Risk of Postmenopausal Bleeding in Women: An Active-Comparator, New-User Cohort Study.](https://europepmc.org/article/MED/42957436)

- 标识：`p-743354216635218b0792`；发表：2026-10-29；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用All of Us数据开展活性对照、新用药者队列研究，比较55–90岁女性启动SGLT2抑制剂与DPP-4抑制剂后绝经后出血风险，采用倾向评分匹配及Cox/泊松回归，未发现风险显著升高（HR 1.14，95%CI 0.70–1.84）。

限制：仅见摘要，属药物警戒性流行病学研究；全文方法细节、亚组与敏感性分析内容未提供，且事件数少、置信区间宽。

判断：研究对象为降糖药物与绝经后出血的药物安全性关联，未涉及任何AI/机器学习算法，也无算法公平性、亚组差异、偏倚机制或缓解措施的分析。虽以女性人群为对象，但性别为纳入条件而非公平性属性，不满足算法公平性筛选标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42957436)；模型：qoder-cn/dfmodel。

### [Breaking Teacher’s Mean Regression Bias: Boundary-Aware Contrastive Distillation for Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/0128-Paper6393.html)

- 标识：`p-75cc99cb6ada1e0686a3`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

针对内窥镜图像超分辨率中L1/L2优化导致的均值回归（纹理过度平滑）问题，提出边界感知对比蒸馏框架。以极端退化样本作为下界排斥模糊伪影，以基于梯度的教师优化输入作为安全上界提取高频先验，重塑优化空间，使轻量学生网络在知识蒸馏压缩下恢复高保真临床细节。

限制：仅有摘要，无实验数据、数据集与代码信息。全文未涉及人群分组、敏感属性或算法公平性评估；所述“bias”为超分辨率优化的均值回归统计偏差，而非群体间差异或不公平。

判断：该文虽属医学影像（内窥镜）算法方法学研究，但核心问题是超分辨率均值回归造成的纹理平滑及知识蒸馏放大该问题，属图像质量/优化偏差，未定义受保护群体、未做亚组公平性度量或差异比较，不符合算法公平性纳入标准。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0128-Paper6393.html)；模型：qoder-cn/dfmodel。

### [Auditing Intersectional Bias in Clinical LLMs: Sparse Autoencoders Reveal Race-HIV Stigma Circuits](https://aclanthology.org/2026.emnlp-main.2687/)

- 标识：`p-7b9ff4c0f8764f93bcf5`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Toward equitable fidelity measurement of evidence-based psychosocial interventions.](https://europepmc.org/article/MED/42956225)

- 标识：`p-90e758f61454cf309cc5`；发表：2026-11-01；发现：2026-11-09
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该文为心理健康心理社会循证干预中临床医生保真度测量的视角文章，讨论观察性保真度编码成本高、编码方案源于以白人及中产样本为主的临床试验所带来的公平性问题，并介绍与社区合作开发标准化病人、片段编码、人工智能自动生成保真度评分等ongoing策略。

限制：仅摘要；未报告任何按人群分层的保真度指标、算法公平性量化评估或已实施的实证结果，AI自动评分仅为提及的ongoing工作，无群体定义、无语料或代码信息，无法判断全文是否包含具体公平性分析。

判断：摘要聚焦保真度测量方法与实施公平性考量，属观点/评论性文字；虽提及AI自动生成保真度评分，但未对算法进行公平性评估，缺乏明确定义群体、分层指标与已实施的实证测量，属泛化的公平测量建议，不满足五项证据标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42956225)；模型：qoder-cn/dfmodel。

### [Circulating miRNA profiling identifies hsa-miR-23a-3p and a three-miRNA signature associated with serous ovarian cancer](https://europepmc.org/article/PPR/PPR1373555)

- 标识：`p-9248ffc4421b28b6931d`；发表：2026-11-20；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在卵巢癌患者与无癌对照的血浆中检测8种候选miRNA，发现hsa-miR-23a-3p差异表达并具中等判别性能，并探索三miRNA逻辑回归模型；同时讨论样本来源、技术变异与过拟合对标志物验证的影响。

限制：摘要仅报告miRNA表达与诊断性能，未定义任何公平性相关群体或敏感属性，也未开展亚组公平性比较、偏差机制分析或缓解措施评估；生物库样本失衡仅被表述为分析前混杂因素。

判断：该文为卵巢癌循环miRNA生物标志物研究，虽涉及逻辑回归与ROC评估，但通篇未提出或检验算法公平性问题，缺乏受保护群体、亚组公平性指标及偏差或缓解分析，属于公平性主题之外的研究。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1373555)；模型：qoder-cn/dfmodel。

### [Treatment intensity and survival benefit among older adults with glioblastoma: A population-based analysis.](https://pubmed.ncbi.nlm.nih.gov/42710195/)

- 标识：`p-a11377379ca4050b6b0d`；发表：2026-09-07；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

基于SEER数据库回顾性分析≥65岁胶质母细胞瘤患者的治疗强度与生存，发现高龄与较低治疗强度相关，但未涉及AI/ML算法或算法公平性评估。

限制：仅摘要；未评估任何AI/ML模型、算法偏倚或公平性指标；年龄相关治疗差异属临床流行病学不平等，非算法公平性研究。

判断：该文为胶质母细胞瘤治疗强度与生存的临床流行病学分析，虽按年龄分层并显示治疗差异，但未评估AI/ML算法、算法编码偏倚或公平性测量，不符合医学算法公平性研究纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42710195/)；模型：qoder-cn/dfmodel。

### [Systemic ethics framework for artificial intelligence in nursing and healthcare.](https://pubmed.ncbi.nlm.nih.gov/42989488/)

- 标识：`p-a13199f8b00c3ef3f702`；发表：2026-11-05；发现：2026-11-09
- 主题：待分类
- 状态：机器建议排除，待抽查

该文通过整合性综述构建护理与医疗AI的系统伦理框架，提出微观、中观、宏观三层模型，强调问责、人类监督、数据正义与生命周期治理，但未针对具体疾病或算法开展公平性测量。

限制：摘要仅提供综述主题与概念框架，未给出具体疾病或任务、算法、受保护群体、亚组指标或公平性实证评估；无法确认全文是否包含算法公平性细节。

判断：属护理与医疗AI伦理治理综述，聚焦原则、问责与监督；未命名具体疾病或任务，也未提供实质性的算法公平性分析、群体指标或缓解评估，按规则应排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42989488/)；模型：qoder-cn/dfmodel。

### [Plausibly Causal Plasma Proteins in Psychiatric Disorders: A Proteogenomic Appraisal](https://www.medrxiv.org/content/10.64898/2026.07.10.26357744v2)

- 标识：`p-a69100e96ac4063ef781`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究结合孟德尔随机化、共定位分析及eQTL/罕见变异验证，评估2,923种血浆蛋白与抑郁、焦虑、双相障碍和精神病性障碍的因果关系，最终仅7种蛋白（以CD40为首）获得可信因果证据。

限制：摘要未涉及任何AI/ML模型、算法公平性、亚组差异或偏倚缓解；研究对象为遗传因果推断，无算法层面的组间公平性测量。

判断：该文为精神疾病血浆蛋白的蛋白质基因组学因果推断研究，不含AI/ML算法评估，也不涉及算法公平性、偏倚机制或缓解措施，与医学算法公平性主题无关。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.07.10.26357744v2)；模型：qoder-cn/dfmodel。

### [Evaluation of chromosome-level structural variation for acute myocardial infarction risk prediction](https://europepmc.org/article/PPR/PPR1362124)

- 标识：`p-aa065ed711d05a970047`；发表：2026-11-09；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在All of Us研究计划数据（N=3,290）中，按出生性别、自报种族和年龄进行1:1匹配病例与对照，以全基因组微阵列Log R Ratio分布的统计矩构建染色体级结构变异（CLSV）特征，并用随机森林在10次分层交叉验证中预测急性心肌梗死。CLSV模型平均AUC为0.529，与置换标签对照0.491及随机水平相当，作者认为宏观结构变异不能解释AMI缺失遗传度。

限制：摘要仅报告预测性能与匹配去混杂设计，未按性别、种族、年龄等亚组报告任何公平性指标、差异或缓解措施；出生性别的近完美预测仅作为技术有效性阳性对照，不构成编码或下游差异分析。证据仅为摘要，未见代码或数据链接。

判断：该工作是染色体级结构变异对AMI风险预测的性能评估，虽在匹配中使用出生性别、自报种族和年龄，但目的是消除人口学混杂，未提出算法公平性、差异、编码或缓解问题，也未开展亚组公平性测量。仅以人群匹配或预测性别作为技术对照不足以构成算法公平性研究，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1362124)；模型：qoder-cn/dfmodel。

### [Baseline Prognosis and Treatment Benefit From First-Line Immunotherapy Strategies: Target Trial Emulations Across Advanced Solid Tumors](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1)

- 标识：`p-aa1497b8fb9028ca713e`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

利用Flatiron EHR对8,688例晚期实体瘤患者进行目标试验模拟，以机器学习预测6个月生存并按预后分层，评估一线免疫治疗策略的2年RMST差异。发现头颈癌和尿路上皮癌中预后较差者从含化疗方案获益更多，而dMMR/MSI-H结直肠癌和BRAF突变黑色素瘤中ICI获益不随预后明显变化。

限制：仅基于摘要；为观察性EHR目标试验模拟，预测预后分层不等同于公平性分析，未报告受保护人群或偏倚评估。

判断：研究按机器学习预测的基线预后分层比较一线免疫治疗获益，未涉及受保护属性、算法公平性/偏倚测量或缓解，故不属于医学算法公平性研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1)；模型：qoder-cn/dfmodel。

### [Efficacy and Safety of Stent-Assisted Coiling Versus Coiling Alone for Ruptured Multilobed Aneurysms: A Multicenter Study.](https://pubmed.ncbi.nlm.nih.gov/42974369/)

- 标识：`p-b1770139d184f1002ae3`；发表：2026-09-03；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于中国多中心前瞻性SANE注册队列（627例破裂多叶颅内动脉瘤），比较支架辅助栓塞与单纯栓塞的围手术期安全性、功能预后及血管造影闭塞分级，采用重叠权重与双稳健logistic回归控制混杂。

限制：摘要未涉及任何AI/ML算法、亚组公平性、偏倚机制或缓解方法；仅为临床疗效与安全性比较，无算法层面的组间性能差异测量。仅摘要层面证据，方法学细节需全文核实。

判断：全文为破裂多叶动脉瘤的介入治疗方式比较研究，结局指标为闭塞分级、mRS与安全性事件。未评估任何AI/ML算法，也未提出算法公平性、差异或缓解问题，属明显离题。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42974369/)；模型：qoder-cn/dfmodel。

### [Analisi dell’appropriatezza prescrittiva ed evoluzione digitale: integrazione tra ricetta dematerializzata, intelligenza artificiale e manuale Rao.](https://europepmc.org/article/MED/42979883)

- 标识：`p-b1f1c2e8dcbc74c8d6c7`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

研究使用 NotebookLM 分析意大利 Marche 地区 36,465 份去材料化处方，对照 RAO 优先级标准评估眼科、乳腺诊断和肌电图检查的处方适当性，发现 30% 不一致且异常集中于少数开方者，并推动区域平台建设。

限制：仅有摘要；未涉及算法公平性、受保护属性、亚组差异或偏倚机制；“healthcare equity”为泛泛表述，无公平性指标或实验证据。

判断：摘要聚焦处方适当性审计和数字工具应用，仅泛泛提及医疗公平，未定义受保护群体，也未提出或评估算法公平性问题，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42979883)；模型：qoder-cn/dfmodel。

### [Reproductive genetic literacy and health equity: barriers to access and informed decision-making across the reproductive care trajectory.](https://pubmed.ncbi.nlm.nih.gov/43085370/)

- 标识：`p-b75db80905b1e3a2dbce`；发表：2026-11-25；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

系统综述生殖遗传检测中认知、情感与系统障碍，提出健康素养框架，强调文化响应咨询与公平决策支持；未涉及AI/ML算法或算法公平性评估。

限制：摘要仅为综述，无原始算法评估或子组性能指标；其公平讨论限于医疗服务可及性与健康素养，不能证明算法偏倚。

判断：该文为生殖遗传检测健康素养与公平获取的系统综述，关注认知、情感和系统障碍及咨询，不涉及AI/ML算法或算法公平性评估；属医疗不平等而非算法公平研究，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43085370/)；模型：qoder-cn/dfmodel。

### [Brain Cell-Type-Specific X-Chromosome Gene Regulation Reveals Sex-Biased Candidate Genes in Neurodegeneration](https://www.medrxiv.org/content/10.64898/2026.11.18.26368437v1)

- 标识：`p-b9928ec714c8efb1b9d2`；发表：2026-11-20；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在423名老年人的七种脑细胞类型中定位X染色体cis-eQTL，发现细胞类型特异的遗传调控、性别异质调控及女性上调基因，并整合TWAS、孟德尔随机化和共定位分析，为阿尔茨海默病、帕金森病和多系统萎缩提名候选因果基因。

限制：仅有摘要；未涉及AI/ML模型、算法评估、公平性指标、亚组性能比较或缓解方法，无法支持算法公平性审查。

判断：摘要为X染色体基因调控与神经退行性疾病性别差异的遗传学研究，虽涉及生物医学任务和性别差异，但未评估任何AI/ML算法，也未提出算法公平性、差异、编码、缓解或公平性测量问题，属于范围外。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.18.26368437v1)；模型：qoder-cn/dfmodel。

### [Oxidation over omega-3: Reinterpreting the paradoxical link between fish oil supplements and accelerated cognitive decline.](https://pubmed.ncbi.nlm.nih.gov/42612547/)

- 标识：`p-be1ec4309a4ce2fb4aa3`；发表：2026-08-18；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该致编辑信重新解释鱼油补充与认知下降的关联，指出暴露错分、残余混杂、FDG-PET机制过度推断和情境依赖，并建议生物标志物建模与敏感性分析；不涉及医疗算法公平性。

限制：仅有摘要/信件文本，未见算法或公平性实验；其方法学批评属于流行病学偏倚，不是算法公平性证据。

判断：文章为致编辑信，批评omega-3与认知下降观察性研究的方法学局限；未评估任何AI/ML算法，也未涉及算法公平性、群体差异或公平性测量，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42612547/)；模型：qoder-cn/dfmodel。

### [MRCP-derived radiomics features associated with biliary dilation: a multi-step feature reduction, multivariable regression, and diagnostic classification study.](https://pubmed.ncbi.nlm.nih.gov/42138743/)

- 标识：`p-c481c3634d23e0326c99`；发表：2026-05-15；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于MRCP影像提取三维CBD radiomics特征，经ICC可重复性、低方差、相关性、FDR与Cliff's delta多步降维，并用多变量线性回归校正年龄、性别和胆囊切除状态，再用随机森林等三种分类器做胆管扩张诊断分类，并在6-10 mm临界病例中做探索性分析。

限制：仅有摘要，未见全文；年龄、性别仅作为回归混杂因素校正，未按亚组报告差异指标、公平性度量或缓解方法，也未提供代码或数据链接。

判断：研究属于影像组学诊断分类方法学工作，任务与算法评估明确，但公平性维度仅体现为对人口学混杂因素的回归校正，属于统计混杂控制而非算法公平性/差异/编码/缓解或公平性度量问题，也未设定受保护亚组或报告亚组性能差异，故不满足公平性、群体与公平性评估三项证据。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42138743/)；模型：qoder-cn/dfmodel。

### [Comparing Lightweight Models for Physician-Consensus Pharyngitis Classification from Primary-Care Smartphone Images.](https://europepmc.org/article/MED/43028421)

- 标识：`p-c52d73c3e19f9160643a`；发表：2026-10-28；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

研究比较五种轻量模型在智能手机咽部图像上预测医生共识细菌性咽炎标签的性能与效率；PR-AUC 0.317–0.372、AUROC 0.663–0.708，并报告采集设备间标签患病率差异及设备混杂，PPV较低。

限制：仅见摘要；无敏感属性定义、公平性指标、亚组公平比较或缓解方法；设备相关标签差异仅作为混杂警示，未证明下游不公平。

判断：摘要仅比较轻量模型性能并提示采集设备与标签相关、存在混杂；未提出公平性/差异问题，未按敏感群体做公平指标或缓解评估，设备/站点偏移本身不足以构成算法公平研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43028421)；模型：qoder-cn/dfmodel。

### [Cross-cohort analyses of OLFML2B cellular distribution and stromal associations in gastric adenocarcinoma.](https://pubmed.ncbi.nlm.nih.gov/43040151/)

- 标识：`p-c7d769f27ffccb863361`；发表：2026-11-17；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该摘要报告胃癌中OLFML2B的跨队列表达与细胞分布分析，整合TCGA、单细胞、空间转录组与蛋白组数据，评估其与成纤维细胞、细胞外基质及TGF-β程序的相关性，并考察复发与总生存关联。全文属肿瘤分子标志物研究，未涉及算法公平性评估。

限制：摘要仅涉及生物标志物的表达、细胞定位与预后关联分析，未报告任何人工智能或机器学习模型、敏感属性分组、亚组性能比较或公平性度量，因此无法支持公平性相关判断。

判断：研究为胃癌分子标志物的跨队列生物信息学分析，虽属生物医学任务，但未评估任何人工智能或机器学习算法，也未涉及算法公平性、差异、编码或缓解问题，缺乏定义分组与公平性实证测量，属明显离题。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43040151/)；模型：qoder-cn/dfmodel。

### [Four Imperatives for US Health Systems Governing Racial Bias in Health Care AI.](https://europepmc.org/article/MED/43097714)

- 标识：`p-c8b60eb84fdc677d2ec4`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

这是一篇面向美国卫生系统领导者的观点文章，提出治理医疗AI种族偏见的四项要务：部署前治理、要求供应商透明、将公平嵌入临床流程、使差异可见。文章自述是对CHAI蓝图、NIST风险管理框架与Rajkomar公平框架的领导层操作化，附带采购前公平审计清单、合同条款示例与是否保留种族/祖源变量的标准等工具。

限制：仅为观点/评论，摘要未指明具体疾病或临床任务，未给出任何子群指标、偏倚机制测量或实证评估；所提工具与“四级要务”属通用治理建议，且证据集中于反黑人偏倚，其他群体存在证据缺口。

判断：该文属观点评论，未命名具体医学疾病或临床任务，也未提供针对某一场景的实质性算法公平分析（如子群指标、机制测量或缓解方法比较），仅为通用公平治理与伦理建议；不满足“具体任务+详尽公平分析”两项评论入选条件，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43097714)；模型：qoder-cn/dfmodel。

### [Association of objectively measured physical activity with incident spinal stenosis in a Fitbit-linked cohort from the All of Us Research Program.](https://europepmc.org/article/MED/43050913)

- 标识：`p-d577bfdc715f5d3350d6`；发表：2026-11-18；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用All of Us项目中Fitbit可穿戴设备数据与电子健康记录，回顾性分析客观测量的体力活动（日均步数、中高强度活动分钟数）与新发椎管狭窄（颈椎、腰椎）风险的关联，采用时变Cox模型调整多项混杂因素。

限制：摘要未涉及任何AI/ML算法或其公平性评估；未比较不同人群亚组间的模型表现差异或偏倚机制。种族、性别等仅作为混杂因素调整，不构成算法公平性分析。

判断：该文为观察性流行病学研究，评估体力活动与椎管狭窄的关联，既未评估AI/ML算法，也未提出算法公平性、偏倚机制或缓解措施问题；种族、性别仅作为混杂变量调整，不构成算法公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43050913)；模型：qoder-cn/dfmodel。

### [EXPRESS: Brain Age Gap from Non-Contrast CT Is Independently Associated with Functional Outcome after Acute Ischemic Stroke.](https://europepmc.org/article/MED/43015642)

- 标识：`p-d5df31f2d791fe9c70ba`；发表：2026-11-11；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用非对比CT训练深度学习模型估计脑龄，并在1173例急性缺血性卒中患者中评估脑龄差与90天功能结局的关联，发现脑龄差较高与较差结局独立相关，但仅带来有限的增量预后价值。

限制：摘要未涉及算法公平性、亚组差异或偏倚测量；年龄和性别仅作为回归协变量，未定义受保护群体或开展公平性评估。仅有摘要，无法确认全文是否包含公平性分析。

判断：摘要聚焦脑龄差对卒中功能结局的预后关联，未提出算法公平性、差异或偏倚问题，也未定义公平性相关群体或进行公平性测量；不符合五项公平性准入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43015642)；模型：qoder-cn/dfmodel。

### [Association of Cumulative Pharmacist Interventions and Interprofessional Adherence With Survival Among Patients Requiring Pharmacotherapeutic Optimization in a Pediatric Intensive Care Unit: A Retrospective Time-Dependent Cohort Study.](https://europepmc.org/article/MED/43000161)

- 标识：`p-e6d3c6428f1e2c8de26d`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

回顾性时间依赖队列研究，纳入565例儿科重症监护病房患者，评估累计药师干预数及团队对建议的依从性与ICU生存的关联，使用扩展Cox模型并校正PIM-2疾病严重度。结果提示累计干预与依从性同较低死亡风险相关。该研究属临床药学与预后流行病学，不涉及AI/ML算法或算法公平性。

限制：仅有摘要，无全文方法细节；研究为观察性设计，无算法模型、无亚组公平性指标、无偏倚机制或缓解方法。摘要未报告代码或数据。

判断：研究主题为药师干预与儿科ICU生存的临床流行病学关联，摘要中未出现任何AI/ML算法、算法公平性/差异/编码/缓解或公平性测量问题，也无基于群体的公平性评估，完全不满足医学算法公平性研究的五项证据标准，属明显离题。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43000161)；模型：qoder-cn/dfmodel。

### [Tenecteplase vs Alteplase in Basilar Artery Occlusion Treated with Endovascular Thrombectomy: A Propensity Score-Matched Analysis of 90- and 180-Day Outcomes.](https://europepmc.org/article/MED/42217837)

- 标识：`p-e9bbb6c62205518a6b32`；发表：2026-11-19；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

基于TriNetX多机构回顾性队列，采用倾向评分匹配比较替奈普酶与阿替普酶作为基底动脉闭塞血管内取栓桥接溶栓的90天与180天安全性及功能结局，未发现显著差异，仅康复利用信号未通过多重检验校正。

限制：仅有摘要，无全文方法细节；研究为药物疗效比较，未评估任何AI/ML算法，也无亚组公平性指标、编码偏倚或缓解方法分析。

判断：该文是替奈普酶与阿替普酶的临床疗效比较研究，虽含倾向评分匹配与NIHSS亚组分析，但不涉及AI/ML算法评估或算法公平性/偏倚/缓解问题，五项准入标准均無证据支持，属明显离题。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42217837)；模型：qoder-cn/dfmodel。

### [Artificial intelligence, health literacy, and sex and gender specific medicine: navigating the new paradigm in the physician-patient relationship.](https://europepmc.org/article/MED/42979871)

- 标识：`p-ea3b2e02ee0a3aa3db56`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

评论性文章讨论生成式AI、健康素养与性别特异医学对医患关系的影响，泛泛提及训练数据偏倚可能影响女性及少数群体的诊断适当性，未针对具体疾病或任务开展公平性分析或评估。

限制：仅摘要，且为观点/评论；无具体医学任务、无算法评估、无亚组指标或缓解方法，未提供实证公平性证据。

判断：文章属评论/观点，仅泛泛提及AI训练数据偏倚，未命名具体疾病或任务，也未提供实质性算法公平性分析，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42979871)；模型：qoder-cn/dfmodel。

### [Robust Forest-based Estimation of Heterogeneous Treatment Effect Under High-dimensional Confounding](https://arxiv.org/abs/2611.28662)

- 标识：`p-f03ffe5b230b026c1b6f`；发表：2026-11-21；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出正交Huber随机森林（OHRF），用于在高维混杂和重尾结局下估计异质性治疗效应，并在ADNI中分析多奈哌齐剂量与12个月认知表现的关联；方法具备理论保证与模拟评估。

限制：仅有摘要；未报告算法公平性、亚组公平性指标或缓解措施；诊断阶段和海马体积仅作为治疗效应异质性分组。

判断：研究关注阿尔茨海默病治疗效应异质性与稳健估计，未提出或评估算法公平性问题；临床亚组分析不等同于公平性测量，故排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.28662)；模型：qoder-cn/dfmodel。

### [Morphology-based selvester QRS score for phenotyping acute heart failure in patients with native left bundle branch block.](https://pubmed.ncbi.nlm.nih.gov/42721639/)

- 标识：`p-f2b6a21e012418a77837`；发表：2026-09-10；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该回顾性单中心研究纳入318例伴原生左束支传导阻滞的急性心衰患者，评估基于形态学的Selvester QRS评分（SQS）在区分HFrEF、HFmrEF、HFpEF与右心衰表型中的诊断价值，并与常规QRS指标比较；结果显示SQS对HFrEF的判别能力中等（AUC=0.768），对右心衰为0.710。

限制：摘要未涉及任何算法公平性、亚组差异、偏见机制或缓解措施；未报告性别、年龄、种族等亚组的诊断性能比较，也未提供代码或数据。仅凭摘要无法获知全文是否含公平性分析。

判断：本文为心电图衍生评分用于心衰表型鉴别的临床诊断研究，属传统规则型评分而非AI/ML公平性研究；摘要中无算法公平性、差异或缓解相关的内容，也未定义受保护群体或进行亚组公平性评估，故不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42721639/)；模型：qoder-cn/dfmodel。

### [Association of C-reactive protein to albumin ratio with progression of CKD and all-cause mortality in diabetic CKD.](https://pubmed.ncbi.nlm.nih.gov/42412363/)

- 标识：`p-f497b8eb950e521f7701`；发表：2026-07-07；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在231例糖尿病合并慢性肾脏病（CKD）患者中回顾性评估C反应蛋白与白蛋白比值（CAR）与CKD进展及全因死亡的关联，采用Kaplan-Meier、多因素Cox回归、限制性立方样条及SHAP机器学习分析，并按年龄、性别、BMI做亚组稳健性检验，发现CAR为独立预测因子并可提升C统计量、IDI与NRI。

限制：摘要未见任何算法公平性提问、受保护属性定义或亚组性能差异度量；年龄、性别、BMI亚组仅用于验证关联稳健性与交互作用，属统计稳健性分析，不能构成公平性评估证据。仅基于摘要，未核查全文。

判断：属于生物标志物预后关联与预测建模研究，虽使用SHAP机器学习，但完全缺少算法公平性/偏倚/缓解或公平性度量的研究问题，亚组分析为稳健性检验而非差异评估，故不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42412363/)；模型：qoder-cn/dfmodel。

### [Clinical and sociodemographic predictors of AI use for mental health among college students.](https://pubmed.ncbi.nlm.nih.gov/42217639/)

- 标识：`p-faa1ff8cf33578158f1a`；发表：2026-05-29；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于2024-2025年Healthy Minds Study两个美国高校的675名大学生样本，用分层与多项逻辑回归分析大学生将生成式AI用于心理健康支持的社会人口学与临床预测因素，发现重度抑郁、重度焦虑、自杀倾向、亚裔身份及既往治疗经历与更高的AI使用几率相关。

限制：仅有摘要；样本仅两所高校、横断面设计无法推断因果，且未评估任何医疗AI模型的公平性指标；所述差异是AI使用行为的群体差异，而非算法本身的偏倚或缓解措施。

判断：研究考察的是谁在使用生成式AI寻求心理健康支持（使用者特征预测），并非对某个医学AI/ML算法进行公平性评估、偏倚测量或缓解干预；缺少算法层面的公平性指标与评估设计，属于使用行为差异描述，不满足算法公平性纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42217639/)；模型：qoder-cn/dfmodel。

### [Association Between MIA3 and Coronary Collateral Circulation Formation in Patients with Chronic Total Occlusion](https://europepmc.org/article/PPR/PPR1354723)

- 标识：`p-ff7c424314366178daee`；发表：2026-11-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在489例冠状动脉慢性完全闭塞（CTO）患者中检测血浆MIA3与VEGFA水平，按Rentrop分级分为侧支循环良好组与不良组，用多因素logistic回归、ROC曲线、NRI/IDI评估MIA3对良好侧支形成的预测价值，并做临床亚组与交互分析。结果显示高MIA3是良好侧支形成的独立相关因素。

限制：仅有摘要，无代码、数据或外部验证信息；亚组分析基于血脂异常等临床变量，未涉及种族、性别、年龄等敏感属性或算法公平性指标。

判断：属临床生物标志物相关性研究，未评估任何AI/ML算法的公平性、偏倚机制或缓解方法；亚组分析为临床变量交互，不构成算法公平性评价，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1354723)；模型：qoder-cn/dfmodel。

### [Critical Validation of Deep Learning-Based Cervical Vertebral Fracture Detection on Computed Tomography Localizer Radiographs.](https://europepmc.org/article/MED/42970201)

- 标识：`p-1346d065a32670a53db3`；发表：2026-11-02；发现：2026-11-09
- 主题：Bias Mechanisms and Measurement
- 状态：相关，待核实是否纳入

该研究在346例创伤患者的CT定位片上比较整图二分类与先定位颈椎再分类的两阶段深度学习骨折检测流程，并通过置换检验、遮挡测试、Grad-CAM、混杂因素分析及按骨折解剖部位的分组分析验证模型行为，发现整图模型PR-AUC更高（0.477 vs 0.349），但并不主要依赖骨折区域，属捷径学习案例。

限制：仅摘要层面；分组分析维度为骨折解剖位置，未涉及种族、性别、年龄等受保护属性的公平性度量；无偏见缓解方法；样本量较小（346例）。

判断：摘要显示该文为医学影像深度学习有效性验证与捷径学习案例，虽有明确亚组分析，但亚组为解剖部位而非敏感属性，缺乏明确的算法公平/差异或缓解问题；作为偏见机制相关研究列为相关。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42970201)；模型：qoder-cn/dfmodel。

### [Substance Use, Mental Health, and Health care Disparities in Transgender Adolescents.](https://europepmc.org/article/MED/43102452)

- 标识：`p-280b09970b4acd990ff4`；发表：2026-11-27；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Ethical Decision-Making in Nursing Management: Comparing Nurse Managers and Generative Artificial Intelligence](https://europepmc.org/article/PPR/PPR1359832)

- 标识：`p-2a813b12a1e170b90af2`；发表：2026-11-05；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在模拟护理管理情境中比较护士管理者的伦理决策与三个生成式AI模型的回答一致性及重复稳定性，分析人类回答分布、管理层级差异、模型一致性与模型内稳定性，并指出总体一致性掩盖了情境特异的分歧模式。

限制：仅摘要层面可见；研究关注伦理决策一致性与输出稳定性，未涉及算法公平性、亚组差异、敏感属性或偏倚测量，也未开展公平性指标评估，无法支持医学算法公平性贡献判断。

判断：本文是护理管理伦理决策与生成式AI回答一致性的探索性研究，摘要中“fairness-related actions”指伦理意义上的公正行动，而非算法公平性；缺乏明确弱势群体/敏感属性、亚组分析或公平性度量，也未评估下游性能差异，属于与医学算法公平性无关的通用一致性与稳定性研究，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1359832)；模型：qoder-cn/dfmodel。

### [Concurrent cognitive, behavioral and systemic physiological features mark preclinical Alzheimer’s disease](https://europepmc.org/article/PPR/PPR1354470)

- 标识：`p-2d4258f545c1b26784f5`；发表：2026-10-30；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在644名自报认知正常、无系统或神经系统疾病的老年人中，以血浆p-tau217界定临床前阿尔茨海默病亚组，比较其认知、行为与生理指标差异，并构建整合常规多域临床数据的AI分类器以提升高风险个体识别。

限制：摘要未涉及算法公平性或偏倚问题：无按性别、种族、年龄、社会经济地位等属性分层的性能比较，也未报告亚组编码证据或任何缓解方法，无法评估下游差异。

判断：主题为临床前阿尔茨海默病的多域表型与生物标志物筛查，AI仅作为提升识别效果的分类工具；摘要中不存在算法公平性、差异测量或缓解问题，也未定义受保护群体或公平性评价设计，故不属于医学算法公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1354470)；模型：qoder-cn/dfmodel。

### [Early Catheter Ablation for Patients With Atrial Fibrillation and a Stroke History: A Target Trial Emulation Analysis.](https://pubmed.ncbi.nlm.nih.gov/42821842/)

- 标识：`p-481a4db85e5cf700e6a2`；发表：2026-10-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为回顾性目标试验模拟研究，纳入6家中国中心431例房颤合并缺血性卒中患者，比较早期导管消融与药物治疗对MACE、再住院、死亡及mRS/AD8功能认知结局的影响，采用克隆-删失-加权与倾向评分匹配。

限制：摘要未涉及任何AI/ML模型或算法公平性分析；仅以女性比例描述人群构成，未报告亚组公平性指标、偏倚机制或缓解方法。

判断：属临床治疗比较研究（目标试验模拟），评估导管消融疗效，不含被评估的AI/ML算法，也无公平性/差异/编码/缓解或公平性测量问题，故不属医学算法公平性范畴。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42821842/)；模型：qoder-cn/dfmodel。

### [Value-Based Care in Neurosurgery: Results from Maryland’s Global Budget Revenue Program](https://europepmc.org/article/PPR/PPR1344342)

- 标识：`p-596a0bc151428ccc8ae7`；发表：2026-10-18；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该回顾性研究利用马里兰州行政数据库，比较2014年全球预算收入（GBR）实施前后垂体手术的住院费用、住院时长、再入院及不同年龄和保险人群比例，发现费用下降且低社会经济地位患者可及性提高，临床结局未见恶化。

限制：仅提供摘要，缺少算法公平性指标、模型或算法干预细节；研究关注支付政策与医疗可及性，不是AI/ML公平性研究。

判断：研究评估马里兰GBR支付政策对垂体手术费用与可及性的影响，属于卫生政策/健康公平评估；未评估AI/ML算法，也未开展算法公平性测量。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1344342)；模型：qoder-cn/dfmodel。

### [How to tackle inequities in bereavement support for ethnically diverse communities: a national qualitative study using experience-based co-design.](https://pubmed.ncbi.nlm.nih.gov/42902353/)

- 标识：`p-7d86f34b5b0505602795`；发表：2026-10-21；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为多阶段全国定性研究，采用经验型共同设计方法，访谈和焦点小组覆盖13个族裔背景的121名丧亲者及12家服务机构，考察少数族裔群体获得丧亲支持服务时的障碍与促进因素，识别种族主义与交叉性主题，并产出逻辑模型和系统性改进建议。

限制：摘要显示全文为卫生服务定性研究，未涉及任何AI/ML模型、算法编码、亚组算法性能度量或去偏干预，也无算法层面的经验评估；其“公平”指服务可及性公平，而非算法公平。

判断：研究主题是丧亲支持服务对少数族裔的可及性不公平，属于卫生服务公平与定性共同设计，不含被评估的算法或AI系统，也无算法公平性度量、偏倚机制或缓解方法，均为算法公平性筛查的硬性缺失。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42902353/)；模型：qoder-cn/dfmodel。

### [Clinical equipoise as inclusion criterion to control for confounding in observational studies.](https://pubmed.ncbi.nlm.nih.gov/42854534/)

- 标识：`p-875da7d10afd9f30ec2b`；发表：2026-10-01；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用LADON肱骨近端骨折前瞻性队列，检验以专家小组意见分歧程度（作为临床均势的代理指标）设定的纳入标准能否改善手术与非手术治疗组的基线可比性，并考察逐步收紧纳入标准对标准化差异（年龄、性别、ASA评分、AO分型）及样本量的影响。

限制：仅有摘要；研究对象为观察性研究的混杂控制方法，未涉及任何AI/机器学习模型、算法输出、亚组公平性指标或缓解方法，无法支撑算法公平性证据。

判断：本文属流行病学方法学研究，讨论用专家意见分歧设定纳入标准以减少观察性研究混杂，全文无AI/算法被评估，也无算法公平性、偏倚测量或缓解问题，与医学算法公平性综述范围无关。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42854534/)；模型：qoder-cn/dfmodel。

### [Propensity Score Matching Unmasks Core Predictors of Psychosis Conversion in Clinical High-Risk Individuals.](https://pubmed.ncbi.nlm.nih.gov/42960986/)

- 标识：`p-9a0944cda37da259a878`；发表：2026-10-27；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

研究随访920例临床高危精神病个体3年，用倾向评分匹配平衡人口学与认知变量，比较转化者与非转化者，并以逻辑回归和ROC评估预测因子，报告匹配后临床与功能指标的预测力提高。

限制：摘要仅描述倾向评分匹配控制混杂及预测性能，未提出算法公平性问题，也未按受保护群体报告模型差异或公平性指标；PSM属统计去混杂而非公平性干预。

判断：该研究是精神病转化预测的预后建模，PSM用于控制人口学与认知混杂以提升预测准确度，未将算法公平性、群体性能差异或缓解措施作为研究问题，故不满足公平性证据要求。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42960986/)；模型：qoder-cn/dfmodel。

### [Extracapsular and joint-dominant hand and wrist MRI patterns in psoriatic and rheumatoid arthritis: an exploratory case-control study.](https://pubmed.ncbi.nlm.nih.gov/42978735/)

- 标识：`p-9ea0a6100ead36f59229`；发表：2026-10-20；发现：2026-11-14
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究回顾性比较银屑病关节炎与类风湿关节炎患者手/腕MRI特征，包括关节外炎症、附着点相关表现、关节积液及腕部滑膜炎/骨侵蚀，并报告读者间与读者内信度；属于临床影像学判别研究。

限制：仅有摘要；未涉及AI/ML算法公平性、亚组差异、偏见机制或缓解措施。年龄和性别仅作为调整协变量，未构成公平性分析。

判断：研究虽为医学影像任务并进行了组间比较，但核心是PsA与RA的MRI表型鉴别，不是算法公平性评估；缺少明确的公平性/差异问题、受保护群体定义及公平性测量，故不属于本综述范围。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42978735/)；模型：qoder-cn/dfmodel。

### [Early Postoperative NLR Change and Breast Cancer Recurrence: A Retrospective Day-30 Landmark Cohort Study.](https://europepmc.org/article/MED/43068077)

- 标识：`p-afc8f01de52bcdee3f90`；发表：2026-11-17；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [DiabetIA: A Longitudinal Electronic Health Record Dataset for Diabetes Research from Mexico](https://www.medrxiv.org/content/10.64898/2026.11.24.26368871v1)

- 标识：`p-b1fb4470bfdcf4342ee3`；发表：2026-11-26；发现：2026-11-28
- 主题：EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Same day discharge following bimaxillary osteotomy surgery a single center retrospective study.](https://pubmed.ncbi.nlm.nih.gov/42993311/)

- 标识：`p-d6abeded64d1a68e9115`；发表：2026-11-06；发现：2026-11-09
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为单中心回顾性队列，比较80例双颌骨截骨术后患者当日出院与留院过夜的记录并发症比例，仅描述可行性，明确不确立比较安全性。

限制：摘要未涉及任何人工智能或算法，也未涉及公平性/偏倚问题；仅提供未校正的并发症比例差异，样本量小且分组非随机，作者自述缺乏标准化结局窗口。

判断：主题为颌面外科当日出院可行性的临床回顾性研究，无AI/ML算法被评估，无公平性、差异或亚组测量问题，五项入选标准均未满足，属于明显离题。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42993311/)；模型：qoder-cn/dfmodel。

### [Mortality and In-Hospital Costs After Surgical Treatment of Periprosthetic Femoral Fractures Following Hip Arthroplasty: A Retrospective Single-Centre Cohort Study.](https://europepmc.org/article/MED/43091652)

- 标识：`p-dae01bfbcd68295e55a8`；发表：2026-11-17；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Transcriptomic and Genomic Sequencing of South African Colorectal Cancer Patients Reveal Population-Specific Insights and Variants](https://www.medrxiv.org/content/10.64898/2026.11.19.26368287v1)

- 标识：`p-e6b93890dd296d0551c1`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Concern seriousness quantified in regulatory decisions as a main factor in questioning safe, trustworthy medical practice: a cross-sectional study](https://www.medrxiv.org/content/10.64898/2026.11.09.26366477v2)

- 标识：`p-14eaf136c89976d17a6c`；发表：2026-11-27；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Beyond Outcome Gaps: Process-Aware Fairness Diagnosis for LLM-based Multi-Agent Decision Systems](https://aclanthology.org/2026.emnlp-main.1066/)

- 标识：`p-30a2d73f803615d16476`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442)

- 标识：`p-4f1962ced04b96b8b71a`；发表：2026-11-23；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、In-processing Mitigation、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review and a Proposed Minimum Evaluation Checklist.](https://europepmc.org/article/MED/42933376)

- 标识：`p-8133fbf008b01c6049b4`；发表：2026-10-26；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Beyond scales: Artificial intelligence, language, and behavior in suicide risk modeling-a narrative review.](https://europepmc.org/article/MED/43035089)

- 标识：`p-ee87c34c3078786f90ec`；发表：2026-11-15；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Depression Measurement in Autistic Adults and Adults Who Did Not Meet Autism Criteria: Retrospective Psychometric Evaluation of the Patient Health Questionnaire-9 in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.11.24.26368910v1)

- 标识：`p-2ad957d26f5c7aee0ec6`；发表：2026-11-26；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [SimCHW: ABrowser-Based, Multi-Modal AI Simulation Platform for Community Health Worker Communication Training](https://europepmc.org/article/PPR/PPR1374041)

- 标识：`p-61abe6360f23eaf69007`；发表：2026-11-20；发现：2026-11-28
- 主题：Pre-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Community-Based Hypertension Screening in Urban and Rural Zimbabwe: A Comparative Analysis and Implementation Lessons (2022-2025)](https://www.medrxiv.org/content/10.64898/2026.11.23.26368728v1)

- 标识：`p-6da038992ae8c5ee99e4`；发表：2026-11-24；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1)

- 标识：`p-6edcca7f896ef73b933f`；发表：2026-11-19；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Automatic cerebral angiographic perfusion analysis](https://www.medrxiv.org/content/10.64898/2026.11.24.26368862v1)

- 标识：`p-aa3e702ee9c51dccac15`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Efficacy, Immunogenicity, and Safety of an Inactivated Bivalent EV-A71-CVA16 Vaccine in Children: A Randomized Phase 3 Trial](https://www.medrxiv.org/content/10.64898/2026.11.23.26368796v1)

- 标识：`p-cfd2aa3f5e6ee055efe9`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Phenome-wide associations of polygenic scores for anorexia nervosa and binge eating in the UK Biobank](https://www.medrxiv.org/content/10.64898/2026.11.25.26368946v1)

- 标识：`p-229b9574f43c96185a4e`；发表：2026-11-26；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Effect of Varespladib in Patients with Neurotoxic Krait Envenoming: A Subgroup Analysis of the BRAVIO Trial](https://www.medrxiv.org/content/10.64898/2026.11.24.26368895v1)

- 标识：`p-3a76d346d8c0977b0c48`；发表：2026-11-26；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Evidence sufficiency assessment enables cost-effective review allocation in on-premise clinical AI agents](https://arxiv.org/abs/2611.27390)

- 标识：`p-47bfdff79ce836890d5e`；发表：2026-11-20；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [How Cognitive Biases Propagate in LLM Clinical Differential Diagnosis](https://aclanthology.org/2026.emnlp-main.2434/)

- 标识：`p-571adf5881b83b061c2f`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Estimated effects of plant- and animal-based protein food strategies on muscle function, strength and lean mass after 6 years: a target trial emulation in the Canadian Longitudinal Study on Aging](https://www.medrxiv.org/content/10.64898/2026.11.20.26368611v1)

- 标识：`p-5b54bd636d5ee82e372f`；发表：2026-11-23；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Missing Outcomes and Treatment Effect Estimates in the A4 Study of Solanezumab](https://www.medrxiv.org/content/10.64898/2026.11.20.26368608v1)

- 标识：`p-87170aca6d0dc102d603`；发表：2026-11-23；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Rapid species-specific molecular diagnosis of amoebic liver abscess by isothermal RNA amplification: a case report](https://www.medrxiv.org/content/10.64898/2026.11.24.26368577v1)

- 标识：`p-a1c2ddddc576f62a8e28`；发表：2026-11-24；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Artificial intelligence and causation: from prediction to causal inference in biomedical research.](https://europepmc.org/article/MED/43085651)

- 标识：`p-a701ca6023facdf50f51`；发表：2026-11-25；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Tokenization as Structural Inductive Bias: Grapheme-Constrained Subwords for Multilingual Modeling and Vocabulary Surgery](https://aclanthology.org/2026.emnlp-main.972/)

- 标识：`p-b90e609dcbb890fc0158`；发表：2026；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Prediction Models for Frailty in People Living with HIV: Systematic Review.](https://pubmed.ncbi.nlm.nih.gov/43083745/)

- 标识：`p-e77b4e8ec31690f430b1`；发表：2026-11-23；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Hitchhiker bias can distort inference of pathogen severity and pathogen-pathogen interactions from symptom-based surveillance: A modeling study](https://www.medrxiv.org/content/10.64898/2026.03.13.26348325v2)

- 标识：`p-ebd9a6e354da8839e341`；发表：2026-11-23；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Plasma proteomic markers of cognitive and brain aging in a multi-ethnic cohort](https://www.medrxiv.org/content/10.64898/2026.11.22.26368682v1)

- 标识：`p-f08bda6ea917f1aa3456`；发表：2026-11-24；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Peripheral TARC (CCL17) Levels Track Widespread Microstructural Vulnerability in Cognitively Unimpaired Older African Americans](https://www.medrxiv.org/content/10.64898/2026.05.12.26353011v2)

- 标识：`p-f92078e2d59b18b9227f`；发表：2026-11-25；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Ethics of Surveillance in the Public Health Response to the Opioid Crisis.](https://pubmed.ncbi.nlm.nih.gov/43096238/)

- 标识：`p-0c1ca259681286c61509`；发表：2026-11-25；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [A pilot study of the mutational landscape of colorectal cancer in Black South Africans](https://www.medrxiv.org/content/10.64898/2026.11.18.26368225v1)

- 标识：`p-492e8450a14546aa9671`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Emergency Department Visits and Hospitalizations for Controlled Substance Use Among Youth With Chronic Medical Conditions.](https://europepmc.org/article/MED/43102453)

- 标识：`p-5f241a5fe34effec1d6b`；发表：2026-11-27；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Proceedings from the 2025 precision public health transdisciplinary conference: capacity building.](https://pubmed.ncbi.nlm.nih.gov/43086884/)

- 标识：`p-62c160fda0bf60455355`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Enhancing Access to and Utilization of Maternal and Child Health Service through Implementation of a District-led Integrated Mobile Health Service Delivery Model in Pastoral Ethiopia: A Multi-Method Implementation Research](https://www.medrxiv.org/content/10.64898/2026.11.18.26368458v1)

- 标识：`p-6483530f879a7f9c4ab2`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Equity gaps in the genetic diagnosis of monogenic cardiomyopathy: an intersectional analysis of race and gender in the All of Us Research Program](https://europepmc.org/article/PPR/PPR1378275)

- 标识：`p-92184dc4e146f0b77ef5`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Newborn Screening Equity in Spain: Progress and Persistent Gaps.](https://europepmc.org/article/MED/43081535)

- 标识：`p-a1ba4f1581cf2767ddcb`；发表：2026-11-18；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Machine learning-based risk prediction of hepatocellular carcinoma in patients with chronic hepatitis B: current evidence and future directions.](https://europepmc.org/article/MED/43064890)

- 标识：`p-b7ac23993de63dc9a3e9`；发表：2026-11-20；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Amyotrophic lateral sclerosis progression is tracked in plasma by systemic proteins independent of motor neurons](https://www.medrxiv.org/content/10.64898/2026.11.15.26368153v1)

- 标识：`p-dc12628b38c2a0af9f38`；发表：2026-11-20；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Procedure composition, age and race/color in gender-affirming surgical authorizations of the Brazilian public health system, 2014-2025](https://europepmc.org/article/PPR/PPR1378261)

- 标识：`p-e9fe30afdb4c894e04b1`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Reappraisal of Blood Markers in Sudden Sensorineural Hearing Loss Using a Single-Center OMOP Common Data Model: Associations with Onset, Baseline Severity, and Recovery Across Clinical Axes and Sampling Timings.](https://pubmed.ncbi.nlm.nih.gov/43088924/)

- 标识：`p-f318124202de82aeb7bc`；发表：2026-11-18；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Nurse academics' experiences and perceptions of artificial intelligence in education, research, clinical practice and nursing management: a qualitative descriptive study](https://europepmc.org/article/PPR/PPR1377304)

- 标识：`p-a32ef1d9039b99e3a452`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [The Role of Ethics in the Use of Big Data in Healthcare Information Management.](https://europepmc.org/article/MED/43089248)

- 标识：`p-004ba623cc2e6001aabe`；发表：2026-11-17；发现：2026-11-28
- 主题：Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [In-context learning for medical artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/43008739/)

- 标识：`p-62e5a416316a8b47bef5`；发表：2026-11-10；发现：2026-11-14
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation、In-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Ambient digital scribes in health care: a scoping review and evaluation checklist.](https://europepmc.org/article/MED/43103916)

- 标识：`p-7d9bf947a4316969cc46`；发表：2026-11-27；发现：2026-11-28
- 主题：EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Integrating Artificial Intelligence into Medication Prescribing in Hospital Pharmacy Practice: A Critical Review and Proposed Stewardship Framework.](https://europepmc.org/article/MED/43089268)

- 标识：`p-8465dbdd7449014b97c6`；发表：2026-11-18；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Artificial Intelligence and Large Language Models Across the Heart Failure Care Pathway: A Narrative Review.](https://europepmc.org/article/MED/43082831)

- 标识：`p-ab4efeacd54e3349a616`；发表：2026-11-20；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Risk Factors and Predictive Models for Gastrostomy Tube Placement After Stroke: A Systematic Review and Meta-Analysis.](https://pubmed.ncbi.nlm.nih.gov/43098281/)

- 标识：`p-0dc76e417e5f7acfc0e8`；发表：2026-11-26；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Assessing and Labeling Digital Medical Devices in Orthopedic Surgery: A Comprehensive Methodology from Technology to Practice.](https://europepmc.org/article/MED/43085543)

- 标识：`p-2d7895d36be45254f95b`；发表：2026-11-25；发现：2026-11-28
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Towards causal prediction models to guide personalised clinical decisions.](https://pubmed.ncbi.nlm.nih.gov/43078942/)

- 标识：`p-6bc437920f0b7f2b854b`；发表：2026-11-25；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [A Narrative Review on Cleft Lip and/or Palate: Epidemiology, Burden, Outcome Measurement and the Imperative for a Region-Specific Utility Index in Ghana.](https://europepmc.org/article/MED/43095072)

- 标识：`p-df6f67e4424bb7655357`；发表：2026-11-25；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Widening racial and ethnic disparities in Helicobacter pylori infection in the United States: a Bayesian meta-analytic catalytic model of age-specific forces of infection.](https://pubmed.ncbi.nlm.nih.gov/43100421/)

- 标识：`p-12cf8d4345fb9430579f`；发表：2026-11-18；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446)

- 标识：`p-68c5abdf7119f5f4bcd2`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Targeted Muscle Reinnervation (TMR) or Regenerative Peripheral Nerve Interface (RPNI) for pain prevention in patients with limb amputation: A systematic review and meta-analysis](https://www.medrxiv.org/content/10.64898/2026.11.15.26368167v1)

- 标识：`p-2de5de1edcd6ef87fdd9`；发表：2026-11-19；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [How do we measure clinical alignment for AI?](https://pubmed.ncbi.nlm.nih.gov/43101097/)

- 标识：`p-37812a662673e2f31cd4`；发表：2026-11-23；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Early patient-level quality of care and in-hospital outcomes among preterm and low-birth-weight newborns in Western Kenya: a multicentre retrospective record-review study](https://www.medrxiv.org/content/10.64898/2026.11.16.26368257v1)

- 标识：`p-54fd6d0e38687961a27a`；发表：2026-11-19；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [The Caffeinated Brain Part 4: Effects of Caffeine on Human Functional MRI-Task-Evoked Brain Activity and Intrinsic Functional Networks: A Systematic and Mechanistic Review.](https://europepmc.org/article/MED/43092952)

- 标识：`p-93ee7fb9315966a0abbf`；发表：2026-11-18；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

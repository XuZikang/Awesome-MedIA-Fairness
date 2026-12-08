# 2026-12-08 人工通过后的全文核查

人工通过 12 篇。新增目录 8 篇，保留待办 4 篇。

已收录编号：01, 02, 04, 08, 09, 12, 14, 17。

待办编号：03, 10, 11, 13。

## 01 · Shortcut or Overlap? Separating Demographic Reliance from Genuine Biology in Medical Vision Foundation Models

该文主要贡献是提出并验证一种匹配擦除审计测试，用于测量和追溯人口统计捷径与生物学重叠，属于 Xu et al. 2024 分类中的 Fairness Evaluation（测量、机制发现/审计），而非修改训练数据、训练目标或已训练模型预测的缓解方法。文中虽对 RETFound 做部分微调并重新审计，但这是评估协议的一部分，不是主要贡献，因此不归为 Pre-processing、In-processing 或 Post-processing。证据限制包括：结论基于单一论文的 12 个设置，PAPILA 仅 79 对年龄匹配样本且未做年龄加性别联合匹配，测试分辨率为 0.005 AUC，ODIR-5K 与 NIH 标签由文本挖掘得到，未记录族裔，临床审阅为单读者试点，因此不能外推为所有医学影像基础模型均无生物学重叠。

初筛理由：摘要明确提出人口学捷径公平问题，定义年龄/性别匹配组，提出并实证检验区分捷径与生物学的测试，在六个医学影像基础模型上报告AUC结果，五项标准均有证据。

精读判断：全文给出原创公平性评估方法并实施多模型、多数据集实证审计；明确年龄/性别分组、匹配设计和已知答案实验，五项证据均满足。

公开代码：[Code](https://github.com/StellarDrift15/Retinal_Shortcuts) （Article availability statement）

[全文](https://arxiv.org/html/2611.38022v1)

## 02 · Normative Anatomical Modelling for Fair Glaucoma Diagnosis in Vision-Language Models

按 Xu et al. 2024 综述，主贡献是在训练阶段引入图像推断的盘径表型路由、软门控 LoRA 专家、表型归一化偏差特征和仅健康样本 MMD 损失，改变模型优化与表征，因此归为 In-processing；不是仅评估或事后修改预测。证据来自所给论文摘要与方法/结果段落，未独立复核；代码仅称将发布，未给出公开 GitHub 仓库 URL，故 code_urls 为空。

初筛理由：摘要明确给出青光眼诊断任务、视觉语言模型算法、公平性指标（FPR差异、DPD、TPR差距）、Race×Gender×Age亚组以及近3万图像九种配置的实证评估，五项标准均有直接证据。

精读判断：全文提出并实证评估面向青光眼视觉语言模型的解剖表型条件化公平方法，含明确临床任务、算法、公平问题、种族/性别/年龄及交叉亚组和跨队列多骨干测量，符合原创方法与评估纳入标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://arxiv.org/html/2612.05130v1)

## 03 · FairEnc: A Fair vision-language model with fair vision and text encoders for glaucoma detection.

人工已通过，等待可获取的原文全文。

## 04 · Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis

主要贡献发生在训练阶段：通过双图编码器学习时域与频域连接组表征，以拓扑保持重建约束网络结构，并用 Optimal Transport 在潜在空间对齐人口学子群分布，从而学习更公平的表征；这些属于改变训练目标、学习表征和优化的 In-processing 方法，而不是对已训练模型或预测结果做 Post-processing。实验部分虽报告诊断效用与人口学偏差的权衡，但核心贡献不是基准评测或综述，因此不归为 Fairness Evaluation。证据仅含题名、摘要、方法、实验与参考文献，未给出可核验的 GitHub 仓库链接，故 code_urls 为空。

初筛理由：摘要明确给出临床任务（MDD 诊断）、自监督图学习算法、人口学偏差与子群性能不一致的公平性问题、按子群分布对齐的分组设定，以及在 REST-meta-MDD 上的实证评估，五项标准均有据。

精读判断：原文明确针对MDD诊断，提出并实证评估RESOLVE，在表征学习阶段用OT对齐性别亚组并报告DP差与FATE，满足五项证据标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/4867_paper.pdf)

## 08 · Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation

按 Xu 等 2024 年系统综述分类，本文主要贡献不是改变训练数据、优化目标或已训练模型，而是对多种模型进行种族和族裔分层校准、再分类以及去除种族变量的审计，因此归为 Fairness Evaluation。证据仅来自 medRxiv 预印本，验证为 SEER 内部交叉验证和时间切分，尚无外部或前瞻性验证。文章称分析代码将在发表后公开，当前未提供 GitHub 仓库，故不能视为可复现的公开实现，也不能从回顾性结果推断临床获益。

初筛理由：摘要明确报告前列腺癌死亡预测任务、XGBoost等机器学习模型、剔除种族变量的公平性/校准问题、Black/Asian或Pacific Islander/Hispanic分组，以及交叉验证和时间切分的实证评估，符合五项纳入证据。

精读判断：该文为原始临床预测模型研究，明确评估竞争风险预后算法在种族/族裔亚组的校准差异，并量化剔除种族变量后的再分类与校准后果，属于任务特异的算法公平性审计，满足五项证据标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://www.medrxiv.org/content/10.64898/2026.11.24.26368666v1.full.pdf)

## 09 · External Evaluation Reveals Reduced Performance of the PathFX Survival Model in 1018 Patients With Extremity Metastases.

文章主线是对已训练好的PathFX预测工具进行外部验证，并按性别、种族、肿瘤类型和时间段等亚组比较判别与校准表现，属于公平性评估；未修改训练数据、训练目标或已训练模型，因此不是预处理、处理中或后处理。证据来自摘要与全文片段，亚组样本量有限、部分置信区间较宽，且作者称部分结果为探索性，故公平性结论有不确定性。

初筛理由：摘要明确报告对PathFX生存预测模型进行外部评估，并按种族 ethnicity、性别等预设亚组比较判别、校准和误差分布，符合医学任务、算法评估、公平性问题和经验测量五项标准。

精读判断：该文针对具体临床预测任务开展外部公平性审计，预设性别和种族等亚组并量化AUC、Brier与校准差异；虽为负性结果且无缓解实验，仍符合原始任务特异性公平性评估的纳入标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://doi.org/10.1097/CORR.0000000000003955)

## 10 · Sex-specific clinical history improves disease prediction while revealing context-dependent effects on fairness in multimorbid populations.

人工已通过，等待可获取的原文全文。

## 11 · Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction

人工已通过，等待可获取的原文全文。

## 12 · Conformal uncertainty quantification to evaluate predictive fairness of foundation AI model for skin lesion classes across patient demographics.

根据摘要、方法和结果部分，论文的主要贡献是使用保形预测对基础模型嵌入按性别、年龄和族裔进行预测不确定性与公平性评估，并展示其作为公平性度量的用途。动态F1采样虽属于采样/重采样缓解手段，但文中定位为辅助的类别不平衡处理，因此主类别判为Fairness Evaluation。证据限于摘要、方法、结果与讨论片段，未见作者自建代码仓库的明确公开链接，无法从现有记录确认更完整的实现细节。

初筛理由：摘要明确给出医学任务（皮肤病变分类）、被评估的ViT基础模型、按性别/年龄/族裔考察的公平性评估问题、明确群体属性，以及在公开基准数据上开展的保形不确定性实证测量（含有无采样缓解的对比），五项标准均有直接证据。

精读判断：全文显示其针对皮肤病变分类，使用基础模型与保形预测在性别、年龄和族裔分组上开展公平性测量，并比较F1采样前后不确定性，符合方法学与评估纳入标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://link.springer.com/content/pdf/10.1007/s13755-025-00412-z.pdf)

## 13 · Development and internal validation of a machine learning model for work-related sick leave in Brazilian workers with mental disorders.

人工已通过，等待可获取的原文全文。

## 14 · Benchmarking electrocardiogram foundation and task-specific models for occlusive myocardial infarction detection and culprit vessel localisation

文章核心是对17个心电图基础模型和4个任务特定模型在闭塞性心肌梗死检测与罪犯血管定位上的系统性基准测试，并明确纳入年龄和性别公平性分析；按Xu等分类，基准测试与公平性测量属于Fairness Evaluation。文中未将预处理、训练目标或表示修改、或已训练模型的后处理作为主要干预，模型微调只是适配与评估流程，因此不归为缓解方法。证据为medRxiv预印本，包含摘要、方法和结果，但未获同行评审、无独立外部队列，结论需外部前瞻性验证。

初筛理由：摘要明确包含临床任务、ECG基础/任务特定模型、公平性评估、≥65岁男性亚组及患者级交叉验证/留出测试，满足五项初筛证据；但公平性分析仅一句，需全文确认其深度。

精读判断：属医学算法公平性原创评测：有明确临床任务（造影证实的OMI检测）、明确的AI模型集合、按年龄与性别分层并实施亚组AUROC测量，报告组间差距与置换检验p值，满足五项证据标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://www.medrxiv.org/content/10.64898/2026.12.01.26368299v1.full.pdf)

## 17 · Evaluating algorithmic fairness in the performance of the AHA PREVENT equations versus pooled cohort equations among single-race and multiracial populations.

文章的主要贡献是对既有风险预测方程进行性能与公平性基准评估，比较 AHA PREVENT 与 Pooled Cohort Equations 在单一种族和拆分多种族人群中的表现，并使用 DI、AOD、EOD 等指标衡量公平性。全文为回顾性队列分析，没有修改训练数据、训练目标、表征或已训练模型，因此不属于 Pre-processing、In-processing 或 Post-processing，而归入 Fairness Evaluation。证据仅支持评估与比较，不应推断临床获益或缓解干预效果。

初筛理由：摘要明确给出五项要素：ASCVD发病风险的临床预测任务；被评估的AHA PREVENT与PCE模型；以DI、AOD、EOD衡量的算法公平性问题；按单一种族与细分多种族定义的群体；以及实际实施的性能与公平性实证比较。属于任务特异的原始公平性审计（含阴性/阳性比较结果），符合纳入标准。

精读判断：全文实证比较两种ASCVD风险方程的预测性能与多种族公平性，报告DI、AOD、EOD及亚组校准，满足五项证据标准；属于原始任务特异性公平性审计，而非综述或泛泛讨论。

公开代码：在所读证据中未核实到公开实现

[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13632069/)

# 主目录人工审核与收录证据

仅将明确通过且证据版本匹配的文章加入 README。

## Bayesian generative models can flag performance loss and bias in medical imaging.

人工已通过，等待可获取的原文全文。

## MedBiasBench: Medical Question Benchmark for LLM Bias Estimation

该文主要构建并验证面向医疗大语言模型回答的偏倚评测基准，包含专家编写的临床提示、人工标注和三分类自动检测器，并在留一LLM协议下评估泛化。核心贡献是公平性测量与基准评测，而非对模型训练数据、训练目标或预测阶段的干预，因此归为 Fairness Evaluation。

初筛理由：摘要明确给出临床任务、LLM算法评估、社会人口偏置问题、六类受保护/社会属性以及专家标注与基准实验，五项标准均满足，故建议纳入；属于基准与评估类方法学贡献。

精读判断：该文为医学LLM偏见评估的原创基准与方法学研究：构建261条临床提示与5,220条专家标注回答，定义明确偏见轴（性别、年龄、种族、残疾、职业等），并将偏见检测作为三分类任务在留一LLM-out协议下进行实证评测与误差分析，符合五项入库标准。

公开代码：[Code](https://github.com/raduionescu/MedBiasBench) （Article availability statement）

证据：
- medical：261 clinical prompts written by experts across six bias categories
- algorithm：four large language models (MEDITRON, OpenBioLLM, BiMediX, ChatGPT-4o) were each queried independently five times per prompt
- fairness：a medical benchmark for automatically estimating demographic and social bias in LLMs
- groups：six bias categories (including gender, age, race, disability, occupation, and other)
- evaluation：benchmark automated detectors under a leave-one-LLM-out protocol that measures generalization to unseen LLMs

[全文](https://arxiv.org/html/2612.32087v1)

## The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment

人工已通过，等待可获取的原文全文。

## Stratified Fairness in Skilled Nursing Facility Risk Prediction

人工已通过。重试时未能在全文核实模型引用的算法证据，保留待核。

## Automated Clinical Summary Generation from interRAI Assessments Using Large Language Models: A Multi-Method Evaluation of Quality, Safety, and Equity

该文的主要贡献是对LLM生成的老年照护临床摘要进行多方法评估，系统比较质量、安全性与族裔公平性，并按居家照护和长期照护机构、不同数据准备方式及读者群体进行基准测试。虽然Codebook数据丰富化属于数据预处理改变，但文章的核心是公平性与质量评价，而非提出减缓偏差的干预方法；RAG也只是被评估的输入增强策略。证据显示无系统性族裔偏差，但专家审查仅覆盖5例居家照护案例，生成与自动评价使用同一模型家族，且太平洋族裔因样本不足未纳入偏差分析，且代码未公开，因此不足以支持减缓方法分类。

初筛理由：摘要明确报告了针对老年照护LLM摘要的族裔公平性评估，含族裔分层设计、自动与专家评测及实证结果，满足五项标准；虽未发现系统性族裔偏差，仍属原创任务特异性公平性审计。

精读判断：全文明确涉及老年照护临床摘要任务、GPT-4.1算法、族群偏倚问题、毛利/欧洲分组及已实施的多种偏倚评估，满足五项标准，故建议纳入。

公开代码：在所读证据中未核实到公开实现

证据：
- medical：interRAI assessments are mandated for all publicly funded home and residential aged care in New Zealand
- algorithm：Using GPT-4.1, we generated 560 summaries
- fairness：Do LLM-generated summaries exhibit systematic differences based on patient ethnicity?
- groups：equal representation of Māori and European patients
- evaluation：Evaluation combined automated error analysis, a modified PDQI-9 quality instrument, semantic similarity, and expert clinical review.

[全文](https://arxiv.org/html/2612.34436v1)

## Classification of Parkinson's Disease Status From Sustained-Vowel Acoustic Features: A Participant-Level Machine Learning Benchmark

该文的主要贡献是评测性研究而非任何缓解方法：它在公开持续元音语音数据集上建立参与者级、无泄漏的基准，量化不确定性，比较五种分类器，检验性别混杂，并评估SHAP归因的稳定性，属于Xu等（2024）框架下的公平性基准评测与测量。文中去除性别特异性特征均值的分析仅为敏感性分析，作者明确说明这不是因果校正，也不构成公平性评估或预处理缓解方法。证据限制明显：单一机构单语种数据集、无外部验证、留出集仅51名参与者（含13名对照）、年龄与疾病分期缺失，作者结论本身也仅为内部基准，不支持筛查或临床使用。

初筛理由：摘要明确给出医学任务（语音帕金森病分类）、被评估的机器学习模型、性别混杂/偏倚的公平性测量问题、按性别分层的分组分析，以及实际执行的参与者级经验评估（bootstrap、重复划分、性别分层与特征归因稳定性），五项证据齐备，属任务特异的公平性审计基准。

精读判断：原始评估型研究，任务为帕金森病语音分类；实现了性别分层假阳性率差异测量（Fisher检验）、声学特征编码性别检验（AUROC 0.96）及去除性别均值的预处理缓解分析，属带子组基线的任务特异性偏差审计（阴性/警示性结果），符合纳入标准的五项证据。

公开代码：在所读证据中未核实到公开实现

证据：
- medical：voice-based Parkinson's disease (PD) classification
- algorithm：Five classifiers (KNN, XGBoost, random forest, SVM, naïve Bayes) were compared
- fairness：Controls were misclassified far more often among males than females across all models, acoustic features predicted sex (AUROC 0.96)
- groups：Sex-stratified holdout results (female: 10 PD, 5 controls; male: 28 PD, 8 controls)
- evaluation：In all five models a larger fraction of male than female controls was classified as PD

[全文](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2.full.pdf)

## Beyond Leaderboard Utility: Auditing Copy Risk, Fairness and Validity in Synthetic Clinical Tabular Data with EHRGen

人工已通过，等待可获取的原文全文。

## Demographic-aware self-supervised anomaly detection pretraining for equitable rare cardiac diagnosis.

人工已通过，等待可获取的原文全文。

## CLARA-CF: Clinically Localised, Attention-Guided, and Representation Anchored Counterfactuals for Medical Imaging

归类为 Fairness Evaluation。主贡献是面向医学影像基础模型的反事实生成与临床对齐评估框架，并用性别、年龄和采集伪影等成对干预结合子群公平性差距进行模型审计，属于公平性测量与机制发现，而非数据预处理、训练目标或表示修改，也不是对已训练预测器的后处理。方法在冻结编码器和预测头下只优化候选图像，但证据仍受单一随机种子、生成与锚定及部分评估共享同一表示、报告级确认依赖外部报告模型等限制。

初筛理由：摘要同时具备临床任务（胸片与皮肤镜）、被评估的医学视觉基础模型、明确的子群差异与受保护属性干预的公平性测量问题、性别与年龄等分组属性，以及在公开数据集上的实证评估，五项标准均有显式文本证据。

精读判断：满足五项标准：明确胸片与皮肤镜临床任务；针对冻结医学视觉基础模型的算法生成反事实；显式结合子组公平性差距与受保护属性/伪影反事实干预；定义女性/男性及年龄组；并实施子组指标和诊断保持的实证评估。公平性审计虽为次级贡献，但具有具体测量设计与结果，属于可纳入的评估/审计方法贡献。

公开代码：在所读证据中未核实到公开实现

证据：
- medical：The framework is evaluated on chest radiography using CheXpert and Rad-DINO, and on dermoscopy using ISIC2019 and PanDerm.
- algorithm：a counterfactual generation framework for medical vision foundation models that combines patch-level prediction, spatial guidance, and real target-class exemplars
- fairness：Combining subgroup disparities with paired counterfactual responses exposes model sensitivities that may not be apparent from subgroup metrics alone.
- groups：female–male gaps measure demographic parity (DP: positive prediction rates), equal opportunity (EO: true-positive rates), and equalised odds
- evaluation：We then replace each image by its corresponding opposite sex counterfactual, retain the original pathology labels, and regroup the resulting cohort by the counterfactual target sex before recomputing the same metrics.

[全文](https://arxiv.org/html/2612.08418v1)

## Growing Old in Latent Space: Auditing Condition-Specific Reliance on Age in Emergency Triage with VAE-LLM Counterfactuals

该文的主要贡献是构建并应用配对反事实审计流程，评估分诊模型对年龄的条件特异性依赖，并辅以梯度归因、线性探针和最优传输概念归因等机制诊断。按照 Xu 等 2024 的系统综述，这属于对模型公平性的评测与审查，而不是修改训练数据、训练目标或预测后处理。可用记录已涵盖摘要、方法和结果，足以支持 Fairness Evaluation 分类，但未显示其提出或验证新的缓解干预。

初筛理由：摘要明确给出急诊分诊这一临床任务、被审计的微调acuity模型、基于年龄的反事实公平性审计问题、按条件分组的18-40岁与+40岁配对组，以及实际完成的实测评估（四条件中两条件出现分诊不足并做消融），五项标准均有直接文本证据，属原创方法学/审计贡献。

精读判断：全文给出并实证评估了条件特异的年龄反事实审计方法，明确定义年龄组、反事实构建、方向性偏差判定标准，并做了消融与可解释性分析，属于原创方法学与公平性评估贡献。

公开代码：[Code](https://github.com/Arielogg/AgeCounterfactual-EX) （Repository paper citation）

证据：
- medical：Emergency triage is one of the most consequential decisions in healthcare delivery.
- algorithm：A fine-tuned acuity model undertriages the older counterpart in two of four conditions
- fairness：Separating undue reliance from legitimate clinical calibration further requires a strict directional criterion.
- groups：we construct four test groups of younger adults aged 18 to 40
- evaluation：the acuity model assigns a less urgent acuity to the older counterpart in SI/Self-harm and Psychosis/Agitation

[全文](https://arxiv.org/html/2612.16769v1)

## FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening.

人工已通过，等待可获取的原文全文。

## Evaluating Fairness and Generalizability of Large Language Models for Social Isolation Extraction From Electronic Health Records: Multisite Evaluation.

人工已通过，等待可获取的原文全文。

## Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction

人工已通过，等待可获取的原文全文。

## Advancing Equitable and Trustworthy AI in Breast Cancer Detection Through Interpretable Deep Learning

人工已通过，等待可获取的原文全文。

## Fair-LoRA: A Unified LoRA Framework for Fairness-Aware Medical Vision-Language Model Fine-Tuning

该工作不是公平性评测或对已训练模型的后处理，而是在冻结骨干的同时训练LoRA适配器，并在训练目标中引入动态组重加权、基于可微软准确率的组间差距正则化及二者混合策略，因此主贡献属于训练中干预。证据仅来自两项公开影像数据集和单一InternVL2.5-8B基础模型，少数群体样本量较小，结论的跨疾病、跨模态和跨敏感属性泛化仍有限。

初筛理由：摘要明确涉及医学诊断任务（青光眼、心脏扩大检测）、被评估的算法（LoRA微调的视觉-语言模型）、显式算法公平性问题（子组准确率差距）、定义的敏感属性分组（族裔、种族）以及实证实验结果，五项标准均有直接证据。属于面向医学任务的原创性预处理/训练阶段公平性缓解方法贡献。

精读判断：原创方法学研究：提出统一的LoRA公平微调框架及三种目标，并在两个医学影像任务上以四个亚组公平指标进行实证评估，直接针对算法公平问题，符合五项标准。

公开代码：在所读证据中未核实到公开实现

证据：
- medical：glaucoma detection across ethnicity groups and cardiomegaly detection across race groups
- algorithm：we keep the backbone frozen and optimize lightweight LoRA adapters
- fairness：Fair-LoRA reduces subgroup accuracy gaps while updating less than 0.5% of model parameters
- groups：using ethnicity as the sensitive attribute
- evaluation：We report overall accuracy (Acc) and four group-based fairness metrics

[全文](https://arxiv.org/html/2612.29898v1)

## Evaluating four consumer artificial intelligence chatbots on smartphone dermatology images: diagnostic accuracy, the contribution of clinical context, and skin-tone equity

人工已通过，等待可获取的原文全文。

## Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit

人工已通过，等待可获取的原文全文。

## Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility

该研究是横断面的数据一致性评估，比较自报与电子健康记录中的吸烟包年数在肺癌筛查资格阈值上的一致性，并按种族、年龄和性别等亚组分析公平性差异；研究未训练、修改或后处理模型，也未实施并验证缓解干预，仅在讨论中建议未来评估混合工作流。因此主贡献属于公平性评估，而非预处理、处理中或后处理。证据来自预印本且未包含干预试验结果，不能归类为缓解方法。

初筛理由：摘要明确评估肺癌筛查包年资格算法在不同数据源间的一致性，并按种族等亚组报告一致性和不一致资格风险，属于针对具体临床任务的算法公平性审计；五条标准均有摘要原文支持。

精读判断：该文是面向肺癌筛查资格判定算法（≥20包年阈值）的原创任务特异性公平性审计：明确定义种族/年龄/性别亚组，实证量化一致性指标及种族差异的校正比值比，并区分“数据可用性”与“数据采集一致性”两种偏差机制，属可纳入的评估类研究。

公开代码：在所读证据中未核实到公开实现

证据：
- medical：adults assessed for lung cancer screening (LCS) eligibility, and whether concordance varied by subgroup
- algorithm：evaluating concordance between structured self-report and documented EHR data is important for assessing the validity of EHR-derived eligibility classification
- fairness：discordance was greater among Black participants, indicating a concordance disparity distinct from previous eligibility-criterion disparities
- groups：Subgroups included age, gender, and race.
- evaluation：Concordance was assessed using Spearman correlation, Bland–Altman, Cohen's kappa, and McNemar's test at the 20 pack-year threshold

[全文](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1.full.pdf)

## Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality

人工已通过，等待可获取的原文全文。

## Fairness of Deep Learning Models Across Breast Density Groups in Mammography

本文主贡献是对五种骨干网络在不同乳腺密度分组上的系统公平性评测与差距量化，属于基准测试和来源探查，而非预处理、训练中或后处理缓解方法。文中虽提出未来可探索密度感知训练和公平性约束优化，但未实施或验证任何干预，因此方法类别确定为 Fairness Evaluation，且不能据此推断缓解效果。

初筛理由：摘要明确给出乳腺钼靶深度学习诊断任务、五种被评估架构、max-min亚组公平性度量、BI-RADS A-D与二元密度分组定义，以及跨两个公开数据集的实证评估，五项标准均有直接证据，属于原始公平性评估研究。

精读判断：全文报告了乳腺X线摄影癌症诊断任务、五种深度学习模型、明确的密度亚组及max–min公平性指标，并给出跨数据集实证结果，符合五项纳入标准。

公开代码：在所读证据中未核实到公开实现

证据：
- medical：strong performance in mammography-based breast cancer diagnosis
- algorithm：we systematically evaluate the performance of five widely used backbone architectures
- fairness：we assess both overall performance and a max–min disparity metric to quantify subgroup-level fairness
- groups：across the four standard BI-RADS breast density categories (A–D)
- evaluation：Model performance was assessed using four standard classification metrics

[全文](https://arxiv.org/html/2612.26175v1)

## Skin Disease Prediction and Classification using Deep Learning: A Comparative Study of Four Convolutional Neural Networks and a Hybrid Image–Metadata Model on the HAM10000 Dataset

人工已通过，等待可获取的原文全文。

## Reproducing Bias? A Systematic Review and Meta-Analysis of Race and Ethnicity Reporting and Representation in AI-Based Prediction of Maternal Mortality.

人工已通过，等待可获取的原文全文。

## Analyzing fairness of an X-ray image classification model.

人工已通过，等待可获取的原文全文。

## Signal or Spurious? The Diagnostic Trade-off of Debiasing Medical Vision Foundation Models

主要贡献是提出并验证一种审计冻结医学视觉基础模型的匹配擦除检验，结合基准评测与机制诊断来判断擦除成本来自人口学捷径还是疾病与年龄的共享信号，属于公平性评估而非修改数据、训练目标或预测后处理的缓解方法；文中的概念擦除和微调只是被审计的干预对象。证据来自摘要与正文方法、结果节选，且所给文本未说明作者自己的公开代码仓库，因此不列代码链接。

初筛理由：摘要明确给出医学影像（眼底照片、胸片）基础模型上的算法公平干预（擦除年龄/性别特征），提出新的公平性测量/评估检验，定义年龄与性别分组并报告实证AUC结果，五项标准均有直接证据。

精读判断：原创方法学研究：提出年龄/性别匹配加置换零假设的擦除检验，在视网膜和胸片基础模型上实证区分人口学捷径与疾病-年龄重叠，符合五项纳入标准。

公开代码：在所读证据中未核实到公开实现

证据：
- medical：Foundation models for retinal photographs and chest radiographs detect disease from frozen features
- algorithm：an audit of six foundation models in 12 settings
- fairness：Removing age and sex from a medical foundation model’s features is a standard fairness intervention
- groups：it pairs diseased and healthy patients of the same age and sex
- evaluation：Across six foundation models on retinal photographs and chest radiographs, erasure costs up to 0.09 AUC

[全文](https://arxiv.org/html/2612.41059v1)

# 2026-11-30 人工通过后的全文核查

人工通过 21 篇。新增目录 18 篇，保留待办 3 篇。

已收录编号：01, 04, 05, 06, 08, 09, 10, 12, 13, 14, 15, 16, 20, 22, 23, 29, 30, 33。

待办编号：03, 07, 19。

## 01 · Reliable Skin-Tone Fairness in Dermatology AI: From Lesion-Level Leakage to Tone-Adaptive Learning

主要干预是修改训练图像并采用风险感知过采样增强，属于 Pre-processing；病灶分组泄漏审计和无泄漏评估协议是重要的评估方法学贡献，但不改变主类别。证据仅来自所给摘要与正文摘录，PAD-UFES-20 深肤色测试样本量小且报告未达到个体显著性，HAM10000 的肤色代理也未经验证，因此结果应视为方向性证据而非已确立的临床获益。

初筛理由：摘要明确给出皮肤科AI、肤色分组、病灶级公平评估与预处理干预及定量结果，五项标准均有证据，建议纳入全文复核。

精读判断：全文明确报告皮肤病变分类任务、深度学习模型、肤色分组、EOG等公平性指标及三数据集实证评估，并提出预处理缓解与病灶级泄漏评估方法，五项标准均有证据。

公开代码：在所读证据中未核实到公开实现

[全文](https://assets-eu.researchsquare.com/files/rs-11239538/v1/v1_covered.pdf)

## 03 · Design-based fairness monitoring for healthcare prediction with complex survey data.

人工已通过，等待可获取的原文全文。

## 04 · FSD-Net: A Unified Skin-Tone-Aware Framework for Fair Skin Lesion Segmentation and Classification

主贡献是在分割网络瓶颈处用连续 ITA 分数经 FiLM 调制高层特征表示，属于改变学习表示的 In-processing；虽然也用了 CLAHE、采样/增强和 TTA 等预处理或后处理环节，但证据显示 FiLM 是核心消融干预，因此按主导干预分类。证据仅来自预印本正文，暗色肤色测试样本仅 135 例且未提供公开代码，故外部可复现性和临床泛化仍有限。

初筛理由：摘要明确给出皮肤病变分割/分类任务、ViT/Swin深度学习模型、Fitzpatrick肤色分层、Equalized Opportunity差距及多数据集/消融/统计检验，五项标准均有直接证据。

精读判断：全文提出并实证评估面向皮肤镜分割与分类的肤色公平框架，定义了ITA肤色分层，报告分组Dice/EO差距及统计检验，符合算法公平方法学与评估纳入标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://assets-eu.researchsquare.com/files/rs-11319017/v1/v1_covered.pdf)

## 05 · MelanoFusion: An Explainable and Uncertainty-Aware Hybrid CNN–Transformer Framework for Dermoscopic Melanoma Detection

归类为Fairness Evaluation，因为作者把主要贡献表述为在统一框架下对六种模型进行多维评估，包括判别、校准、不确定性、可解释性、亚组行为、外部测试和消融，并明确称其为评估缺口而非模型优越性。公平性正则因缺少经验证的保护组标签在主训练中未激活，亚组分析仅限年龄和性别，无法支持肤色公平性或任何已演示的缓解干预，因此不归为Pre-processing、In-processing或Post-processing。

初筛理由：摘要明确为黑色素瘤皮肤镜检测AI框架，包含公平性表征学习与年龄/性别亚组敏感性分析，并报告多数据集实证评估，满足五项纳入标准。

精读判断：全文为原创方法/评估研究，明确报告年龄与性别亚组敏感度及卡方检验，并讨论公平正则未启用；满足医学任务、算法、公平差异、亚组定义和实证评估五项标准，故建议纳入。

公开代码：在所读证据中未核实到公开实现

[全文](https://assets-eu.researchsquare.com/files/rs-11208377/v1/v1_covered.pdf)

## 06 · FairPneum: Improving Fairness in Pneumonia Diagnosis and Lesion Segmentation

主要干预发生在训练阶段：在编码器各阶段后插入对抗式嵌入解耦与反事实重纠缠模块，改变学习到的表示和训练过程，因此归为 In-processing。论文同时提出 LPE 和 GPE 公平性指标，但这是评估贡献而非主要缓解阶段；证据未显示其修改原始训练数据或仅对已训练模型预测做后处理。分类依据来自论文对训练流程的描述，未检查代码或复现实验，因此不对实现细节作额外断言。

初筛理由：摘要明确给出肺炎诊断/分割任务、FairPneum算法、公平性目标、敏感属性维度及在两个数据集上的实证评估，符合五条筛查标准；具体属性类别待全文确认。

精读判断：原文明确研究肺炎诊断与分割中的算法公平性，定义年龄、性别、地区、亚型分组，并实现FairPneum及LPE/GPE在胸片和CT数据上的实证评估，满足五项标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/0602_paper.pdf)

## 07 · A Multi-Model Framework for Explainable Sepsis Mortality Prediction With Dynamic Fairness and Drift Analysis.

人工已通过，等待可获取的原文全文。

## 08 · AEGIS: Anatomy-Embedded Group-Invariant Segmentation for Fair Medical Foundation Models

归类为 In-processing：AEGIS 在 PEFT 微调过程中加入属性条件特征对齐损失和历史感知动态加权损失，直接改变训练目标与学习到的表示，而不是修改训练数据或仅对已训练模型做后处理。该判断依据所给论文的方法与实验部分，未进行外部复核，结果仅限文中报告。

初筛理由：摘要明确涉及HNSCC分割、SAM类基础模型适配、亚组差异与群体公平、性别/部位属性及多中心与OOD实验，五项纳入标准均有直接证据。

精读判断：方法论文提出并实证评估PEFT阶段的公平性干预；在HNSCC及两个OOD基准上按性别、年龄、站点计算Dice与EA Gap，满足五项证据标准。

公开代码：[Code](https://github.com/lettuce09/AEGIS) （Article availability statement）

[全文](https://papers.miccai.org/miccai-2026/paper/0597_paper.pdf)

## 09 · FairGE: Gated Expert Routing for Intersectional Fairness in Medical Foundation Models

归类为 In-processing，因为主要贡献是在医学基础模型视觉编码器后部加入可训练的 MA-dMoE 适配器，并通过多属性对抗分类器与梯度反转改变最终表征和训练目标，而不是仅修改已训练模型的预测。论文在 HAM10000 和 Harvard-FairVLMed 上报告了实验结果，但当前记录仅覆盖摘要、方法和结果表，缺少独立外部验证与完整实现细节，结论受此证据范围限制。

初筛理由：摘要明确针对医学基础模型的交叉子群公平性，提出训练期缓解方法并在两个医学基准上实证评估，五项标准均有直接证据；但结论仍需全文复核。

精读判断：原创方法论文，针对医学基础模型的交集公平性，提出多属性门控MoE与对抗净化，并在两个医学影像基准上定量评估AUC差距等指标，符合纳入标准。

公开代码：[Code](https://github.com/yuchenshao749/FairGE) （Article availability statement）

[全文](https://papers.miccai.org/miccai-2026/paper/2301_paper.pdf)

## 10 · Controllable Generation of Diverse Dermatological Imagery for Fair and Efficient Malignancy Classification

归为 Pre-processing：文章的主要干预是用扩散模型合成健康、病灶映射和语义皮肤图像，扩充不平衡或稀缺的训练数据，再训练恶性分类器；摘要和方法显示这些合成图作为训练数据使用，而非改变训练目标或仅对已训练模型输出做后处理。证据为摘要、方法及结果节选，未见独立复现或完整审稿材料，因此分类基于作者对皮肤影像生成式数据增强流程和评估的描述。

初筛理由：摘要明确给出皮肤恶性肿瘤分类、生成式算法、肤色公平性、肤色分组及 DDI/F17k 实证评估，五项标准均有证据，故建议纳入。

精读判断：五项证据齐备：皮肤恶性病变分类任务；评估PatchAlign分类器；明确定义并报告肤色公平性指标；按浅、中、深肤色分组；在留出真实DDI与F17k上做实证评测。合成数据属预处理干预。

公开代码：[Code](https://github.com/hectorcarrion/ControllableGenDDI) （Repository paper citation）

[全文](https://papers.miccai.org/miccai-2026/paper/1473_paper.pdf)

## 12 · CIPHER: Causal Intervention Pathways for Healthcare Equity and Robustness

归类为 Pre-processing：CIPHER 的主要干预是在下游诊断模型训练前，通过扩散模型生成和编辑反事实医学图像以重塑敏感属性与疾病分布，属于修改训练数据或数据增强的策略；文中虽也包含因果分析与公平性评估，但主导贡献是数据层面的干预。可用证据为论文正文摘录，未提供独立复现或外部验证细节，因此结论应限于作者报告的结果。

初筛理由：摘要明确以医学诊断深度学习为对象，针对race/sex等敏感子组差异，提出扩散生成反事实数据增强方法，并在胸片和皮肤镜基准上实证降低最差组差异35.8%，五项标准均有直接证据。

精读判断：全文报告明确临床影像任务、扩散生成算法、四条因果偏差路径、年龄/种族/性别/肤色分组及定量最差组差距评估，属原创方法学贡献。

公开代码：[Code](https://github.com/fdu-farm/CIPHER) （Article availability statement）

[全文](https://papers.miccai.org/miccai-2026/paper/2601_paper.pdf)

## 13 · Robust Mitigation of Age-Dependent Confounding Effects via Sample-Difficulty Decorrelation

分类为 In-processing：论文的主要干预是在训练目标中加入可微的、按标签条件化的年龄–难度斜率惩罚，并用 Age Coverage Score 按小批量年龄方差调节该惩罚，属于改变训练目标与优化过程。它不是以重采样或数据增强为主，也不是在已训练模型上做后处理。证据来自所给摘要、方法和结果，能看到两个放射学数据集上的报告结果，但未提供作者自有代码链接，因此无法从记录核验实现或独立复现。

初筛理由：摘要明确涉及医学影像分类、年龄相关性能差异、训练期去相关方法及两套数据集的实证评估，五项标准均有直接证据。

精读判断：满足五项标准：有胸片放射学任务、DenseNet模型、明确的年龄相关TPR/FPR公平性问题、连续年龄及年龄分组，以及基于∆Sep10和AUC的实证评估；属原始方法学贡献。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/2145_paper.pdf)

## 14 · Fair Curriculum Learning for Concept Bottleneck Models in Dermatology

主贡献是在训练过程中按四阶段课程协调采样、公平损失与对抗去偏，直接改变优化目标和学习表示，因此归为 In-processing，并非仅调整已训练模型或预测阈值。证据仅来自单一皮肤科影像数据集 SkinCon 的受控实验，缺乏外部验证和临床评估，且作者未与 GroupDRO、LAFTR、CFair 等专用公平基线比较，故结论范围有限。

初筛理由：摘要明确给出皮肤科CBM的肤色组间差异、训练中公平干预及SkinCon分组量化结果，五项证据齐全，建议纳入。

精读判断：全文为原创方法学论文：在皮肤科SkinCon上以Fitzpatrick肤色类型定义分组，训练中引入公平约束与对抗去偏，并以100次重复运行的组间指标与配对检验评估，满足五项纳入标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/3379_paper.pdf)

## 15 · Group-Conditioned Representation Modulation for Fair Skin Disease Diagnosis

主要贡献是在预训练骨干上先基于冻结模型估计各群体通道效用，再以组条件二值掩码在微调时同时屏蔽前向激活和反向梯度，从而改变共享表征与优化过程，符合 In-processing 对学习表征或优化过程的干预定义；它不是仅修改预测或仅调整训练数据。证据仅覆盖摘要、方法和实验片段，且代码仅写作“link”而未给出可核验的公开 GitHub URL，因此无法列出代码仓库。

初筛理由：摘要同时给出皮肤病诊断任务、模型性能差异、群体条件公平干预和实证结果，五项纳入标准均有直接证据，建议进入全文复核。

精读判断：全文提出并实证评估GIM，在共享骨干上按群体通道效用掩码并微调，以EOpp/EOdds/FATE评估肤色与性别差异，属于医学算法公平性的原创方法。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/1968_paper.pdf)

## 16 · Fairness Beyond Demographics: Optimizing Performance Across Appearance-Based Hidden Cohorts in Medical Imaging

该文主要贡献是在训练阶段利用图像嵌入聚类得到隐藏队列，并把队列身份作为敏感属性加入公平性损失进行优化，因此归为 In-processing。聚类仅用于构造训练时的伪敏感分组，并非只对数据做预处理；也没有证据表明其核心是对已训练模型或预测做后处理。证据来自摘要和所附方法/实验片段，未提供独立代码仓库链接，具体实现细节与完整结果仍需原文核验。

初筛理由：摘要明确针对医学影像模型，提出LHCF训练范式并以图像外观聚类发现隐藏队列、优化公平性，且在HIDFairBench上评估单/多人口属性，五项标准均有明确证据；具体任务与实验细节待全文确认。

精读判断：全文提出新的医学影像公平训练方法与基准，并在皮肤镜、乳腺X线等数据上对人口学及隐藏队列进行实证公平评测，满足五项纳入标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/4959_paper.pdf)

## 19 · Implications of Image-Level Duplication in Public Glaucoma Datasets.

人工已通过，等待可获取的原文全文。

## 20 · Predicting Depression Risk Using Machine Learning Among Students

按Xu等2024的系统综述分类，本文主要贡献是在最佳模型XGBoost上按性别亚组比较预测表现以评估潜在不平等，属于公平性评估中的测量与基准分析。性别重加权只是探索性预处理检验，结果显示性能几乎不变，不能作为主要缓解方法；SHAP和LIME属于事后解释。证据仅覆盖所给方法与结果摘录，无法核验完整论文、代码仓库或外部有效性。

初筛理由：摘要明确给出医学任务（学生抑郁风险预测）、被评估的机器学习模型、显式公平性问题（事后性别公平性评估）、分组属性（男/女学生）以及已实施的实证测量（跨组性能差异），属于任务特定的公平性审计且为阴性或无差异结果，符合入选条件。

精读判断：原文明确建立学生抑郁风险预测模型，并实施性别亚组公平性评估和重加权实验，报告了亚组指标与负性结果，属于任务特异的算法公平审计。

公开代码：在所读证据中未核实到公开实现

[全文](https://www.preprints.org/manuscript/202611.0844)

## 22 · ECG foundation models share an age-related performance disparity that originates in the data, not the models

该研究的主贡献是对四类ECG基础模型进行年龄、性别和种族的亚组公平性测评，并用嵌入几何、未训练副本和经典模型进行来源追踪与机制探查；虽然也测试了LoRA、重加权等干预，但结论强调这些干预不能消除差距，因此按Xu等2024系统综述归为Fairness Evaluation。证据来自medRxiv预印本的摘要、方法和结果叙述，文章明确标注未经同行评审，且代码仓库声明将在发表时公开，因此这里只归纳其报告的设计与发现，不能把预印本结果视为已确立的临床结论。

初筛理由：摘要明确报告临床ECG任务、四种基础模型、年龄/性别/种族分层评估及大规模外部验证，并测试多种缓解方法与对照，符合五项纳入标准；属原创任务特异性公平性评估而非综述。

精读判断：全文报告了明确的临床ECG任务、四种基础模型、年龄/性别/种族分层、外部验证及多种干预和对照，属于原创的算法公平性评估与偏差机制研究，满足五项纳入标准。

公开代码：在所读证据中未核实到公开实现

[全文](https://www.medrxiv.org/content/10.64898/2026.10.30.26366943v1.full.pdf)

## 23 · A Benchmark Protocol and Fairness Analysis Towards Open-Set EEG Seizure Type Classification

该文主要贡献是提出首个面向 EEG 癫痫发作类型分类的开放集基准协议并进行公平性分析，属于基准与测量类公平性评估。虽然作者对 EEG 基础模型做参数高效微调并比较七种 post-hoc 开放集评分器，但这些评分器是既有方法的评估基线，文章未提出新的预处理、训练目标或已训练模型修改的缓解方法，因此不归为 Pre-processing、In-processing 或 Post-processing。证据覆盖摘要、方法和结果，但结果仅基于 TUSZ 一个队列、三个种子和窗口级指标，作者也承认受试者新颖性混杂、稀有类样本少，故结论有限。

初筛理由：摘要明确给出临床任务（EEG癫痫类型分类）、被评估算法（EEG基础模型加七种开放集评分器）、显式公平性问题（逐受试者拒绝率不均、GHOST未显著改善逐受试者公平性）、分组定义（按受试者）及实证测量（AUROC、跨种子差异、Wilcoxon检验），五项标准均有据可查，属于带公平性审计的基准评估。

精读判断：该文是TUSZ开放集癫痫分类的原创基准与公平性评估，定义受试者层面拒绝率差异并做统计检验，报告阴性结果；符合五条纳入标准。

公开代码：[Code](https://github.com/Targolb/openset-seizure-tusz) （Repository paper citation）

[全文](https://arxiv.org/html/2611.27783v1)

## 29 · Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias

该文的主要贡献是构建并实施 OphFM-bench 全国尺度基准，对基础模型进行筛查效率、跨地域泛化和年龄、性别、城乡公平性评测。文章未提出新的数据预处理、训练目标或表示优化、或对已训练模型的修改方法，因此主方法归为 Fairness Evaluation。现有证据为标题、摘要和正文节选，结果与实验细节仍需以完整论文核验，且未提供自有代码链接。

初筛理由：摘要明确给出多视网膜病变筛查任务、基础模型评估、年龄/性别/居住地公平性维度及全国基准实证评估，符合五项纳入标准；但具体亚组结果需全文确认。

精读判断：全文提出OphFM-bench，在全国眼底彩照队列上系统评估基础模型的筛查性能、地理泛化及年龄/性别/城乡公平性，并报告AUC差异与EOpp等指标，符合原创任务级公平性基准。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/4580_paper.pdf)

## 30 · Demographic Encoding is Not Exposure: Fairness and Privacy in Chest X-ray Foundation Models

归类为公平性评估：主要贡献是对同一批冻结嵌入模型进行人口统计学编码、诊断公平性差距和成员推断漏洞的联合审计，并使用等价性检验与 LEACE 作为分析性干预来检验三者关系，而非提出主要训练阶段缓解方法；LEACE 擦除虽改变年龄相关欠诊断差距，但文章明确称其为分析性干预而非可部署缓解，且结果限于冻结嵌入上的小型头部、两个公开胸片数据集，不能外推到端到端微调或其他影像模态。

初筛理由：摘要明确给出胸片诊断任务、基础模型与分类头、人口学编码及年龄相关诊断公平性差距、年龄亚组和统计性实证评估，五项标准均有直接证据。

精读判断：全文为胸片基础模型的原始联合审计，明确测量人口学编码、诊断公平差距与成员推断脆弱性，实施LEACE干预并在两个数据集上完成实证评估，五项证据标准均满足。

公开代码：[Code](https://github.com/SAMZ2610/privacy_bias_fairness) （Article availability statement）

[全文](https://arxiv.org/html/2611.31014v1)

## 33 · Are Foundational Models Less Biased Than Specialized Models? An Ultrasound Study

归类为 Fairness Evaluation，因为论文的核心贡献是在两个产前超声任务上对 SSL 基础模型与经典监督基线进行受控的亚组公平性测量与偏差画像比较，而非提出新的去偏训练方法；预训练数据策略比较属于分析性干预，未作为主要缓解方法。可用证据为提供的摘要、方法和结果摘录，未给出作者自有代码仓库，故 code_urls 为空；也无法从现有记录确认外部验证或临床收益。

初筛理由：摘要明确报告产前超声任务、基础模型与监督模型对比、临床/采集亚组偏差画像及实证评估，符合五项纳入标准；属于原创任务特异性公平性评估。

精读判断：全文提供明确的产前超声临床任务、基础模型与CS模型对照、亚组偏差指标与实证结果；含55/38亚组及预训练策略比较，满足五项证据标准，故建议纳入。

公开代码：在所读证据中未核实到公开实现

[全文](https://papers.miccai.org/miccai-2026/paper/4565_paper.pdf)

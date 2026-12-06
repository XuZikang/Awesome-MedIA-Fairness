# 医疗算法公平性文献摘要 · 2026-12-05

机器整理的候选与收录建议；未代表人工审核或实验复现。

候选库：563 篇；当日发现、更新或完成分析：171 篇。

已有有效中文分析：423 篇；待分析或缺少摘要证据：140 篇。

## 检索覆盖

- arxiv / 查询 4d95054412d0：1 条；完整
- arxiv / 查询 1d928560eb85：2 条；完整
- arxiv / 查询 1bb76ffa3406：2 条；完整
- arxiv / 查询 ab649b821460：4 条；完整
- arxiv / 查询 889f8ece294d：3 条；完整
- europepmc / 查询 d71eee65c043：0 条；完整
- europepmc / 查询 0013545bb3c4：2 条；完整
- europepmc / 查询 c227ae0068a5：0 条；完整
- europepmc / 查询 98f731ea147a：0 条；完整
- europepmc / 查询 f392a780813e：31 条；完整
- europepmc / 查询 4fbe2719fd72：18 条；完整
- pubmed / 查询 6d3220d57721：5 条；完整
- pubmed / 查询 a53b390db83d：8 条；完整
- pubmed / 查询 76fa0a7789bf：3 条；完整
- pubmed / 查询 4e705cd230bc：0 条；完整
- pubmed / 查询 12b1793035a0：125 条；完整
- pubmed / 查询 77caa6b8d3e4：44 条；完整
- medrxiv / 查询 027a22a01175：30 条；完整
- conference / 查询 18b18ca38cd4：0 条；完整
- conference / 查询 a2e11e536501：5 条；完整
- conference / 查询 693f34183ea2：4 条；完整

## 当日候选

### [Shortcut or Overlap? Separating Demographic Reliance from Genuine Biology in Medical Vision Foundation Models](https://arxiv.org/abs/2611.38022)

- 标识：`p-1605fb75b17fe1d8c75b`；发表：2026-11-24；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

提出一种区分医学影像基础模型依赖年龄/性别捷径与真实生物学的检验：按年龄和性别匹配患病与健康者，并用随机重分配人口学特征作对照；在视网膜照片和胸片上评估六个基础模型，发现匹配后多数AUC代价低于0.005，部分数据集仍有残差，且微调可能加深捷径。

限制：仅摘要筛查；摘要未给出完整模型清单、数据集细节、置信区间或代码/数据链接，0.005 AUC阈值的稳健性需全文核实。

判断：摘要明确提出人口学捷径公平问题，定义年龄/性别匹配组，提出并实证检验区分捷径与生物学的测试，在六个医学影像基础模型上报告AUC结果，五项标准均有证据。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.38022)；模型：qoder-cn/dfmodel。

### [External Evaluation Reveals Reduced Performance of the PathFX Survival Model in 1018 Patients With Extremity Metastases.](https://pubmed.ncbi.nlm.nih.gov/42171494/)

- 标识：`p-35131566396e8530a869`；发表：2026-05-22；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

该研究在外部队列中评估PathFX生存预测模型对长骨转移患者1至24个月生存的预测性能，并按社会人口学、临床和时间亚组比较AUC、校准、Brier评分及决策曲线，发现女性判别较好、非白人患者表现较差且校准斜率更平，提示模型存在亚组性能差异并需重新校准或重建。

限制：仅基于摘要；未提供各亚组样本量、完整亚组校准指标及置信区间细节，也未报告代码或数据链接。单中心外部队列和回顾性设计限制对公平性结论的全面核实。

判断：摘要明确报告对PathFX生存预测模型进行外部评估，并按种族 ethnicity、性别等预设亚组比较判别、校准和误差分布，符合医学任务、算法评估、公平性问题和经验测量五项标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42171494/)；模型：qoder-cn/dfmodel。

### [AI-Driven Real-Time Hyperlactatemia Prediction in ICU: A Multi-Cohort International Retrospective Study with External Validation.](https://pubmed.ncbi.nlm.nih.gov/42008773/)

- 标识：`p-42f3e47391c0e6863d4a`；发表：2026-04-08；发现：2026-12-05
- 主题：EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

该研究基于AmsterdamUMCdb与MIMIC-III开发并外部验证（eICU、HiRID）两个XGBoost模型，用常规生命体征和化验数据对ICU成人患者做6小时与12小时高乳酸血症（乳酸&gt;2 mmol/L）的逐小时实时预测，报告了判别力、校准与决策曲线效用，AUROC在0.76-0.87之间。摘要仅将“亚组公平性”列为评估维度，未给出任何亚组定义、敏感属性、公平性指标或结果。

限制：仅有摘要，未见亚组类别、敏感属性、公平性度量或分层结果；无法判断全文是否含实质公平性分析。也未报告队列构成、样本筛选偏倚及模型代码/数据可用性。

判断：属ICU高乳酸血症预测模型的多队列开发与外部验证，主线是判别力、校准和临床效用；摘要只在评估清单中提到“subgroup fairness”，未界定任何分组或敏感属性，也未报告分层指标或偏倚机制，属附带提及，不满足分组与公平性实证测量两项证据。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42008773/)；模型：qoder-cn/dfmodel。

### [Sex-specific clinical history improves disease prediction while revealing context-dependent effects on fairness in multimorbid populations.](https://pubmed.ncbi.nlm.nih.gov/42800405/)

- 标识：`p-496389542d1f90ac8172`；发表：2026-09-18；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

基于PLCO队列约15.5万人，比较共享预测因子+生物性别模型与加入性别特异性临床史XGBoost模型，评估多病共存下的判别、校准、临床效用及两性公平性。结果显示预测性能提升不必然缩小性别差异，且效应随疾病表型和多病负担变化。

限制：仅依据摘要；未说明具体公平性指标、各组样本量与不确定性，也未提供代码或数据链接；无法确认全文是否包含更细的亚组分析或缓解干预。

判断：摘要明确给出医学预测任务、XGBoost算法、性别公平问题、女性/男性分组及判别/校准/效用/公平性的实证评估，并报告阴性/情境依赖的公平性发现，满足五项标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42800405/)；模型：qoder-cn/dfmodel。

### [Explainable and Trustworthy Machine Learning for Alzheimer’s Disease Detection: A Comprehensive Framework for Predictive Performance, Fairness, Robustness, and Computational Efficiency](https://europepmc.org/article/PPR/PPR1382064)

- 标识：`p-57649cd21e6b85783039`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文提出阿尔茨海默病检测的机器学习框架，用F-score选取19个临床、人口学和行为特征，比较9种基分类器与4种集成模型，LightGBM准确率达95.68%，并用SHAP和LIME解释；摘要仅笼统列出公平性指标，未定义受保护群体或报告亚组公平性结果。

限制：仅见摘要，无法核验全文是否包含亚组分析；摘要未给出敏感属性、公平性指标定义及具体结果，因此其公平性贡献不可确认。

判断：该文具备AD临床任务与多模型实证评估，但公平性仅作为标题和评估指标名称泛泛出现，缺少受保护群体/属性定义及亚组公平性结果，属偶发性提及，不满足五项证据要求，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1382064)；模型：qoder-cn/dfmodel。

### [Beyond Accuracy: Machine Learning Models for Predicting the Presence of Permanent Molar Caries in U.S. Children and Adolescents With Fairness Consideration.](https://pubmed.ncbi.nlm.nih.gov/42908670/)

- 标识：`p-5a78499ce24f7fe48dfb`；发表：2026-05-09；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、In-processing Mitigation
- 状态：建议纳入，待审核

基于NHANES 2011-2016数据，构建logistic回归、随机森林与XGBoost模型预测美国儿童及青少年恒磨牙龋齿，并按种族/族裔比较TPR与FPR的组间差距；采用指数梯度下降的均衡赔率约束进行在训练过程缓解，报告了缓解后差异缩小及模型性能权衡。

限制：仅见摘要：未提供代码或数据链接，未说明各族裔子组样本量与置信区间，缓解细节与交叉验证设计需查全文；数据仅来自美国NHANES调查，外部可推广性未验证。

判断：摘要明确给出临床任务（恒磨牙龋齿预测）、机器学习模型、种族/族裔公平性度量（TPR/FPR、均衡赔率违规）、组别定义及实证的缓解前后对比评估，五项标准均有直接证据。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42908670/)；模型：qoder-cn/dfmodel。

### [Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256)

- 标识：`p-5ca48dbd0d18fdc259a9`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

基于SEER前列腺腺癌队列，构建并验证多时间跨度竞争风险机器学习预后模型，比较四种机器学习算法与样条回归，并按种族/族裔评估校准；发现剔除种族变量虽不改变区分度，却使Black男性其他原因死亡风险被低估、Asian或Pacific Islander及Hispanic男性被高估。

限制：仅基于摘要筛选，无法核实全文方法细节、代码数据、外部验证与完整亚组结果；干预阶段和标签为初步判断，需全文复核。

判断：摘要明确报告前列腺癌死亡预测任务、XGBoost等机器学习模型、剔除种族变量的公平性/校准问题、Black/Asian或Pacific Islander/Hispanic分组，以及交叉验证和时间切分的实证评估，符合五项纳入证据。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1379256)；模型：qoder-cn/dfmodel。

### [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

- 标识：`p-69b61ef485d01d15abf2`；发表：2026-12-04；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

该研究基于UK Biobank（N=327,923）与All of Us（N=177,104），评估将多基因风险评分（PRS）纳入心血管疾病风险预测（QRISK3、PCE）时的算法公平性。研究按年龄、性别、族裔和地区剥夺程度分组，采用准确率平等、机会均等、条件使用准确率平等与治疗平等四项指标，比较PRS单独使用及作为中危人群风险增强因素的公平性表现，发现PRS未明显加剧差异。

限制：仅有摘要，未提供各亚组公平性指标的具体数值、阈值敏感性分析细节及代码或数据可用性信息；族裔间差异仅在极端阈值下被提及，机制解释有限，需全文核实。

判断：摘要明确显示：以心血管疾病风险预测为临床任务，评估PRS与QRISK3/PCE等算法工具，提出算法公平性度量问题，定义年龄、性别、族裔与地区剥夺等分组，并在两个队列中实施四项公平性指标的经验评估，五项标准均有明确证据。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)；模型：qoder-cn/dfmodel。

### [Conformal uncertainty quantification to evaluate predictive fairness of foundation AI model for skin lesion classes across patient demographics.](https://pubmed.ncbi.nlm.nih.gov/41458068/)

- 标识：`p-6b95c07b99b01631aede`；发表：2025-12-24；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

该研究用保形分析（conformal analysis）量化ViT基础模型（Google DermFoundation）在皮肤病变分类中对性别、年龄、族裔群体的预测不确定性，论证可将总体覆盖率保证与个体不确定性分数用作公平性评估指标，并对比训练期动态F1采样（类别不平衡缓解）对不确定性量化的影响。

限制：仅见摘要：未报告数据集名称与样本量、各群体样本数、具体保形分数与群体间差异数值；所提"bias mitigation"实为类别不平衡采样，而非群体公平性干预；无代码或数据链接信息。

判断：摘要明确给出医学任务（皮肤病变分类）、被评估的ViT基础模型、按性别/年龄/族裔考察的公平性评估问题、明确群体属性，以及在公开基准数据上开展的保形不确定性实证测量（含有无采样缓解的对比），五项标准均有直接证据。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41458068/)；模型：qoder-cn/dfmodel。

### [Normative Anatomical Modelling for Fair Glaucoma Diagnosis in Vision-Language Models](https://arxiv.org/abs/2612.05130)

- 标识：`p-71ab3a3377982c7f2da2`；发表：2026-12-03；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation
- 状态：建议纳入，待审核

该研究将青光眼诊断中的算法公平性问题重新表述为规范解剖建模：视盘大小在人群中系统性变化，若以单一群体平均规范训练视觉语言模型，大视盘中的生理性大杯常被误判为青光眼。作者提出Physio-MoE，从眼底图像推断视盘尺寸表型，并据此对冻结主干上的表型特异LoRA专家进行软门控，且推理时无需人口学标签。研究在三个队列、三种主干上，以AUC和人口学差异指标评估。

限制：仅有摘要，无法核实完整方法、统计检验及代码与数据可用性；公平性评估仍依赖亚组标签；外部验证仅限三个队列，泛化性与残余偏倚需阅读全文确认。

判断：摘要明确给出青光眼诊断任务、视觉语言模型算法、公平性指标（FPR差异、DPD、TPR差距）、Race×Gender×Age亚组以及近3万图像九种配置的实证评估，五项标准均有直接证据。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.05130)；模型：qoder-cn/dfmodel。

### [Instance level analysis of equitable learning via dissimilar variable grouping on healthcare datasets.](https://pubmed.ncbi.nlm.nih.gov/42804997/)

- 标识：`p-80260e7e3ebed5e8270f`；发表：2026-09-23；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、In-processing Mitigation
- 状态：待核验

提出SHIELD框架：用条件互信息对变量分组以削弱可能编码敏感属性的相关性，结合组特定自编码器与SHAP进行实例级归因；在三个临床数据集上评估六项公平性指标，公平性平均改善17.09%，预测性能下降6.18%，体现实例级公平与可解释性的权衡。

限制：仅依据摘要；未具体说明敏感属性或受保护群体、数据集类型与模型细节；公平性提升与性能下降的权衡仍需全文确认。

判断：摘要明确医疗数据集、算法框架、公平性指标和实证评估，但未给出具体敏感属性或群体定义，无法确认groups标准，故暂hold。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42804997/)；模型：qoder-cn/dfmodel。

### [FairEnc: A Fair vision-language model with fair vision and text encoders for glaucoma detection.](https://pubmed.ncbi.nlm.nih.gov/42735617/)

- 标识：`p-8a2e3c69f02146c3f550`；发表：2026-09-08；发现：2026-12-05
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出FairEnc，一种面向视觉-语言模型的公平预训练方法，用于青光眼检测。文本编码器借大模型生成改变敏感属性的合成临床描述，并以对比对齐学习人口统计不变表示；视觉编码器采用互信息正则化与多判别器对抗去偏的双层策略。在Harvard-FairVLMed上以DPD、DEOdds衡量差异，并在零样本与线性探针下评估，另在私有FairFundus上检验跨域跨模态泛化。

限制：仅见摘要：具体网络结构、各属性去偏强度的权衡、DPD与DEOdds数值及置信区间、私有数据集规模与人口构成均未报告；语言属性归入其他类别的依据不明；尚无法核实公平性提升与诊断性能下降之间的定量取舍。

判断：摘要明确给出医学任务（青光眼检测）、被评估算法（视觉-语言模型预训练）、公平性去偏问题（多敏感属性）、受保护群体（种族、性别、族裔、语言）以及在公开与私有数据集上的DPD/DEOdds实证测量，五项标准均有直接证据，属原创方法学贡献。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42735617/)；模型：qoder-cn/dfmodel。

### [Development and internal validation of a machine learning model for work-related sick leave in Brazilian workers with mental disorders.](https://pubmed.ncbi.nlm.nih.gov/42800406/)

- 标识：`p-8bc663d2562c0d93629c`；发表：2026-09-23；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究基于巴西SINAN工作相关精神障碍通报数据（21,601条），构建并内部验证弹性网、随机森林和XGBoost模型预测病假，随机森林为冠军模型；并评估性别、种族/民族、教育程度和地区的亚组公平性，发现黑人及中等教育人群AUC较低，提示需校准与公平审计。

限制：仅摘要；内部验证，无外部或前瞻性验证；未提供具体公平性缓解方法或校准细节；亚组差异的机制未阐明。

判断：摘要明确报道ML模型开发与内部验证，并按性别、种族、教育、地区进行亚组歧视度评估，发现黑人和中等教育人群AUC较低，满足五项证据标准，建议纳入。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42800406/)；模型：qoder-cn/dfmodel。

### [Reliability and relevance of multimodal generative ai for facial surgery indications: an expert panel study.](https://europepmc.org/article/MED/43130790)

- 标识：`p-b69af9630b24b73d5c71`；发表：2026-12-03；发现：2026-12-05
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

该研究评估定制GPT-4o（部分病例改用GPT-5）依据面部照片与简要临床摘要生成面部手术指征的可靠性、质量与安全性，由八位头颈专家对四十三例进行一百七十八次评分，并与真实手术指征比对；结果显示总体可靠性不足，安全性指标少见，亚组表现存在差异。

限制：仅有摘要。所谓亚组分析按疾病类型分层，而非按敏感属性；公平性仅作为安全性评分项之一被提及，缺少按人群分层的公平性度量或机制分析。

判断：研究属多模态生成模型用于面颊手术指征的可靠性与安全性评估，未提出明确的算法公平性问题，也未按敏感属性定义分组或开展公平性度量，属附带提及公平性，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43130790)；模型：qoder-cn/dfmodel。

### [Benchmarking electrocardiogram foundation and task-specific models for occlusive myocardial infarction detection and culprit vessel localisation](https://www.medrxiv.org/content/10.64898/2026.12.01.26368299v1)

- 标识：`p-d9adc80981ad597b6565`；发表：2026-12-02；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

该研究在17,958份心电图、17,016例冠脉造影患者上基准测试17个ECG基础模型和4个任务特定模型，用于闭塞性心肌梗死检测及罪犯血管定位，并报告年龄/性别亚组公平性差异：4个模型在≥65岁男性中判别力最低。属任务特定模型评估，公平性为次要分析。

限制：摘要仅提供一句公平性结果，未说明敏感属性定义、完整亚组指标、置信区间或缓解措施；也未见代码/数据链接，无法判断全文公平性分析深度。

判断：摘要明确包含临床任务、ECG基础/任务特定模型、公平性评估、≥65岁男性亚组及患者级交叉验证/留出测试，满足五项初筛证据；但公平性分析仅一句，需全文确认其深度。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.01.26368299v1)；模型：qoder-cn/dfmodel。

### [Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis](https://papers.miccai.org/miccai-2026/0352-Paper4867.html)

- 标识：`p-c04d10cbe8d546d4a78b`；发表：2026；发现：2026-11-28
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出 RESOLVE：面向重度抑郁症诊断的自监督多域脑连接组表征学习框架，融合相关性与相干性双图编码器、拓扑保持重建，并用最优传输对齐子群分布以学习人口学不变表征，在 REST-meta-MDD 上兼顾诊断性能与人口学偏差。

限制：仅见摘要：未说明具体敏感属性、子群划分方式与公平性指标，缺少定量结果、统计检验和代码以外的可复现细节，也未报告多站点泛化验证。

判断：摘要明确给出临床任务（MDD 诊断）、自监督图学习算法、人口学偏差与子群性能不一致的公平性问题、按子群分布对齐的分组设定，以及在 REST-meta-MDD 上的实证评估，五项标准均有据。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0352-Paper4867.html)；模型：qoder-cn/dfmodel。

### [SBERT-InterpEVAL: A Semantic Evaluation Framework for Large Language Models in Fine-Grained Mental Health Topic Classification](https://arxiv.org/abs/2611.36170)

- 标识：`p-039d5678aca738542e22`；发表：2026-11-26；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该摘要提出语义评估框架，将模型输出与主题标签映射到共享嵌入空间，以对RoBERTa（掩码）与Llama-2（因果）语言模型在心理健康细分主题分类上进行零样本等价比较，并对比通用与领域适配模型。结果显示领域适配的结论高度依赖评估策略。

限制：仅有摘要；未定义任何人群或敏感属性，也未报告分组的差异或偏倚指标。“fair/equitable”仅指跨模型架构的可比性，而非算法公平性，缺少可核验的公平性证据。

判断：属心理健康主题分类的语言模型评估研究，但公平性仅体现为“评估方法公平/架构间可比”，无敏感属性分组、亚组指标或偏倚测量，不满足分组与公平性判据，故排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.36170)；模型：qoder-cn/dfmodel。

### [Occlusion-aware Disparity Estimation via Depth Prior Embedded Cost Volume for Stereo Endoscopic Images](https://papers.miccai.org/miccai-2026/0721-Paper4567.html)

- 标识：`p-0b739880269111f3d0bf`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出DEDENet，用于立体腹腔镜图像的视差估计：先用仿射变换深度图生成初始视差先验（CDE模块），再通过深度先验嵌入代价体（DPCV）以交叉注意力迭代融合相关体，提升遮挡区域匹配鲁棒性，并在SCARED数据集上取得优于多种先进方法的结果。

限制：摘要仅涉及遮挡区域的几何匹配误差，未涉及任何人群、敏感属性或算法公平性问题；无亚组指标、偏倚机制或缓解措施证据，且未提供代码或数据链接信息。

判断：该文为立体内窥镜视差估计的精度方法研究，所谓“遮挡”指图像匹配失配区域，并非人群或敏感属性；摘要无公平性/差异性评估问题、无受保护群体定义，也无亚组测量，故不符合纳入标准。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0721-Paper4567.html)；模型：qoder-cn/dfmodel。

### [Classification of Parkinson's Disease Status From Sustained-Vowel Acoustic Features: A Participant-Level Machine Learning Benchmark](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2)

- 标识：`p-1522800ab1700f04cf16`；发表：2026-11-30；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

基于公开持续元音声学特征数据集（252名参与者）构建参与者级帕金森病分类基准，比较五种分类器，采用bootstrap置信区间、重复划分与SHAP稳定性评估，并检验性别混杂：声学特征可预测性别（AUROC 0.96），男性对照被误分类更多，去除性别相关特征均值后XGBoost AUROC降至76.5%。

限制：仅见摘要：单中心公开数据集，未报告代码或外部验证；公平性仅涉及性别单一属性，去除性别特征均值属诊断性消融而非完整缓解方案；模型间差异多在抽样不确定性内。

判断：摘要明确给出医学任务（语音帕金森病分类）、被评估的机器学习模型、性别混杂/偏倚的公平性测量问题、按性别分层的分组分析，以及实际执行的参与者级经验评估（bootstrap、重复划分、性别分层与特征归因稳定性），五项证据齐备，属任务特异的公平性审计基准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2)；模型：qoder-cn/dfmodel。

### [Evaluation of Outpatient Antibiotic Prescribing Patterns Using the 2023 WHO AWaRe Classification in a Tertiary Care Teaching Hospital in Sana'a, Yemen: A Cross-Sectional Study](https://www.medrxiv.org/content/10.64898/2026.12.02.26369545v1)

- 标识：`p-4a53eb04831bd4d79ada`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为回顾性横断面处方审计，利用WHO/INRUD指标和2023版AWaRe分类评估也门一家三级医院门诊抗生素处方模式，并按儿科与非儿科进行亚组比较，发现儿童接受Watch组广谱抗生素的几率约为成人的三倍。研究不涉及任何AI/ML算法或算法公平性评估。

限制：仅有摘要，无法看到全文方法与细节；研究属抗菌药物管理领域的处方模式审计，不含算法模型、编码或缓解方法，也无算法公平性定义与度量。

判断：研究比较儿科与非儿科患者的抗生素处方差异，属于临床用药管理与流行病学亚组分析，未评估任何AI/ML算法，也未提出算法公平性、偏倚机制或缓解措施，因此不满足算法与算法公平性两项核心标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.02.26369545v1)；模型：qoder-cn/dfmodel。

### [Model Capacity and the Limits of Reconstruction Metrics in ECG and sEMG Denoising](https://arxiv.org/abs/2611.37317)

- 标识：`p-4dd753c9ff0c141a2f82`；发表：2026-11-27；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在固定深度可分离卷积骨干与训练配方下，系统扫描ECG与sEMG去噪模型的参数量（392至15万余），结合条件扩散、噪声池与预算控制及七个临床队列的分层下游评估，考察重建指标能否预测下游效用，发现最优容量依赖任务与噪声条件。

限制：仅提供摘要，缺少全文的方法细节与代码/数据信息。全文未涉及任何算法公平性、亚组差异或敏感属性的分析，队列间差异仅作为泛化性而非公平性问题讨论。

判断：该文研究信号去噪的模型容量与重建指标-下游效用关系，属于性能与评测方法学，摘要中完全没有公平性、偏倚、亚组或敏感属性的问题设置与测量，不符合公平性纳入标准。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.37317)；模型：qoder-cn/dfmodel。

### [Ambient AI as a Tool for Returning Time to Care.](https://pubmed.ncbi.nlm.nih.gov/43049313/)

- 标识：`p-61deda8b123aff7de295`；发表：2026-10-23；发现：2026-12-05
- 主题：Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare
- 状态：相关，待核实是否纳入

报告某大型整合医疗系统门诊全面部署环境AI书写助手后的运营评估：283,028次就诊、5234名配置医师，记录时长与文书时间下降，患者体验无损害证据；并观察到高级实践护士/助理医师的文书减负约为医师的2.5倍，作者将其解读为「提升底线」式的劳动力公平含义。

限制：摘要仅提供部署前后运营指标与按岗位分层的收益差异，未定义公平性指标、未分析患者侧受保护亚组的模型表现差异，也无偏倚机制或缓解方法；分组基于岗位与使用量，结论可能受自选择与剂量效应影响。

判断：属医疗AI部署评估，含按临床岗位的收益差异分析并提及「劳动力公平」，但缺乏明确的算法公平问题、公平性度量或偏倚机制，且未评估患者受保护群体的差异；属于运营层面的公平邻近研究，而非算法公平方法学或审计，故不列入候选纳入。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43049313/)；模型：qoder-cn/dfmodel。

### [Causal Machine Learning Analysis of Empirical Relative Biological Effectiveness for Mandible Osteoradionecrosis in Head and Neck Cancer Radiation Therapy.](https://pubmed.ncbi.nlm.nih.gov/42624220/)

- 标识：`p-75364a5e7643e06ad56c`；发表：2026-08-20；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究采用倾向评分匹配与因果森林方法，比较质子治疗与VMAT在下颌骨放射性骨坏死中的剂量体积约束阈值，并推导经验相对生物效应值，属于因果推理与剂量学建模研究。

限制：摘要未涉及任何受保护人群分组、亚组性能差异、偏见机制或公平性缓解措施；协变量不平衡仅为统计混杂问题，不构成算法公平性分析。

判断：研究问题为质子治疗RBE的因果估计与剂量阈值推导，不含算法公平性/差异/编码/缓解或公平性测量问题，也无明确受保护属性分组，故不属于医疗算法公平性范畴。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42624220/)；模型：qoder-cn/dfmodel。

### [Patient-wise evaluation of sleep-disorder classifiers on the CAP Sleep Database: a benchmark, record-wise inflation, and recording-system and age confounds](https://arxiv.org/abs/2611.39604)

- 标识：`p-83662fe47b880b9eab76`；发表：2026-11-29；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

在CAP睡眠数据库上对睡眠障碍分类器进行患者级基准评测：改为患者级交叉验证后，四种已发表方法的平衡准确率从0.680-0.991骤降至0.177-0.415；并量化记录系统与年龄混杂被特征编码的程度（健康对照中识别记录系统的AUC由1.000降至0.852，未被消除）。

限制：仅依据摘要；论文以数据泄漏与混杂框架表述，未报告按记录系统或年龄分组的差异指标（如机会均等、亚组敏感度）；未提及代码或数据链接。阶段与属性需全文核实。

判断：摘要同时给出睡眠障碍临床分类任务、被评估的分类器及四种再实现方法、记录系统与年龄混杂被编码的测量、以及患者级交叉验证的实证对比结果，五项标准均有直接证据；属基准与偏倚机制类评测，非纯综述。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.39604)；模型：qoder-cn/dfmodel。

### [Dispatch disparities: Neighborhood segregation as a predictor of EMS triage discordance among critically injured trauma patients.](https://pubmed.ncbi.nlm.nih.gov/42246942/)

- 标识：`p-92083f46fbd685fad9b7`；发表：2026-06-05；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

利用2018—2022年全国EMS数据，分析3400余万危重创伤患者中社区种族/族裔居住隔离与调度分级同现场严重度不一致的关联；中高隔离社区的 under-triage 风险约高60%。

限制：仅为摘要，缺少调度算法具体规则、隔离指标阈值、个体种族/族裔数据与混杂因素细节；观察性关联不能证明因果，也未评估干预或缓解措施。

判断：摘要明确以创伤分诊为临床任务，评估EMS调度分级协议与现场严重度的一致性，并按社区种族/族裔隔离分层发现 under-triage 差异，使用多变量回归；属任务特定公平性审计。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42246942/)；模型：qoder-cn/dfmodel。

### [GUIDE: Guided Unbiased Image Diffusion for Endoscopy](https://arxiv.org/abs/2611.35317)

- 标识：`p-b33734f3c09db11237e6`；发表：2026-11-25；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 GUIDE，一种面向内窥镜影像的类别与图像条件扩散数据增强框架：先用不确定性选出难样本，再生成多样合成图，以缓解类别不平衡与样本稀缺。在结直肠息肉结肠镜 RGB 数据与胃癌病灶体模视触觉数据上，用三种分类器在低数据条件下验证，准确率最高提升 9.8%，F1 提升 0.086，并优于仅用真实数据、非生成式增强与仅类别引导的合成增强。

限制：仅基于摘要筛查。全文未提供任何按人群属性分组的性能比较、差异度量或公平性定义；类别不平衡与难样本稀缺属一般性能问题，不能等同于算法公平性证据。

判断：工作核心为扩散生成式数据增强以缓解类别不平衡和难例稀缺，摘要未提出算法公平性、偏倚或差异度量问题，也未定义受保护群体或亚组分析协议，虽在真实临床任务上做了实证评估，但缺少公平性维度，按规则判为离题。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.35317)；模型：qoder-cn/dfmodel。

### [Interpretable Probabilistic Medical Image Segmentation via Gaussian Process with Explicit Modelling of Annotation Bias and Variability](https://papers.miccai.org/miccai-2026/0506-Paper2379.html)

- 标识：`p-b856d6298dcd05b4e49b`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出基于随机变分高斯过程的logit空间概率分割框架，将预测分解为图像相关的参考logit分布与由偏倚和方差参数化的标注者特定扰动，从而显式建模多标注者之间的系统偏倚与变异，并在多标注者医学图像数据集上评估不确定性校准与分割精度。

限制：仅有摘要可查；文中的“偏倚”指标注者间/内的标注变异，未涉及任何敏感属性群体、公平性指标或差异评估；数据集与影像模态未说明，缺少对下游公平性影响的分析。

判断：该工作聚焦标注者偏倚与变异的不确定性建模与校准，虽属医学影像算法方法学研究，但未提出算法公平性/差异问题，未定义受保护群体或公平性度量，也未进行公平性评估，因此不符合纳入标准。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0506-Paper2379.html)；模型：qoder-cn/dfmodel。

### [Scalable frameworks for local evaluation of AI-enabled imaging devices using PACS-integrated large language models](https://www.medrxiv.org/content/10.64898/2026.11.25.26368956v1)

- 标识：`p-c7836e10749ff97a50e0`；发表：2026-11-26；发现：2026-11-28
- 主题：Clinical NLP and Foundation Models、Fairness Evaluation and Benchmarking
- 状态：相关，待核实是否纳入

提出基于PACS集成的LLM评判框架，用于本地自动评估AI影像设备：通过三层式系列筛选，以及用LLM从放射报告生成标签，评估两所医院4000例头颅CT上商业颅内出血检测设备与报告的一致性（PPA约87.7%，NPA约94.7%），并分析易出现设备与报告分歧的临床情形。

限制：摘要未按性别、种族、年龄等受保护属性开展公平性分析；所列亚组仅为近期颅内手术、高密度非出血病灶等临床情形，属于设备与报告不一致分析，而非算法公平性研究；且仅基于摘要，无法确认全文是否含人口学亚组评估。

判断：该文是医学影像AI设备的本地评估与监测方法学研究，包含LLM标签生成与一致性测量，属于相关主题；但摘要仅笼统提及人群差异，未提出明确的算法公平性问题，也未定义受保护属性或报告人口学亚组差异，不满足公平性标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.25.26368956v1)；模型：qoder-cn/dfmodel。

### [How Much Randomization Does Equity Monitoring Require? A Power Analysis of Control-Arm Evaluation for Deployed Clinical AI](https://europepmc.org/article/PPR/PPR1384401)

- 标识：`p-cb10426ca6657e724739`；发表：2026-12-03；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

该文以CLOT试验的对照臂为案例，对已部署临床预测模型的公平性监测开展功效分析，量化种族亚组间C统计量与校准差异的可检测性，并讨论监测面板、多重比较及多站点规模对公平性评估可行性的限制。

限制：仅基于摘要，未提供完整方法、模型细节、数据或代码；具体临床任务与模型类型未在摘要中明确，结论需全文核实。

判断：摘要明确报告针对已部署临床预测模型的公平性监测功效分析，包含种族亚组、C统计量与校准差异及基于CLOT对照臂的实证计算，满足五项标准；属原创方法学评估。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1384401)；模型：qoder-cn/dfmodel。

### [Adaptive Sequence Modeling for Progressive Emergency Medical Service Protocol Prediction Under Streaming Information](https://arxiv.org/abs/2611.38357)

- 标识：`p-db2b4c6d5198dd2d356a`；发表：2026-11-27；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

本文提出面向急诊医疗服务（EMS）的分阶段协议预测框架：PCFL 将协议排序划分为六个累积工作流阶段，STEP 通过交叉拟合对数池化与时序特征聚合融合各阶段及模态预测，SEP 用于与 LLM 在相同阶段可见性下对比，DPCS 依据验证召回与派遣条件准确率给出置信分层。在 2024 NEMSIS 82 个协议上刻画了随信息累积的准确率提升。

限制：摘要未涉及任何敏感属性、亚组划分或算法公平性度量；“fair comparisons”仅指与 LLM 的可比实验设置，非公平性分析。缺乏人口学分组、偏倚机制或缓解方法的证据，也无代码/数据链接说明。

判断：该工作属于分阶段临床预测与评测方法，摘要中的“公平比较”指实验可比性而非算法公平性；未定义受保护群体或亚组发现协议，也无差异度量或缓解实验。按规则，缺少算法公平性问题的研究不予纳入。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.38357)；模型：qoder-cn/dfmodel。

### [Covariate-Stratified Model for Cuffless Blood Pressure Estimation.](https://pubmed.ncbi.nlm.nih.gov/43123742/)

- 标识：`p-facd73c0ce5076a25bcc`；发表：2026-12-02；发现：2026-12-05
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究针对无袖带血压估计中单一全局模型的系统性亚组误差，提出按高血压病史硬分层训练子群模型，并以性别作比较。实验显示分层模型在准确性和推理效率上优于全局模型，亚组误差与偏倚分析表明其缓解了组间预测差异，且仅用PPG即可保持性能。

限制：仅见摘要，缺少各亚组样本量、具体公平性指标、置信区间及外部验证；性别仅作比较，未提供交叉亚组结果；分层依据为高血压病史这一临床协变量，尚需全文确认公平性定义与统计检验。

判断：摘要明确给出无袖带血压估计任务、分层学习算法、组间预测差异与偏倚分析、高血压病史和性别分组，以及实验评估，五项证据齐备；属原始方法学研究，故建议纳入。阶段与标签待全文确认。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43123742/)；模型：qoder-cn/dfmodel。

### [Open World MRI Reconstruction with Bias-Calibrated Adaptation](https://papers.miccai.org/miccai-2026/0732-Paper0763.html)

- 标识：`p-ff2ba0ff3c3d599f9ad7`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 BiasRecon，一个面向开放世界 MRI 重建的“偏差校准”自适应框架：通过频率引导的先验校准、基于分数的去噪和 SURE 自适应正则交替优化，仅需少于100个可调参数，在四个数据集上取得最优重建性能。

限制：摘要仅涉及分布偏移（成像中心、解剖结构、采集协议）下的重建鲁棒性，未涉及任何人群敏感属性、亚组指标或公平性评估；无法据摘要判断是否存在算法公平性分析。

判断：文中的“bias”指测试数据分布偏移与先验校准，而非人群间算法公平性；未定义受保护群体、未做亚组或反事实公平性测量，属于通用域适应/鲁棒性工作，不符合公平性准入标准。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0732-Paper0763.html)；模型：qoder-cn/dfmodel。

### [Multivariate Time Series Causal Foundation Model with In-Context Learning](https://arxiv.org/abs/2612.05159)

- 标识：`p-083b3fa60de84ec2ade0`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 MTS-CFM，一种多变量时间序列因果基础模型：基于个体历史、相关轨迹上下文集与治疗计划，一次前向传播预测整个多步时程内所有变量（结局与协变量），无需微调；仅在带显式治疗分配的时间结构因果模型先验生成的合成轨迹上训练。在干预结局预测上与领域训练基线及因果 PFN 相当，协变量预测更准。

限制：摘要仅涉及因果预测精度与干预效果，未涉及任何敏感属性、亚组公平性、偏倚机制或缓解方法；亦未指明具体疾病或临床任务，健康领域仅作为应用背景之一提及。

判断：该文属于通用时间序列因果基础模型方法，评估指标为干预结局与协变量预测精度，摘要中没有任何算法公平性、差异或编码/缓解问题的证据，也未定义受保护群体或亚组分析协议，属明显离题，故排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.05159)；模型：qoder-cn/dfmodel。

### [ReLiF-3D: Prior-Guided Semi-supervised 3D MRI Segmentation via Robust Bias-Consistent Paired Views](https://papers.miccai.org/miccai-2026/0875-Paper1855.html)

- 标识：`p-1b9a623e479d24c96727`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

ReLiF-3D 提出一种基础模型引导的半监督 3D MRI 分割框架：冻结 SAM-Med3D 作为空间先验，训练轻量 3D U-Net，并用平滑正交偏置场（SOBF）成对视图生成器模拟扫描仪强度不均匀，配合置信度门控体素共正则化和病灶感知表示对齐。在 BraTS 与左心房数据集上，1-5 例标注下重叠度与边界指标均有提升。

限制：摘要仅涉及强度不均匀与分布漂移下的鲁棒性，未定义任何敏感人群属性或亚组，也未报告分组公平性指标或差异分析；无分组公平性评估，不涉及算法公平性问题。

判断：工作聚焦半监督 3D MRI 分割在低标注与扫描仪偏置场下的鲁棒性，属通用鲁棒性/域漂移问题。摘要未提及敏感属性分组、亚组性能差异或公平性度量，缺少算法公平性问题的明确证据，故排除。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0875-Paper1855.html)；模型：qoder-cn/dfmodel。

### [Risk factors and coronary events: attenuation of the association in secondary prevention.](https://pubmed.ncbi.nlm.nih.gov/42556799/)

- 标识：`p-26b57400c278a2969e6d`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

基于英格兰CPRD关联电子健康记录，比较327万无心血管病成人与5.7万冠心病幸存者中15个危险因素与首发/再发冠心病事件的关联，发现幸存者中危险性关联普遍衰减，呈指数事件偏倚特征；初级预防10年风险评分对首发事件AUC约0.84，对再发事件仅约0.55。

限制：仅有摘要；研究关注的是流行病学中的指数事件偏倚（collider/index event bias），未涉及按受保护人群分组的算法公平性评估、差异指标或缓解方法；无亚组公平性分析证据。

判断：虽涉及冠心病风险预测模型与偏倚机制，但该偏倚为流行病学选择/碰撞偏倚，摘要未定义任何敏感属性分组，也未开展算法公平性测量或缓解，故不属医学算法公平性范畴。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42556799/)；模型：qoder-cn/dfmodel。

### [Spectral Harmonic Routing: A MechanisticInterpretability Framework for Tracing AcousticBiomarkers in Vision Transformers](https://europepmc.org/article/PPR/PPR1382346)

- 标识：`p-2f03ca623865ce225d54`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 Spectral Harmonic Routing（SHR）机制可解释性框架，追踪 Vision Transformer 在声学频谱图中的内部激活通路，构建 ACFG，并通过因果消融与 faithfulness 基准揭示“谐波电路”瓶颈，以提升语音病理诊断的可审计性。

限制：摘要未涉及算法公平性、差异评估、敏感群体或缓解方法；仅讨论可解释性与机制追踪，缺少公平性证据。

判断：该工作聚焦语音病理 ViT 的机制可解释性与捷径学习风险，但未提出公平性/差异/编码/缓解或公平性测量问题，也未定义群体或亚组发现协议；属于非公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1382346)；模型：qoder-cn/dfmodel。

### [Evaluating algorithmic fairness in the performance of the AHA PREVENT equations versus pooled cohort equations among single-race and multiracial populations.](https://pubmed.ncbi.nlm.nih.gov/42828276/)

- 标识：`p-45e51f22d54867f305e7`；发表：2026-07-06；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究基于加州大型整合医疗系统2010–2023年电子健康记录，纳入298,276名40–79岁患者，比较AHA PREVENT与PCE方程在单一种族及细分多种族人群中的ASCVD风险预测性能与算法公平性，采用Disparate Impact、平均几率差(AOD)与机会均等差(EOD)三项指标。结果显示PREVENT在三个公平性指标上均优于PCE，但多种族亚组AUC存在差异（0.692–0.793）。

限制：仅为摘要层面证据：未说明公平性指标的参考群体与判定阈值、各亚组样本量与置信区间，也未报告差异的统计显著性检验；数据来自单一医疗系统的回顾性队列，外推性受限。

判断：摘要明确给出五项要素：ASCVD发病风险的临床预测任务；被评估的AHA PREVENT与PCE模型；以DI、AOD、EOD衡量的算法公平性问题；按单一种族与细分多种族定义的群体；以及实际实施的性能与公平性实证比较。属于任务特异的原始公平性审计（含阴性/阳性比较结果），符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42828276/)；模型：qoder-cn/dfmodel。

### [LeGend: Lesion-Guided Longitudinal CXR Generation via Gaussian-Biased Causal Attention](https://papers.miccai.org/miccai-2026/0580-Paper3214.html)

- 标识：`p-65cbe518156016b7407b`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该文提出LeGend，一种用于纵向胸部X光生成的病灶引导框架。作者识别出自回归生成中关注角落/边缘的注意力偏差，并用离线视觉语言模型预测的稀疏病灶坐标构造病灶条件二维高斯先验，注入因果自注意力logits，从而在不改动骨干结构的情况下软性引导解码。实验显示病灶相关注意力、图像保真度与分类器评估的疾病一致性均有提升。

限制：摘要所述“偏差”仅指注意力聚焦于非病灶周边区域的空间偏差，与人群分组或算法公平性无关；未涉及任何受保护属性、亚组比较或差异度量，也未报告公平性评估或缓解。

判断：该文属医学图像生成方法研究，虽评估了算法且有实验，但摘要中的“偏差”指注意力空间定位偏差，并非针对特定人群的算法公平性、差异或编码问题；未定义分组或公平性度量，故不属于医疗算法公平性范畴。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0580-Paper3214.html)；模型：qoder-cn/dfmodel。

### [Genomic Literacy as a Core Competency for Cancer Education in Precision Oncology.](https://europepmc.org/article/MED/43130683)

- 标识：`p-6b58bbc85dafa35158e3`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

本文提出将基因组素养作为精准肿瘤学癌症教育的核心能力，主张培养区分预后与预测信息、评估证据强度与不确定性、解读临床可操作性并将分子发现与患者目标相连接的能力，并建议通过病例学习、决策辅助、分子肿瘤委员会和床旁决策支持等方式实施，同时将评估扩展到沟通表现、知情选择与公平性等维度。

限制：摘要为教育能力框架的评论/主张，未涉及任何AI/ML算法、数据集或实证测量；公平性仅作为评估维度之一被列出，未给出亚组指标、偏倚机制或具体评估设计，也无实验或量化结果。

判断：该文属教育评论，讨论基因组素养能力与课程/评估建议，未评估任何算法，也未提出算法公平性问题或定义受保护群体；公平性仅为一句泛化提及，无具体亚组度量或实证评估，五项纳入标准均不满足，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43130683)；模型：qoder-cn/dfmodel。

### [Diagnosing source-nested label confounding in pooled biological data](https://arxiv.org/abs/2611.35330)

- 标识：`p-9f7eb1fbe97b3682f225`；发表：2026-11-25；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：待核验

提出“来源嵌套标签混杂”这一汇集多研究数据时的偏倚机制：标签嵌套于数据来源，模型可借来源线索而非生物学特征做出预测，使表面性能与误差被误读为生物学发现。作者在小鼠颅骨micro-CT深度学习分类与地标形状分析中演示该现象，并提出仅依赖来源元数据与模型预测的六项审计检查。

限制：摘要信息有限：对象为小鼠临床前micro-CT，未说明具体预测标签与临床人群，也未涉及受保护人群或人群间差异比较；该机制是否构成算法公平性问题、能否迁移至临床影像需全文核实。

判断：摘要给出明确的偏倚机制、实证演示与可操作的审计评估设计，属于方法学贡献，具备纳入潜力；但缺乏明确的算法公平性/群体差异测量问题与临床任务界定，来源/批次混杂更接近有效性与泛化问题，故暂缓待全文确认。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.35330)；模型：qoder-cn/dfmodel。

### [Diagnosing source-nested label confounding in pooled biological data.](https://pubmed.ncbi.nlm.nih.gov/43134347/)

- 标识：`p-b143509919ce169e332c`；发表：2026-11-25；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：待核验

论文提出“来源嵌套标签混淆”：汇集多研究数据时，样本来源（研究、批次、位点）与标签嵌套，模型可识别来源而非学习生物学即可预测标签，使性能指标与错误被误读为生物学发现。作者以数千张小鼠标本micro-CT训练深度学习分类器并用形态学标志点分析演示该现象，提出六项仅依赖来源元数据与模型预测的诊断检查，量化固定来源后的剩余性能。

限制：仅有摘要：研究对象为小鼠micro-CT，非临床医学任务；未使用公平性/差异表述，也未定义受保护人群或亚组分析方案，来源混杂更接近数据偏倚与稳健性问题；六项检查的具体验证结果、实现与数据代码在摘要中未说明。

判断：该文属数据集层面偏倚机制与审计方法，可能对多中心医学影像公平性评估有参考价值；但摘要未建立明确的算法公平性/差异问题，也未给出受保护属性分组，且为临床前动物影像，是否满足医学算法公平性标准需人工确认。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43134347/)；模型：qoder-cn/dfmodel。

### [Algorithms for Prospectively Identifying Pregnancies and Their Outcomes in a US Insurance Claims Database](https://www.medrxiv.org/content/10.64898/2026.11.27.26369146v1)

- 标识：`p-b1bf79b078ae5b8fddc5`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

研究在商业保险索赔数据中开发前瞻性妊娠识别算法，比较其与回顾性算法的一致性，并描述失访妊娠与有结局妊娠的差异及失访内部异质性。

限制：摘要仅涉及索赔数据中的妊娠识别与失访差异；未涉及受保护群体、公平性指标或算法公平性缓解方法。

判断：该研究比较妊娠识别算法并报告失访导致的系统性差异，属于测量与选择偏倚研究，未提出算法公平性问题，也未基于受保护属性评估差异。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.27.26369146v1)；模型：qoder-cn/dfmodel。

### [Welfare regimes and the adoption of artificial intelligence in healthcare.](https://pubmed.ncbi.nlm.nih.gov/42913288/)

- 标识：`p-61c1f1b3bba5de15a2a7`；发表：2026-10-13；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

概念性理论文章，以福利制度类型分析AI医疗采用的监管与分配差异，未针对具体疾病或临床任务，也未评估算法、亚组指标或实证公平性。

限制：仅有摘要；无具体疾病、算法、分组或经验评估信息，无法确认存在详细的算法公平性分析。

判断：文章泛论政治决定因素与医疗AI采用，仅顺带提及算法偏见，缺乏具体临床任务、算法评估和公平性测量，属于偶然提及。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42913288/)；模型：qoder-cn/dfmodel。

### [Are ECG Foundation Models Always Better? A Study of Heart Failure Risk Prediction and Fairness](https://arxiv.org/abs/2611.40104)

- 标识：`p-7bbb25847917ad9f5b9d`；发表：2026-11-29；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究首次按种族分层评估自监督ECG基础模型用于新发心力衰竭风险预测的公平性。基于Harvard-Emory ECG数据库比较监督ResNet1D与ECG-FM，以C-index评估性能、以PG和CV评估性别与种族亚组差异。结果显示预训练ECG-FM总体性能略低，但种族差异最小，提示预训练可能降低亚组性能差距，且总体性能不能代表公平性。

限制：仅基于摘要，无法核实全文方法细节、代码与数据可用性；证据来自单一数据库，未提出具体缓解方法，性别差异轻微使相关结论受限。

判断：摘要明确给出心衰风险预测任务、ECG基础模型与监督模型比较、按种族和性别的公平性评估问题、亚组定义及C-index/PG/CV实证测量，五项标准均有直接证据。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.40104)；模型：qoder-cn/dfmodel。

### [Evaluating the impact of social determinants of health on model performance and fairness in artificial intelligence for glaucoma progression prediction.](https://europepmc.org/article/MED/42813648)

- 标识：`p-94a4ec46e47784fa842f`；发表：2026-12-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该多中心研究利用12个中心63,268例青光眼患者的电子健康记录及社区社会决定因素特征，构建XGBoost手术进展预测模型，比较纳入SDoH前后AUROC与广义均衡赔率，发现公平性改善但未普遍泛化至人口学差异大的外部站点。

限制：仅摘要可用，缺少SDoH分组定义、GEO计算细节、置信区间及外部站点人群构成；无法核实全文模型校准与统计稳健性。

判断：摘要明确报告在63,268例青光眼患者中比较SDoH-aware与SDoH-unaware的XGBoost模型，以AUROC和GEO评估性能与公平性，并发现公平性改善但外部泛化有限。

证据层级：abstract；[来源](https://europepmc.org/article/MED/42813648)；模型：qoder-cn/dfmodel。

### [Big data in healthcare and medicine revisited design and managerial challenges in the age of artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/41659839/)

- 标识：`p-958deb45af790eca8d77`；发表：2026-02-06；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文回顾十年前提出的医疗大数据框架，梳理从Hadoop架构到云计算、GPU加速AI（含大语言模型与智能体AI）的转变，并讨论生物样本库、AlphaFold、FDA获批AI医疗器械增长等进展，提出将4Vs扩展为含可解释性、公平性与可持续性的新框架，并给出面向机构、开发者与政策方的建议。

限制：仅有摘要级证据，且为宏观综述/评论：公平性仅作为泛化挑战一句话提及，未给出具体疾病或临床任务、亚组指标、偏倚机制或缓解方法的实质分析，无实证评估。

判断：属综述/评论类，仅泛泛列举“算法偏见加剧健康差距”等伦理与治理挑战，未针对特定医学任务提供实质性的算法公平性分析（无亚组指标、机制或缓解比较），按规则属偶然提及，应排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41659839/)；模型：qoder-cn/dfmodel。

### [Rewarding the Heroes: Hierarchical Gradient-Based Shapley for Fair Federated Valuation](https://arxiv.org/abs/2611.40268)

- 标识：`p-b21aab0d3f4db7f967bc`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出分层梯度Shapley（HGS-Shapley）框架，用于联邦学习中参与者贡献估值：通过Johnson-Lindenstrauss投影、梯度聚类与分层置换采样降低复杂度，并用幅度感知Gated Softmax在簇内再分配预算，以识别搭便车者、标签翻转攻击者与后门。在CIFAR-10、FEMNIST、CheXpert、StackOverflow四个基准上接近蒙特卡洛精确解的保真度并显著降低计算成本。

限制：仅摘要层面证据：公平性只在引言中作为动机被提及（贡献度量是公平的前提），未定义任何敏感属性群体、未给出亚组公平指标或差异分析。CheXpert仅作为四个通用基准之一出现，未针对具体临床任务做公平性审计。

判断：该工作属通用联邦学习贡献估值与鲁棒聚合方法，虽在CheXpert等四个基准上评测，但摘要中没有任何敏感群体定义、亚组公平度量或针对特定医学任务的公平性分析；仅有“公平”一词的动机性提及，属偶发提及，不满足算法公平性证据标准。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.40268)；模型：qoder-cn/dfmodel。

### [Addressing free rider issues in academic authorship in medical education.](https://pubmed.ncbi.nlm.nih.gov/41834706/)

- 标识：`p-f55d2cc2a2828d448ed2`；发表：2026-03-16；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

本文为医学教育领域的评论文章，讨论学术论文署名中的“搭便车”现象，归纳强制、互惠、感恩、购买与特权五类挂名作者形式，并提出通过署名政策、CRediT贡献追踪、伦理培训与贡献验证技术来维护署名诚信。

限制：全文仅涉及学术出版与署名伦理，未涉及任何医学影像、临床预测或AI/ML算法，也未报告分组指标或实证公平性评估；仅为摘要级评论，无原始数据。

判断：该文为学术署名伦理评论，讨论的是作者贡献归属与诚信，不涉及医学算法、模型或数据集，也不含算法公平性/偏倚的测量或缓解，缺乏五项证据标准，明显偏离范围。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41834706/)；模型：qoder-cn/dfmodel。

### [MDCU MedUMORE: a national digital platform for equitable and lifelong medical education in Thailand and beyond.](https://pubmed.ncbi.nlm.nih.gov/42391026/)

- 标识：`p-2d2d6bbc9e03b6a02cb1`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

摘要介绍泰国国家级数字医学教育平台MDCU MedUMORE的建设与运营：整合视频讲座、互动模块、模拟学习等资源，覆盖全国并延伸至邻国，报告注册用户数、视频观看量与学习者满意度、知识提升等成效。平台配有AI辅助搜索与内容推荐，未来计划扩展AI个性化与多语言协作。

限制：仅基于摘要，未见对AI搜索或推荐算法的任何公平性评估、分组指标或偏差分析；所谓“公平”指城乡教育可及性，非算法公平；无具体实验设计、数据或代码信息。

判断：该文为医学教育平台的项目描述，虽提及AI辅助搜索与推荐及城乡教育资源差异，但未提出或评估任何算法公平性/偏差问题，缺乏分组定义与实证公平性测量，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42391026/)；模型：qoder-cn/dfmodel。

### [MedFrame-R1: Reliable Reinforcement Learning Framework for a Baseline Medical MLLM with Multimodal Reasoning](https://arxiv.org/abs/2611.36732)

- 标识：`p-3c82d7916c3b332e0ab0`；发表：2026-11-26；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 MedFrame-R1 开源框架，用于提升医学多模态大模型强化学习流程的可靠性与可复现性，包含基于评判决策的动态采样、嵌入门控与长度奖励、监督式思维链冷启动以及评测协议，并在17个医学基准上比较4B与8B/9B变体。

限制：摘要仅讨论强化学习的奖励可靠性与单一评判模型带来的评测偏差，未定义任何受保护群体、亚组指标或公平性测量方案；无法判断全文是否包含算法公平性分析。

判断：研究聚焦医学MLLM强化学习的可靠性与奖励利用问题，摘要中“evaluation bias”指单一LLM评判者的评测偏差，并非跨群体算法公平性问题，且缺少受保护属性与亚组评估证据。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.36732)；模型：qoder-cn/dfmodel。

### [Subtype-Specific Genetic Liability to Congenital Heart Disease and Late Atrial Fibrillation: A Cross-Cohort Mendelian Randomization Study with Quantification of Same-Cohort Bias](https://www.medrxiv.org/content/10.64898/2026.11.25.26369016v1)

- 标识：`p-580938d8b401d440882c`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用跨队列孟德尔随机化，评估四种先天性心脏病亚型遗传易感性与晚年房颤的关联，并量化同队列偏倚；报告BAV和LVOTO/CoA与房颤odds小幅升高相关。

限制：仅基于摘要；未涉及AI/ML医疗算法、公平性分组、算法偏倚机制或缓解评估；同队列偏倚属于流行病学方法学问题，并非算法公平性。

判断：研究主题为先天性心脏病遗传易感性与房颤的孟德尔随机化因果推断，虽涉及同队列偏倚，但未评估医疗算法公平性、差异或缓解措施，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.25.26369016v1)；模型：qoder-cn/dfmodel。

### [The re-Humanization Gap: Ambient Artificial Intelligence Scribes, Nursing Documentation, and the Future of Relational Care.](https://europepmc.org/article/MED/43136157)

- 标识：`p-59694edb320a60e3753c`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

这是一篇护理学立场文章，结合概念分析与叙事性文献综述，讨论环境式AI记录助手减轻护理文书负担后，是否真正改善关系性照护；文章提出“再人化鸿沟”概念、社会生态框架、六项研究优先级及分角色实践议程。

限制：仅为摘要；文章自述为立场文章，无原始实证数据，未报告任何亚组公平性指标、偏差机制测量或缓解方法比较；健康公平仅在文献检索主题中被列举，未构成算法公平性分析。

判断：该文属立场/评论类文献，聚焦护理文书时间节省与关系性照护之间的转化差距及伦理治理建议，未针对特定疾病或任务提供实质性算法公平性分析（无亚组指标、机制或缓解比较），健康公平仅为泛泛列举，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43136157)；模型：qoder-cn/dfmodel。

### [Med3D-R1: Mitigating Narrative Bias and Enhancing Reasoning Consistency in 3D Medical Vision-Language Models](https://papers.miccai.org/miccai-2026/0627-Paper0550.html)

- 标识：`p-66b4e409684208eb53a6`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

提出Med3D-R1统一框架，面向3D CT异常诊断，通过异常重加权、残差对齐和带一致性奖励的强化学习，缓解标准化报告中的叙述位置偏置并提升推理一致性；在CT-RATE与RAD-ChestCT基准上报告最优性能。

限制：仅有摘要；未涉及受保护群体、公平性指标或亚组评估，叙述偏置不等同于算法公平性，缺少全文细节。

判断：摘要中的“narrative bias”指报告结构或位置先验，而非按人群的算法公平性；未定义受保护群体、亚组比较或公平性测量，不满足公平性与群体证据标准。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0627-Paper0550.html)；模型：qoder-cn/dfmodel。

### [Adversarial Vulnerability of Relational Reasoning in LVLMs](https://arxiv.org/abs/2611.40527)

- 标识：`p-824200a26c2f062ee9b9`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文研究大型视觉语言模型在对抗图像扰动下，关系推理与物体识别两类能力的脆弱性差异。作者评测六个LVLM及对抗微调模型，在四个VQA基准上比较两类任务精度损失，提出比值与差值两个诊断指标，并通过配对图像评估和高斯噪声对照验证差异的特异性；文中仅一句提及医学LVLM也存在类似关系性差距。

限制：仅有摘要，无具体临床任务、疾病或影像模态；差异指能力类型（关系vs物体）而非人群/敏感属性间差异，也没有受保护属性分组或亚组公平性指标；医学部分仅一句泛泛提及，未提供任何医学实验细节。

判断：该工作属通用VLM对抗鲁棒性研究，虽使用“disparity”一词，但衡量的是关系推理与物体识别的能力差异，未涉及受保护属性分组或算法公平性问题；医学影像理解仅为安全性场景的一句举例，未构成具体临床任务与实质性公平分析，故与医学算法公平范围不符。

证据层级：abstract；[来源](https://arxiv.org/abs/2611.40527)；模型：qoder-cn/dfmodel。

### [Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit](https://europepmc.org/article/PPR/PPR1383506)

- 标识：`p-847a116b4d481bdee963`；发表：2026-12-02；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Mitigation with Unverified Stage
- 状态：建议纳入，待审核

该研究用24个合成成人神经创伤病例，在中性、低患者过错和高患者过错框架下审计5个开源LLM的手术建议，比较标准提示、显式去偏提示和指南锚定提示；分析21,600次输出，发现平均序数效应小但二元建议翻转呈方向性不对称，指南锚定可改善二元稳定性。

限制：仅基于摘要，无法核查完整方法、统计细节、代码或数据；合成情景与本地部署模型限制外推，未涉及真实临床验证。

判断：摘要明确以TBI手术建议为临床任务，审计5个开源LLM在患者过错框架下的反事实稳定性，并比较去偏与指南提示；含21,600次输出和翻转分析，满足五项标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1383506)；模型：qoder-cn/dfmodel。

### [Deterministic Photometric Harmonization and High-Frequency Gradient Preservation in Biomedical Radiography](https://europepmc.org/article/PPR/PPR1382078)

- 标识：`p-86256905676035b98ad1`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出确定性光度协调（DPH）信号处理流程，包含VOI LUT归一化、光度反转、百分位裁剪与傅里叶域边缘轮廓完整性分析，在特征提取前标准化放射影像的强度与空间频率分布；采用留一数据集外部部署验证显示其在跨机构分布偏移下比未约束基线更稳定，且具线性复杂度。

限制：仅有摘要，未见代码或数据链接；全文方法细节无法核实。摘要未涉及任何受保护人群、亚组比较或公平性度量，其目标是分布偏移下的稳健性而非算法公平性。

判断：该文属图像预处理与域偏移稳健性方法，虽提及shortcut learning与分布偏移，但未定义受保护群体/敏感属性、未做任何亚组或公平性度量。按规则，仅讨论通用鲁棒性、类别不平衡或站点偏移不构成算法公平性问题，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1382078)；模型：qoder-cn/dfmodel。

### [Prior-Anchored Debiasing for Long-Tailed Multi-Organ Pathology Report Generation](https://papers.miccai.org/miccai-2026/0809-Paper2990.html)

- 标识：`p-8a011ff9e5a9c0f95dd2`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

面向多器官病理全切片图像的报告生成提出 PriOrGen 框架，识别视觉表征偏置与文本解码偏置两类长尾偏置，用信息瓶颈与可学习锚表示抑制头类冗余，并构建器官特定元报告锚库检索文本先验引导解码器；在多器官病理数据集上提升头类与尾类器官的报告生成性能。

限制：仅见摘要，无全文与代码数据信息；所谓“偏置”指器官类别长尾分布导致的头尾类性能差异，未涉及任何人群敏感属性或公平性指标，无亚组公平性度量。

判断：该文虽在病理报告生成任务上提出方法并做实证评估，但其“偏置”是类别长尾/类别不平衡问题，属头类与尾类器官的性能差异，未涉及受保护群体属性、公平性度量或公平性缓解，按规则类别不平衡不足以构成算法公平性问题，故排除。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0809-Paper2990.html)；模型：qoder-cn/dfmodel。

### [The Personalized Patient Large Language Model (PLLM): A framework for patient-level inference-layer adaptation in clinical AI.](https://europepmc.org/article/MED/43126393)

- 标识：`p-90eb035877868262e3ff`；发表：2026-12-02；发现：2026-12-05
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

提出个性化患者大语言模型（PLLM）四层架构：患者知识图谱、分层记忆、经联邦学习训练的个体化低秩适配器，以及含溯源追踪与公平审计的安全治理层；基于文献综述给出研究规范、数据基础设施与评估框架。

限制：仅为摘要层面的研究框架与规范提案，无实证结果、无子群体指标或偏差测量；公平性只在治理层以“equity auditing”一词列出，缺乏针对具体临床任务与属性的实质性算法公平性分析。

判断：本文是临床大模型个性化架构规范，未开展算法公平性评估：既未定义受保护属性群体，也无经验性测量或子群体指标，公平性仅作治理层功能一笔带过，属偶然提及，按规则排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43126393)；模型：qoder-cn/dfmodel。

### [Data-Driven Tooth Selection Enhances Partial-Mouth Periodontal Screening.](https://pubmed.ncbi.nlm.nih.gov/41947526/)

- 标识：`p-96682872374cfa5c2a7f`；发表：2026-04-07；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于NHANES 2009-2014数据，用XGBoost和LightGBM结合SHAP值排序28颗牙的重要性，构建可解释的数据驱动部分口牙周检查(PMPE)方案，并与CPI及改良Ramfjord方案基准比较，以QWK诊断一致性和患病率估计膨胀因子(IF)评估。还试算了按年龄和性别定制的牙位方案，发现统一方案在各层更稳健。

限制：仅有摘要，无法确认全文是否包含亚组公平性指标、差异机制或缓解方法；未提供代码或数据链接；年龄/性别分层仅为方案优化，未报告组间差异检验。

判断：研究虽涉及牙周病临床任务与机器学习模型，并按年龄、性别定制牙位方案，但核心是提升PMPE与FMPE的诊断一致性和降低患病率估计偏差，未提出或测量算法公平性/差异性，也未比较亚组间性能差距或不公平机制，不符合公平性准入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41947526/)；模型：qoder-cn/dfmodel。

### [The American College of Rheumatology Updated Recommended Methods for Development of Disease Classification and Response Criteria.](https://pubmed.ncbi.nlm.nih.gov/42148886/)

- 标识：`p-aa464393f3f0b1582dbe`；发表：2026-05-18；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为美国风湿病学会（ACR）关于风湿病疾病分类标准与应答标准开发方法学的更新指导文件，提出原则、方法路径、示例及供研究者与评审使用的核查清单，并已获ACR相关委员会批准。

限制：摘要仅提及笼统的“偏倚缓解策略”，未涉及任何AI/ML模型的公平性评估、亚组指标、敏感属性或实证测量；无具体研究设计与结果数据。

判断：属于风湿病学分类/应答标准的制定方法学指南，非算法公平性研究：未评估AI/ML算法，无明确公平性/差异问题、亚组定义或实证测量；“bias mitigation”为泛化方法学表述，不构成算法公平性证据。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42148886/)；模型：qoder-cn/dfmodel。

### [Evaluating racial disparities in opioid use disorder: Insights from a pilot digital health intervention.](https://europepmc.org/article/MED/43112283)

- 标识：`p-bbbc75b696c9d6855277`；发表：2026-11-30；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Fairness Evaluation and Benchmarking
- 状态：待核验

摘要报告某城市急诊物质使用导航项目（Project ASSERT，n=3889）中非裔与白人患者在MOUD转介与启动上的显著差异，并将含AI辅助简短干预的试点数字健康项目RecoveryPad入组者（n=30）与资格匹配对照（n=207）作描述性比较：RecoveryPad入组者更年轻、以非裔为主，但治疗入组率与30天MOUD启动率偏低。摘要未评估AI算法本身的公平性。

限制：仅摘要，无法判断全文是否包含AI组件的子群性能或公平性测量；RecoveryPad为n=30描述性试点，无随机化，对照组为资格限制队列；差异分析针对临床转介路径而非算法输出，算法公平性证据在摘要层面缺失。

判断：临床任务（OUD/MOUD）与明确的种族差异测量均有据，但证据中的差异针对急诊导航项目与试点数字项目入组，AI仅作为“AI-assisted brief intervention”被提及，未呈现算法层面的子群评估或缓解，需查全文确认是否对AI组件做公平性分析。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43112283)；模型：qoder-cn/dfmodel。

### [Korea's National Cancer Control in Transition: Toward Equity, Continuity, and Data-Driven Innovation.](https://europepmc.org/article/MED/43133145)

- 标识：`p-c7f00b9fc0c04051640f`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

本文回顾韩国国家癌症控制规划（NCCP）从1996年至今的演进，评估第4期规划（2021-2025）在癌症监测与数据基础设施、筛查、生存者照护和区域癌症诊疗方面的成果，并介绍2026-2030年第5期规划的四大战略领域。文章指出老龄化、区域可及性差异及多模态癌症数据需求等挑战，提出公平、连续、以患者为中心和数据驱动的政策方向。

限制：摘要为政策综述，未涉及任何具体AI/ML算法、模型评估、性能分组指标或缓解方法；'公平'与'区域差异'仅为政策目标与挑战描述，缺乏可核验的算法公平性分析证据。

判断：文章属国家癌症控制政策综述，虽提及'equitable'与区域可及性差异，但未描述任何被评估的AI/ML算法、分层指标、偏倚机制或缓解方法，不符合算法公平性五条准入标准，也不满足综述豁免所需的'具体疾病/任务+实质性算法公平性分析'双条件。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43133145)；模型：qoder-cn/dfmodel。

### [Large language models in healthcare: a systematic evaluation on medical Q/A datasets.](https://pubmed.ncbi.nlm.nih.gov/41281608/)

- 标识：`p-d114297b9a30e75e514d`；发表：2025-11-21；发现：2026-12-05
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

该文系统评测GPT-4、Med-PaLM-2、OpenBioLLM等多种大语言模型在PubMedQA、MedQA和MedMCQA医学问答数据集上的准确率，并讨论模型规模、领域微调及医疗应用中的挑战。

限制：摘要仅将偏差缓解列为泛化挑战，未提供受保护群体定义、亚组公平性指标、偏差机制或公平性实验，无法评估算法公平性。

判断：摘要虽涉及医学问答模型评测，但公平性仅以“bias mitigation”一笔带过，未定义群体、未报告亚组差异或具体偏差分析，属于偶然提及，不满足医学算法公平性研究标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41281608/)；模型：qoder-cn/dfmodel。

### [Efficacy and safety of microsurgical clipping versus endovascular coiling for ruptured intracranial anterior circulation aneurysms with total bleeding volume stratification.](https://europepmc.org/article/MED/43125965)

- 标识：`p-e2498b50631add58aeaa`；发表：2026-12-02；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该回顾性队列研究比较夹闭术与介入栓塞术治疗破裂的前循环动脉瘤（727例，倾向评分匹配后260例），按总出血量分层，并用深度学习算法量化出血量；主要结局为12个月不良预后，次要结局包括再出血、脑积水和迟发性脑缺血。

限制：摘要仅涉及治疗方式比较和临床结局，未提出任何算法公平性问题，也未报告亚组公平性指标、敏感属性或偏倚机制；深度学习仅作为出血量量化工具，未被评估。

判断：属临床疗效比较研究，深度学习算法仅用于量化出血体积，未评估算法在不同人群中的公平性或性能差异，无明确受保护群体或公平性评价指标，不符合五项入选标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43125965)；模型：qoder-cn/dfmodel。

### [Left ventricular systolic dysfunction in long-term aficamten therapy for obstructive HCM is rare, transient, and well-tolerated](https://www.medrxiv.org/content/10.64898/2026.11.23.26360829v1)

- 标识：`p-e966a1624fa08c876785`；发表：2026-11-24；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

报告FOREST-HCM研究中aficamten治疗梗阻性肥厚型心肌病时左室收缩功能障碍（LVSD）的发生率、严重程度与转归，基于系列超声心动图监测与剂量调整，结果显示LVSD少见、轻微且可逆。

限制：摘要仅涉及药物安全性与超声监测，未涉及任何AI/机器学习算法、算法公平性或群体差异分析，无法支撑公平性证据条目。

判断：该文为心脏药物临床试验的安全性/超声监测分析，无算法构建或评估，也无公平性、偏倚或亚组公平性度量问题，属明显离题。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.23.26360829v1)；模型：qoder-cn/dfmodel。

### [EMULATE: an evidence-grounded, human-in-the-loop tool for designing, auditing, and executing target trial emulation protocols](https://europepmc.org/article/PPR/PPR1382931)

- 标识：`p-f2c194e9b5b39aa6b686`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

EMULATE 是一个本地运行、人在回路的目标试验模拟（TTE）方案设计工具：LLM 代理依据文献知识图谱为每个方案决策提出选项，工具按 19 条偏倚规则、数据可行性规则与 TARGET 清单审计方案，并编译为可在本地 EHR 数据上执行的聚合分析。作者以 GLP-1 受体激动剂与肥胖成人癌症的再分析为例，在多站点 EHR 网络执行验证，并测试了审计与选项可辩护性。

限制：摘要仅报告方法学与流行病学偏倚（immortal time、time zero 选择、prevalent-user 偏倚）的审计表现，未涉及任何人群分组、差异性或算法公平性指标；摘要也未说明全文中是否存在亚组公平性分析。

判断：文本中的“偏倚”指因果推断中的流行病学偏倚与方案缺陷，而非跨人群的算法公平性或差异性；摘要未定义任何敏感属性或亚组，也无公平性度量或缓解评估，故不属于医疗算法公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1382931)；模型：qoder-cn/dfmodel。

### [Can a Large Language Model Replace Human Reviewers in Grading Online Patient Education? A Validation Study Using GI Procedure Webpages](https://www.medrxiv.org/content/10.64898/2026.11.27.26369159v1)

- 标识：`p-ffef5492626b3713765c`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该验证研究以213个胃肠道操作患者教育网页为样本，检验大语言模型（Claude Opus 5.5）能否替代人工评审者，按DISCERN与CDC CCI量表评分。研究报告了与人类评分者之间的Spearman相关、ICC、Bland-Altman一致性、重测信度及线性校准后误差下降，结论是模型自一致性高、与各评审者的一致性不低于评审者之间的一致性，但绝对分数需校准，纯文本CCI未能复现人工评级。

限制：仅摘要层面信息；研究关注LLM与人类评分的一致性/信度，摘要未涉及任何敏感属性、亚组比较、公平性指标或偏倚缓解措施，也未提及按人群分层的差异分析。

判断：该研究是LLM作为评分工具的一致性验证，属评测方法学研究，但完全不涉及算法公平性问题：没有定义受保护群体或属性，没有亚组公平性指标，也没有编码/差异/缓解的测量，因此不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.27.26369159v1)；模型：qoder-cn/dfmodel。

### [Feasibility, Acceptability, and Safety of a Drug-Free Nasal Spray in Frontline Healthcare Workers During Respiratory Virus Season: A Randomized Pilot Study](https://www.medrxiv.org/content/10.64898/2026.11.30.26369303v1)

- 标识：`p-01a0c9d290a8515416e5`；发表：2026-12-02；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

一项单中心随机开放标签试点研究，评估无药物鼻腔喷雾（Profi）在127名一线医护人员中连续8周每日两次使用的可行性、可接受性与安全性，并探索性分析暴露后呼吸道症状发生率。

限制：仅提供摘要；未涉及任何AI/机器学习模型、算法或算法公平性分析，亦无亚组公平性指标、偏倚机制或缓解方法；研究本身为小样本探索性试验，症状为自报且未实验室确诊。

判断：该文为鼻腔喷雾的临床试验报告，研究对象是医护人员的感染预防与安全性，不含AI/ML算法评估，也无任何算法公平性、偏倚编码、亚组差异或缓解措施的探讨；其亚组分析针对暴露人群的疗效而非公平性，故不属于医学算法公平性研究范畴。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.30.26369303v1)；模型：qoder-cn/dfmodel。

### [Adherence of the Mediterranean diet and risk of breast cancer: a genome-wide association and Mendelian randomisation study](https://www.medrxiv.org/content/10.64898/2026.11.28.26367543v1)

- 标识：`p-04df4304eccb3db7825a`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用英国生物样本库开展全基因组关联分析，构建地中海饮食依从性的遗传工具变量，并通过观察性PheWAS及单样本、双样本孟德尔随机化分析，探讨地中海饮食依从性与乳腺癌风险的潜在因果关系。

限制：摘要未涉及任何AI/机器学习模型、算法公平性评估、群体差异分析或偏差缓解方法；仅为遗传流行病学因果推断研究，缺乏算法公平性相关证据。

判断：本文是地中海饮食与乳腺癌风险的GWAS/孟德尔随机化因果推断研究，虽涉及乳腺癌这一临床结局，但未构建或评估任何AI/ML算法，也未提出算法公平性、群体差异或缓解问题，属于明显离题。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.28.26367543v1)；模型：qoder-cn/dfmodel。

### [Causal mediation analysis of contact with COVID-19 patients and burnout syndrome in physiotherapists in Japan: secondary analysis of a multicentre observational study.](https://pubmed.ncbi.nlm.nih.gov/42496126/)

- 标识：`p-0567b2c4403d4c3e05fb`；发表：2026-07-24；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为日本物理治疗师新冠护理全国多中心调查的二次分析，用反事实中介分析（BCa自助法）检验直接接触新冠患者与职业倦怠之间是否通过「想辞职/休息」这一压力相关行为中介传导，并考察组织资源（被认可/尊重、双人护理报销）对该通路的调节。倦怠患病率19.4%，间接效应小但显著，直接与总效应不显著。

限制：摘要未涉及任何AI/机器学习模型或算法公平性/偏倚问题；年龄、性别仅作混杂调整，非公平性亚组分析；横断面设计且缺乏未测量中介-结局混杂的敏感性分析。

判断：属职业健康流行病学的中介分析，评估的是接触暴露与倦怠的因果通路，既无AI/算法被评估，也无算法公平性、偏倚机制或亚组差异测量问题，与医学算法公平性主题无关。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42496126/)；模型：qoder-cn/dfmodel。

### [Genetic diversity of Multiple Sclerosis patients in the French national OFSEP-HD cohort](https://www.medrxiv.org/content/10.1101/2025.04.28.25326562v5)

- 标识：`p-0facbe9c21ef7b8aebfd`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

法国OFSEP-HD多发性硬化症登记队列（2542份基因样本）的遗传多样性描述：基于PMRA芯片及插补数据，用PCA聚类识别七个祖先聚类，分析遗传祖先与自我报告来源的不一致、HLA单倍型、多基因风险评分及纬度分布，并生成符合GDPR的合成数据集。

限制：仅摘要可读，未见全文方法、代码或数据链接信息。该研究属群体遗传学与数据再利用描述，未涉及任何AI/ML算法，也未开展算法公平性度量、偏倚机制分析或缓解方法评估。

判断：摘要描述MS患者队列的遗传祖先、HLA与PRS分布，属群体遗传学与数据再利用工作；虽提到自我报告族裔与遗传祖先不符，但没有被评估的AI/ML算法，也没有亚组公平性度量、偏倚机制或缓解实验，不符合五项纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.1101/2025.04.28.25326562v5)；模型：qoder-cn/dfmodel。

### [Cultivating "Everyone as a Caregiver": the five-education flower model for narrative medicine in general education.](https://europepmc.org/article/MED/43120310)

- 标识：`p-1522c791ce29178823c2`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究构建融合“五育并举-花朵模型”的叙事医学通识课程，对283名一年级本科生开展前后测比较，以绘画描述评分、反思性写作质性分析与AI辅助量化评估课程在叙事能力与跨文化生命伦理意识上的效果。

限制：仅有摘要，无全文方法与数据；无算法公平性评估设计、无受保护群体分层指标，提及健康公平仅为学生作文主题占比，不构成公平性证据。

判断：本文属医学人文通识教学干预的效果评价，涉及的是学生叙事能力与伦理意识，未评估任何AI/ML算法，也未定义受保护群体或开展公平性测量；“health equity”仅为反思写作内容占比，属偶然提及，不符合五项证据标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43120310)；模型：qoder-cn/dfmodel。

### [Below-Detection-Limit Reporting and the Association of Plasma %p-tau217 With Kidney Function: A PET-Anchored ADNI4 Analysis](https://europepmc.org/article/PPR/PPR1381132)

- 标识：`p-1b4569465e9ab3538bcc`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

基于ADNI4 731份血浆样本，评估p-tau217低于检测限时固定替代值（0.65 pg/mL）对%e p-tau217肾脏相关斜率的影响，并用Tobit模型与五折交叉验证比较浓度与比值对PET淀粉样蛋白阳性的分类性能。

限制：仅摘要可见；受保护属性（种族、社会经济地位等）未纳入，年龄与性别仅作协变量；无公平性指标或亚组差异检验，也无AI模型公平性评估。

判断：该文关注血浆p-tau217检测限替代对肾功能混杂与分类性能的影响，属生物标志物测量方法学；未提出算法公平性/差异问题，无公平性分组或缓解评估，故不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1381132)；模型：qoder-cn/dfmodel。

### [Five-year risk of cardiovascular events in women with history of pregnancy complicated by fetal growth restriction.](https://europepmc.org/article/MED/43050674)

- 标识：`p-1de4b4c47fd32c7cf15f`；发表：2026-11-18；发现：2026-11-21
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于TriNetX联邦电子病历网络，回顾性分析首次妊娠合并胎儿生长受限（FGR）女性在产后5年内发生心血管复合结局（心衰、急性心梗、缺血性卒中）的风险，采用倾向性评分匹配与Cox回归，发现FGR与风险升高相关。

限制：仅提供摘要；研究为临床流行病学关联分析，未涉及任何AI/ML算法、亚组公平性指标或偏倚机制评估；FGR与对照的分组属暴露分组，而非敏感属性公平性分析。

判断：摘要评估的是FGR与产后心血管结局的流行病学关联，使用倾向评分匹配与Cox回归，未涉及算法模型、算法公平性/差异/编码或缓解措施，也无敏感属性亚组或反事实公平定义，故不满足算法与公平性两条核心标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43050674)；模型：qoder-cn/dfmodel。

### [Toward a national framework for AI literacy in healthcare: multi-stakeholder insights, maturity-model gaps, and a proposed readiness survey.](https://europepmc.org/article/MED/43138643)

- 标识：`p-22bcd847649bcc7af3a7`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为视角性文章，提出国家层面的医疗AI素养路线图，并设计可扩展的基线调查，基于网络研讨会、全国会议、工作坊与文献综述的多阶段共识过程，指出现有AI成熟度模型缺乏角色化能力与实施指导。

限制：摘要仅笼统提及健康公平与自动化偏差，未针对具体疾病或临床任务提供亚组指标、偏倚机制或缓解方法比较；无算法评估或实证测量。

判断：文章聚焦AI素养与 workforce 准备度，仅一次性提及健康公平，属泛化公平/伦理建议，缺乏具体医学任务与实质性算法公平分析，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43138643)；模型：qoder-cn/dfmodel。

### [Machine learning approaches to identify rare fungal and tuberculous infections in hospitalized patients.](https://pubmed.ncbi.nlm.nih.gov/42691871/)

- 标识：`p-31f7a8da71eab1371bf0`；发表：2026-08-28；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于Mayo Clinic的EHR数据开发机器学习临床决策支持系统，用于早期识别六种罕见感染；模型使用HistGradientBoosting和SMOTE，并报告总体AUC为0.947。摘要未涉及算法公平性分析。

限制：仅有摘要；未报告任何亚组公平性指标、差异评估、敏感属性定义或缓解方法，无法判断模型在不同人群中的公平性表现。

判断：摘要聚焦罕见感染早期诊断模型的开发与整体性能评估，未提出算法公平性/差异问题，也未开展亚组公平性测量，因此不符合医学算法公平性纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42691871/)；模型：qoder-cn/dfmodel。

### [Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

- 标识：`p-3f85173155408b67cbb3`；发表：2026-11-24；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究基于HCUP数据开发逻辑回归、随机森林、XGBoost和KNN模型，预测CKD患者90天可预防入院，并按Black与white人群分层比较AuROC、AuPRC及假阴性率，报告了模型性能的种族差异。

限制：证据仅限摘要，无法核实全文的数据处理、模型验证、置信区间及偏倚缓解细节；未提供代码或数据链接。

判断：摘要明确报告CKD可预防入院的ML预测，并按Black/white分层评估AuROC、AuPRC和FNR差异，五项标准均有直接证据。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)；模型：qoder-cn/dfmodel。

### [Cross–Bicipital Groove Double-Row Subscapularis Repair Is Associated With a Lower Incidence of Popeye Deformity After Arthroscopic Tenotomy of the Long Head of the Biceps Tendon](https://europepmc.org/article/PPR/PPR1382236)

- 标识：`p-53bb81063715b824a2cb`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

回顾性队列研究评估肱二头肌长头腱切断术后Popeye畸形与影像学肌肉宽度比及肩胛下肌修复的关系，未涉及人工智能或算法公平性。

限制：仅提供摘要；无AI/ML模型、算法公平性、受保护群体或缓解评估证据。

判断：临床骨科预后研究，非医学算法公平性研究；缺少AI/ML评估、公平性问题和群体分析，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1382236)；模型：qoder-cn/dfmodel。

### [Artificial intelligence-assisted pharmacoepidemiology in pregnancy: a privacy-preserving workflow for bias control in a national primary-care database](https://europepmc.org/article/PPR/PPR1385030)

- 标识：`p-5cad673395593a7e65c7`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

在ADVANCE项目中，研究者提出问题与分析计划，由AI编码代理编写并在本地执行代码，再以Python与Stata双语言实现进行一致性校验。基于THIN Italy妊娠相关记录，围绕19个ATC类别建立统一的妊娠早期暴露窗口与复合结局设计，经5版迭代修正11处缺陷，使可分析人群扩大且漏报率下降。其“bias”指流行病学偏倚，而非算法公平性。

限制：仅摘要可及；偏倚控制指不朽时间偏倚、适应证混杂等流行病学偏倚，未涉及人群分组差异、公平性指标或缓解方法，也无敏感属性分析。

判断：摘要聚焦妊娠药物流行病学分析的偏倚控制与AI编码工作流，未提出算法公平性/差异问题，未定义受保护群体或亚组比较，也无公平性度量或缓解评估；属统计偏倚而非算法公平性，超出范围。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1385030)；模型：qoder-cn/dfmodel。

### [Out-of-Hospital Cardiac Arrest Detection Using Smartwatches: The BECA-S1 Study](https://www.medrxiv.org/content/10.64898/2026.11.30.26369301v1)

- 标识：`p-6100a3118dca79bfe809`；发表：2026-12-02；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究在智能手表PPG与加速度信号上训练循环神经网络检测模拟院外心脏骤停，并采用留一参与者交叉验证评估性能，同时分析性别与时段亚组差异；结果显示男性性别与较低模型性能独立相关，假报警率随时段变化。

限制：仅基于摘要；数据为动脉阻断模拟心脏骤停，样本60人，未验证真实自发OHCA；公平性分析仅涉及性别和时段，未提出或比较缓解措施，全文方法细节未知。

判断：摘要明确给出OHCA检测任务、循环神经网络、按性别/时段的亚组性能分析及留一参与者交叉验证的实证评估，符合五项纳入标准；但仅为摘要筛查，阶段与标签需全文确认。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.30.26369301v1)；模型：qoder-cn/dfmodel。

### [Con-sequins 2026: From mission to momentum.](https://pubmed.ncbi.nlm.nih.gov/42751391/)

- 标识：`p-69102af23c0192b90767`；发表：2026-08-12；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

这是SEQUINS第二届年会（CON-Sequins '26）的会议纪要，汇总了神经病学健康公平领域的会议日程、报告主题、人才培养与传播工作、参会指标及未来优先事项。人工智能仅作为会议主题之一被列举，文中没有针对任何具体算法开展公平性评估、测量或缓解方法研究。

限制：仅有摘要，内容为会议综述与规划，未提供任何算法、数据集、亚组指标或实证评估。

判断：该文是健康公平神经科学会议的纪要，属于会议总结而非特定临床任务下的算法公平性研究。文中虽提及人工智能与卒中种族差异等主题，但未描述任何AI/ML方法的公平性评估、编码或缓解分析，也未给出亚组量化结果，因此不满足五项纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42751391/)；模型：qoder-cn/dfmodel。

### [Relationship of Colchicine Treatment, C-Reactive Protein, and Recurrence After Stroke: A Secondary Analysis of the CONVINCE Randomized Trial.](https://pubmed.ncbi.nlm.nih.gov/43138537/)

- 标识：`p-6d3fa36044a9958f375c`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为 CONVINCE 随机试验的预设观察性二次分析，评估在接受秋水仙碱治疗的近期非重症卒中/TIA 患者中，28 天 C 反应蛋白（CRP）抑制程度与卒中复发及主要心脑血管事件（MACCE）的关系，使用多变量 Cox 回归并按 CRP 分组比较事件率。

限制：摘要未涉及任何 AI/ML 算法、影像或算法公平性评估；仅提供临床疗效亚组分析，无算法偏倚、亚组公平性度量或缓解方法。

判断：主题为秋水仙碱治疗与 CRP 相关的卒中复发临床预后分析，属药物疗效研究，不含 AI/ML 算法评估，也无 algorithmic fairness 问题，明显不属于医学算法公平性范围。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43138537/)；模型：qoder-cn/dfmodel。

### [Multicentre electrophysiology reveals the limits of auditory prediction responses as biomarkers of chronic tinnitus](https://europepmc.org/article/PPR/PPR1380365)

- 标识：`p-7083d5a0c90cb677f55d`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

研究在六个中心用EEG局部-全局范式比较440名慢性耳鸣者与对照的听觉预期加工，发现多数组间差异在调整人口学与听力学因素后减弱，分类AUC仅0.624–0.689且留出验证未复现。

限制：仅摘要；未报告算法公平性、受保护群体或公平性指标；人口学调整属混杂控制，不能替代公平性分析。

判断：该文为耳鸣EEG生物标志物评估，虽涉及分类模型与人口学调整，但未提出算法公平性、差异、编码、缓解或公平性测量问题，也未定义受保护群体，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1380365)；模型：qoder-cn/dfmodel。

### [Causal Machine Learning for Comparative Effectiveness of GLP-1 RA versus SGLT2i in Heart Failure Using Real-World EHR Data](https://www.medrxiv.org/content/10.64898/2026.04.06.26350259v2)

- 标识：`p-74686f43ca9a2920fe6e`；发表：2026-11-30；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用某医院电子健康记录，采用双稳健因果机器学习框架，比较心力衰竭患者启用GLP-1受体激动剂与SGLT2抑制剂的疗效，估计1年全因死亡或心衰住院复合结局的人群平均效应，并做异质性/亚组分析（利尿剂使用、BMI、eGFR）。未涉及任何算法公平性、人群差异或偏倚机制分析。

限制：仅有摘要：为单中心观察性因果推断，无公平性相关分组、指标或缓解方法；亚组仅为临床效应修饰因子，非受保护属性；无法评估编码偏倚或下游差异。

判断：摘要为心衰治疗效果的因果机器学习比较研究，属临床精准医学问题，未提出算法公平性/差异/编码/缓解或公平性度量问题，亚组分析针对临床协变量而非受保护人群属性，不符合五条纳入标准中的公平性要求。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.04.06.26350259v2)；模型：qoder-cn/dfmodel。

### [Breaking Teacher’s Mean Regression Bias: Boundary-Aware Contrastive Distillation for Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/0128-Paper6393.html)

- 标识：`p-75cc99cb6ada1e0686a3`；发表：2026；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

针对内窥镜图像超分辨率中的均值回归问题，提出边界感知对比蒸馏框架：以极端退化样本作为下界排斥模糊伪影，以基于梯度的教师优化输入作为安全上界提取高频先验，从而在知识蒸馏压缩场景下恢复临床细节。

限制：仅提供摘要，未见数据集、评价指标或量化结果；文中"bias"指超分辨率优化的均值回归偏差，不涉及人群或敏感属性的算法公平性；无亚组比较、公平性度量或缓解措施。

判断：该文研究内窥镜超分辨率与知识蒸馏中的均值回归偏差（优化/统计偏差），不涉及任何人群亚组、敏感属性或算法公平性评估，属于通用图像质量与模型压缩问题，不符合医学算法公平性范围。

证据层级：abstract；[来源](https://papers.miccai.org/miccai-2026/0128-Paper6393.html)；模型：qoder-cn/dfmodel。

### [Design and validation of a responsible artificial intelligence-based system for the referral of diabetic retinopathy patients.](https://pubmed.ncbi.nlm.nih.gov/41399713/)

- 标识：`p-763e596269be25e1780a`；发表：2025-12-14；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出RAIS-DR责任型AI糖尿病视网膜病变转诊系统，在1046例本地未见数据上与FDA批准的EyeArt对比，按患者和图像两种粒度评估可转诊DR与全因转诊，并报告人口学子群的Disparate Impact（0.984–1.031）与接近零的Equal Opportunity Difference。

限制：仅有摘要：未列出子群具体属性（种族、性别、年龄等）、各组样本量与置信区间；「贯穿AI生命周期的伦理原则」是否含实质缓解措施无法确认；性能提升倍数与公平性数值均需全文核验。

判断：摘要显示该工作在糖尿病视网膜病变转诊这一临床任务上构建并评估AI系统，明确以DI与EOD量化人口学子群间公平性，并给出实测对比结果，五项标准均有直接证据；子群属性未具体化，故阶段与标签待全文确认。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41399713/)；模型：qoder-cn/dfmodel。

### [Differences in the motor profiles of children and adolescents with ADHD in a clinically referred outpatient sample.](https://pubmed.ncbi.nlm.nih.gov/42484878/)

- 标识：`p-7b5ab905fce6ba7299e2`；发表：2026-07-22；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究分析临床转诊的ADHD儿童与青少年中不同临床亚型与运动缺陷的关系，并比较性别差异。属于临床观察性研究，未涉及人工智能或算法公平性。

限制：仅有摘要，无法获取全文方法与细节；研究对象为临床转诊样本，存在转诊偏倚可能；未评估任何算法、模型或医学AI系统。

判断：文章评估ADHD症状与运动缺陷的临床关联及性别差异，没有AI/ML算法被评估，也没有算法公平性、偏倚测量或缓解问题，故不属于医学算法公平性研究。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42484878/)；模型：qoder-cn/dfmodel。

### [Deep learning to overcome human error and bias in electrode position extraction in tDCS-fMRI studies.](https://pubmed.ncbi.nlm.nih.gov/43117606/)

- 标识：`p-844c33bbb17692276175`；发表：2026-11-25；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出3D U-Net从PETRA MRI自动提取tDCS电极坐标，在54例专家分割及4234幅多中心图像上比较五种U-Net变体，并对比自动、半自动与手动提取相对专家金标准的一致性；无门控U-Net的电极坐标有效产出更高。

限制：摘要仅报告分割、坐标提取及测量一致性结果，未涉及算法公平性、受保护群体或差异评估；标题中的bias指人工定位误差，而非算法偏见。

判断：该文关注tDCS电极位置自动提取和测量误差，虽提及human error and bias，但未提出算法公平性问题、定义受保护群体或开展公平性评估，属于明确的非公平性方法学工作。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43117606/)；模型：qoder-cn/dfmodel。

### [Operative timing predicts postoperative complications after staged reverse total shoulder arthroplasty.](https://pubmed.ncbi.nlm.nih.gov/42248343/)

- 标识：`p-89f9c9d572492abd1497`；发表：2026-06-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究回顾性分析Premier医疗数据库中2016至2020年接受分期双侧反式全肩关节置换术的患者，采用倾向评分匹配及多变量模型，评估两次手术间隔时间与90天手术并发症的关联，并用Metropolis-Hastings算法估计风险转折点（约390天）。

限制：摘要仅涉及手术时机与并发症风险的临床流行病学分析，未涉及任何AI/ML模型的公平性、亚组差异或偏倚机制，也无受保护属性分组比较。

判断：研究主题为分期双侧肩关节置换术的手术间隔与术后并发症关联，属临床结局分析；Metropolis-Hastings仅为统计转折点估计工具，未评估算法公平性或群体差异，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42248343/)；模型：qoder-cn/dfmodel。

### [Community and stakeholder perspectives on the socioecological factors shaping cholera prevention and control in Zambia: A qualitative study](https://www.medrxiv.org/content/10.64898/2026.12.01.26369361v1)

- 标识：`p-8ab2dd7c509138ddd00a`；发表：2026-12-02；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究为赞比亚霍乱防控的定性描述性研究，通过焦点小组、深度访谈和关键知情人访谈（56名参与者），基于社会生态框架进行反思性主题分析，探讨社区与利益相关者对霍乱传播、预防和就医行为的认知，以及污名、费用与可及性等公平相关障碍。

限制：摘要未涉及任何AI/ML算法、模型或数据集，也未开展算法公平性度量、亚组性能比较或偏倚缓解；仅有常规公共卫生服务可及性与污名的定性描述，属于医疗健康不平等而非算法公平性证据。

判断：为非算法类定性公共卫生研究，缺少被评估的AI/ML算法与算法公平性/偏倚测量问题，五项纳入标准均无证据支持，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.01.26369361v1)；模型：qoder-cn/dfmodel。

### [Plausibly Causal Plasma Proteins in Psychiatric Disorders: A Proteogenomic Appraisal](https://www.medrxiv.org/content/10.64898/2026.07.10.26357744v2)

- 标识：`p-a69100e96ac4063ef781`；发表：2026-11-26；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该蛋白基因组学研究结合孟德尔随机化与共定位分析，在UK Biobank 52,615人中评估2,923种血浆蛋白与抑郁、焦虑、双相障碍和精神病性障碍的关联，将1,685个蛋白关联缩减至7个具可信因果证据的蛋白，以CD40最为突出。

限制：仅有摘要；研究为遗传流行病学因果推断，未涉及任何算法公平性、亚组差异或缓解方法，也无公平性指标或分组分析。

判断：摘要聚焦血浆蛋白与精神疾病的因果遗传证据（孟德尔随机化、共定位），虽提及疾病任务与规则化评估框架，但完全没有算法公平性/偏倚/亚组公平性测量问题，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.07.10.26357744v2)；模型：qoder-cn/dfmodel。

### [Care delivery among patients with early-onset versus average-onset cholangiocarcinoma: a nationwide retrospective analysis.](https://pubmed.ncbi.nlm.nih.gov/42787855/)

- 标识：`p-a98a5dce62f4c64586b0`；发表：2026-09-17；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用全国性理赔数据库回顾性比较早发型与平均发病年龄胆管癌患者的诊疗轨迹，发现早发型患者诊断时间更长、≥30天诊断延迟的几率更高，并报告少数族裔与公共保险人群在治疗接受上的差异。

限制：摘要未涉及任何人工智能或机器学习算法的开发、评估或审计；此处所称公平性差异针对诊疗可及性与社会人口学因素，而非算法公平性。仅有摘要，无法核验建模细节、混杂控制与完整结果。

判断：研究虽涉及胆管癌诊疗中的年龄、种族与保险相关差异，但未评估任何AI/ML算法，缺乏算法公平性、偏倚机制或缓解措施问题，属医疗服务差异的流行病学研究，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42787855/)；模型：qoder-cn/dfmodel。

### [Baseline Prognosis and Treatment Benefit From First-Line Immunotherapy Strategies: Target Trial Emulations Across Advanced Solid Tumors](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1)

- 标识：`p-aa1497b8fb9028ca713e`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

利用Flatiron Health电子病历数据，对8,688例晚期实体瘤一线治疗患者开展目标试验模拟，用机器学习模型预测6个月生存作为基线预后，并通过重叠加权伪观测回归检验2年限制平均生存时间（RMST）的疗效差异是否随预测生存变化。结果显示头颈鳞癌和尿路上皮癌中预后较差者从含化疗方案获益更多，而dMMR/MSI-H结直肠癌和BRAF突变黑色素瘤中免疫治疗在各预后层均获益。

限制：仅为摘要，未提及代码、数据可及性或完整建模细节。分析维度为预测预后分层而非受保护属性，未涉及种族、性别、年龄等群体公平性指标，也未定义亚组公平性评价框架。

判断：该研究是治疗效应异质性（按机器学习预测预后分层）的目标试验模拟，虽使用EHR与机器学习模型，但未提出算法公平性/偏倚问题，也未按敏感属性定义群体或开展亚组公平性度量；试验入组不平等属于医疗不平等，不足以构成算法公平性研究，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1)；模型：qoder-cn/dfmodel。

### [Geographic disparities and health inequality evolution in the disease burden of tracheal, bronchus, and lung cancer in Asia: a 33-year longitudinal analysis and future projections.](https://pubmed.ncbi.nlm.nih.gov/41630487/)

- 标识：`p-b2f375465411cf1aac7b`；发表：2026-02-02；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于GBD 2023数据分析1990–2023年亚洲气管、支气管和肺癌负担，采用joinpoint回归、年龄-时期-队列分析、Das Gupta分解、DEA、SII/CI及BAPC预测，报告地区、性别和年龄差异及低HDI地区集中趋势。

限制：仅摘要；非AI/ML算法公平性研究，未评估模型、算法编码或缓解措施；健康不平等指标不能等同于算法公平性。

判断：研究为肺癌流行病学负担与健康不平等分析，虽涉及地区、性别和年龄差异，但未评估AI/ML算法或算法公平性，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41630487/)；模型：qoder-cn/dfmodel。

### [Building sustainable primary healthcare systems: Lessons from Brazil and China.](https://pubmed.ncbi.nlm.nih.gov/42438604/)

- 标识：`p-b834159181bd142c3b0d`；发表：2026-06-07；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为评论性文章，比较巴西与中国基层医疗体系的可持续性，涉及社区嵌入、筹资、连续性、数字工具及城乡/年龄数字鸿沟，并提出面向中低收入国家的整合框架。

限制：摘要仅泛谈数字健康公平与AI工具，未针对具体疾病或医学任务评估算法公平性，也无子组指标、偏倚机制或缓解方法。

判断：文章属卫生体系评论，虽提及数字公平和年龄/城乡差异，但未构成医学算法公平性研究，且不满足评论文章需具备具体疾病/任务与详细算法公平分析的条件。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42438604/)；模型：qoder-cn/dfmodel。

### [Building Bridges: Perspectives of Healthcare Providers and Key Informants on Developing a Peer Navigation Strategy to Improve HIV Care for Latines in a Priority Jurisdiction for the Ending the HIV Epidemic Initiative](https://www.medrxiv.org/content/10.64898/2026.12.01.26369415v1)

- 标识：`p-c50c59acc9067b818c77`；发表：2026-12-02；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于对15名医疗服务提供者和10名关键知情人的深度访谈，探讨在马里兰州一个“终结HIV流行”重点辖区为拉丁裔HIV感染者建立同伴导航策略的障碍、促进因素与机会，并归纳出多层次同伴导航框架。

限制：仅有摘要；属质性访谈研究，未涉及任何AI/ML算法、算法公平性指标或亚组性能测量，不符合本审查范围。

判断：摘要为HIV照护中同伴导航策略的质性访谈研究，虽提及健康差异，但无AI/ML算法被评估，也无算法公平性、亚组指标或缓解措施的实证测量，属范围外研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.01.26369415v1)；模型：qoder-cn/dfmodel。

### [Precision Prevention for Health: The Global Alliance Framework for the Promotion of Physical Activity.](https://pubmed.ncbi.nlm.nih.gov/42768240/)

- 标识：`p-c8269b700002b3865efa`；发表：2026-09-21；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

这是一篇概念性、面向实施的论文，提出以身体活动促进为核心的精准预防框架，整合多组学、数字健康、可穿戴生物传感器与AI分析，强调跨部门合作、公平与文化适配，并主张将该框架作为可检验的实施路径以降低慢性非传染性疾病负担。

限制：摘要仅为概念框架与政策倡议，未提出任何被评估的算法，也未报告数据集、分组指标、公平性度量或实证评测；公平仅以“equity／文化适配／服务不足人群”等概括性表述出现。

判断：该文为公共卫生精准预防的概念框架，虽提及AI分析与公平、弱势人群，但无具体医学任务下的算法公平性评估设计、指标或实证测量，属泛泛的公平与治理表述，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42768240/)；模型：qoder-cn/dfmodel。

### [Association Between Early In-Patient Laxative Use and Poststroke Mortality: A Real-World Nationwide Cohort Study From Taiwan.](https://europepmc.org/article/MED/43131460)

- 标识：`p-d23c407f6e517d3d6e3f`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用台湾全民健康保险数据库，回顾性分析急性缺血性卒中患者入院早期使用泻药与院内死亡、30天死亡及总体死亡之间的关联，采用IPW-ATT加权及双重稳健Cox回归，并按性别、年龄、城市化程度等亚组进行分析。

限制：仅有摘要；该研究为药物流行病学观察性研究，不涉及任何AI/ML算法，也未提出算法公平性、偏倚机制或缓解方法；亚组分析属于疗效异质性分析，而非算法公平性评估。

判断：研究对象为泻药使用与卒中死亡率的临床关联，未涉及AI/ML模型或算法，也没有算法公平性、亚组编码或缓解措施的问题，明显不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43131460)；模型：qoder-cn/dfmodel。

### [The Resource Gadgets Pedagogical Framework: A conceptual model for lecturer-guided mobile learning in resource-constrained nursing education.](https://pubmed.ncbi.nlm.nih.gov/42401106/)

- 标识：`p-db078b76df2c17a7112f`；发表：2026-07-01；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

提出资源受限护理教育中的“资源小工具教学框架”（RGPF），以智能手机为媒介、由教师引导的五步教学设计流程，基于六种学习理论与定性学生数据，强调数字公平保障条件，面向LMIC护理教学。

限制：仅为概念性教学框架，缺少AI/ML算法评估、组间比较数据与定量结果；摘要未提供公平性度量或实证验证细节。

判断：该文属护理教育教学法概念模型，不涉及医学AI算法，也未开展任何算法公平性（亚组指标、偏倚机制或缓解）的实证测量，超出本综述范围。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42401106/)；模型：qoder-cn/dfmodel。

### [Clinical and diagnostic findings, in-hospital outcomes, and long-term survival across encephalitis etiologies: a tertiary center study.](https://europepmc.org/article/MED/43120119)

- 标识：`p-e81565cb6b33e5275fb5`；发表：2026-12-02；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

回顾性单中心研究，比较336例脑炎患者（自身免疫性、副肿瘤性、感染性、未定型）的临床、MRI、EEG与脑脊液表现、院内结局及长期生存，采用Kaplan-Meier与Cox回归，并行探索性标准化死亡比分析。

限制：摘要未涉及任何人工智能或算法模型，也未提出算法公平性、亚组差异或偏倚测量问题；年龄与性别仅作为Cox回归的调整协变量，非公平性属性分析。

判断：该文为脑炎病因学的临床流行病学比较研究，无AI/ML算法被评估，无公平性/差异/编码/缓解或公平性测量问题，属明显离题。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43120119)；模型：qoder-cn/dfmodel。

### [Epicardial Adipose Tissue and Long-Term Outcomes in CMR-Confirmed MINOCA.](https://pubmed.ncbi.nlm.nih.gov/42663365/)

- 标识：`p-eb2c7ed3686c56eea33b`；发表：2026-08-28；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment](https://europepmc.org/article/PPR/PPR1385781)

- 标识：`p-072907431d51b9388a88`；发表：2026-12-04；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Finance and fertility forty years after Warnock.](https://pubmed.ncbi.nlm.nih.gov/41395971/)

- 标识：`p-21d7c3a938e20a6b8d8d`；发表：2025-12-15；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Speech Heterogeneity and Functional Connectivity in Individuals at Clinical High Risk of Psychosis.](https://pubmed.ncbi.nlm.nih.gov/43117736/)

- 标识：`p-97256bd34bbdbfbc7fa3`；发表：2026-12-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Subjective wellbeing and mortality in adults from 25 high-income, middle-income, and low-income countries: a prospective cohort study.](https://pubmed.ncbi.nlm.nih.gov/43139054/)

- 标识：`p-a614a7862e1fe1074621`；发表：2026-12-04；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [A Foundational Exome Resource for Jordan: Regional Ancestry, Novel Variants, and Implications for Clinical Variant Interpretation](https://www.medrxiv.org/content/10.64898/2026.05.23.26353895v2)

- 标识：`p-aafd1a9d60dd6ff1469a`；发表：2026-11-29；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Age moderates resting-state functional connectivity alterations in chronic low back pain](https://www.medrxiv.org/content/10.64898/2026.11.26.26369098v1)

- 标识：`p-fe0d60e55e16e2b3fbd0`；发表：2026-11-29；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Machine Learning Models for Biological Age Estimation From Routine Blood Biomarkers: Systematic Review and Quality Assessment.](https://europepmc.org/article/MED/43123756)

- 标识：`p-11b8ddf0f7728bda9b34`；发表：2026-12-02；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Clinical speech AI for schizophrenia: Diagnostic accuracy of speech- and language-based digital biomarkers in a PRISMA-DTA systematic review and meta-analysis.](https://pubmed.ncbi.nlm.nih.gov/42691873/)

- 标识：`p-2bc7791f7f1b57ae56c3`；发表：2026-08-29；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Capturing clinical heterogeneity: Towards rigorous, transparent, and equitable clustering in real-world healthcare data.](https://europepmc.org/article/MED/43138269)

- 标识：`p-2c7085ff275de1ce8729`；发表：2026-12-04；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Predictors of internet utilization during pregnancy in selected Sub-Saharan African countries: Evidence from multilevel and machine learning analyses.](https://pubmed.ncbi.nlm.nih.gov/43118091/)

- 标识：`p-768c18f2dca1308ff884`；发表：2026-12-01；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Artificial intelligence and computational approaches involving PALB2 gene alterations: a scoping review of variant interpretation and clinical implications.](https://europepmc.org/article/MED/43117627)

- 标识：`p-abfabdd2347d9be47b04`；发表：2026-12-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Clinicians' Ethical Considerations Regarding the Use of Prediction Models in Hand and Wrist Care: A Qualitative Study.](https://pubmed.ncbi.nlm.nih.gov/42700941/)

- 标识：`p-beba0c97bbcebb053fda`；发表：2026-09-06；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Developing a social vulnerability index for antenatal care screening of risk for adverse maternal and perinatal outcomes.](https://pubmed.ncbi.nlm.nih.gov/42322122/)

- 标识：`p-c1b53ead2dcbbfcb2cb7`；发表：2026-06-20；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Proficiency of artificial intelligence in addressing patient frequently asked questions on oral lichen planus.](https://pubmed.ncbi.nlm.nih.gov/42823233/)

- 标识：`p-c4204599e39182adfdaf`；发表：2026-07-07；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Retinal image analysis for clinical translation: From deep learning to foundation models, generalization, and trustworthy deployment.](https://pubmed.ncbi.nlm.nih.gov/42785152/)

- 标识：`p-f2d121102aa350734d15`；发表：2026-09-08；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [AI in clinical diagnostics in dermatology: applications, validation, and real-world use cases.](https://pubmed.ncbi.nlm.nih.gov/42386041/)

- 标识：`p-1552776d1c218b2994e3`；发表：2026-07-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Neurotechnology in Low-Resource Settings: Affordable Innovations in Diagnosis and Rehabilitation.](https://europepmc.org/article/MED/43115944)

- 标识：`p-18ce35d12bab00fa42b5`；发表：2026-11-30；发现：2026-12-05
- 主题：EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Depression Measurement in Autistic Adults and Adults Who Did Not Meet Autism Criteria: Retrospective Psychometric Evaluation of the Patient Health Questionnaire-9 in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.11.24.26368910v1)

- 标识：`p-2ad957d26f5c7aee0ec6`；发表：2026-11-26；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Effect of Varespladib in Patients with Neurotoxic Krait Envenoming: A Subgroup Analysis of the BRAVIO Trial](https://www.medrxiv.org/content/10.64898/2026.11.24.26368895v1)

- 标识：`p-3a76d346d8c0977b0c48`；发表：2026-11-26；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [The healthcare-travel carbon burden of multimorbidity in secondary care, investigations and community dispensing: a closed-cohort study of one million patient-years in NHS Greater Glasgow & Clyde.](https://www.medrxiv.org/content/10.64898/2026.11.26.26368943v1)

- 标识：`p-49739d14cf084f71f3c7`；发表：2026-11-30；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Circulating Tsukushi Predicts Incident Sarcopenia and Functional Decline in Older Adults: A Prospective Cohort Study.](https://pubmed.ncbi.nlm.nih.gov/43000212/)

- 标识：`p-4b1e53a5883dd9a56743`；发表：2026；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Psychometric Evaluation of the GAD-7 in Adults Assessed for Autism and Participating in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.12.02.26368924v1)

- 标识：`p-5a6d2b554fa44439e0cc`；发表：2026-12-02；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Fostering Cultural Safety Through COIL: Evaluating an Indigenous Health Module for Nursing Students in Australia and Canada.](https://pubmed.ncbi.nlm.nih.gov/42423511/)

- 标识：`p-649c24444b3eb4a3e9bd`；发表：2026-07-09；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Automatic cerebral angiographic perfusion analysis](https://www.medrxiv.org/content/10.64898/2026.11.24.26368862v1)

- 标识：`p-aa3e702ee9c51dccac15`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Hard to Halt: Automation Bias in Agent-Driven Sequencing Prior Authorization Workflows](https://www.medrxiv.org/content/10.64898/2026.06.16.26355782v3)

- 标识：`p-f77aa0c0a5e75fcc163a`；发表：2026-12-02；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Peripheral TARC (CCL17) Levels Track Widespread Microstructural Vulnerability in Cognitively Unimpaired Older African Americans](https://www.medrxiv.org/content/10.64898/2026.05.12.26353011v2)

- 标识：`p-f92078e2d59b18b9227f`；发表：2026-11-25；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Stakeholder perspectives on AI-assisted pain assessment in pediatrics: A qualitative study of shared needs and divergent priorities.](https://pubmed.ncbi.nlm.nih.gov/42595203/)

- 标识：`p-0c753989557e4ea72fd3`；发表：2026-08-13；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Development and internal validation of a prognostic meta-model for overall survival after radical cystectomy for bladder cancer: An advance toward individualized postoperative risk stratification and clinical decision-making.](https://pubmed.ncbi.nlm.nih.gov/43131651/)

- 标识：`p-1c8e9394dd2219d89f6b`；发表：2026-12-03；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Hypertension Care and Ischemic Stroke Risk: A Mismatch in Normal-Weight Adults](https://www.medrxiv.org/content/10.64898/2026.11.30.26369342v1)

- 标识：`p-26a12b90ccd12a503a47`；发表：2026-12-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Attention-Deficit/Hyperactivity Disorder and Late-Life Cognitive Impairment.](https://europepmc.org/article/MED/42842281)

- 标识：`p-33fcac18689811780985`；发表：2026-12-01；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Zero-Dose in Pakistan: A Decadal Investigation of the Roots of Incomplete Immunization](https://www.medrxiv.org/content/10.64898/2026.11.27.26369124v1)

- 标识：`p-3c5774d0696d509cf033`；发表：2026-11-29；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Multimodal generative artificial intelligence for dermatologic diagnosis across clinical contexts and skin types.](https://pubmed.ncbi.nlm.nih.gov/42674075/)

- 标识：`p-9be86c64f9a7e41ef217`；发表：2026-08-31；发现：2026-12-05
- 主题：Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Artificial intelligence and causation: from prediction to causal inference in biomedical research.](https://europepmc.org/article/MED/43085651)

- 标识：`p-a701ca6023facdf50f51`；发表：2026-11-25；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Task-Based Sampling of Patient Data for Rigorous Machine Learning/AI Performance Assessment.](https://pubmed.ncbi.nlm.nih.gov/41806049/)

- 标识：`p-ae6a209c2fd881ed161d`；发表：2026-03-10；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Implementation of the Bristol Community Approach to improve vaccine confidence - A realist evaluation](https://www.medrxiv.org/content/10.64898/2026.11.26.26367909v1)

- 标识：`p-b79ce2d7752cae38fdc1`；发表：2026-11-29；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Racial and ethnic variation in exposure to community violence in the year before birth across California from 2007-2018](https://www.medrxiv.org/content/10.64898/2026.11.30.26368785v1)

- 标识：`p-c30cc8423d6236c31e2d`；发表：2026-12-02；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [NeXus as a Community Standard for Data Interoperability in Experimental Materials Science](https://arxiv.org/abs/2612.02200)

- 标识：`p-d757fef5d8837bdf6716`；发表：2026-12-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [The silent partner: A commentary on how artificial intelligence could redefine surgical team dynamics.](https://pubmed.ncbi.nlm.nih.gov/42777288/)

- 标识：`p-e46ef392fb3eea432a11`；发表：2026-08-26；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Predictive analytics and risk stratification models in internal medicine: from risk scores to real-time machine learning.](https://pubmed.ncbi.nlm.nih.gov/42386043/)

- 标识：`p-e909136d9d29afa62ecd`；发表：2026-07-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Gender, acceptability of medically indicated contraception and implications for equitable access to treatment and clinical research in a leishmaniasis-endemic community in Brazil: a mixed-methods study](https://www.medrxiv.org/content/10.64898/2026.11.26.26369048v1)

- 标识：`p-0cc023129ebcd92a6f32`；发表：2026-11-29；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Public Lung Cancer CT Datasets for Artificial Intelligence: Mapping Dataset Reuse and Fit-for-Claim Structural Appraisal.](https://europepmc.org/article/MED/43113965)

- 标识：`p-4e18d20f5ec1b9db8115`；发表：2026-11-30；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Precision medicine in SLE: where we are and where we are going.](https://europepmc.org/article/MED/43106362)

- 标识：`p-5bd1beb980a4e6bfb8e9`；发表：2026-11-28；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Mixture-of-experts in medical foundation models: a scoping review.](https://europepmc.org/article/MED/43108600)

- 标识：`p-9be0a69bd4da6d066f12`；发表：2026-11-30；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Democratising PET: Building affordable, sustainable and equitable PET ecosystems worldwide.](https://europepmc.org/article/MED/43132934)

- 标识：`p-a0e6f946f38590d8d8c3`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Artificial intelligence in organ transplantation within European healthcare systems: A scoping review of model development, validation and clinical implementation.](https://pubmed.ncbi.nlm.nih.gov/42470837/)

- 标识：`p-b9227876e43a4161209a`；发表：2026-07-15；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [The lung as an autoimmune organ: From mucosal tolerance breach to AI-enabled interception.](https://pubmed.ncbi.nlm.nih.gov/42815746/)

- 标识：`p-f1c0e4fb7351dd621e43`；发表：2026-09-30；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Artificial intelligence in metabolic and bariatric surgery: current applications and future direction from the ASMBS Emerging Technology and Procedures Committee.](https://pubmed.ncbi.nlm.nih.gov/42869677/)

- 标识：`p-f7f5819650688dabc3f5`；发表：2026-09-29；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Tutorial: guidance on the use of large language models for medical research.](https://pubmed.ncbi.nlm.nih.gov/42498804/)

- 标识：`p-1beaf1891b7a6ca1fd20`；发表：2026-07-24；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、In-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Collaborative artificial intelligence for the diagnosis and management of acute ischemic stroke.](https://pubmed.ncbi.nlm.nih.gov/41457873/)

- 标识：`p-46b5b1acae12c613deab`；发表：2025-12-29；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、In-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Ethical Risks and Governance Directions of Conversational Artificial Intelligence in Nursing Triage and Patient Education: Shared Foundations and Contextual Differences.](https://pubmed.ncbi.nlm.nih.gov/42535866/)

- 标识：`p-75f3877c99ce552a4912`；发表：2026-07-31；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Digital transformation in intensive care: A risk-management framework for AI-enabled safety-critical infrastructure.](https://europepmc.org/article/MED/43123579)

- 标识：`p-0ff27465d98d66456a1b`；发表：2026-12-02；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Large Language Models (LLMs) in Mental Health: Scoping Review of Clinical Promise, Human Factors, and Implementation Challenges.](https://europepmc.org/article/MED/43115015)

- 标识：`p-379849b771510994e115`；发表：2026-11-27；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [The Hardest Skill in AI Medicine May Be Knowing When Not to Intervene.](https://pubmed.ncbi.nlm.nih.gov/43113993/)

- 标识：`p-8e25b66e697b20a265c4`；发表：2026-11-30；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Ethical Governance of Open Data Across Biomedical Research, Healthcare, and Public Health: Privacy, Equity, Trust, and Controlled Access.](https://pubmed.ncbi.nlm.nih.gov/42752788/)

- 标识：`p-a41feb08ce1876f25ab2`；发表：2026-09-17；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation、In-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Risk Factors and Predictive Models for Gastrostomy Tube Placement After Stroke: A Systematic Review and Meta-Analysis.](https://pubmed.ncbi.nlm.nih.gov/43098281/)

- 标识：`p-0dc76e417e5f7acfc0e8`；发表：2026-11-26；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Baseline Adjustment in Pharmacogenomic Change-from-Baseline Analyses: A Literature Review, Causal Framework, and Estimand-Based Perspective](https://www.medrxiv.org/content/10.64898/2026.11.23.26368790v1)

- 标识：`p-2300e36c1c817e067ffa`；发表：2026-11-30；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [What the Smart Hospital Cannot See: Algorithmic Visibility and the Moral Work of Fundamental Nursing Care.](https://europepmc.org/article/MED/43106693)

- 标识：`p-3c70258c932a2197741f`；发表：2026-11-28；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Operationalizing low back pain phenotypes across health systems: a translational crosswalk between the Berliner Rückenstudie and UCSF REACH.](https://pubmed.ncbi.nlm.nih.gov/43135491/)

- 标识：`p-7a678ec647222b272857`；发表：2026-10-28；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Teleneurocritical Care Beyond the Video Encounter: Building the Geography-Independent Neurocritical Care Unit.](https://europepmc.org/article/MED/43127132)

- 标识：`p-9c1028a67ad4f44ea85c`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [The hidden injuries of work: Institutional invisibility, precarity, and the recognition of occupational harm. A scoping review.](https://pubmed.ncbi.nlm.nih.gov/42892086/)

- 标识：`p-d74a3c1d9b0a604887ba`；发表：2026-10-04；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [The Restored Physician: When Artificial Intelligence Serves Healing Instead of Throughput.](https://europepmc.org/article/MED/43123536)

- 标识：`p-0b0ebc9070896b7e0d8f`；发表：2026-12-02；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Is a tiered classification framework needed for sexually transmitted infections?](https://pubmed.ncbi.nlm.nih.gov/42710521/)

- 标识：`p-b8692caa93bd496e91fe`；发表：2026-09-08；发现：2026-12-05
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [High-Stakes Assessment in Anesthesiology: The Design, Evidence, and Governance of American Board of Anesthesiology Certification.](https://pubmed.ncbi.nlm.nih.gov/42896933/)

- 标识：`p-970b5793c869a58c3bff`；发表：2026-08-01；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Artificial Intelligence in Pharmacovigilance: Guiding Principles from the CIOMS Working Group XIV.](https://pubmed.ncbi.nlm.nih.gov/42645766/)

- 标识：`p-b2a3cad42cdfb649d6d7`；发表：2026-08-26；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Microbial biomarkers of tuberculosis infection and disease in blood: a systematic review and meta-analysis](https://www.medrxiv.org/content/10.64898/2026.03.09.26347934v2)

- 标识：`p-3aadda1c2de33982e799`；发表：2026-12-05；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446)

- 标识：`p-68c5abdf7119f5f4bcd2`；发表：2026-11-25；发现：2026-11-28
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Associations between smart infusion pump-electronic health record interoperability and healthcare outcomes: A systematic review.](https://pubmed.ncbi.nlm.nih.gov/42486746/)

- 标识：`p-bcf31e4c81786347ebd9`；发表：2026-07-22；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Costs and Quality of Care: Disparities in Heart Failure Diagnosis and Care.](https://pubmed.ncbi.nlm.nih.gov/42991853/)

- 标识：`p-bd81de5dae01f79664c9`；发表：2026-03-17；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [From beta thresholds to learned control: machine learning in adaptive deep brain stimulation.](https://pubmed.ncbi.nlm.nih.gov/42777426/)

- 标识：`p-cb14270d1dadaa6172f8`；发表：2026-09-22；发现：2026-12-05
- 主题：Pre-processing Mitigation、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Beyond the field of view: Radiomics and artificial intelligence for organ-specific and systemic disease prediction from localized medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42748665/)

- 标识：`p-d8b79700e8a09086f383`；发表：2026-09-12；发现：2026-12-05
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

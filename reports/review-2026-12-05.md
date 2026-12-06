# 文献人工审核单 · 2026-12-05

共 20 篇。
初筛推荐且渠道符合条件的候选，方法学优先。预印本单独标注。
可按编号回复通过／排除／暂缓，也可填写审核决定与备注并保留编号、证据版本。通过后进入全文精读。
[排除抽查](screening-exclusions.md) · [证据、渠道与已通过的待办](screening-pending.md)

## p-1605fb75b17fe1d8c75b

文章：[Shortcut or Overlap? Separating Demographic Reliance from Genuine Biology in Medical Vision Foundation Models](https://arxiv.org/abs/2611.38022)

审核决定：待审核
审核备注：
证据版本：e542ef216c9c35f17a89ebe4101506f376d4cad3b6177b524eb2518547424c62

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

提出一种区分医学影像基础模型依赖年龄/性别捷径与真实生物学的检验：按年龄和性别匹配患病与健康者，并用随机重分配人口学特征作对照；在视网膜照片和胸片上评估六个基础模型，发现匹配后多数AUC代价低于0.005，部分数据集仍有残差，且微调可能加深捷径。

判断：摘要明确提出人口学捷径公平问题，定义年龄/性别匹配组，提出并实证检验区分捷径与生物学的测试，在六个医学影像基础模型上报告AUC结果，五项标准均有证据。

[初筛证据](https://arxiv.org/abs/2611.38022)

## p-71ab3a3377982c7f2da2

文章：[Normative Anatomical Modelling for Fair Glaucoma Diagnosis in Vision-Language Models](https://arxiv.org/abs/2612.05130)

审核决定：待审核
审核备注：
证据版本：76132f132d29f8320c1ff1f74f02fd879d679e84a23b371ed3734ad4d366f22d

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

该研究将青光眼诊断中的算法公平性问题重新表述为规范解剖建模：视盘大小在人群中系统性变化，若以单一群体平均规范训练视觉语言模型，大视盘中的生理性大杯常被误判为青光眼。作者提出Physio-MoE，从眼底图像推断视盘尺寸表型，并据此对冻结主干上的表型特异LoRA专家进行软门控，且推理时无需人口学标签。研究在三个队列、三种主干上，以AUC和人口学差异指标评估。

判断：摘要明确给出青光眼诊断任务、视觉语言模型算法、公平性指标（FPR差异、DPD、TPR差距）、Race×Gender×Age亚组以及近3万图像九种配置的实证评估，五项标准均有直接证据。

[初筛证据](https://arxiv.org/abs/2612.05130)

## p-8a2e3c69f02146c3f550

文章：[FairEnc: A Fair vision-language model with fair vision and text encoders for glaucoma detection.](https://pubmed.ncbi.nlm.nih.gov/42735617/)

审核决定：待审核
审核备注：
证据版本：7348bf3969dcf591c9cbae02b55b5f3dc33a7dd6d6e9eb78f9349b2d2fa4384b

渠道：CAS 2 区 · 类型：methodology · 证据：abstract

提出FairEnc，一种面向视觉-语言模型的公平预训练方法，用于青光眼检测。文本编码器借大模型生成改变敏感属性的合成临床描述，并以对比对齐学习人口统计不变表示；视觉编码器采用互信息正则化与多判别器对抗去偏的双层策略。在Harvard-FairVLMed上以DPD、DEOdds衡量差异，并在零样本与线性探针下评估，另在私有FairFundus上检验跨域跨模态泛化。

判断：摘要明确给出医学任务（青光眼检测）、被评估算法（视觉-语言模型预训练）、公平性去偏问题（多敏感属性）、受保护群体（种族、性别、族裔、语言）以及在公开与私有数据集上的DPD/DEOdds实证测量，五项标准均有直接证据，属原创方法学贡献。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42735617/)

## p-c04d10cbe8d546d4a78b

文章：[Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis](https://papers.miccai.org/miccai-2026/0352-Paper4867.html)

审核决定：待审核
审核备注：
证据版本：d19f0958ab70cf1b7c98f09f55071578b6db0b661d4ff53b387d24df726c6509

渠道：CCF B · 类型：methodology · 证据：abstract

提出 RESOLVE：面向重度抑郁症诊断的自监督多域脑连接组表征学习框架，融合相关性与相干性双图编码器、拓扑保持重建，并用最优传输对齐子群分布以学习人口学不变表征，在 REST-meta-MDD 上兼顾诊断性能与人口学偏差。

判断：摘要明确给出临床任务（MDD 诊断）、自监督图学习算法、人口学偏差与子群性能不一致的公平性问题、按子群分布对齐的分组设定，以及在 REST-meta-MDD 上的实证评估，五项标准均有据。

[初筛证据](https://papers.miccai.org/miccai-2026/0352-Paper4867.html)

## p-cb10426ca6657e724739

文章：[How Much Randomization Does Equity Monitoring Require? A Power Analysis of Control-Arm Evaluation for Deployed Clinical AI](https://europepmc.org/article/PPR/PPR1384401)

审核决定：待审核
审核备注：
证据版本：a3307958414922ab334c7d365e6719bf53a440780b30e8721acd4a192bcc95fa

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

该文以CLOT试验的对照臂为案例，对已部署临床预测模型的公平性监测开展功效分析，量化种族亚组间C统计量与校准差异的可检测性，并讨论监测面板、多重比较及多站点规模对公平性评估可行性的限制。

判断：摘要明确报告针对已部署临床预测模型的公平性监测功效分析，包含种族亚组、C统计量与校准差异及基于CLOT对照臂的实证计算，满足五项标准；属原创方法学评估。

[初筛证据](https://europepmc.org/article/PPR/PPR1384401)

## p-facd73c0ce5076a25bcc

文章：[Covariate-Stratified Model for Cuffless Blood Pressure Estimation.](https://pubmed.ncbi.nlm.nih.gov/43123742/)

审核决定：待审核
审核备注：
证据版本：c47950325dabcf1308753be09a9ef1ec6ff3d6eac4f34e81d35671b9da50eb6a

渠道：CAS 2 区 · 类型：methodology · 证据：abstract

该研究针对无袖带血压估计中单一全局模型的系统性亚组误差，提出按高血压病史硬分层训练子群模型，并以性别作比较。实验显示分层模型在准确性和推理效率上优于全局模型，亚组误差与偏倚分析表明其缓解了组间预测差异，且仅用PPG即可保持性能。

判断：摘要明确给出无袖带血压估计任务、分层学习算法、组间预测差异与偏倚分析、高血压病史和性别分组，以及实验评估，五项证据齐备；属原始方法学研究，故建议纳入。阶段与标签待全文确认。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/43123742/)

## p-763e596269be25e1780a

文章：[Design and validation of a responsible artificial intelligence-based system for the referral of diabetic retinopathy patients.](https://pubmed.ncbi.nlm.nih.gov/41399713/)

审核决定：待审核
审核备注：
证据版本：ebf752b0b4b7f2db24d5f13a4d1d7300f73ccb53b69be12b65e1392009b91ccb

渠道：CAS 2 区 · 类型：methodology · 证据：abstract

提出RAIS-DR责任型AI糖尿病视网膜病变转诊系统，在1046例本地未见数据上与FDA批准的EyeArt对比，按患者和图像两种粒度评估可转诊DR与全因转诊，并报告人口学子群的Disparate Impact（0.984–1.031）与接近零的Equal Opportunity Difference。

判断：摘要显示该工作在糖尿病视网膜病变转诊这一临床任务上构建并评估AI系统，明确以DI与EOD量化人口学子群间公平性，并给出实测对比结果，五项标准均有直接证据；子群属性未具体化，故阶段与标签待全文确认。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/41399713/)

## p-5ca48dbd0d18fdc259a9

文章：[Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256)

审核决定：待审核
审核备注：
证据版本：f0fca800873640afbf0abbd204be22ccf56b0a49cac7f3832998e24008e652c0

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

基于SEER前列腺腺癌队列，构建并验证多时间跨度竞争风险机器学习预后模型，比较四种机器学习算法与样条回归，并按种族/族裔评估校准；发现剔除种族变量虽不改变区分度，却使Black男性其他原因死亡风险被低估、Asian或Pacific Islander及Hispanic男性被高估。

判断：摘要明确报告前列腺癌死亡预测任务、XGBoost等机器学习模型、剔除种族变量的公平性/校准问题、Black/Asian或Pacific Islander/Hispanic分组，以及交叉验证和时间切分的实证评估，符合五项纳入证据。

[初筛证据](https://europepmc.org/article/PPR/PPR1379256)

## p-35131566396e8530a869

文章：[External Evaluation Reveals Reduced Performance of the PathFX Survival Model in 1018 Patients With Extremity Metastases.](https://pubmed.ncbi.nlm.nih.gov/42171494/)

审核决定：待审核
审核备注：
证据版本：b8241a12d18d8a6c9cfe11d8cdb2d16558eab0a083d4c00bed7b998442dd8bae

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

该研究在外部队列中评估PathFX生存预测模型对长骨转移患者1至24个月生存的预测性能，并按社会人口学、临床和时间亚组比较AUC、校准、Brier评分及决策曲线，发现女性判别较好、非白人患者表现较差且校准斜率更平，提示模型存在亚组性能差异并需重新校准或重建。

判断：摘要明确报告对PathFX生存预测模型进行外部评估，并按种族 ethnicity、性别等预设亚组比较判别、校准和误差分布，符合医学任务、算法评估、公平性问题和经验测量五项标准。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42171494/)

## p-496389542d1f90ac8172

文章：[Sex-specific clinical history improves disease prediction while revealing context-dependent effects on fairness in multimorbid populations.](https://pubmed.ncbi.nlm.nih.gov/42800405/)

审核决定：待审核
审核备注：
证据版本：2e335f831f7eae1e1cda925198a8899b75f5790c2fca07695e561edaac0a2310

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

基于PLCO队列约15.5万人，比较共享预测因子+生物性别模型与加入性别特异性临床史XGBoost模型，评估多病共存下的判别、校准、临床效用及两性公平性。结果显示预测性能提升不必然缩小性别差异，且效应随疾病表型和多病负担变化。

判断：摘要明确给出医学预测任务、XGBoost算法、性别公平问题、女性/男性分组及判别/校准/效用/公平性的实证评估，并报告阴性/情境依赖的公平性发现，满足五项标准。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42800405/)

## p-69b61ef485d01d15abf2

文章：[Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

审核决定：待审核
审核备注：
证据版本：c1894dc39e7a837b91f47e2773d3d2976529944f6b7204fa9e536667f864f598

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究基于UK Biobank（N=327,923）与All of Us（N=177,104），评估将多基因风险评分（PRS）纳入心血管疾病风险预测（QRISK3、PCE）时的算法公平性。研究按年龄、性别、族裔和地区剥夺程度分组，采用准确率平等、机会均等、条件使用准确率平等与治疗平等四项指标，比较PRS单独使用及作为中危人群风险增强因素的公平性表现，发现PRS未明显加剧差异。

判断：摘要明确显示：以心血管疾病风险预测为临床任务，评估PRS与QRISK3/PCE等算法工具，提出算法公平性度量问题，定义年龄、性别、族裔与地区剥夺等分组，并在两个队列中实施四项公平性指标的经验评估，五项标准均有明确证据。

[初筛证据](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

## p-6b95c07b99b01631aede

文章：[Conformal uncertainty quantification to evaluate predictive fairness of foundation AI model for skin lesion classes across patient demographics.](https://pubmed.ncbi.nlm.nih.gov/41458068/)

审核决定：待审核
审核备注：
证据版本：d6e3ac148cc304b06c9fe9c443ab85bc665b43aa96d12ac9febabac8e046735d

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

该研究用保形分析（conformal analysis）量化ViT基础模型（Google DermFoundation）在皮肤病变分类中对性别、年龄、族裔群体的预测不确定性，论证可将总体覆盖率保证与个体不确定性分数用作公平性评估指标，并对比训练期动态F1采样（类别不平衡缓解）对不确定性量化的影响。

判断：摘要明确给出医学任务（皮肤病变分类）、被评估的ViT基础模型、按性别/年龄/族裔考察的公平性评估问题、明确群体属性，以及在公开基准数据上开展的保形不确定性实证测量（含有无采样缓解的对比），五项标准均有直接证据。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/41458068/)

## p-8bc663d2562c0d93629c

文章：[Development and internal validation of a machine learning model for work-related sick leave in Brazilian workers with mental disorders.](https://pubmed.ncbi.nlm.nih.gov/42800406/)

审核决定：待审核
审核备注：
证据版本：00087b834b8812e53c433647a7e9fd2abe120834add7e364f580631a59d381ca

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

该研究基于巴西SINAN工作相关精神障碍通报数据（21,601条），构建并内部验证弹性网、随机森林和XGBoost模型预测病假，随机森林为冠军模型；并评估性别、种族/民族、教育程度和地区的亚组公平性，发现黑人及中等教育人群AUC较低，提示需校准与公平审计。

判断：摘要明确报道ML模型开发与内部验证，并按性别、种族、教育、地区进行亚组歧视度评估，发现黑人和中等教育人群AUC较低，满足五项证据标准，建议纳入。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42800406/)

## p-d9adc80981ad597b6565

文章：[Benchmarking electrocardiogram foundation and task-specific models for occlusive myocardial infarction detection and culprit vessel localisation](https://www.medrxiv.org/content/10.64898/2026.12.01.26368299v1)

审核决定：待审核
审核备注：
证据版本：25c04d60b3476d859658c4d393ad363281aaaf0319bab9a72a69cd7945d29dd4

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究在17,958份心电图、17,016例冠脉造影患者上基准测试17个ECG基础模型和4个任务特定模型，用于闭塞性心肌梗死检测及罪犯血管定位，并报告年龄/性别亚组公平性差异：4个模型在≥65岁男性中判别力最低。属任务特定模型评估，公平性为次要分析。

判断：摘要明确包含临床任务、ECG基础/任务特定模型、公平性评估、≥65岁男性亚组及患者级交叉验证/留出测试，满足五项初筛证据；但公平性分析仅一句，需全文确认其深度。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.01.26368299v1)

## p-1522800ab1700f04cf16

文章：[Classification of Parkinson's Disease Status From Sustained-Vowel Acoustic Features: A Participant-Level Machine Learning Benchmark](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2)

审核决定：待审核
审核备注：
证据版本：3ede412a93499fe26b01e09fe844badb40b224177b291e57a2850acf2c2608bf

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

基于公开持续元音声学特征数据集（252名参与者）构建参与者级帕金森病分类基准，比较五种分类器，采用bootstrap置信区间、重复划分与SHAP稳定性评估，并检验性别混杂：声学特征可预测性别（AUROC 0.96），男性对照被误分类更多，去除性别相关特征均值后XGBoost AUROC降至76.5%。

判断：摘要明确给出医学任务（语音帕金森病分类）、被评估的机器学习模型、性别混杂/偏倚的公平性测量问题、按性别分层的分组分析，以及实际执行的参与者级经验评估（bootstrap、重复划分、性别分层与特征归因稳定性），五项证据齐备，属任务特异的公平性审计基准。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2)

## p-83662fe47b880b9eab76

文章：[Patient-wise evaluation of sleep-disorder classifiers on the CAP Sleep Database: a benchmark, record-wise inflation, and recording-system and age confounds](https://arxiv.org/abs/2611.39604)

审核决定：待审核
审核备注：
证据版本：d4c91a0333a3b575d91a9d769efca51da42954f17a76fe7c36e9cd9906cf62d1

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

在CAP睡眠数据库上对睡眠障碍分类器进行患者级基准评测：改为患者级交叉验证后，四种已发表方法的平衡准确率从0.680-0.991骤降至0.177-0.415；并量化记录系统与年龄混杂被特征编码的程度（健康对照中识别记录系统的AUC由1.000降至0.852，未被消除）。

判断：摘要同时给出睡眠障碍临床分类任务、被评估的分类器及四种再实现方法、记录系统与年龄混杂被编码的测量、以及患者级交叉验证的实证对比结果，五项标准均有直接证据；属基准与偏倚机制类评测，非纯综述。

[初筛证据](https://arxiv.org/abs/2611.39604)

## p-45e51f22d54867f305e7

文章：[Evaluating algorithmic fairness in the performance of the AHA PREVENT equations versus pooled cohort equations among single-race and multiracial populations.](https://pubmed.ncbi.nlm.nih.gov/42828276/)

审核决定：待审核
审核备注：
证据版本：4c6e4d45d8ce5ab0e081eb8074b2f80cd59c0b64448c323361f8fda5c3da8392

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

该研究基于加州大型整合医疗系统2010–2023年电子健康记录，纳入298,276名40–79岁患者，比较AHA PREVENT与PCE方程在单一种族及细分多种族人群中的ASCVD风险预测性能与算法公平性，采用Disparate Impact、平均几率差(AOD)与机会均等差(EOD)三项指标。结果显示PREVENT在三个公平性指标上均优于PCE，但多种族亚组AUC存在差异（0.692–0.793）。

判断：摘要明确给出五项要素：ASCVD发病风险的临床预测任务；被评估的AHA PREVENT与PCE模型；以DI、AOD、EOD衡量的算法公平性问题；按单一种族与细分多种族定义的群体；以及实际实施的性能与公平性实证比较。属于任务特异的原始公平性审计（含阴性/阳性比较结果），符合纳入标准。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42828276/)

## p-847a116b4d481bdee963

文章：[Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit](https://europepmc.org/article/PPR/PPR1383506)

审核决定：待审核
审核备注：
证据版本：222baa38b053753e8f3e4d52cc8eb2c258b31d60972819f13d804fbf9b0013c3

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究用24个合成成人神经创伤病例，在中性、低患者过错和高患者过错框架下审计5个开源LLM的手术建议，比较标准提示、显式去偏提示和指南锚定提示；分析21,600次输出，发现平均序数效应小但二元建议翻转呈方向性不对称，指南锚定可改善二元稳定性。

判断：摘要明确以TBI手术建议为临床任务，审计5个开源LLM在患者过错框架下的反事实稳定性，并比较去偏与指南提示；含21,600次输出和翻转分析，满足五项标准。

[初筛证据](https://europepmc.org/article/PPR/PPR1383506)

## p-3f85173155408b67cbb3

文章：[Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

审核决定：待审核
审核备注：
证据版本：5613987b40d343bdb01c4736d14ab1735fab9fdfbb9e81cd5077840d114c6501

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究基于HCUP数据开发逻辑回归、随机森林、XGBoost和KNN模型，预测CKD患者90天可预防入院，并按Black与white人群分层比较AuROC、AuPRC及假阴性率，报告了模型性能的种族差异。

判断：摘要明确报告CKD可预防入院的ML预测，并按Black/white分层评估AuROC、AuPRC和FNR差异，五项标准均有直接证据。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

## p-6100a3118dca79bfe809

文章：[Out-of-Hospital Cardiac Arrest Detection Using Smartwatches: The BECA-S1 Study](https://www.medrxiv.org/content/10.64898/2026.11.30.26369301v1)

审核决定：待审核
审核备注：
证据版本：68389668d1b939de14f1689772d3428e85ee0a2290e76c05c15d71ec444ba35e

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究在智能手表PPG与加速度信号上训练循环神经网络检测模拟院外心脏骤停，并采用留一参与者交叉验证评估性能，同时分析性别与时段亚组差异；结果显示男性性别与较低模型性能独立相关，假报警率随时段变化。

判断：摘要明确给出OHCA检测任务、循环神经网络、按性别/时段的亚组性能分析及留一参与者交叉验证的实证评估，符合五项纳入标准；但仅为摘要筛查，阶段与标签需全文确认。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.30.26369301v1)

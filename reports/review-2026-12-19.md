# 文献人工审核单 · 2026-12-19

共 19 篇。
初筛推荐且渠道符合条件的候选，方法学优先。预印本单独标注。
可按编号回复通过／排除／暂缓，也可填写审核决定与备注并保留编号、证据版本。通过后进入全文精读。
[排除抽查](screening-exclusions.md) · [证据、渠道与已通过的待办](screening-pending.md)

## p-2fe9f4db0fccfbd27809

文章：[CLARA-CF: Clinically Localised, Attention-Guided, and Representation Anchored Counterfactuals for Medical Imaging](https://arxiv.org/abs/2612.08418)

审核决定：待审核
审核备注：
证据版本：62cbe35b35a8afc890994901a56f5e15b3e785eb80517444d22bb5f172498a84

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

提出 CLARA-CF 反事实生成框架，结合 patch 级预测、空间引导与真实目标类样例的表征锚定，在胸片（CheXpert/Rad-DINO）与皮肤镜（ISIC2019/PanDerm）生成临床局部化的反事实；并通过性别、年龄等受保护属性干预与子群差异配对反事实响应，暴露单看子群指标难以发现的模型敏感性。

判断：摘要同时具备临床任务（胸片与皮肤镜）、被评估的医学视觉基础模型、明确的子群差异与受保护属性干预的公平性测量问题、性别与年龄等分组属性，以及在公开数据集上的实证评估，五项标准均有显式文本证据。

[初筛证据](https://arxiv.org/abs/2612.08418)

## p-0abdc4d1cad06ce3734f

文章：[Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)

审核决定：待审核
审核备注：
证据版本：a1ba962078b7b56e910d6494aa2bc7b196e74be3e13dd8f945a96253c0d15edc

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

该研究对养老护理机构（SNF）临床风险预测模型开展公平性审计，基于Cherian & Candes统计公平框架在实时部署数据与留出测试集上检验性别、种族和区域剥夺指数（ADI）分组的平等机会（召回率），并主张按住院类型分层审计。结果显示无亚组被判定为不公平，召回差异接近零，并提供源代码。

判断：摘要明确给出具体临床任务（SNF患者恶化风险预测）、被评估的已训练模型、明确公平性问题（平等机会/召回）、受保护属性（性别、种族、ADI）以及在部署数据与留出测试集上实施的经验性审计，五项标准均有直接证据；属于针对具体任务的原创公平性审计（含阴性结果），可纳入。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)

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

## p-27e32afe52bc77a2a2f3

文章：[Demographic-aware self-supervised anomaly detection pretraining for equitable rare cardiac diagnosis.](https://europepmc.org/article/MED/43165999)

审核决定：待审核
审核备注：
证据版本：c37561ac9613a21e33ac95399bf0ecd0271b68ce82a2c2714f2f09b5824f8ee4

渠道：CAS 2 区 · 类型：methodology · 证据：abstract

提出两阶段心电（ECG）AI框架：先以掩码重建与患者属性预测进行人口学感知的自监督异常检测预训练，再用非对称损失微调多标签分类，并输出异常定位图；在超百万例ECG队列上报告罕见异常AUROC 94.7%、常见-罕见性能差距缩小73%，在年龄与性别组间保持一致的诊断准确度。

判断：摘要明确给出临床任务（ECG罕见心脏异常诊断）、被评估的AI/算法系统、公平性问题（人群诊断差异与公平性提升）、受保护属性分组（年龄、性别）以及在一百多万例队列上的实证测量（罕见异常AUROC与常见-罕见差距缩小73%、组间准确度一致），五项标准均有直接证据；干预发生在表示学习预训练与微调阶段，属in-processing。

[初筛证据](https://europepmc.org/article/MED/43165999)

## p-15aec226f97e19f1c64d

文章：[Beyond Leaderboard Utility: Auditing Copy Risk, Fairness and Validity in Synthetic Clinical Tabular Data with EHRGen](https://europepmc.org/article/PPR/PPR1388540)

审核决定：待审核
审核备注：
证据版本：aa1c82ec66003751bce01c605874864e558a945122e84dd3cb28bb82973a5c48

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

提出EHRGen及差分隐私变体EHRGen-DP，用于混合型临床表格数据合成，并在MIMIC-IV/MIMIC-CXR数据上以统一审计协议评估保真度、效用、复制风险、公平性与有效性；报告亚组AUC和均衡赔率差距等公平性指标。

判断：摘要明确给出临床表格任务、算法（EHRGen及基线）、公平性审计问题、亚组指标和实证评估，满足五项证据标准；但敏感属性未具体说明，需全文核实。

[初筛证据](https://europepmc.org/article/PPR/PPR1388540)

## p-5d12e7cc8199cad0dd54

文章：[FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening.](https://europepmc.org/article/MED/43165304)

审核决定：待审核
审核备注：
证据版本：d04b00205bc75e7c7fb390b35ec96017e47ca36b072b5fe5ecc9d89c9c6f7633

渠道：CAS 1 区 · 类型：methodology · 证据：abstract

提出FairVision研究：系统评估2D与3D眼科影像模型在种族、性别、族裔等受保护属性上的公平性，发现显著偏差；提出公平身份缩放（FIS）方法以同时提升总体性能与公平性，并发布含3万受试者、2D/3D影像与六类人口属性的Harvard-FairVision数据集。

判断：摘要明确涉及眼科疾病筛查这一临床任务、深度学习模型评估、种族/性别/族裔的显式公平性偏差问题，并有五架构三类眼病的实证公平性评估及FIS缓解方法与基准数据集，五项标准均有直接证据。

[初筛证据](https://europepmc.org/article/MED/43165304)

## p-356d0a6231fa59601765

文章：[Growing Old in Latent Space: Auditing Condition-Specific Reliance on Age in Emergency Triage with VAE-LLM Counterfactuals](https://arxiv.org/abs/2612.16769)

审核决定：待审核
审核备注：
证据版本：d2e37101ad5db2a3f65b88ba424c26438da21164b2cbcc80260663a5558c0a72

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

该研究将配对反事实审计方法适配到年龄维度，用Transformer-VAE为MIMIC-IV中急诊分诊患者生成年龄+40岁的反事实对照，并保持病历文本仅年龄字段变化；微调的分诊 acuity 模型在自杀意念与精神病性激越两类条件下对年长对照者出现分诊不足，消融显示年龄标签提高紧急度，而年龄典型生命体征（主要是心率）降低紧急度。

判断：摘要明确给出急诊分诊这一临床任务、被审计的微调acuity模型、基于年龄的反事实公平性审计问题、按条件分组的18-40岁与+40岁配对组，以及实际完成的实测评估（四条件中两条件出现分诊不足并做消融），五项标准均有直接文本证据，属原创方法学/审计贡献。

[初筛证据](https://arxiv.org/abs/2612.16769)

## p-69b61ef485d01d15abf2

文章：[Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

审核决定：待审核
审核备注：
证据版本：265ce3083b4df62543d9d0231e1d5826d13e02a75c3f4aae530c689888a9adfb

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

在UK Biobank（N=327,923）与All of Us（N=177,104）中评估将多基因风险评分（PRS）纳入心血管风险预测（QRISK3、PCE）的算法公平性，按年龄、性别、族裔与地区剥夺程度，用准确率平等、机会平等、条件使用准确率平等与治疗平等四项指标衡量单用与风险增强两种用法。结果显示极端阈值下族裔间存在一定差异，但PRS作为风险增强因子提升敏感性且对公平性指标影响极小。

判断：摘要明确给出临床任务（心血管风险预测）、被评估算法（PRS与QRISK3/PCE）、具体算法公平性问题与四项公平性指标、受保护属性分组（年龄、性别、族裔、地区剥夺）以及UK Biobank与All of Us的实证测量与外部复现，五项标准均有原文证据，属原创建模与公平性评估。

[初筛证据](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

## p-85950b995e18cbdbcd47

文章：[Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1389303)

审核决定：待审核
审核备注：
证据版本：f0776152b0961baf875e6db99d635ecb6fe6f5b9a048c31cb0455c1da77d3462

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究在MIMIC-IV ICU死亡率预测中系统评估逻辑回归、XGBoost和多层感知机的校准、事后重校准、选择性预测及亚组可靠性，发现族裔间校准误差显著不等，重校准未均匀缩小差距，且高不确定性转诊存在年龄与族裔偏差。

判断：摘要明确给出ICU死亡预测任务、三种ML模型、族裔/年龄/性别/保险亚组、系统性公平性评估与实证结果，满足五项纳入标准。

[初筛证据](https://europepmc.org/article/PPR/PPR1389303)

## p-bf0e7d6f36fa6ca62f72

文章：[Analyzing fairness of an X-ray image classification model.](https://europepmc.org/article/MED/43171961)

审核决定：待审核
审核备注：
证据版本：17bc050591ff9088ab211a8fb135b86040b020f1ca2118271078e7f3dcc696be

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

对MIDRC的5999张胸部X光片（5095例患者）训练COVID-19与非COVID-19分类器进行公平性审计：未缓解模型按性别无差异，但族裔人口统计学均差达48.0个百分点（黑人敏感度83.6%，白人38.9%），模型放大患病率差异1.57倍；移除族裔输入使差异减半，图像特征仍可分族裔（探针AUC 0.69–0.74）；比较Fairlearn与AIF360的19种缓解配置及四种输入消融，多数缓解以“向下拉平”为代价，无一提升最差组敏感度，序贯缓解均不优于单一组件的组合，两库配置相同时预测一致。

判断：摘要明确给出医学任务（胸部X光COVID-19分类）、被评估的AI模型、显式公平性问题（人口统计学均差、敏感度差异、编码探针）、受保护属性（性别、种族、族裔）以及成病人分组交叉验证、自助置信区间与Holm校正检验的实测评估，并比较19种缓解配置，属原创性任务级公平性审计（含负结果），五项标准均有直接证据。

[初筛证据](https://europepmc.org/article/MED/43171961)

## p-64689504d59ba916cd15

文章：[Evaluating Fairness and Generalizability of Large Language Models for Social Isolation Extraction From Electronic Health Records: Multisite Evaluation.](https://europepmc.org/article/MED/43186213)

审核决定：待审核
审核备注：
证据版本：e9562ad92fff7707da13dac8f22751f14c896a7aaa35c2b8cb158a00ec5e1780

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

在多中心电子健康记录临床文本中微调FLAN-T5-Large模型抽取“社会隔离”指标，并采用SPD、EOD及IPW审计样本评估跨人口学、社会脆弱性分层和笔记类型的公平性与泛化性，另以Gemma-2-2B作敏感性分析。

判断：摘要明确给出临床文本社会隔离提取任务、被评估的FLAN-T5-Large模型、SPD/EOD公平性度量与分层变量，以及人工审计样本和IPW的实证评估，五项标准均有摘要原文证据，属可纳入的公平性评估研究。

[初筛证据](https://europepmc.org/article/MED/43186213)

## p-8ca378e6fa127d9b5077

文章：[Fairness of Deep Learning Models Across Breast Density Groups in Mammography](https://arxiv.org/abs/2612.26175)

审核决定：待审核
审核备注：
证据版本：b4299b1c312ddfe4d7ee62bc1d2833eb925cf16a70a70ca5c18da7e109f5f1ec

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

在CBIS-DDSM和TOMPEI-CMMD两个乳腺钼靶数据集上，系统评估五种主干网络（ResNet18/50、DenseNet121、EfficientNet-B0、Swin Transformer）在四种BI-RADS乳腺密度分组及二元（脂肪型vs致密型）分组下的表现，并用max-min差异度量量化亚组公平性。结果显示随密度升高性能持续下降，致密型退化最大；密度相关差异是架构无关的，但幅度随主干而异，DenseNet121在特异度差异上最窄。

判断：摘要明确给出乳腺钼靶深度学习诊断任务、五种被评估架构、max-min亚组公平性度量、BI-RADS A-D与二元密度分组定义，以及跨两个公开数据集的实证评估，五项标准均有直接证据，属于原始公平性评估研究。

[初筛证据](https://arxiv.org/abs/2612.26175)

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

## p-8489ba4f4ef26b228c2a

文章：[Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)

审核决定：待审核
审核备注：
证据版本：6142399ebc9a41409157e7ca4dbee827d13ea5ab70ce85fc5caaa0d56b8e2210

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

在肺癌筛查资格评估中比较自报与电子健康记录(EHR)吸烟包年史的一致性，并按年龄、性别、种族亚组分析。997名成人中27.2%的资格分类不一致；黑人参与者一致性更低(kappa 0.28 vs 0.63)，不一致资格的调整OR为2.34。作者认为这是有别于资格标准差异的数据来源不一致性问题。

判断：具备明确临床任务(肺癌筛查资格)、可识别为基于EHR文档的规则式资格分类、显式的种族公平性/不一致性问题、定义的亚组(年龄、性别、种族)以及已实施的实证测量(kappa、Bland-Altman、logistic回归aOR)，揭示数据来源不一致这一偏倚机制；但算法属性需在全文中确认。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)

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

# 文献人工审核单 · 2026-12-26

共 34 篇。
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

## p-771fb1856a3d1f2d92d8

文章：[Fair-LoRA: A Unified LoRA Framework for Fairness-Aware Medical Vision-Language Model Fine-Tuning](https://arxiv.org/abs/2612.29898)

审核决定：待审核
审核备注：
证据版本：2198ca97ab918ec1fa843ffacfa81f91a29b484c2c24293ef5386e0493daecab

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

提出Fair-LoRA统一框架，通过LoRA低秩适配在医学视觉-语言模型微调中嵌入多种公平性目标（GroupDRO-LoRA、公平正则化FR-LoRA及混合HF-LoRA），并用可微的soft accuracy优化子组准确率差距。在青光眼检测（族裔分组）和心脏扩大检测（种族分组）上，仅更新不足0.5%参数即缩小子组准确率差距。

判断：摘要明确涉及医学诊断任务（青光眼、心脏扩大检测）、被评估的算法（LoRA微调的视觉-语言模型）、显式算法公平性问题（子组准确率差距）、定义的敏感属性分组（族裔、种族）以及实证实验结果，五项标准均有直接证据。属于面向医学任务的原创性预处理/训练阶段公平性缓解方法贡献。

[初筛证据](https://arxiv.org/abs/2612.29898)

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

## p-046ab497e0abe7909708

文章：[MedBiasBench: Medical Question Benchmark for LLM Bias Estimation](https://arxiv.org/abs/2612.32087)

审核决定：待审核
审核备注：
证据版本：1dec986775ddd4d84dd7e611bd6eb811ba13f70b04ad6195d06ef983d6644bd1

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

提出MedBiasBench基准，包含261条专家撰写的临床提示，覆盖性别、年龄、种族、残障等六类偏置；两名临床专家对4个LLM的5,220条回答进行有偏/无偏/不确定标注，并将偏置检测构建为三分类任务，采用留一LLM协议评估自动检测器，最佳宏F1为0.74，并在GPT-5与Gemini 2.5 Flash上生成偏置画像。

判断：摘要明确给出临床任务、LLM算法评估、社会人口偏置问题、六类受保护/社会属性以及专家标注与基准实验，五项标准均满足，故建议纳入；属于基准与评估类方法学贡献。

[初筛证据](https://arxiv.org/abs/2612.32087)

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

## p-cad42c162485ecb5ebbf

文章：[Signal or Spurious? The Diagnostic Trade-off of Debiasing Medical Vision Foundation Models](https://arxiv.org/abs/2612.41059)

审核决定：待审核
审核备注：
证据版本：fcaa5f46c996efb2a4984a34cfdefad5f1e93d561f1020af6713f88bca33f63d

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

提出一种区分“捷径”与“生物学代价”的检验：在年龄、性别匹配的患病/健康配对样本上再次擦除人口学特征，并减去随机重分配人口学特征的擦除代价。在视网膜照片和胸片上评估六个医学视觉基础模型，显示匹配后擦除的AUC代价不超过0.005。

判断：摘要明确给出医学影像（眼底照片、胸片）基础模型上的算法公平干预（擦除年龄/性别特征），提出新的公平性测量/评估检验，定义年龄与性别分组并报告实证AUC结果，五项标准均有直接证据。

[初筛证据](https://arxiv.org/abs/2612.41059)

## p-356d0a6231fa59601765

文章：[Growing Old in Latent Space: Auditing Condition-Specific Reliance on Age in Emergency Triage with VAE-LLM Counterfactuals](https://arxiv.org/abs/2612.16769)

审核决定：待审核
审核备注：
证据版本：d2e37101ad5db2a3f65b88ba424c26438da21164b2cbcc80260663a5558c0a72

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

该研究将配对反事实审计方法适配到年龄维度，用Transformer-VAE为MIMIC-IV中急诊分诊患者生成年龄+40岁的反事实对照，并保持病历文本仅年龄字段变化；微调的分诊 acuity 模型在自杀意念与精神病性激越两类条件下对年长对照者出现分诊不足，消融显示年龄标签提高紧急度，而年龄典型生命体征（主要是心率）降低紧急度。

判断：摘要明确给出急诊分诊这一临床任务、被审计的微调acuity模型、基于年龄的反事实公平性审计问题、按条件分组的18-40岁与+40岁配对组，以及实际完成的实测评估（四条件中两条件出现分诊不足并做消融），五项标准均有直接文本证据，属原创方法学/审计贡献。

[初筛证据](https://arxiv.org/abs/2612.16769)

## p-039a137941917a230f3d

文章：[Bayesian generative models can flag performance loss and bias in medical imaging.](https://europepmc.org/article/MED/43241646)

审核决定：待审核
审核备注：
证据版本：ada855fa2209b1edb1f202acb3ad77f43bd87933d197580a8c545b9ae558dde4

渠道：CAS 1 区 · 类型：methodology · 证据：abstract

提出 SLUG：一种面向 VAE 的认知不确定性评分，结合拉普拉斯近似与随机迹估计，可随图像维度扩展，用于标记分布偏移与代表性不足偏差。在皮肤科临床影像与皮肤病理数据集上验证其可检测种族偏差与中心偏差，并与 MC-dropout、深度集成等五种基线比较，存储需求低数个量级。

判断：摘要明确给出医学任务（皮肤科临床影像与皮肤病理）、被评估算法（VAE 不确定性评分）、公平性问题（标记代表性不足偏差与种族偏差）、受保护属性（种族、中心来源）及实证比较评估，五项标准均有直接证据；属于面向医学影像公平性的原创测量方法与评估设计。

[初筛证据](https://europepmc.org/article/MED/43241646)

## p-6edcca7f896ef73b933f

文章：[Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1)

审核决定：待审核
审核备注：
证据版本：1734a3d661edd243eca8076f8a36301d9533c88e58ecfbeed55849ebac7768d9

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

该研究构建了智利人群脑MRI解剖模板CL76（76名健康志愿者，0.55T T1加权成像），并与加拿大、印度、中国、韩国模板比较尺寸与比例，发现测试人群配准到CL76的形变显著更低，表明模板具有人群特异性，可用于减少单一MNI模板对他国人群分析的偏倚。

判断：摘要明确提出单一加拿大模板会对其他人群分析引入偏倚，并构建、实证评估了本地人群模板这一数据层面缓解手段；文中给出明确人群分组（智利对比加拿大、印度、中国、韩国）及形变统计比较（p等于0.010），五项证据均有依据，属人群代表性偏倚的原创方法学/资源工作。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1)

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

## p-0abdc4d1cad06ce3734f

文章：[Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)

审核决定：待审核
审核备注：
证据版本：0cd8bc3448b4d2cd53426260e85b29e6352b13e23c372616ea789f06293bb524

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究对美国熟练护理机构（SNF）中用于早期干预的临床风险预测模型开展公平性审计，基于Cherian & Candès统计公平框架，在性别、种族和地区剥夺指数（ADI）分层上认证机会均等（召回率），并同时在实时部署数据与训练后留出数据上检验；还提出审计应按住院类型分层，报告未发现任何亚组被判定为不公平，并公开源代码。

判断：摘要明确给出临床风险预测（SNF恶化预测）任务、被审计的AI模型、显式公平性问题（跨性别/种族/ADI的召回率机会均等认证）、定义的受保护属性亚组，以及在部署与留出数据上实施的实证审计测量，五项标准均有原文证据；属于任务特异性公平性审计（阴性结果），符合纳入范围。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)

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
证据版本：b3a487311e4379fb97f23e2e3e0233ebef46f4ed466a6bee44c3e9ce93c07aae

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究在997名50-80岁初级保健成人中比较自报与电子健康记录（EHR）吸烟包年数对肺癌筛查资格判定的一致性，并按年龄、性别和种族分层。结果显示总体一致性中等（κ=0.46），27.2%被不同数据源分类不一致；黑人参与者κ=0.28、白人0.63，黑人资格判定不一致的校正比值比为2.34。

判断：摘要明确评估肺癌筛查包年资格算法在不同数据源间的一致性，并按种族等亚组报告一致性和不一致资格风险，属于针对具体临床任务的算法公平性审计；五条标准均有摘要原文支持。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)

## p-5d412620c5844799faea

文章：[Cross-Institutional Validation of Type 2 Diabetes Risk Models: Evaluating Local Feature Attribution Stability and Demographic Subgroup Calibration Across Two Clinical Cohorts](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1)

审核决定：待审核
审核备注：
证据版本：c17375377ab44227a89095d1bd98ceb11f1530ff266223977bc4fb5ad7db23c2

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

在两个独立成人队列（N=2,768）中跨机构验证2型糖尿病风险预测模型，用RBO审计局部TreeSHAP解释稳定性，并按年龄与BMI分层开展最小支持门槛＋配对bootstrap的亚组校准评估；无监督CORAL将严重分布偏移下的亚组ECE降低68.4%–78.1%。

判断：摘要明确给出医学任务（T2DM筛查预测模型）、被评估的多种树集成与逻辑回归算法、明确的亚组校准公平性问题、按年龄与WHO BMI分层的分组定义，以及跨机构外部验证与配对bootstrap统计检验的实证评估，五项标准均有直接证据，属原创多队列公平性/校准审计研究（含缓解干预）。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1)

## p-847a116b4d481bdee963

文章：[Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit](https://europepmc.org/article/PPR/PPR1383506)

审核决定：待审核
审核备注：
证据版本：222baa38b053753e8f3e4d52cc8eb2c258b31d60972819f13d804fbf9b0013c3

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究用24个合成成人神经创伤病例，在中性、低患者过错和高患者过错框架下审计5个开源LLM的手术建议，比较标准提示、显式去偏提示和指南锚定提示；分析21,600次输出，发现平均序数效应小但二元建议翻转呈方向性不对称，指南锚定可改善二元稳定性。

判断：摘要明确以TBI手术建议为临床任务，审计5个开源LLM在患者过错框架下的反事实稳定性，并比较去偏与指南提示；含21,600次输出和翻转分析，满足五项标准。

[初筛证据](https://europepmc.org/article/PPR/PPR1383506)

## p-a7e9effab022075a7647

文章：[Skin Disease Prediction and Classification using Deep Learning: A Comparative Study of Four Convolutional Neural Networks and a Hybrid Image–Metadata Model on the HAM10000 Dataset](https://europepmc.org/article/PPR/PPR1402581)

审核决定：待审核
审核备注：
证据版本：d584ae29b0bad246fca3ebde5bd5bbe09629e681c7e729556ca2c7704d784af0

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究在HAM10000皮肤镜数据集上比较ResNet-18、ResNet-50、VGG16与InceptionV3，并构建结合年龄、性别和病灶部位的混合模型，同时用Grad-CAM解释预测；摘要还报告了按年龄分组的公平性检查，发现两个纯图像模型对70岁及以上患者准确率最低。

判断：摘要明确报告了皮肤镜分类任务中对70岁及以上患者亚组的准确率差异，构成具体的算法公平性测量，五项标准均有直接证据；但公平性分析较简略，需全文确认。

[初筛证据](https://europepmc.org/article/PPR/PPR1402581)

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

## p-072907431d51b9388a88

文章：[The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment](https://europepmc.org/article/PPR/PPR1385781)

审核决定：待审核
审核备注：
证据版本：4ca9b0ca14a9b3e1773452c7a5745a458b55b7f7909d3b6f16f9acb30713bf6b

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

随机对照实验（N=408）检验诱发愤怒、焦虑、厌恶或平静情绪后，受试者在8个心理健康紧急呼叫摘要中决定派遣警察还是医疗援助时，对带有种族偏置的AI建议的依赖。结果情绪未放大种族偏置，但偏置AI建议导致对黑人呈现者更倾向派警（OR=1.23）；对AI的信任与感知偏置影响依赖程度。

判断：摘要明确给出医疗机构决策任务、被评估的偏置AI建议、种族公平问题、黑白两组及随机实验的量化结果（OR=1.23，CI），满足五项标准；属任务特定的公平性实证评估，非综述或泛泛提及。

[初筛证据](https://europepmc.org/article/PPR/PPR1385781)

## p-a604b406485c915ee207

文章：[Machine Learning to Assess Stimulant Therapy Risk for Stimulant Use Disorder.](https://europepmc.org/article/MED/43186166)

审核决定：待审核
审核备注：
证据版本：15042b98774e3285732d8507a0e571e1660676e496b4b22853d1bb492531282d

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

利用TriNetX电子病历纳入361004名启动兴奋剂治疗的成人，用随机森林、神经网络、梯度提升和弹性网预测兴奋剂使用障碍风险，AUROC大于0.9，并按性别与种族/族裔分层评估性能偏倚。

判断：摘要明确给出临床任务（兴奋剂治疗中StUD风险预测）、机器学习模型构建、按性别与种族/族裔的公平性分层分析及361004例的实测结果，五项证据标准均有直接依据。

[初筛证据](https://europepmc.org/article/MED/43186166)

## p-79ee704c380a3242315c

文章：[Evaluating four consumer artificial intelligence chatbots on smartphone dermatology images: diagnostic accuracy, the contribution of clinical context, and skin-tone equity](https://europepmc.org/article/PPR/PPR1365867)

审核决定：待审核
审核备注：
证据版本：3a30568071ea2474e94f206ac0d6ce2a81f17955f5184f0c27b11bf581bf4d4f

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

评估四款消费级AI聊天机器人（Grok、Gemini、GPT、Claude）对3005例SCIN智能手机皮肤科图像的诊断准确性，比较单图、多图、图文和纯文本输入条件，并分析Fitzpatrick肤色差异；发现模型准确性分层、临床背景增益有限，深色皮肤存在显著差异。

判断：针对皮肤科诊断任务，实证评估四款AI聊天机器人的诊断准确性与Fitzpatrick肤色公平性，报告了肤色组间差异及统计检验，满足五项标准。

[初筛证据](https://europepmc.org/article/PPR/PPR1365867)

## p-12526c1b6245f09566df

文章：[Automated Clinical Summary Generation from interRAI Assessments Using Large Language Models: A Multi-Method Evaluation of Quality, Safety, and Equity](https://arxiv.org/abs/2612.34436)

审核决定：待审核
审核备注：
证据版本：64b6564782da3c7efd039f289077d54a8331ae343373de28e74a3e9b7319e959

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究评估GPT-4.1基于新西兰interRAI结构化老年照护评估生成临床摘要的质量、安全性与公平性，比较原始数据、Codebook富化及RAG三种数据准备方式，并检验摘要是否因毛利人与欧洲裔患者族裔而异，采用自动误差分析、PDQI-9、语义相似度与专家临床复核。

判断：摘要明确报告了针对老年照护LLM摘要的族裔公平性评估，含族裔分层设计、自动与专家评测及实证结果，满足五项标准；虽未发现系统性族裔偏差，仍属原创任务特异性公平性审计。

[初筛证据](https://arxiv.org/abs/2612.34436)

## p-dfd76ee4553e36909d88

文章：[Predicting PANSS symptoms in schizophrenia spectrum disorders using speech only: an international, multi-centre, computational secondary analysis across multiple languages.](https://pubmed.ncbi.nlm.nih.gov/42991136/)

审核决定：待审核
审核备注：
证据版本：cebb4d02e52ddd901b1059e14a0ad5c7a35e891a381500232e14c7381e493121

渠道：CAS 1 区 · 类型：evaluation · 证据：abstract

该研究汇总10个国际中心453名精神分裂症谱系障碍患者的语音，比较16种算法预测8项PANSS症状，并对年龄、性别、教育程度和症状严重度进行偏倚检查，未发现年龄、性别或教育偏倚（男性N4准确率略低）。

判断：基于多中心语音数据评估精神分裂症症状预测模型，并明确对年龄、性别、教育程度和症状严重度开展偏倚检查，符合医学算法公平性评估类研究的纳入条件。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42991136/)

## p-10dcece28aef3a91e53a

文章：[Measurement of performance bias in an AI based Type II Diabetes co-morbidity decision support tool](https://www.medrxiv.org/content/10.64898/2026.12.04.26369667v1)

审核决定：待审核
审核备注：
证据版本：e9e36c0c8ad9da0f283c32e1c3a0db5a8295590eefc8bd27c46b5ef9c12d8361

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

评估一个基于AI的2型糖尿病共病决策支持工具在不同社会经济剥夺程度患者间的性能偏倚。按多重剥夺指数（IMD）将测试集分为最贫困与较富裕两组，构建含插补与仅完整记录的两个模型版本，比较假阳性率和假阴性率。结果显示最贫困患者FP与FN更高，且插补模型偏倚更明显。

判断：摘要明确描述了临床任务（2型糖尿病共病决策支持）、被评估的AI模型、针对社会经济剥夺群体的算法公平性问题、明确分组方式以及对假阳性/假阴性率的实证测量，并发现插补会放大偏倚，五项标准均有原文证据支持。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.04.26369667v1)

## p-6c2d4e6ce2f485ff83ff

文章：[Advancing Equitable and Trustworthy AI in Breast Cancer Detection Through Interpretable Deep Learning](https://europepmc.org/article/PPR/PPR1361567)

审核决定：待审核
审核备注：
证据版本：ce0f534bb4a88574dd834591c964a781c9f02c43f7e5344b01d667328524bd79

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：review · 证据：abstract

该PRISMA系统综述综合50项研究，聚焦乳腺X线摄影（mammography）深度学习检测中的公平性问题，强调黑人女性、老年及高乳腺密度人群代表性不足，提出“推理偏差”概念及基于IoU、熵和KS统计的热图偏差评估框架，并列出五项研究空白。

判断：摘要以乳腺X线摄影乳腺癌检测为具体任务，评估CNN/ViT深度学习模型，明确提出跨种族、年龄和乳腺密度的公平性问题，并以PRISMA系统综述50项研究作为综合证据；其“推理偏差”概念和IoU/熵/KS热图指标框架构成针对该任务的实质性公平性分析，符合综述的纳入条件。

[初筛证据](https://europepmc.org/article/PPR/PPR1361567)

## p-a88ac5fd96e48693ef1d

文章：[Reproducing Bias? A Systematic Review and Meta-Analysis of Race and Ethnicity Reporting and Representation in AI-Based Prediction of Maternal Mortality.](https://europepmc.org/article/MED/43154283)

审核决定：待审核
审核备注：
证据版本：e3991cd5ca61c1285d35a3b8c6df8d0a1b7b3734382cc51b7ffe6c754b6b209b

渠道：CAS 2 区 · 类型：review · 证据：abstract

该系统综述与荟萃分析纳入29项美国AI/ML孕产妇死亡预测研究，量化种族/族裔报告与代表性，发现仅38%研究报告按种族分层的模型性能，并与CDC出生统计对比，显示白人、黑人女性过代表、西班牙裔女性欠代表，呼吁公平性评估与透明度。

判断：属综述，但明确聚焦孕产妇死亡预测这一具体医学任务，并对该领域给出实质性公平性分析：报告率统计、按种族/族裔分层的性能指标、与CDC对比的代表性荟萃分析及CARE-CPM偏倚评估框架，满足五项证据要求。

[初筛证据](https://europepmc.org/article/MED/43154283)

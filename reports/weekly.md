# 文献候选七日汇总 · 2026-12-20—2026-12-26

主题为规则建议或机器分析结果；候选不等同于正式收录。

## Bias Mechanisms and Measurement

- [Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1) · 建议纳入，待审核 · `p-0abdc4d1cad06ce3734f`
  该研究对美国熟练护理机构（SNF）中用于早期干预的临床风险预测模型开展公平性审计，基于Cherian & Candès统计公平框架，在性别、种族和地区剥夺指数（ADI）分层上认证机会均等（召回率），并同时在实时部署数据与训练后留出数据上检验；还提出审计应按住院类型分层，报告未发现任何亚组被判定为不公平，并公开源代码。
- [MedBiasBench: Medical Question Benchmark for LLM Bias Estimation](https://arxiv.org/abs/2612.32087) · 建议纳入，待审核 · `p-046ab497e0abe7909708`
  提出MedBiasBench基准，包含261条专家撰写的临床提示，覆盖性别、年龄、种族、残障等六类偏置；两名临床专家对4个LLM的5,220条回答进行有偏/无偏/不确定标注，并将偏置检测构建为三分类任务，采用留一LLM协议评估自动检测器，最佳宏F1为0.74，并在GPT-5与Gemini 2.5 Flash上生成偏置画像。
- [Assessing Bias in AI-Mediated Radiology Resident Selection: A Discrete Choice Experiment.](https://pubmed.ncbi.nlm.nih.gov/43241145/) · 机器建议排除，待抽查 · `p-2ced0f3e15b4503b456a`
  利用1900对放射科住院医师申请者的离散选择实验，比较GPT-4与教师面试选择，并测试基础、群体引导与忽略种族/性别提示对属性权重及学业-种族权衡的影响。
- [Cross-Institutional Validation of Type 2 Diabetes Risk Models: Evaluating Local Feature Attribution Stability and Demographic Subgroup Calibration Across Two Clinical Cohorts](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1) · 建议纳入，待审核 · `p-5d412620c5844799faea`
  在两个独立成人队列（N=2,768）中跨机构验证2型糖尿病风险预测模型，用RBO审计局部TreeSHAP解释稳定性，并按年龄与BMI分层开展最小支持门槛＋配对bootstrap的亚组校准评估；无监督CORAL将严重分布偏移下的亚组ECE降低68.4%–78.1%。
- [Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1) · 建议纳入，待审核 · `p-8489ba4f4ef26b228c2a`
  该研究在997名50-80岁初级保健成人中比较自报与电子健康记录（EHR）吸烟包年数对肺癌筛查资格判定的一致性，并按年龄、性别和种族分层。结果显示总体一致性中等（κ=0.46），27.2%被不同数据源分类不一致；黑人参与者κ=0.28、白人0.63，黑人资格判定不一致的校正比值比为2.34。
- [Signal or Spurious? The Diagnostic Trade-off of Debiasing Medical Vision Foundation Models](https://arxiv.org/abs/2612.41059) · 建议纳入，待审核 · `p-cad42c162485ecb5ebbf`
  提出一种区分“捷径”与“生物学代价”的检验：在年龄、性别匹配的患病/健康配对样本上再次擦除人口学特征，并减去随机重分配人口学特征的擦除代价。在视网膜照片和胸片上评估六个医学视觉基础模型，显示匹配后擦除的AUC代价不超过0.005。
- [Visual Dependence and Answer-Order Bias in Vision-Language Models for Echocardiographic Question Answering](https://arxiv.org/abs/2612.31439) · 机器建议排除，待抽查 · `p-2b300708732f88d364a5`
  该研究在MIMICEchoQA上系统评估两个视觉-语言模型（Qwen2.5-VL-7B、LLaVA-OneVision-7B）对超声心动图问答的视觉依赖性与作答选项顺序偏差，通过文本基线、单帧、八帧、异体患者帧、空白帧和彩色多普勒阳性对照，发现图像帧并未提升准确率，且选项顺序可反转表面图像效应。
- [Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping](https://arxiv.org/abs/2612.26318) · 相关，待核实是否纳入 · `p-4a4e5a5470bd06d7ee20`
  提出概念不变微调（CIFT），在内部表征中定位混杂概念并惩罚预测对其的依赖，在222个自然混杂胸片分类任务上提升平衡诊断判别并保持总体性能，并用于临床报告生成器。
- [Bayesian generative models can flag performance loss and bias in medical imaging.](https://europepmc.org/article/MED/43241646) · 建议纳入，待审核 · `p-039a137941917a230f3d`
  提出 SLUG：一种面向 VAE 的认知不确定性评分，结合拉普拉斯近似与随机迹估计，可随图像维度扩展，用于标记分布偏移与代表性不足偏差。在皮肤科临床影像与皮肤病理数据集上验证其可检测种族偏差与中心偏差，并与 MC-dropout、深度集成等五种基线比较，存储需求低数个量级。
- [Neighborhood Opportunity and Asthma-Related Acute Care Utilization Among Children in New York State.](https://pubmed.ncbi.nlm.nih.gov/43242746/) · 机器建议排除，待抽查 · `p-f0f6ad18f76b60e04fed`
  该回顾性队列研究纳入纽约州57,100名2–17岁哮喘儿童，使用因果森林（doubly robust）估计社区机会指数（COI）总体及14个子域较高机会与哮喘相关急诊/住院利用的调整后差异，并按子域、种族民族亚组和县分析异质性。结果显示黑人/西班牙裔儿童及大城市县的估计降幅更大。
- [The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment](https://europepmc.org/article/PPR/PPR1385781) · 建议纳入，待审核 · `p-072907431d51b9388a88`
  随机对照实验（N=408）检验诱发愤怒、焦虑、厌恶或平静情绪后，受试者在8个心理健康紧急呼叫摘要中决定派遣警察还是医疗援助时，对带有种族偏置的AI建议的依赖。结果情绪未放大种族偏置，但偏置AI建议导致对黑人呈现者更倾向派警（OR=1.23）；对AI的信任与感知偏置影响依赖程度。
- [Racial Composition and Single-Input Dominance in the First Hospice Special Focus Program Cohort.](https://pubmed.ncbi.nlm.nih.gov/42895138/) · 建议纳入，待审核 · `p-e2c8854d96deaa4b99ad`
  横断面分析2024年全部7115家活跃临终关怀机构，检验SFP复合遴选算法与机构规模、患者种族构成及独立质量指标HVLDL的关联，并分解入选机构评分输入，发现遴选常由单一输入主导且不成比例地影响服务黑人患者的机构。
- [Capturing clinical heterogeneity: Towards rigorous, transparent, and equitable clustering in real-world healthcare data.](https://europepmc.org/article/MED/43138269) · 机器建议排除，待抽查 · `p-2c7085ff275de1ce8729`
  该综述讨论医疗真实世界数据中聚类方法的应用、验证与报告，提出五层验证框架与CREST报告标准，并泛泛讨论分析流程中的公平性考量及编码既有不平等的风险。
- [Contribution of artificial intelligence research to the development of inclusive applications for people with disabilities: A scoping review (2015-2025).](https://europepmc.org/article/MED/42879324) · 机器建议排除，待抽查 · `p-5ff397bb1086a10ff761`
  该范围综述（2015-2025）系统检索93项研究，评估AI在健康领域对残障人士的包容性与公平性，发现仅约12.9%研究采取具体公平措施、6.5%让残障人士参与共同设计。
- [Advancing Equitable and Trustworthy AI in Breast Cancer Detection Through Interpretable Deep Learning](https://europepmc.org/article/PPR/PPR1361567) · 建议纳入，待审核 · `p-6c2d4e6ce2f485ff83ff`
  该PRISMA系统综述综合50项研究，聚焦乳腺X线摄影（mammography）深度学习检测中的公平性问题，强调黑人女性、老年及高乳腺密度人群代表性不足，提出“推理偏差”概念及基于IoU、熵和KS统计的热图偏差评估框架，并列出五项研究空白。
- [Automated Clinical Summary Generation from interRAI Assessments Using Large Language Models: A Multi-Method Evaluation of Quality, Safety, and Equity](https://arxiv.org/abs/2612.34436) · 建议纳入，待审核 · `p-12526c1b6245f09566df`
  该研究评估GPT-4.1基于新西兰interRAI结构化老年照护评估生成临床摘要的质量、安全性与公平性，比较原始数据、Codebook富化及RAG三种数据准备方式，并检验摘要是否因毛利人与欧洲裔患者族裔而异，采用自动误差分析、PDQI-9、语义相似度与专家临床复核。
- [Exploring Racial Bias in Rating Facial Attractiveness Among Artificial Intelligence Platforms.](https://europepmc.org/article/MED/42906598) · 建议纳入，待审核 · `p-2511def0b4e92255227b`
  该横断面研究用120张AI生成的各族裔（黑人、白人、拉丁裔、亚裔）女性标准化正面照片，在五个商业化AI面部吸引力评分平台上进行评分，检验族裔间评分差异。结果显示白人女性平均分最高（8.18），黑人最低（6.91），白人与黑人差异+1.27（p&lt;0.001），提示部分平台存在偏向白人特征的评分偏差，供美容医学患者咨询时参考。
- [Depression Measurement in Autistic Adults and Adults Who Did Not Meet Autism Criteria: Retrospective Psychometric Evaluation of the Patient Health Questionnaire-9 in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.11.24.26368910v1) · 相关，待核实是否纳入 · `p-2ad957d26f5c7aee0ec6`
  回顾性心理测量研究，在两个独立队列（自闭症确诊与未达诊断标准成人）中检验PHQ-9的因子结构、测量等值性及条目9在匹配严重度下的组间差异，用于自闭症成人远程医疗中抑郁症状评分的可比性解释。
- [Psychometric Evaluation of the GAD-7 in Adults Assessed for Autism and Participating in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.12.02.26368924v1) · 机器建议排除，待抽查 · `p-5a6d2b554fa44439e0cc`
  研究对接受自闭症评估并参与远程心理治疗的成人GAD-7进行心理测量学评估，检验因子结构、内部一致性及跨自闭症诊断结果和性别、年龄、种族等亚组的测量可比性与DIF。
- [Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1) · 建议纳入，待审核 · `p-6edcca7f896ef73b933f`
  该研究构建了智利人群脑MRI解剖模板CL76（76名健康志愿者，0.55T T1加权成像），并与加拿大、印度、中国、韩国模板比较尺寸与比例，发现测试人群配准到CL76的形变显著更低，表明模板具有人群特异性，可用于减少单一MNI模板对他国人群分析的偏倚。
- [Evaluating four consumer artificial intelligence chatbots on smartphone dermatology images: diagnostic accuracy, the contribution of clinical context, and skin-tone equity](https://europepmc.org/article/PPR/PPR1365867) · 建议纳入，待审核 · `p-79ee704c380a3242315c`
  评估四款消费级AI聊天机器人（Grok、Gemini、GPT、Claude）对3005例SCIN智能手机皮肤科图像的诊断准确性，比较单图、多图、图文和纯文本输入条件，并分析Fitzpatrick肤色差异；发现模型准确性分层、临床背景增益有限，深色皮肤存在显著差异。
- [Sleep staging from smartphone audio: the Sleep Cycle algorithm against at-home polysomnography in a community and clinical sample](https://www.medrxiv.org/content/10.64898/2026.12.17.26370749v1) · 相关，待核实是否纳入 · `p-93a4107722dfc3ba4aaa`
  在247名成人居家环境下，将Sleep Cycle智能手机音频睡眠分期算法与便携式多导睡眠监测（PSG）同步对比，报告四分期Cohen's kappa 0.656、宏平均F1 0.751及各睡眠连续性指标的Bland-Altman结果；并按呼吸暂停严重度分层及按年龄四分位探索性比较一致性。
- [Protocol for the development of sex specific population attributable risks for all-cause dementia](https://www.medrxiv.org/content/10.64898/2026.12.20.26371073v1) · 机器建议排除，待抽查 · `p-ec22e81e1c65e49c6a9c`
  该文是一项研究方案，计划基于伞状综述和初级研究数据，估计痴呆危险因素在男女中的性别特异性人群归因风险（PAR），包括女性生殖健康相关因素，并使用Levin公式与乘法组合模型。其动机是女性痴呆患病率更高，而既有风险负担估计常合并男女数据。
- [Reassessing chronotherapy evidence in immuno-oncology: a systematic review and critical appraisal of time-of-day studies.](https://europepmc.org/article/MED/43233927) · 待分析／证据不足 · `p-156fd437df0eb40753a8`
- [Age-dependent APOE associations with recorded response to the UK Biobank Sleep Questionnaire](https://www.medrxiv.org/content/10.64898/2026.12.21.26371174v1) · 待分析／证据不足 · `p-16c32eea5bc9feae7941`
- [The Effect of Combined Oral Contraception on Adolescent Mental Health: The Generation R Study](https://www.medrxiv.org/content/10.64898/2026.12.22.26371230v1) · 待分析／证据不足 · `p-184b854725456e1ccfc5`
- [Whole-genome sequencing in mitral valve prolapse: an exploratory study on genes associated with mitral valve prolapse and cardiac arrhythmias](https://www.medrxiv.org/content/10.64898/2026.09.03.26362147v2) · 待分析／证据不足 · `p-1f781773b765b49669e1`
- [Addressing Gendered Barriers to Immunization Uptake among Zero-Dose Children in Haruka Woreda, Afar Region, Ethiopia](https://www.medrxiv.org/content/10.64898/2026.12.22.26371113v1) · 待分析／证据不足 · `p-1fab656ead4b52360faf`
- [Prioritized or Uniform? Strengthening Health Equity Considerations for Public Health Emergency Preparedness - An environmental scan](https://www.medrxiv.org/content/10.64898/2026.12.15.26370277v1) · 待分析／证据不足 · `p-81f89ee9086bb86ad940`
- [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400900) · 待分析／证据不足 · `p-8aa908fe89ee02dd737f`
- [Detecting Language-Related Disparities in Spiritual Care Using Artificial Intelligence.](https://pubmed.ncbi.nlm.nih.gov/42902576/) · 相关，待核实是否纳入 · `p-8c77e8f6e91acd395a98`
  该研究基于一所三级医院2010-2023年7360名65岁及以上逝者的电子病历，用自然语言处理识别灵性照护记录并与结构化查房数据结合，采用逻辑回归分析患者语言与灵性照护可及性及时间的关系：非英语使用者获得正式灵性照护的几率低59%，且接受支持延迟近10个月。
- [Self-rated health perception bias reveals biological and disease risk heterogeneity](https://www.medrxiv.org/content/10.64898/2026.12.16.26369929v1) · 待分析／证据不足 · `p-90a2cb190412486e4667`
- [Evidence and Applications of Artificial Intelligence in Target Trial Emulation: Scoping Review.](https://europepmc.org/article/MED/43239770) · 待分析／证据不足 · `p-a3bf9c4f36a67b165328`
- [Stroke risk in pregnancy and the postpartum period: a national population-based cohort study from the COVID-19 pandemic](https://www.medrxiv.org/content/10.64898/2026.12.21.26371097v1) · 待分析／证据不足 · `p-ae9b7359d2966fc4e90d`
- [Abnormal Grey Matter Volumes Associated with Pelvic Pain and Endometriosis: A Cross-Sectional and Pre-Post Surgery Longitudinal Voxel-Based Morphometric Study](https://www.medrxiv.org/content/10.64898/2026.12.23.26369063v1) · 待分析／证据不足 · `p-b5cc62389b6b7f189488`
- [Bridging Vaccination Barriers for Zero-Dose Children in Urban Slums: Experiences from Implementing Human-Centered Design with Continuous learning in Addis Ababa, Ethiopia](https://www.medrxiv.org/content/10.64898/2026.12.20.26370561v1) · 待分析／证据不足 · `p-bb6f3cde71c2110788c7`
- [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400901) · 待分析／证据不足 · `p-c98e93da83055eb0a324`
- [Bioinformatics-driven biomarker discovery in colorectal cancer: from computational candidates to clinical evidence.](https://europepmc.org/article/MED/43217996) · 待分析／证据不足 · `p-db21158d6a746711ed2f`
- [Predicting PANSS symptoms in schizophrenia spectrum disorders using speech only: an international, multi-centre, computational secondary analysis across multiple languages.](https://pubmed.ncbi.nlm.nih.gov/42991136/) · 建议纳入，待审核 · `p-dfd76ee4553e36909d88`
  该研究汇总10个国际中心453名精神分裂症谱系障碍患者的语音，比较16种算法预测8项PANSS症状，并对年龄、性别、教育程度和症状严重度进行偏倚检查，未发现年龄、性别或教育偏倚（男性N4准确率略低）。
- [Practice heterogeneity accompanying the rising use of proton therapy for paediatric patients: a nationwide study in France, 2006-2021](https://www.medrxiv.org/content/10.64898/2026.12.15.26370119v1) · 待分析／证据不足 · `p-e6830a5547dabee69360`
- [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/) · 待分析／证据不足 · `p-c3ec381e2e5076241081`
- [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/) · 待分析／证据不足 · `p-d90b6dde1219d51f66ea`
- [Towards Generalizable Artificial Intelligence in Ophthalmology.](https://europepmc.org/article/MED/43240627) · 待分析／证据不足 · `p-d9329be5b9228e07b354`
- [Chatbots for Perinatal Depression and a Conceptual Framework for Clinical Implementation: Scoping Review.](https://pubmed.ncbi.nlm.nih.gov/43226762/) · 待分析／证据不足 · `p-9e4ece371b214840784f`
- [Deep Learning for Treatment-Effect Estimation Using Electronic Health Records: A Narrative Review](https://europepmc.org/article/PPR/PPR1401855) · 待分析／证据不足 · `p-091a3ae4a14497d327ed`
- [Revolutionizing colorectal cancer care: The impact of artificial intelligence on screening, diagnosis, and treatment.](https://pubmed.ncbi.nlm.nih.gov/43222489/) · 待分析／证据不足 · `p-3e6549c789c198391443`
- [Oxidative stress, nutrition, nutrigenomics and neuroprotection in glaucoma: a critical narrative review centered on mitochondrial dysfunction.](https://pubmed.ncbi.nlm.nih.gov/43192657/) · 待分析／证据不足 · `p-77988a32189c3e5091e8`

## Clinical NLP and Foundation Models

- [MedBiasBench: Medical Question Benchmark for LLM Bias Estimation](https://arxiv.org/abs/2612.32087) · 建议纳入，待审核 · `p-046ab497e0abe7909708`
  提出MedBiasBench基准，包含261条专家撰写的临床提示，覆盖性别、年龄、种族、残障等六类偏置；两名临床专家对4个LLM的5,220条回答进行有偏/无偏/不确定标注，并将偏置检测构建为三分类任务，采用留一LLM协议评估自动检测器，最佳宏F1为0.74，并在GPT-5与Gemini 2.5 Flash上生成偏置画像。
- [Preserving a decade of machine-learning validity across a ground-up: a five-tier automated validation of RCT-Reviewer, an independent modernization of RobotReviewer](https://www.medrxiv.org/content/10.64898/2026.09.08.26362546v2) · 机器建议排除，待抽查 · `p-f233c426953cc3b54158`
  该文提出五层自动化验证框架，用于检验现代化重写的RCT-Reviewer（RobotReviewer续作）在风险偏倚评估上是否保持原版数学有效性，包括比特级一致性、集成组件消融与外部人标注一致性验证。
- [Evaluating large language models for clinical decision support in resource-constrained settings: protocol for a multicountry prospective observational platform study with a primary healthcare use case (silentMOOVE)](https://www.medrxiv.org/content/10.64898/2026.12.16.26370656v1) · 机器建议排除，待抽查 · `p-3aeba84a9a35dca53b78`
  silentMOOVE是一项多国前瞻性观察平台研究方案，在肯尼亚、马拉维和坦桑尼亚初级保健中，用临床专家与LLM评审比较LLM生成诊疗计划与医生计划的安全性及表现。
- [LATENT-RCT: Foundation-Model Representations of the Electronic Health Record and Electrocardiogram in Target Trial Emulation](https://europepmc.org/article/PPR/PPR1392506) · 机器建议排除，待抽查 · `p-4a985118060bb2af120f`
  研究利用电子健康记录与心电图的基礎模型表征（AI-EHR、AI-ECG）加强目标试验模拟中的混杂控制，在31项心血管RCT模拟中改善留出特征平衡，并缩小与已发表RCT效应估计的差距。
- [SimCHW: ABrowser-Based, Multi-Modal AI Simulation Platform for Community Health Worker Communication Training](https://europepmc.org/article/PPR/PPR1374041) · 机器建议排除，待抽查 · `p-61abe6360f23eaf69007`
  SimCHW 是一个浏览器端多模态模拟平台，用大语言模型扮演患者角色，结合语音识别与语音合成、三维情绪状态模型及四维度（沟通、共情、评估、支持）规则评分，供社区卫生工作者接受创伤知情沟通训练，并包含教师仪表盘；作者报告评分层的启发式评估，指出关键词规则无法识别转述式共情。
- [Evaluating four consumer artificial intelligence chatbots on smartphone dermatology images: diagnostic accuracy, the contribution of clinical context, and skin-tone equity](https://europepmc.org/article/PPR/PPR1365867) · 建议纳入，待审核 · `p-79ee704c380a3242315c`
  评估四款消费级AI聊天机器人（Grok、Gemini、GPT、Claude）对3005例SCIN智能手机皮肤科图像的诊断准确性，比较单图、多图、图文和纯文本输入条件，并分析Fitzpatrick肤色差异；发现模型准确性分层、临床背景增益有限，深色皮肤存在显著差异。
- [Translation and Cross-Cultural Adaptation of the Chronic Rhinosinusitis Control Test for Global Use.](https://pubmed.ncbi.nlm.nih.gov/42262654/) · 机器建议排除，待抽查 · `p-014d28297e30dc61bb6f`
  该研究利用多个大语言模型结合人工语言学家，将慢性鼻窦炎控制测试（CRCT）翻译并跨文化改编为37种语言版本，并报告翻译过程的定性与定量准确性评估。
- [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400900) · 待分析／证据不足 · `p-8aa908fe89ee02dd737f`
- [Detecting Language-Related Disparities in Spiritual Care Using Artificial Intelligence.](https://pubmed.ncbi.nlm.nih.gov/42902576/) · 相关，待核实是否纳入 · `p-8c77e8f6e91acd395a98`
  该研究基于一所三级医院2010-2023年7360名65岁及以上逝者的电子病历，用自然语言处理识别灵性照护记录并与结构化查房数据结合，采用逻辑回归分析患者语言与灵性照护可及性及时间的关系：非英语使用者获得正式灵性照护的几率低59%，且接受支持延迟近10个月。
- [Attitudes Towards Risks and Benefits of Using Generative Artificial Intelligence (GenAI) for African American Family Members of a Person with Dementia.](https://europepmc.org/article/MED/43041993) · 机器建议排除，待抽查 · `p-a3bb94685f1bec630254`
  该研究对527名阿尔茨海默病及相关痴呆（ADRD）患者家属开展横断面在线调查，用机器学习分析人口学与照护因素对生成式AI用于照护的风险与收益态度的影响。结果显示黑人/非裔美国人比白人更倾向于正面评价AI工具（OR 2.23），25-34岁人群更谨慎，并呼吁将年轻家属作为社区伙伴以促进健康公平。
- [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400901) · 待分析／证据不足 · `p-c98e93da83055eb0a324`
- [Synthetic clinical text generated by large language models: A scoping review.](https://pubmed.ncbi.nlm.nih.gov/43223294/) · 待分析／证据不足 · `p-6314de3af4c5961cb981`
- [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/) · 待分析／证据不足 · `p-c3ec381e2e5076241081`
- [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/) · 待分析／证据不足 · `p-d90b6dde1219d51f66ea`
- [Machine Learning and Natural Language Processing for Mental Health Detection in Clinical Text: Scoping Review.](https://europepmc.org/article/MED/43227355) · 待分析／证据不足 · `p-2beb5a2e1d0b9dfc03a2`

## EHR, Physiological Signals and Healthcare

- [Cross-Institutional Validation of Type 2 Diabetes Risk Models: Evaluating Local Feature Attribution Stability and Demographic Subgroup Calibration Across Two Clinical Cohorts](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1) · 建议纳入，待审核 · `p-5d412620c5844799faea`
  在两个独立成人队列（N=2,768）中跨机构验证2型糖尿病风险预测模型，用RBO审计局部TreeSHAP解释稳定性，并按年龄与BMI分层开展最小支持门槛＋配对bootstrap的亚组校准评估；无监督CORAL将严重分布偏移下的亚组ECE降低68.4%–78.1%。
- [DiabetIA: A Longitudinal Electronic Health Record Dataset for Diabetes Research from Mexico](https://www.medrxiv.org/content/10.64898/2026.11.24.26368871v1) · 机器建议排除，待抽查 · `p-b1fb4470bfdcf4342ee3`
  该文发布墨西哥IMSS初级保健纵向电子病历数据集DiabetIA，覆盖6家家庭医学单位、136,674名成人、2005–2020年逾320万次就诊，按两年窗口整理人口学、ICD-10诊断、体测、生命体征、化验与处方，并以次年2型糖尿病诊断为预测目标，面向代表性不足人群的慢病预测研究。
- [What Factors Influence Hospital Admission for Mandible Fractures in Emergency Departments Across the United States?](https://pubmed.ncbi.nlm.nih.gov/42235594/) · 机器建议排除，待抽查 · `p-2929aa6bb236b998782c`
  利用2022年美国全国急诊样本回顾性分析下颌骨骨折患者的住院预测因素，多变量logistic模型显示男性、多发骨折、合并面中部骨折和枪伤与住院相关，无保险患者住院概率较低。
- [LATENT-RCT: Foundation-Model Representations of the Electronic Health Record and Electrocardiogram in Target Trial Emulation](https://europepmc.org/article/PPR/PPR1392506) · 机器建议排除，待抽查 · `p-4a985118060bb2af120f`
  研究利用电子健康记录与心电图的基礎模型表征（AI-EHR、AI-ECG）加强目标试验模拟中的混杂控制，在31项心血管RCT模拟中改善留出特征平衡，并缩小与已发表RCT效应估计的差距。
- [The hospital AI divide: advanced EHR use in 2018 and predictive AI use in 2023 among US hospitals.](https://pubmed.ncbi.nlm.nih.gov/43157607/) · 机器建议排除，待抽查 · `p-f703a346e0ca3265aa1e`
  利用美国医院协会调查与Medicare成本报告，分析1321家急性照护医院2018年高级EHR数据使用与2023年EHR集成预测AI报告使用之间的关联，发现早期EHR领先医院后续预测AI采用率更高，低分集中于公立、农村等医院。
- [Artificial Intelligence in the Early Recognition and Management of Neurologic Disorders: A Practical Guide for Internists and Pediatricians](https://europepmc.org/article/PPR/PPR1401912) · 待分析／证据不足 · `p-13a9770a881839f0c904`
- [Whole-genome sequencing in mitral valve prolapse: an exploratory study on genes associated with mitral valve prolapse and cardiac arrhythmias](https://www.medrxiv.org/content/10.64898/2026.09.03.26362147v2) · 待分析／证据不足 · `p-1f781773b765b49669e1`
- [Identifying patients at elevated risk of stroke after transcarotid artery revascularization.](https://pubmed.ncbi.nlm.nih.gov/42323112/) · 机器建议排除，待抽查 · `p-7a7241c81548105604e8`
  利用血管质量倡议(VQI)登记数据(61,111例)分析TCAR术后院内卒中危险因素，用CART与随机森林筛选变量并分组，再以logistic回归校正混杂，发现症状状态、P2Y12抑制剂依从性及支架数量与卒中风险呈阶梯式升高相关。
- [Stroke risk in pregnancy and the postpartum period: a national population-based cohort study from the COVID-19 pandemic](https://www.medrxiv.org/content/10.64898/2026.12.21.26371097v1) · 待分析／证据不足 · `p-ae9b7359d2966fc4e90d`
- [Predicting PANSS symptoms in schizophrenia spectrum disorders using speech only: an international, multi-centre, computational secondary analysis across multiple languages.](https://pubmed.ncbi.nlm.nih.gov/42991136/) · 建议纳入，待审核 · `p-dfd76ee4553e36909d88`
  该研究汇总10个国际中心453名精神分裂症谱系障碍患者的语音，比较16种算法预测8项PANSS症状，并对年龄、性别、教育程度和症状严重度进行偏倚检查，未发现年龄、性别或教育偏倚（男性N4准确率略低）。
- [AI governance frameworks for prediction models in healthcare: A scoping review.](https://europepmc.org/article/MED/43207646) · 待分析／证据不足 · `p-3819c7e547349a80a5bb`
- [Deep Learning for Treatment-Effect Estimation Using Electronic Health Records: A Narrative Review](https://europepmc.org/article/PPR/PPR1401855) · 待分析／证据不足 · `p-091a3ae4a14497d327ed`
- [Machine Learning and Natural Language Processing for Mental Health Detection in Clinical Text: Scoping Review.](https://europepmc.org/article/MED/43227355) · 待分析／证据不足 · `p-2beb5a2e1d0b9dfc03a2`

## Fairness Evaluation and Benchmarking

- [Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1) · 建议纳入，待审核 · `p-0abdc4d1cad06ce3734f`
  该研究对美国熟练护理机构（SNF）中用于早期干预的临床风险预测模型开展公平性审计，基于Cherian & Candès统计公平框架，在性别、种族和地区剥夺指数（ADI）分层上认证机会均等（召回率），并同时在实时部署数据与训练后留出数据上检验；还提出审计应按住院类型分层，报告未发现任何亚组被判定为不公平，并公开源代码。
- [Fair-LoRA: A Unified LoRA Framework for Fairness-Aware Medical Vision-Language Model Fine-Tuning](https://arxiv.org/abs/2612.29898) · 建议纳入，待审核 · `p-771fb1856a3d1f2d92d8`
  提出Fair-LoRA统一框架，通过LoRA低秩适配在医学视觉-语言模型微调中嵌入多种公平性目标（GroupDRO-LoRA、公平正则化FR-LoRA及混合HF-LoRA），并用可微的soft accuracy优化子组准确率差距。在青光眼检测（族裔分组）和心脏扩大检测（种族分组）上，仅更新不足0.5%参数即缩小子组准确率差距。
- [MedBiasBench: Medical Question Benchmark for LLM Bias Estimation](https://arxiv.org/abs/2612.32087) · 建议纳入，待审核 · `p-046ab497e0abe7909708`
  提出MedBiasBench基准，包含261条专家撰写的临床提示，覆盖性别、年龄、种族、残障等六类偏置；两名临床专家对4个LLM的5,220条回答进行有偏/无偏/不确定标注，并将偏置检测构建为三分类任务，采用留一LLM协议评估自动检测器，最佳宏F1为0.74，并在GPT-5与Gemini 2.5 Flash上生成偏置画像。
- [Assessing Bias in AI-Mediated Radiology Resident Selection: A Discrete Choice Experiment.](https://pubmed.ncbi.nlm.nih.gov/43241145/) · 机器建议排除，待抽查 · `p-2ced0f3e15b4503b456a`
  利用1900对放射科住院医师申请者的离散选择实验，比较GPT-4与教师面试选择，并测试基础、群体引导与忽略种族/性别提示对属性权重及学业-种族权衡的影响。
- [Cross-Institutional Validation of Type 2 Diabetes Risk Models: Evaluating Local Feature Attribution Stability and Demographic Subgroup Calibration Across Two Clinical Cohorts](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1) · 建议纳入，待审核 · `p-5d412620c5844799faea`
  在两个独立成人队列（N=2,768）中跨机构验证2型糖尿病风险预测模型，用RBO审计局部TreeSHAP解释稳定性，并按年龄与BMI分层开展最小支持门槛＋配对bootstrap的亚组校准评估；无监督CORAL将严重分布偏移下的亚组ECE降低68.4%–78.1%。
- [Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1) · 建议纳入，待审核 · `p-8489ba4f4ef26b228c2a`
  该研究在997名50-80岁初级保健成人中比较自报与电子健康记录（EHR）吸烟包年数对肺癌筛查资格判定的一致性，并按年龄、性别和种族分层。结果显示总体一致性中等（κ=0.46），27.2%被不同数据源分类不一致；黑人参与者κ=0.28、白人0.63，黑人资格判定不一致的校正比值比为2.34。
- [A national platform for postoperative morbidity and mortality risk estimation](https://www.medrxiv.org/content/10.64898/2026.12.21.26371151v1) · 建议纳入，待审核 · `p-152b6104abbdf7896629`
  基于新西兰国家最小数据集开发ASSURE机器学习平台，用11项术前指标预测24种术后结局，并在时间/地理验证中报告判别与校准，同时对族裔、性别、手术急迫度和年龄组进行公平性分析，称性能偏倚很小。
- [Signal or Spurious? The Diagnostic Trade-off of Debiasing Medical Vision Foundation Models](https://arxiv.org/abs/2612.41059) · 建议纳入，待审核 · `p-cad42c162485ecb5ebbf`
  提出一种区分“捷径”与“生物学代价”的检验：在年龄、性别匹配的患病/健康配对样本上再次擦除人口学特征，并减去随机重分配人口学特征的擦除代价。在视网膜照片和胸片上评估六个医学视觉基础模型，显示匹配后擦除的AUC代价不超过0.005。
- [Skin Disease Prediction and Classification using Deep Learning: A Comparative Study of Four Convolutional Neural Networks and a Hybrid Image–Metadata Model on the HAM10000 Dataset](https://europepmc.org/article/PPR/PPR1402581) · 建议纳入，待审核 · `p-a7e9effab022075a7647`
  该研究在HAM10000皮肤镜数据集上比较ResNet-18、ResNet-50、VGG16与InceptionV3，并构建结合年龄、性别和病灶部位的混合模型，同时用Grad-CAM解释预测；摘要还报告了按年龄分组的公平性检查，发现两个纯图像模型对70岁及以上患者准确率最低。
- [Bayesian generative models can flag performance loss and bias in medical imaging.](https://europepmc.org/article/MED/43241646) · 建议纳入，待审核 · `p-039a137941917a230f3d`
  提出 SLUG：一种面向 VAE 的认知不确定性评分，结合拉普拉斯近似与随机迹估计，可随图像维度扩展，用于标记分布偏移与代表性不足偏差。在皮肤科临床影像与皮肤病理数据集上验证其可检测种族偏差与中心偏差，并与 MC-dropout、深度集成等五种基线比较，存储需求低数个量级。
- [KERAFound: Foundation Models for Anterior Segment Ocular Imaging](https://www.medrxiv.org/content/10.64898/2026.12.17.26370780v1) · 机器建议排除，待抽查 · `p-5e8dc0486d56dad0cab0`
  对DINOv3与MAE在前节OCT及Placido地形图上进行领域自监督继续预训练，比较其在下游角膜病等任务中的AUROC与标注效率；摘要报告不同编码器间性别、族裔、年龄亚组性能差距相似。
- [The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment](https://europepmc.org/article/PPR/PPR1385781) · 建议纳入，待审核 · `p-072907431d51b9388a88`
  随机对照实验（N=408）检验诱发愤怒、焦虑、厌恶或平静情绪后，受试者在8个心理健康紧急呼叫摘要中决定派遣警察还是医疗援助时，对带有种族偏置的AI建议的依赖。结果情绪未放大种族偏置，但偏置AI建议导致对黑人呈现者更倾向派警（OR=1.23）；对AI的信任与感知偏置影响依赖程度。
- [Racial Composition and Single-Input Dominance in the First Hospice Special Focus Program Cohort.](https://pubmed.ncbi.nlm.nih.gov/42895138/) · 建议纳入，待审核 · `p-e2c8854d96deaa4b99ad`
  横断面分析2024年全部7115家活跃临终关怀机构，检验SFP复合遴选算法与机构规模、患者种族构成及独立质量指标HVLDL的关联，并分解入选机构评分输入，发现遴选常由单一输入主导且不成比例地影响服务黑人患者的机构。
- [Machine Learning Validation Pipelines: From Tabular Benchmarking to Conformal Calibration and Execution-Grounded Agentic Testing](https://europepmc.org/article/PPR/PPR1370333) · 机器建议排除，待抽查 · `p-280deca54061942c17e6`
  该综述整合41项实证研究，提出五层机器学习验证流水线：数据泄漏防护与基线基准、可解释性审计、无分布不确定性量化（含类条件Mondrian保形校准与选择性人工移交）、部署前门槛检测与执行级多智能体验证；并报告财务ML文献元分析中解释忠实性基准使用率仅7.1%。
- [Capturing clinical heterogeneity: Towards rigorous, transparent, and equitable clustering in real-world healthcare data.](https://europepmc.org/article/MED/43138269) · 机器建议排除，待抽查 · `p-2c7085ff275de1ce8729`
  该综述讨论医疗真实世界数据中聚类方法的应用、验证与报告，提出五层验证框架与CREST报告标准，并泛泛讨论分析流程中的公平性考量及编码既有不平等的风险。
- [Contribution of artificial intelligence research to the development of inclusive applications for people with disabilities: A scoping review (2015-2025).](https://europepmc.org/article/MED/42879324) · 机器建议排除，待抽查 · `p-5ff397bb1086a10ff761`
  该范围综述（2015-2025）系统检索93项研究，评估AI在健康领域对残障人士的包容性与公平性，发现仅约12.9%研究采取具体公平措施、6.5%让残障人士参与共同设计。
- [Advancing Equitable and Trustworthy AI in Breast Cancer Detection Through Interpretable Deep Learning](https://europepmc.org/article/PPR/PPR1361567) · 建议纳入，待审核 · `p-6c2d4e6ce2f485ff83ff`
  该PRISMA系统综述综合50项研究，聚焦乳腺X线摄影（mammography）深度学习检测中的公平性问题，强调黑人女性、老年及高乳腺密度人群代表性不足，提出“推理偏差”概念及基于IoU、熵和KS统计的热图偏差评估框架，并列出五项研究空白。
- [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review and a Proposed Minimum Evaluation Checklist.](https://europepmc.org/article/MED/42933376) · 机器建议排除，待抽查 · `p-8133fbf008b01c6049b4`
  该范围综述梳理29项医学视觉语言模型可信度评估研究，涵盖鲁棒性、幻觉、分布偏移、视觉 grounding、可解释性、公平性等8个维度，并提出MiTEC最低评估清单；公平性仅在13.8%的研究中被评估，亚组分析少见。
- [Explainable and Trustworthy AI for Diabetic Retinopathy: A Systematic Review and Diagnostic Meta-analysis](https://europepmc.org/article/PPR/PPR1350140) · 机器建议排除，待抽查 · `p-9830d51967755c683818`
  系统综述与诊断性Meta分析，评估糖尿病视网膜病变（DR）的可解释与可信AI方法：检索2022–2026年研究，10项纳入、6项提供2×2数据，合并Any-DR检测敏感度0.9842、特异度0.9760；指出可解释性验证、外部验证、校准、亚组公平性、隐私与前瞻性人机评估证据不足。
- [Machine Learning to Assess Stimulant Therapy Risk for Stimulant Use Disorder.](https://europepmc.org/article/MED/43186166) · 建议纳入，待审核 · `p-a604b406485c915ee207`
  利用TriNetX电子病历纳入361004名启动兴奋剂治疗的成人，用随机森林、神经网络、梯度提升和弹性网预测兴奋剂使用障碍风险，AUROC大于0.9，并按性别与种族/族裔分层评估性能偏倚。
- [Beyond AUROC: External Validation, Calibration, and Explainability of Machine Learning Models for 30-Day Hospital Readmission Using Electronic Health Records—A Rapid Systematic Review](https://europepmc.org/article/PPR/PPR1346087) · 机器建议排除，待抽查 · `p-fb55a16fedc7a47752c1`
  该快速系统综述评估2020—2026年基于电子健康记录的30天再入院预测机器学习研究，统计外部/时间验证、校准、可解释性、临床效用和亚组公平性的报告情况，并提出超越AUROC的最小评价集。
- [Automated Clinical Summary Generation from interRAI Assessments Using Large Language Models: A Multi-Method Evaluation of Quality, Safety, and Equity](https://arxiv.org/abs/2612.34436) · 建议纳入，待审核 · `p-12526c1b6245f09566df`
  该研究评估GPT-4.1基于新西兰interRAI结构化老年照护评估生成临床摘要的质量、安全性与公平性，比较原始数据、Codebook富化及RAG三种数据准备方式，并检验摘要是否因毛利人与欧洲裔患者族裔而异，采用自动误差分析、PDQI-9、语义相似度与专家临床复核。
- [AI in clinical diagnostics in dermatology: applications, validation, and real-world use cases.](https://pubmed.ncbi.nlm.nih.gov/42386041/) · 机器建议排除，待抽查 · `p-1552776d1c218b2994e3`
  该综述概述皮肤科AI诊断应用（图像分诊、皮损评估、黑色素瘤风险流程、炎症性皮肤病严重度评分、AI辅助皮肤病理），并提出临床验证框架、部署模式与实施治理考量，强调性能不是单一数字，需结合预期用途、阈值、患病率与人机交互。
- [Exploring Racial Bias in Rating Facial Attractiveness Among Artificial Intelligence Platforms.](https://europepmc.org/article/MED/42906598) · 建议纳入，待审核 · `p-2511def0b4e92255227b`
  该横断面研究用120张AI生成的各族裔（黑人、白人、拉丁裔、亚裔）女性标准化正面照片，在五个商业化AI面部吸引力评分平台上进行评分，检验族裔间评分差异。结果显示白人女性平均分最高（8.18），黑人最低（6.91），白人与黑人差异+1.27（p&lt;0.001），提示部分平台存在偏向白人特征的评分偏差，供美容医学患者咨询时参考。
- [Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1) · 建议纳入，待审核 · `p-6edcca7f896ef73b933f`
  该研究构建了智利人群脑MRI解剖模板CL76（76名健康志愿者，0.55T T1加权成像），并与加拿大、印度、中国、韩国模板比较尺寸与比例，发现测试人群配准到CL76的形变显著更低，表明模板具有人群特异性，可用于减少单一MNI模板对他国人群分析的偏倚。
- [Evaluating four consumer artificial intelligence chatbots on smartphone dermatology images: diagnostic accuracy, the contribution of clinical context, and skin-tone equity](https://europepmc.org/article/PPR/PPR1365867) · 建议纳入，待审核 · `p-79ee704c380a3242315c`
  评估四款消费级AI聊天机器人（Grok、Gemini、GPT、Claude）对3005例SCIN智能手机皮肤科图像的诊断准确性，比较单图、多图、图文和纯文本输入条件，并分析Fitzpatrick肤色差异；发现模型准确性分层、临床背景增益有限，深色皮肤存在显著差异。
- [Reassessing chronotherapy evidence in immuno-oncology: a systematic review and critical appraisal of time-of-day studies.](https://europepmc.org/article/MED/43233927) · 待分析／证据不足 · `p-156fd437df0eb40753a8`
- [A Simple Method to Estimate the Infection Rate of a Disease in the General Population from Emergency Department Data](https://www.medrxiv.org/content/10.64898/2026.12.18.26370685v1) · 待分析／证据不足 · `p-15b8cb4d5f2b2afeb1c7`
- [The Effect of Combined Oral Contraception on Adolescent Mental Health: The Generation R Study](https://www.medrxiv.org/content/10.64898/2026.12.22.26371230v1) · 待分析／证据不足 · `p-184b854725456e1ccfc5`
- [Addressing Gendered Barriers to Immunization Uptake among Zero-Dose Children in Haruka Woreda, Afar Region, Ethiopia](https://www.medrxiv.org/content/10.64898/2026.12.22.26371113v1) · 待分析／证据不足 · `p-1fab656ead4b52360faf`
- [Clinical equipoise, treatment preferences and safety concerns for intravenous glucocorticoid treatment in acute intracerebral hemorrhage: a multicenter survey of healthcare professionals](https://www.medrxiv.org/content/10.64898/2026.12.17.26370774v1) · 待分析／证据不足 · `p-427d66ea317b9946bc80`
- ["You asked me to do this method but now you don't respect it". A Qualitative Analysis of Reproductive Coercion and Gender-Based Violence Experiences in Mauritius.](https://www.medrxiv.org/content/10.64898/2026.12.22.26370975v1) · 待分析／证据不足 · `p-75b4b39c6b94ee4f017a`
- [Prioritized or Uniform? Strengthening Health Equity Considerations for Public Health Emergency Preparedness - An environmental scan](https://www.medrxiv.org/content/10.64898/2026.12.15.26370277v1) · 待分析／证据不足 · `p-81f89ee9086bb86ad940`
- [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400900) · 待分析／证据不足 · `p-8aa908fe89ee02dd737f`
- [Self-rated health perception bias reveals biological and disease risk heterogeneity](https://www.medrxiv.org/content/10.64898/2026.12.16.26369929v1) · 待分析／证据不足 · `p-90a2cb190412486e4667`
- [Aligning the Allergy/Immunology Workforce to Address Disparities: Past, Present, and Future.](https://pubmed.ncbi.nlm.nih.gov/43234190/) · 待分析／证据不足 · `p-ab39a26dbf9218424d1d`
- [Abnormal Grey Matter Volumes Associated with Pelvic Pain and Endometriosis: A Cross-Sectional and Pre-Post Surgery Longitudinal Voxel-Based Morphometric Study](https://www.medrxiv.org/content/10.64898/2026.12.23.26369063v1) · 待分析／证据不足 · `p-b5cc62389b6b7f189488`
- [Statistical and computational methods for youth mental health: protocol for a scoping review of validation, equity and racial safety](https://europepmc.org/article/PPR/PPR1400901) · 待分析／证据不足 · `p-c98e93da83055eb0a324`
- [Predicting PANSS symptoms in schizophrenia spectrum disorders using speech only: an international, multi-centre, computational secondary analysis across multiple languages.](https://pubmed.ncbi.nlm.nih.gov/42991136/) · 建议纳入，待审核 · `p-dfd76ee4553e36909d88`
  该研究汇总10个国际中心453名精神分裂症谱系障碍患者的语音，比较16种算法预测8项PANSS症状，并对年龄、性别、教育程度和症状严重度进行偏倚检查，未发现年龄、性别或教育偏倚（男性N4准确率略低）。
- [Practice heterogeneity accompanying the rising use of proton therapy for paediatric patients: a nationwide study in France, 2006-2021](https://www.medrxiv.org/content/10.64898/2026.12.15.26370119v1) · 待分析／证据不足 · `p-e6830a5547dabee69360`
- [Synthetic clinical text generated by large language models: A scoping review.](https://pubmed.ncbi.nlm.nih.gov/43223294/) · 待分析／证据不足 · `p-6314de3af4c5961cb981`
- [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/) · 待分析／证据不足 · `p-c3ec381e2e5076241081`
- [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/) · 待分析／证据不足 · `p-d90b6dde1219d51f66ea`
- [Towards Generalizable Artificial Intelligence in Ophthalmology.](https://europepmc.org/article/MED/43240627) · 待分析／证据不足 · `p-d9329be5b9228e07b354`
- [AI governance frameworks for prediction models in healthcare: A scoping review.](https://europepmc.org/article/MED/43207646) · 待分析／证据不足 · `p-3819c7e547349a80a5bb`
- [Evolution of evidence and clinical care in pleural infection: from fibrinolysis to precision medicine.](https://pubmed.ncbi.nlm.nih.gov/43139375/) · 待分析／证据不足 · `p-2e4bca32f8d8076cca59`
- [Deep Learning for Treatment-Effect Estimation Using Electronic Health Records: A Narrative Review](https://europepmc.org/article/PPR/PPR1401855) · 待分析／证据不足 · `p-091a3ae4a14497d327ed`
- [Revolutionizing colorectal cancer care: The impact of artificial intelligence on screening, diagnosis, and treatment.](https://pubmed.ncbi.nlm.nih.gov/43222489/) · 待分析／证据不足 · `p-3e6549c789c198391443`
- [Telepharmacy: A New Frontier in Mycetoma Patient Care](https://europepmc.org/article/PPR/PPR1398766) · 待分析／证据不足 · `p-5e51c4a1353340da6165`

## In-processing Mitigation

- [Fair-LoRA: A Unified LoRA Framework for Fairness-Aware Medical Vision-Language Model Fine-Tuning](https://arxiv.org/abs/2612.29898) · 建议纳入，待审核 · `p-771fb1856a3d1f2d92d8`
  提出Fair-LoRA统一框架，通过LoRA低秩适配在医学视觉-语言模型微调中嵌入多种公平性目标（GroupDRO-LoRA、公平正则化FR-LoRA及混合HF-LoRA），并用可微的soft accuracy优化子组准确率差距。在青光眼检测（族裔分组）和心脏扩大检测（种族分组）上，仅更新不足0.5%参数即缩小子组准确率差距。
- [Signal or Spurious? The Diagnostic Trade-off of Debiasing Medical Vision Foundation Models](https://arxiv.org/abs/2612.41059) · 建议纳入，待审核 · `p-cad42c162485ecb5ebbf`
  提出一种区分“捷径”与“生物学代价”的检验：在年龄、性别匹配的患病/健康配对样本上再次擦除人口学特征，并减去随机重分配人口学特征的擦除代价。在视网膜照片和胸片上评估六个医学视觉基础模型，显示匹配后擦除的AUC代价不超过0.005。
- [Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping](https://arxiv.org/abs/2612.26318) · 相关，待核实是否纳入 · `p-4a4e5a5470bd06d7ee20`
  提出概念不变微调（CIFT），在内部表征中定位混杂概念并惩罚预测对其的依赖，在222个自然混杂胸片分类任务上提升平衡诊断判别并保持总体性能，并用于临床报告生成器。
- [Synthetic clinical text generated by large language models: A scoping review.](https://pubmed.ncbi.nlm.nih.gov/43223294/) · 待分析／证据不足 · `p-6314de3af4c5961cb981`
- [Towards Generalizable Artificial Intelligence in Ophthalmology.](https://europepmc.org/article/MED/43240627) · 待分析／证据不足 · `p-d9329be5b9228e07b354`

## Mitigation with Unverified Stage

- [From Local Predictors to a Hybrid EuroSCORE II: Development and Validation of an Adapted Risk Model for Isolated Coronary Artery Bypass Grafting in Algeria](https://www.medrxiv.org/content/10.64898/2026.12.15.26370524v1) · 机器建议排除，待抽查 · `p-018b66f38c6dfddff35c`
  该研究在阿尔及利亚单中心252例孤立性冠脉搭桥患者中评估EuroSCORE II、Logistic EuroSCORE与STS-PROM的校准度，发现国际模型均低估院内死亡率，并用Firth惩罚回归构建本地模型及融合EuroSCORE II的混合模型，混合模型AUC达0.919且校准改善。
- [Assessing Bias in AI-Mediated Radiology Resident Selection: A Discrete Choice Experiment.](https://pubmed.ncbi.nlm.nih.gov/43241145/) · 机器建议排除，待抽查 · `p-2ced0f3e15b4503b456a`
  利用1900对放射科住院医师申请者的离散选择实验，比较GPT-4与教师面试选择，并测试基础、群体引导与忽略种族/性别提示对属性权重及学业-种族权衡的影响。
- [Machine Learning Validation Pipelines: From Tabular Benchmarking to Conformal Calibration and Execution-Grounded Agentic Testing](https://europepmc.org/article/PPR/PPR1370333) · 机器建议排除，待抽查 · `p-280deca54061942c17e6`
  该综述整合41项实证研究，提出五层机器学习验证流水线：数据泄漏防护与基线基准、可解释性审计、无分布不确定性量化（含类条件Mondrian保形校准与选择性人工移交）、部署前门槛检测与执行级多智能体验证；并报告财务ML文献元分析中解释忠实性基准使用率仅7.1%。

## Post-processing Mitigation

- [Whole-genome sequencing in mitral valve prolapse: an exploratory study on genes associated with mitral valve prolapse and cardiac arrhythmias](https://www.medrxiv.org/content/10.64898/2026.09.03.26362147v2) · 待分析／证据不足 · `p-1f781773b765b49669e1`

## Pre-processing Mitigation

- [Cross-Institutional Validation of Type 2 Diabetes Risk Models: Evaluating Local Feature Attribution Stability and Demographic Subgroup Calibration Across Two Clinical Cohorts](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1) · 建议纳入，待审核 · `p-5d412620c5844799faea`
  在两个独立成人队列（N=2,768）中跨机构验证2型糖尿病风险预测模型，用RBO审计局部TreeSHAP解释稳定性，并按年龄与BMI分层开展最小支持门槛＋配对bootstrap的亚组校准评估；无监督CORAL将严重分布偏移下的亚组ECE降低68.4%–78.1%。
- [Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1) · 建议纳入，待审核 · `p-6edcca7f896ef73b933f`
  该研究构建了智利人群脑MRI解剖模板CL76（76名健康志愿者，0.55T T1加权成像），并与加拿大、印度、中国、韩国模板比较尺寸与比例，发现测试人群配准到CL76的形变显著更低，表明模板具有人群特异性，可用于减少单一MNI模板对他国人群分析的偏倚。
- [Artificial Intelligence in the Early Recognition and Management of Neurologic Disorders: A Practical Guide for Internists and Pediatricians](https://europepmc.org/article/PPR/PPR1401912) · 待分析／证据不足 · `p-13a9770a881839f0c904`
- [More Human, Not Less: Artificial Intelligence and the Future Profession of Paediatric Surgery-A Scoping Review.](https://pubmed.ncbi.nlm.nih.gov/43223320/) · 待分析／证据不足 · `p-50cf38d034f9ebe03790`
- [Evidence and Applications of Artificial Intelligence in Target Trial Emulation: Scoping Review.](https://europepmc.org/article/MED/43239770) · 待分析／证据不足 · `p-a3bf9c4f36a67b165328`
- [Synthetic clinical text generated by large language models: A scoping review.](https://pubmed.ncbi.nlm.nih.gov/43223294/) · 待分析／证据不足 · `p-6314de3af4c5961cb981`
- [Evolution of evidence and clinical care in pleural infection: from fibrinolysis to precision medicine.](https://pubmed.ncbi.nlm.nih.gov/43139375/) · 待分析／证据不足 · `p-2e4bca32f8d8076cca59`
- [Chatbots for Perinatal Depression and a Conceptual Framework for Clinical Implementation: Scoping Review.](https://pubmed.ncbi.nlm.nih.gov/43226762/) · 待分析／证据不足 · `p-9e4ece371b214840784f`
- [Telepharmacy: A New Frontier in Mycetoma Patient Care](https://europepmc.org/article/PPR/PPR1398766) · 待分析／证据不足 · `p-5e51c4a1353340da6165`

## 待分类

- [An Interpretable Machine-Learning Framework for Prioritizing Management-Reviewed Outpatient Feedback: Development and Temporal Validation](https://europepmc.org/article/PPR/PPR1402876) · 机器建议排除，待抽查 · `p-e730f648d625ab682f04`
  该研究基于结构化门诊满意度问卷（开发集18,056份、时间验证集23,451份），比较逻辑回归、LASSO、Elastic Net、随机森林、XGBoost、LightGBM与CatBoost在固定复核容量下优先识别需质量管理复核的负性事件的能力。XGBoost开发集AP最高（0.797），时间验证AP 0.626、AUC 0.870；5%容量下捕获48.9%事件，优于简单规则，但优势随容量变化。
- [Clinical trajectories in acute decompensation of cirrhosis: Applicability of the early decompensation phenotypic classification in an Indian cohort.](https://pubmed.ncbi.nlm.nih.gov/43230010/) · 机器建议排除，待抽查 · `p-28dfc26e037f2d1559cc`
  该前瞻性观察研究在105例印度急性失代偿期肝硬化患者中验证PREDICT表型分类（SDC/UDC/pre-ACLF）的适用性，并评估基线炎症标志物（如hs-CRP）与ACLF发生及6个月死亡的关联。
- [Pre-pregnancy human papillomavirus-related diagnoses, vaccination, and postpartum cardiovascular risk: a retrospective cohort study](https://europepmc.org/article/PPR/PPR1401328) · 机器建议排除，待抽查 · `p-30a25802663be0a00a36`
  基于IQVIA PharMetrics Plus行政索赔数据的回顾性队列研究，纳入约245万名活产女性，分析孕前HPV相关诊断（低危或高危HPV、宫颈不典型增生）及HPV疫苗接种与产后80周内复合心血管事件的关联。多因素logistic回归显示HPV相关诊断与风险无显著升高，HPV疫苗接种与风险轻度降低相关（aOR 0.931）。文中仅提及使用Microsoft Copilot进行语言编辑。
- [Offline, explainable chest radiograph decision support for resource-limited clinics: development and benchmark evaluation of SYPA](https://www.medrxiv.org/content/10.64898/2026.12.14.26370489v1) · 机器建议排除，待抽查 · `p-4f738d50e616520b42df`
  开发离线可解释胸片决策支持系统SYPA，评估儿童肺炎及CheXpert多标签分类性能，报告阈值敏感性与年龄相关域偏移。
- [A coronary artery disease polygenic risk score modestly improves five-year risk prediction and clinical utility at guideline thresholds in an Australian cohort](https://www.medrxiv.org/content/10.64898/2026.12.18.26370936v1) · 机器建议排除，待抽查 · `p-543a128fea8f7d851015`
  该研究在澳大利亚QSkin队列（14,074名欧洲血统参与者）中建立性别分层的病因特异性Cox模型，评估冠状动脉疾病多基因风险评分（PRS）在5年风险预测与指南治疗阈值下临床效用方面的增益。结果显示PRS使时间依赖AUC由0.737升至0.753，净获益每万人增加5.5例；探索性亚组分析中净获益仅在男性和60–79岁人群中提升。
- [Deep Learning of SEEG High-Frequency Oscillations Predicts Postsurgical Seizure Outcomes Best in Lesional Epilepsy](https://www.medrxiv.org/content/10.64898/2026.12.16.26370483v1) · 机器建议排除，待抽查 · `p-6c86e749f2dc7b1a0f85`
  该研究构建并外部验证三支卷积神经网络，利用立体定向脑电图（SEEG）非快速眼动睡眠期高频振荡与棘波特征预测难治性局灶性癫痫术后持续发作，并按MRI病灶可见性、病理类型等临床亚组比较AUROC、AUPRC、F1等表现。
- [Individualised evoked response detection based on the spectral noise colour](https://www.medrxiv.org/content/10.64898/2026.04.11.26350685v4) · 机器建议排除，待抽查 · `p-86aea50caf402c08ed52`
  提出Fmpi统计推断框架，利用背景噪声功率谱直接估计有效自由度，用于EEG/MEG听觉诱发电位检测，并在成人及婴儿数据上验证校准性与检测效率。
- [Endogenous negative controls resolve missing-control bias in human atlases](https://arxiv.org/abs/2612.40173) · 机器建议排除，待抽查 · `p-8bbfc26cfdfcdb8f5b02`
  文章提出证据约束神经参考学习ENRL，利用活检中共同采样的非目标细胞作为内源阴性对照，校正外部参考带来的队列与处理偏移，降低单细胞图谱疾病分析假阳性并识别跨器官捕获伪影。
- [Impact of L3 landmark selection on CT-derived psoas muscle measurements and sarcopenia classification: a methodological variability analysis.](https://pubmed.ncbi.nlm.nih.gov/43216067/) · 机器建议排除，待抽查 · `p-edf0e745ec818b141595`
  该回顾性研究纳入100例腹部增强CT，基于自动分割比较L3椎体五个轴位标志点（椎体中心、全椎体中点、全层面均值、上/下边界）对总腰大肌面积、腰大肌指数及CT肌少症分类的影响。结果显示中央标志点相关性近完美，而边界标志点致肌少症患病率在7–17%与76–94%之间剧烈分歧，建议以全L3平均或椎体中心作为标准化候选方案。
- [Obstructive sleep apnea in male infertility and hypogonadism: a large-scale study in the &lt;i&gt;All of Us&lt;/i&gt; Research Program.](https://europepmc.org/article/MED/43230417) · 机器建议排除，待抽查 · `p-f48f2c001499065ea523`
  利用All of Us研究项目中83 690名男性的电子健康记录数据，横断面分析男性不育（n=1025）与男性性腺功能减退（n=2863）患者的阻塞性睡眠呼吸暂停（OSA）诊断率，使用多因素logistic回归、倾向评分匹配和E值进行关联分析。
- [A Method for Analyzing Public Centers for Medicare & Medicaid Services Deficiency Narratives with Natural Language Processing](https://www.medrxiv.org/content/10.64898/2026.12.15.26370580v1) · 机器建议排除，待抽查 · `p-fa22ff2af9e2860792bd`
  本文提出一种分析美国联邦医保医院缺陷调查叙述文本的多阶段流程：先以确定性规则筛出急诊相关记录，再以大语言模型打分、人工核准阈值并自动摘要。以急诊滞留为例，规则阶段召回率1.000、精确率0.857，模型标记出600条高相关记录。
- [BridgeJEV: Decoupling Causal Bias and Bridging Pathology Vision for Unified Histopathology Classification](https://arxiv.org/abs/2612.34670) · 机器建议排除，待抽查 · `p-4e78072e6a91dd7b9a84`
  提出BridgeJEV：将冻结的Virchow2病理特征经零初始化残差分支注入MedGemma-4B，并用共享位置起点与等变集合头对候选选项独立打分，解决统一多器官组织病理分类中细粒度形态缺失与选项顺序偏置问题。在6个基准、4个器官、37类上达67.93%平均平衡准确率，选项反转下预测翻转降至0.21%。
- [Cardiovascular Outcomes After Transition From Tamsulosin to 5-Alpha-Reductase Inhibitor Therapy Following a Cardiovascular Event in Men With Benign Prostatic Hyperplasia: A Propensity-Matched TriNetX Study.](https://europepmc.org/article/MED/43223436) · 机器建议排除，待抽查 · `p-77754725a043150d74f1`
  该研究利用TriNetX美国协作网络，对良性前列腺增生合并心血管事件后继续使用坦索罗辛或换用非那雄胺/度他雄胺的男性进行1:1倾向性评分匹配，比较90-730天内心肌梗死、心衰、心脏骤停、脑梗死的复合结局及死亡。
- [Assessing the analytic readiness of routinely collected disease registries for prognostic research: a tiered framework illustrated in a national interstitial lung disease registry.](https://pubmed.ncbi.nlm.nih.gov/43223493/) · 机器建议排除，待抽查 · `p-e4fda328dfd33bf3968a`
  提出分层“分析就绪度”框架（队列定义与描述、基线预测因子、结局模块），并在英国国家间质性肺病登记库中示例应用，报告各分析可用的分母（如70.2%具备关键基线变量，仅6.4%有9–15个月随访FVC），并指出HRCT完成率随登记年代变化。未拟合任何模型。
- [Sensitivity Analysis for Treatment Effect Varieties with Application to Difference-in-Differences](https://arxiv.org/abs/2612.31299) · 机器建议排除，待抽查 · `p-03120bc928e5bb4d08df`
  本文提出因果推断中治疗效应变体（ATE/ATT/ATU）的敏感性分析方法，给出准高斯校准、堆叠构造与Neyman正交得分，用于交错采纳双重差分设计下的平行趋势违背界定，并应用于住院对自付医疗支出影响的实证分析。
- [When a Tertiary-Center EHR Cannot Support Its Own Protocol: Methodologic Lessons for Making Real-World Data Usable for Causal Inference](https://www.medrxiv.org/content/10.64898/2026.12.21.26371123v1) · 机器建议排除，待抽查 · `p-1bebdfb1abe1956b0819`
  该研究在单中心电子病历数据仓库上检验预注册因果推断协议（TMLE、超级学习器、阴性对照校准）的可行性，针对炎症性肠病相关女性特异性癌症累积发病率风险差。结果主估计量无法估计，约束从事件稀缺转为正性违背、再到连续协变量退化；作者提出暴露泄漏协变量审计、可行性门槛、失败模式分类与双约束诊断等方法学工具。
- [Translating Whole-Blood Bulk Transcriptomics into a Monocyte Single-Cell-Type Transcript Abundance Assay (Direct LS-TA Bioassay) for Active Tuberculosis](https://www.medrxiv.org/content/10.64898/2026.12.21.26371190v1) · 机器建议排除，待抽查 · `p-1ea25db07c99703e5c8d`
  该研究提出直接白细胞单细胞类型转录本丰度（Direct LS-TA）检测方法，通过比值型标志物（RBB）在不清分选的情况下从全血中定量单核细胞特异性基因表达，用于活动性肺结核诊断，并在六个转录组数据集上以ROC和机器学习与其他基因集比较。
- [From Awareness to Mitigation: A Needs Assessment of Cross-Cultural Competency and Implicit Bias Education Across Medical Training](https://www.medrxiv.org/content/10.64898/2026.12.15.26370602v1) · 机器建议排除，待抽查 · `p-344b581254ecc7fdb2c9`
  单中心横断面问卷调查（216名预科生、医学生及住院医师）评估其跨文化能力与隐性偏见教育培训现状与需求，发现培训满意度中等、自感准备不足，偏好短时课程并愿参与IAT。
- [Clinician-Induced Diagnostic Anchoring in Large Language Models: A Pre-Registered Pilot Study](https://www.medrxiv.org/content/10.64898/2026.12.23.26371350v1) · 机器建议排除，待抽查 · `p-50c7814095b1a15b60f0`
  一项预注册试点研究：用22个足病临床病例、三种大语言模型和四种提示框架（中性、锚定、强偏倚、魔鬼代言人），检验临床医生的诊断印象是否会影响模型识别危险替代诊断，并评估魔鬼代言人提示能否缓解该效应，主要指标为危险诊断捕获率（DDCR）与锚定指数。
- [Endovascular Thrombectomy vs Medical Management for Acute Vertebrobasilar Tandem Artery Lesions.](https://europepmc.org/article/MED/43204811) · 机器建议排除，待抽查 · `p-817d76d257ea41babdce`
  该研究为多中心前瞻性登记研究，比较急性椎基底动脉串联病变患者接受血管内取栓与单纯药物治疗的90天功能结局，采用logistic回归、IPTW和倾向性评分匹配分析，并报告死亡率与症状性颅内出血差异。
- [Post-Deployment Causal Monitoring of Healthcare AI](https://arxiv.org/abs/2612.32890) · 机器建议排除，待抽查 · `p-bea826ce7fde3d5a38ca`
  提出用于医疗AI部署后监测的近端因果推断框架，为每位使用AI的临床医生构建合成控制以估计无AI时的反事实结果，处理渐进推广、使用强度差异和未测量混杂；在密歇根医学中心的环境AI记录员数据上估计每次就诊EHR时间减少51秒。
- [Biological foundation model variant-effect predictions add to genetic support for drug targets](https://www.medrxiv.org/content/10.64898/2026.12.17.26370801v1) · 机器建议排除，待抽查 · `p-c0a65b4db1906dcf90a1`
  提出将生物基础模型变异效应预测整合进基因聚合检验与孟德尔随机化框架，并在UK Biobank多基因性状中评估药物靶点富集与临床试验成功率。
- [State-Level Hypertension Burden and Undiagnosed Fraction in the United States: Racial Disparities and Geographic Variation, 1999-2023](https://www.medrxiv.org/content/10.64898/2026.12.22.26371205v1) · 机器建议排除，待抽查 · `p-cebb04ba1464f76e0d23`
  该研究结合NHANES实测血压与BRFSS自报诊断数据，用校准和贝叶斯时空模型估计1999-2023年美国州级高血压总患病率及未诊断比例，并报告黑人与白人及地区差异。
- [Progressing From Association to Causation: Examining Prior Antibiotic Exposure and Antimicrobial Resistance Across Three US Health Systems Using Causal Machine Learning.](https://europepmc.org/article/MED/42878671) · 机器建议排除，待抽查 · `p-ef01908a70510b22bc66`
  该研究利用双机器学习因果推断框架，分析三个美国医疗系统逾116万例培养记录，估计既往90天抗生素暴露与同类耐药性的因果关系，并比较经验性治疗无效比例。
- [Expert Evaluation of Agentic Artificial Intelligence for the Design of Target Trial Emulations](https://www.medrxiv.org/content/10.64898/2026.12.18.26370884v1) · 机器建议排除，待抽查 · `p-f8600b2a9cf7a71a46aa`
  该横断面多机构评估研究让基于GPT-5的多智能体系统生成25份目标试验模拟方案，由两名盲法评审者按改编TARGET清单与APPRAISE工具评分，并与6份人工撰写方案比较，发现AI方案多数要素规范但识别假设与统计分析常不完整，且全部存在至少一项潜在偏倚标记。
- [Multi-Ancestry Cis-Mendelian Randomisation and 83-Subpopulation GenomeIndia Audit of Clinical Biochemistry Biomarkers, One-Carbon/Vitamin B12 Pathways, and Erythrocytic HbA1c Diagnostic Bias](https://www.medrxiv.org/content/10.64898/2026.12.19.26371029v1) · 机器建议排除，待抽查 · `p-f97fe1b8849e59d1d2de`
  该研究对胆红素、维生素B12/叶酸及HbA1c相关的遗传位点开展多祖先cis-MR与共定位分析，并在GenomeIndia 83个亚群中做可迁移性与等位基因数加权Wahlund审计，发现红细胞相关位点强烈影响HbA1c而与血糖关联不明确，提示非血糖因素导致HbA1c判读偏倚。
- [Trends and Disparities in Telehealth Use for Mental Health Treatment Among US Adults From 2022 to 2024 Using Nationally Representative Data: Repeated Cross-Sectional Study.](https://pubmed.ncbi.nlm.nih.gov/43227359/) · 机器建议排除，待抽查 · `p-05e463bc2b6c0f0c9473`
  基于2022—2024年NSDUH全国代表性数据，分析美国成年人远程医疗心理健康与物质使用治疗的使用趋势及差异；发现总体使用率稳定，但非都市、无保险及老年人群使用率显著更低。
- [Concurrent agreement between a smartphone-based and a wearable sensor system for postural sway analysis in the assessment of individuals with acute vertigo](https://www.medrxiv.org/content/10.64898/2026.12.15.26370394v1) · 机器建议排除，待抽查 · `p-42575ae9ec642316a935`
  该研究比较了基于智能手机与可穿戴传感器系统在54名健康者和28名急性前庭综合征患者中评估姿势摇摆的一致性，使用ICC与Bland-Altman分析，结果显示两类系统的摇摆幅度、速度与加速度一致性良好至优秀。
- [Estrogen receptor as an accessible prognostic marker for endometrial carcinoma in resource-limited settings: a Chinese multicenter study within the ESGO/ESTRO/ESP risk stratification.](https://europepmc.org/article/MED/43208969) · 机器建议排除，待抽查 · `p-4fc746b664c063db0f57`
  研究在中国22家中心4,891例子宫内膜癌队列中评估ER状态与DFS/OS的关联，并按ESGO/ESTRO/ESP风险组分层及倾向评分匹配分析。
- [Chest X-Ray Counterfactual Generation via Linear Editing and Inversion of Foundation Model Embeddings](https://arxiv.org/abs/2612.20607) · 机器建议排除，待抽查 · `p-5d5a321520799497f1ba`
  提出基于MedSigLIP嵌入联合岭回归的胸片反事实生成方法，通过冻结解码器的嵌入反演实现发现增删编辑，在MIMIC-CXR上编辑强度高且混淆信息泄漏少于RadEdit，并零样本迁移至CheXpert。
- [Psychiatric comorbidity in dissociative identity disorder: A meta-analysis](https://www.medrxiv.org/content/10.64898/2026.10.06.26364737v2) · 机器建议排除，待抽查 · `p-5ffe163dfa512f8e9e1e`
  该文是一项系统综述与随机效应荟萃分析，估计成人解离性身份障碍（DID）患者23种精神科共病的合并患病率（如PTSD 87.44%、抑郁62.64%、边缘型人格障碍47.05%），并考察异质性与调节因素。
- [Reliability and responsiveness of digital mobility outcomes derived from remote augmented-reality rehabilitation in Parkinson's disease](https://www.medrxiv.org/content/10.64898/2026.12.21.26371182v1) · 机器建议排除，待抽查 · `p-73c5e5bfa7c29fe6136e`
  该研究基于78名帕金森病患者6周居家增强现实（AR）眼镜康复数据，提取下蹲、转移、转身与直线行走等数字移动结局（DMO），评估其组内可靠性、最小可检测变化（MDC）及纵向变化，结果显示可靠性中等至优良且个体反应异质。全篇未涉及算法公平性或亚组差异分析。
- [Real-World Pharmacovigilance Analysis of Nerandomilast-Related Adverse Event Reports Using FAERS and VigiAccess: A Cross-Database Comparison](https://europepmc.org/article/PPR/PPR1402458) · 机器建议排除，待抽查 · `p-80ef071f2fea69332679`
  该研究基于FAERS与VigiAccess数据库，对纳朗多米司特相关不良事件报告进行比例失衡分析（ROR、PRR、BCPNN、MGPS），识别29个候选信号并比较两库报告一致性（Jaccard 0.825，Spearman ρ=0.990）。
- [Genome-wide association study of blood pressure-independent aortic stiffness identifies loci linked with cell-matrix structure](https://europepmc.org/article/PPR/PPR1400033) · 机器建议排除，待抽查 · `p-89b9aea6f62ea8c37b60`
  该研究利用深度学习分割心脏磁共振图像，在45,789名UK Biobank参与者中构建不依赖血压的主动脉僵硬度指标β，并进行全基因组关联分析，鉴定出17个位点（14个经血压与主动脉面积校正后仍显著），并用孟德尔随机化分析血压与β的因果方向。
- [Polygenic Risk Scores for Chronic Widespread Pain Predict Pain Severity and Clinical Subtypes in a Population-Based Depression Cohort](https://www.medrxiv.org/content/10.64898/2026.12.09.26370024v1) · 机器建议排除，待抽查 · `p-90a9247fce4f79307f91`
  研究利用澳大利亚抑郁症遗传队列，构建慢性广泛性疼痛多基因评分，并与疼痛严重程度、性别交互及潜类别疼痛亚型关联，属于遗传风险分层而非算法公平性研究。
- [Causal relationships between weather variables can hinder model-based inference of their effects on disease transmission.](https://www.medrxiv.org/content/10.64898/2026.12.14.26370434v1) · 机器建议排除，待抽查 · `p-942d574600538733bf8d`
  该研究通过模拟不同气候下的呼吸道病毒病例数据，回拟传播模型，考察天气变量间因果关系对天气效应估计的影响，发现温度、露点与相对湿度之间的关联会导致系统性偏倚和可识别性问题。
- [Estimating the hospital burden of respiratory viruses after adjustment for partial virological testing](https://www.medrxiv.org/content/10.64898/2026.12.22.26370830v1) · 机器建议排除，待抽查 · `p-94b45a9bdd42d62e39da`
  该研究利用多中心大学医院2016–2025年常规临床、实验室与行政数据，建立动态病毒清除与分类模型，对急诊就诊、住院和死亡等指标进行校正，以估计因检测不充分而被低估的呼吸道病毒住院负担。
- [Cardiac Medication Exposure and Long-Term Outcomes in Patients with Fontan Circulation: Insights from the Pediatric Heart Network Fontan Cohort](https://www.medrxiv.org/content/10.64898/2026.12.10.26370187v1) · 机器建议排除，待抽查 · `p-99b53383b9a926fecaba`
  该研究基于Pediatric Heart Network Fontan队列（F1 N=546，F3 N=373），用Cox回归评估Fontan循环患者心脏药物暴露（利尿剂、盐皮质激素受体拮抗剂等）与死亡/移植、心室功能及峰值摄氧量的长期关联，随访中位15.5年。
- [AI scribes in primary care: a multi-country, mixed-methods deliberative workshop study.](https://europepmc.org/article/MED/43181144) · 机器建议排除，待抽查 · `p-b46cf7fcafdba1284a9c`
  该研究通过多国混合方法研讨工作坊，调查54名基层医疗人员对AI环境语音技术（AVT）用于临床文书的可接受性、互操作性与实施障碍，发现其被视为可提升效率与患者中心性，但受EHR整合、语言口音多样性、安全与治理等因素影响。
- [Early postoperative arthrogenic muscle inhibition is associated with worse patient-reported outcomes two years after total knee arthroplasty.](https://europepmc.org/article/MED/43216147) · 机器建议排除，待抽查 · `p-be070b89bcff5cb45c6c`
  该观察性队列研究评估全膝关节置换术后15天关节源性肌肉抑制（AMI）与2年后患者报告结局（SKV、WOMAC、KSS）的关联，纳入180例患者，未涉及人工智能或公平性分析。
- [Where Does the Alignment Lie? What Language Models and Reading Brains Actually Share](https://arxiv.org/abs/2612.28320) · 机器建议排除，待抽查 · `p-c645c9f793e55fea188f`
  该研究检验语言模型（Pythia、Gemma-3）与阅读时词语级EEG（ZuCo 2.0）预测对齐的来源，使用稀疏自编码器分解，并加入混淆控制、置换检验与无语义基线PWR。结果显示最强相关性主要来自词位置与结构特征，而非语义处理。
- [Culturally Tailored Interventions for Latino Youth With Type 1 Diabetes: Insights From a Multisite Approach to Bridge Gaps in Care.](https://pubmed.ncbi.nlm.nih.gov/43225054/) · 机器建议排除，待抽查 · `p-d915e60dc428688692f9`
  该研究评估了面向拉丁裔1型糖尿病青少年的文化适配、家庭为中心共享医疗预约模式（LP）的可行性与可接受性，并考察A1C、住院、DKA、严重低血糖等临床结局变化。方法为多中心前后对照的描述性统计、t检验与回归分析，非算法研究。
- [Endpoint hierarchy in cell- and gene-based regenerative therapies for knee osteoarthritis: a translational analysis of the DMOAD portfolio](https://europepmc.org/article/PPR/PPR1392188) · 机器建议排除，待抽查 · `p-dea44fc65aa16bf7f301`
  该研究分析2006–2025年ClinicalTrials.gov注册的152项膝骨关节炎DMOAD试验、1308个结局指标，考察结构性与生物学候选终点在全部结局与主要结局中的保留率差异，并比较再生疗法与其它疗法的终点层级分布。
- [Primary and community care service use and hospitalisation among people with dementia in England and Wales in the last three months of life: a mixed-methods secondary analysis](https://www.medrxiv.org/content/10.64898/2026.12.15.26370438v1) · 机器建议排除，待抽查 · `p-f09c171832102cbf3f26`
  一项混合方法二次分析，基于英格兰和威尔士全国代表性死亡回溯调查，考察339名痴呆逝者生命最后三个月的社区照护服务使用与住院关系，并按居住场所（居家/养老院）做亚组分析，结合自由文本访谈主题整合结果。
- [Disparities in Oropharyngeal Squamous Cell Carcinoma Incidence and Mortality Trends by Sex and Appalachian Status](https://www.medrxiv.org/content/10.64898/2026.12.16.26370682v1) · 机器建议排除，待抽查 · `p-f67e8fa3404ab00165cc`
  基于美国癌症统计与SEER数据（2005–2022），分析HPV相关口咽鳞癌发病与发病率基础死亡率在阿巴拉契亚与非阿巴拉契亚地区、性别、年龄及分期上的差异，使用率比与Joinpoint回归评估趋势。
- [Investigating the associations between renin-angiotensin system drugs and COVID-19 outcomes in over 6 million antihypertensive users from England and Wales](https://www.medrxiv.org/content/10.64898/2026.12.03.26369562v1) · 机器建议排除，待抽查 · `p-02499f584e02d1494140`
  该研究基于英格兰与威尔士逾600万高血压患者的电子健康档案，采用观察性队列与固定效应Meta分析，评估肾素-血管紧张素系统药物（ACEi/ARB）与COVID-19诊断、住院、ICU、通气及死亡结局的关联，并按新用户及族裔分组进行亚组分析。
- [TACO: Leveraging Trans-Ancestry Gene Co-Regulation for Transcriptome-Wide Association Studies](https://www.medrxiv.org/content/10.64898/2026.12.14.26370481v1) · 机器建议排除，待抽查 · `p-0fc1469952654bb46523`
  TACO是一个基于汇总统计的跨祖先基因共调控框架，用于转录组关联研究（TWAS），在分离遗传调控表达效应与多效性的同时提升代表性不足人群的检验功效，并报告了I类错误控制与基因发现结果。
- [Early Antibiotic Exposure in Necrotizing Pancreatitis Is Associated With Higher Mortality and Complication Rates.](https://europepmc.org/article/MED/43163999) · 机器建议排除，待抽查 · `p-16d431d00ad64f002c34`
  该研究基于TriNetX多中心回顾性队列（7413对倾向评分匹配患者），评估急性坏死性胰腺炎患者早期抗生素暴露与30天死亡率及并发症的关联，发现抗生素组死亡率和各类并发症发生率更高，提示抗菌药物管理的重要性。
- [MRI-based dental maturity in newborns reflects prenatal exposures and predicts timing of primary tooth eruption.](https://pubmed.ncbi.nlm.nih.gov/43153520/) · 机器建议排除，待抽查 · `p-1bc548328902f33c5221`
  本研究利用新生儿脑MRI训练3D U-Net分割牙列，提取牙齿体积、矿化及牙弓几何特征，预测出生后月经龄并构建校正后的牙龄差（TAG），在1,644例扫描中评估其与产前暴露及乳牙萌出时间的关系。
- [Finance and fertility forty years after Warnock.](https://pubmed.ncbi.nlm.nih.gov/41395971/) · 机器建议排除，待抽查 · `p-21d7c3a938e20a6b8d8d`
  该文为观点/评论性文章，讨论出版Warnock报告四十年后私募股权与风险资本进入辅助生殖领域，重塑IVF的组织、实践与定价、劳动力、临床研究与培训，并提及AI胚胎选择、DIY生育应用等技术创新如何被金融逻辑框定，呼吁更新监管框架。
- [AI governance for West African health systems in transition.](https://pubmed.ncbi.nlm.nih.gov/43187652/) · 机器建议排除，待抽查 · `p-256825a9868fe520e82a`
  该文提出面向西非卫生系统的“转型适配型”AI治理框架，主张按序部署AI干预并建设监管能力，以心血管照护为例列出情境化验证、部署后监测和区域数据与采购协调三项优先事项。
- [Substance Use, Mental Health, and Health care Disparities in Transgender Adolescents.](https://europepmc.org/article/MED/43102452) · 机器建议排除，待抽查 · `p-280b09970b4acd990ff4`
  基于TriNetX数据库的回顾性配对队列研究，比较跨性别与性别多元青少年与顺性别同龄人在物质使用障碍、精神健康障碍及医疗服务利用上的差异，采用倾向性评分匹配与比值比分析；发现跨性别组患病率与就诊率更高，抑郁介导了大部分差异（大麻与致幻剂除外）。
- [Clinical and molecular characteristics associated with megakaryocytic dysplasia in patients with myelodysplastic syndromes.](https://pubmed.ncbi.nlm.nih.gov/43043920/) · 机器建议排除，待抽查 · `p-35e6e11c24cb884c5eeb`
  研究回顾性分析169例骨髓增生异常综合征患者的骨髓形态学，比较巨核细胞发育异常阳性与阴性组的血液学、细胞遗传学及突变特征，发现EZH2突变是唯一独立相关的分子因素。
- [Subthalamic Deep Brain Stimulation Modulates Disparity-Driven but not Blur-Driven Vergence in Parkinsons Disease](https://www.medrxiv.org/content/10.64898/2026.12.10.26370184v1) · 机器建议排除，待抽查 · `p-3fabd793c0818b4df6fd`
  该摘要研究丘脑底核脑深部电刺激（STN DBS）对帕金森病患者双眼视差-模糊与单纯模糊聚散运动的影响，并做探索性预测分析（留一患者交叉验证），发现DBS偏向调节视差驱动聚散。
- [Multidimensional health disparities by insurance status among adults in post-conflict Liberia: a cross-sectional study across four counties](https://www.medrxiv.org/content/10.64898/2026.12.04.26369656v1) · 机器建议排除，待抽查 · `p-6ed52f2089f8a2f8cd3c`
  该文为利比里亚四县横断面调查，比较参保与未参保成年人在疼痛、功能障碍、社会参与及幸福感等PROMIS/WHODAS/WHO-5指标上的差异，并呼吁全民医保设计纳入非正规部门与心理健康福利。
- [Renal function adjusted pTau217 improves diagnostic performance and cost-efficiency for detection of amyloid pathology](https://www.medrxiv.org/content/10.64898/2026.12.15.26370568v1) · 机器建议排除，待抽查 · `p-72cfb9f450fa269dd043`
  研究在五个队列（HABS-HD、WRAP、ADNI、CAM、MCSA，共2780人）中评估用eGFR对血浆pTau217做残差校正以检出Aβ PET阳性淀粉样病理的效果。低eGFR与pTau217升高相关而与Aβ PET无关；校正后总体AUC提升0.8%，需确认性PET减少4.4%，成本效益提高，CKD亚组改善最明显（AUC+2.1%，假阳性减少63.2%）。
- [Approximating full sample likelihoods from case-control rare variant summary statistics](https://www.medrxiv.org/content/10.64898/2026.12.08.26369872v1) · 机器建议排除，待抽查 · `p-74c367f4a56bcae1a419`
  该文提出渐近轮廓对数似然（APLL）方法，仅利用病例-对照罕见变异负荷检验的汇总统计量来近似全样本轮廓似然，用于跨队列荟萃分析、基因集富集分析和经验贝叶斯效应估计，并发布开源包rvlrs。
- [FAIR assessment of a published biomedical dataset: evaluating the impact of metadata enrichment and repository migration.](https://europepmc.org/article/MED/43148414) · 机器建议排除，待抽查 · `p-8e5f85f42e21adebafb3`
  该文为一篇案例研究，评估已有药物数据集在元数据丰富与仓库迁移（Harvard Dataverse→Zenodo）后FAIR评分的变化，使用FAIR-Checker、F-UJI及人工评估比较三阶段得分。
- [Speech Heterogeneity and Functional Connectivity in Individuals at Clinical High Risk of Psychosis.](https://pubmed.ncbi.nlm.nih.gov/43117736/) · 机器建议排除，待抽查 · `p-97256bd34bbdbfbc7fa3`
  利用AMP精神分裂症项目24个站点425名参与者（343名临床高风险者与82名对照）的开放式访谈语言特征进行共识聚类，识别出语言复杂度较低与较高的两个亚组，并关联阴性症状、认知表现与静息态fMRI功能连接改变。
- [What did we learn from the first prospective, randomized, double-blind, placebo-controlled study of epalrestat therapy in pediatric participants with Phosphomannomutase 2 Deficiency (PMM2-CDG)?](https://www.medrxiv.org/content/10.64898/2026.12.22.26371242v1) · 机器建议排除，待抽查 · `p-9ba92ea59c108ffa298f`
  一项针对PMM2-CDG儿童的随机双盲安慰剂对照试验，评估依帕司他对尿山梨醇、抗凝血酶III活性和ICARS复合终点的作用；主要终点组间无显著差异，事后基因型分层提示可能的应答亚组，并报告了肝纤维化。
- [Subjective wellbeing and mortality in adults from 25 high-income, middle-income, and low-income countries: a prospective cohort study.](https://pubmed.ncbi.nlm.nih.gov/43139054/) · 机器建议排除，待抽查 · `p-a614a7862e1fe1074621`
  PURE前瞻性队列研究，纳入25个国家86454名成人，用Cantril梯形量表评估主观幸福感（SWB）与全因死亡率的关系。校正混杂后SWB每升高1分死亡风险降低13%，关联随国家收入、地区和年龄而异。
- [The C-reactive protein to lymphocyte ratio and 28-day mortality in critically ill patients with sepsis: a retrospective propensity score-matched cohort study.](https://pubmed.ncbi.nlm.nih.gov/43011466/) · 机器建议排除，待抽查 · `p-a8215224fac5c572c2b3`
  基于MIMIC-IV数据库的回顾性队列研究，分析脓毒症患者C反应蛋白与淋巴细胞比值（CLR）与28天及长期全因死亡率的关联，采用倾向评分匹配、Cox回归和限制性立方样条。
- [A Foundational Exome Resource for Jordan: Regional Ancestry, Novel Variants, and Implications for Clinical Variant Interpretation](https://www.medrxiv.org/content/10.64898/2026.05.23.26353895v2) · 机器建议排除，待抽查 · `p-aafd1a9d60dd6ff1469a`
  该研究对90名约旦健康个体进行全外显子测序，分析66名无关个体的地区祖先成分与新颖变异，并比对七个群体数据库及ClinVar，讨论其对临床变异解读和VUS的影响。
- [Early Postoperative NLR Change and Breast Cancer Recurrence: A Retrospective Day-30 Landmark Cohort Study.](https://europepmc.org/article/MED/43068077) · 机器建议排除，待抽查 · `p-afc8f01de52bcdee3f90`
  单中心回顾性队列（518例乳腺癌术后女性），评估术后第21-30天NLR相对术前变化与复发/转移的关联，Cox模型显示每标准差log NLR变化HR 2.04（95%CI 1.66-2.50），并探索性比较加入T0测量后的C统计量提升。
- [Development and validation of a cuff size prediction model for pediatric blood pressure measurement outside the office.](https://pubmed.ncbi.nlm.nih.gov/42207271/) · 机器建议排除，待抽查 · `p-ba6fa6408cc8bbe26dd7`
  该研究利用NHANES数据开发并验证了基于电子健康记录（年龄、性别、身高、体重）预测儿童中臂围度及血压袖带尺寸的回归模型，推导队列34,517人，外部验证107人，袖带尺寸总体一致率83.2%。
- [Testing the explainers: simulation-validated attribution maps of brain age in normal aging and Alzheimer's disease](https://www.medrxiv.org/content/10.64898/2026.12.22.26371258v1) · 机器建议排除，待抽查 · `p-c1f709378ba4f885bd31`
  该研究在结构MRI上训练3D EfficientNet-B1预测脑年龄，并用半合成仿真验证七种XAI归因图的可靠性；随后比较认知正常与MCI/AD参与者的体素级归因差异。
- [Artificial Intelligence Applications in General Surgery in the United States of America: A Bibliometric Analysis.](https://pubmed.ncbi.nlm.nih.gov/42104780/) · 机器建议排除，待抽查 · `p-d329a221375326aba663`
  对美国普通外科领域近五年人工智能研究进行文献计量分析，纳入59篇文献，统计作者、期刊、主题分布与资助模式，发现研究集中于手术流程识别与临床决策支持，资助偏向临床可应用方向。
- [Endovascular Thrombectomy vs Standard Medical Management for Acute Posterior Cerebral Artery Occlusion Stroke: A Multicenter Registry.](https://europepmc.org/article/MED/43191935) · 机器建议排除，待抽查 · `p-d6f1b2f9fb7174237bc3`
  该研究为多中心回顾性注册研究，比较急性大脑后动脉闭塞患者血管内取栓与标准药物治疗的90天功能结局，采用倾向评分加权分析。
- [Mortality and In-Hospital Costs After Surgical Treatment of Periprosthetic Femoral Fractures Following Hip Arthroplasty: A Retrospective Single-Centre Cohort Study.](https://europepmc.org/article/MED/43091652) · 机器建议排除，待抽查 · `p-dae01bfbcd68295e55a8`
  该研究为单中心回顾性队列，分析74例髋关节置换术后假体周围股骨骨折患者，用Cox回归评估年龄、ASA分级、Vancouver分型及手术方式与死亡率的关联，用Gamma回归分析住院费用。
- [Transcriptomic and Genomic Sequencing of South African Colorectal Cancer Patients Reveal Population-Specific Insights and Variants](https://www.medrxiv.org/content/10.64898/2026.11.19.26368287v1) · 机器建议排除，待抽查 · `p-e6b93890dd296d0551c1`
  对32例南非结直肠癌样本行转录组测序、12例行全基因组测序，鉴定肿瘤与正常组织差异基因、CMS亚型分布差异及新突变，强调非洲人群在CRC基因组研究中代表性不足，服务群体特异性精准肿瘤学。全篇未涉及算法模型或算法公平性分析。
- [Analytical And Workflow Performance Of The Beckman Coulter Dxi 9000 With Lumi-Phos Pro: A 36-Assay Paired Comparison With The Dxi 800](https://www.medrxiv.org/content/10.64898/2026.12.17.26370721v1) · 机器建议排除，待抽查 · `p-f5f27bb014539dd71a16`
  该研究在临床实验室中比较 Beckman Coulter DxI 800 与 DxI 9000（Lumi-Phos PRO 底物）两种免疫分析平台，纳入36个项目、757对配对样本，采用Bland-Altman与Passing-Bablok回归评估方法学一致性，属分析性能与工作流评估。
- [Good Enough to Sequence: Fluorometry-Guided Salvage of Low-Volume and Compromised Paediatric DNA in Custom Amplicon Next-Generation Sequencing.](https://pubmed.ncbi.nlm.nih.gov/43028320/) · 机器建议排除，待抽查 · `p-f773c3a00472650dfad3`
  该研究回顾性分析314例儿科样本在16个自定义扩增子面板上的测序质控数据，比较Qubit与Nanoquant定量差异，按输入量与A260/280分组评估文库产出、测序深度及覆盖质控指标，并构建文库失败的ROC预测阈值。
- [Age moderates resting-state functional connectivity alterations in chronic low back pain](https://www.medrxiv.org/content/10.64898/2026.11.26.26369098v1) · 机器建议排除，待抽查 · `p-fe0d60e55e16e2b3fbd0`
  研究比较45例慢性下腰痛患者与34名年龄性别匹配健康对照的静息态功能连接与灰质体积，发现年龄与队列在注意、视觉及感觉运动网络连接上存在交互作用，提示年龄应作为效应修饰变量而非单纯混杂因素。
- [Artificial Intelligence in Cancer and Infectious Diseases Therapeutics: Current State-of-the-Art, Challenges, and Perspectives.](https://europepmc.org/article/MED/43208129) · 机器建议排除，待抽查 · `p-056cb592f7d4542ff473`
  该综述概述AI在癌症和传染病诊疗中的应用及转化障碍，泛泛提及数据偏见、公平性评估、可解释性和验证问题，提出跨学科评估框架，但未给出针对特定任务的公平性分析。
- [Artificial intelligence in chronic kidney disease care: An integrative review of outcomes and sociotechnical factors.](https://europepmc.org/article/MED/43057074) · 机器建议排除，待抽查 · `p-0ef43e765130077b006e`
  该整合综述评估慢性肾脏病（CKD）照护中处于临床使用阶段的AI技术，综合25项研究的实施、流程与患者结局，并依据Sittig与Singh八维框架评估社会技术报告情况。
- [Machine Learning Models for Biological Age Estimation From Routine Blood Biomarkers: Systematic Review and Quality Assessment.](https://europepmc.org/article/MED/43123756) · 机器建议排除，待抽查 · `p-11b8ddf0f7728bda9b34`
  该系统综述汇总30项利用常规血液生物标志物构建机器/深度学习生物年龄模型的研究，提取算法、标志物组合、预测性能、死亡关联、偏倚风险与TRIPOD+AI报告质量，并提出模型分类体系和最低报告标准。
- [Concern seriousness quantified in regulatory decisions as a main factor in questioning safe, trustworthy medical practice: a cross-sectional study](https://www.medrxiv.org/content/10.64898/2026.11.09.26366477v2) · 机器建议排除，待抽查 · `p-14eaf136c89976d17a6c`
  该横断面研究通过专家焦点小组构建“关切严重程度”的量化指标，并对英国10年内416,610名涉诉医生进行多变量回归，分析刑事定罪、严重程度、指控类型、投诉来源、执业类型及年龄、性别、国际/国内资格、社会经济状况等与各阶段监管决策结果的关联。结果显示严重程度是监管结果的主要相关因素之一。
- [Density Peak Clustering: A Systematic Survey of Methods, Applications, Challenges, and Future Research Directions](https://europepmc.org/article/PPR/PPR1352750) · 机器建议排除，待抽查 · `p-21c05110656354a438ee`
  系统综述密度峰值聚类（DPC）2014—2026年的方法演进、八大方法族、应用领域与挑战，仅在未来方向中顺带提及公平性，未涉及医学任务或算法公平性评估。
- [Clinical speech AI for schizophrenia: Diagnostic accuracy of speech- and language-based digital biomarkers in a PRISMA-DTA systematic review and meta-analysis.](https://pubmed.ncbi.nlm.nih.gov/42691873/) · 机器建议排除，待抽查 · `p-2bc7791f7f1b57ae56c3`
  该PRISMA-DTA系统综述与荟萃分析纳入46篇报告（47个数据集），评估自动化语音和语言分类器诊断精神分裂症谱系障碍的准确性；患者级健康对照集敏感度0.804、特异度0.829、SROC AUC 0.865，但无独立外部验证，作者在结论中将公平性评估列为未来要求。
- [Promoting Just Culture: Implementing a Medication Error Reporting Process in Nursing Education.](https://pubmed.ncbi.nlm.nih.gov/42089774/) · 机器建议排除，待抽查 · `p-442a05aaacc8e4189c99`
  一项护理教育质量改进项目：通过标准化用药错误报告流程（含事件上报系统、复盘工具、学生行为分类算法及第二受害者支持）提升教师处理用药错误的信心，并营造公正文化。
- [Toward Clinically Trustworthy Deep Learning in Cardiology: A Unified Mathematical Synthesis of Representation, Optimization, and Reliability.](https://europepmc.org/article/MED/43028492) · 机器建议排除，待抽查 · `p-4ba526797d8b268917d7`
  系统综述79篇心脏病学深度学习文献，指出预测精度与临床可靠性存在落差，并提出统合表示学习、优化与可信性（含公平性）的纯理论数学审计框架。
- [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442) · 机器建议排除，待抽查 · `p-4f1962ced04b96b8b71a`
  该系统性综述汇总31项将大语言模型应用于急诊科及急诊相关电子病历数据的研究，梳理临床任务、适配策略（提示工程、微调、RAG、智能体流程）、评价指标与工作流阶段，并指出多数研究为单中心、小样本、仅技术性能评估，缺乏前瞻部署与患者结局证据。
- [Predictors of internet utilization during pregnancy in selected Sub-Saharan African countries: Evidence from multilevel and machine learning analyses.](https://pubmed.ncbi.nlm.nih.gov/43118091/) · 机器建议排除，待抽查 · `p-768c18f2dca1308ff884`
  基于2020–2024年六个撒哈拉以南非洲国家DHS调查中7512名孕妇数据，用多水平logistic回归与机器学习（梯度提升、SHAP）分析孕期互联网不使用的影响因素，报告城乡（80% vs 20%）及财富、教育、手机拥有等差异。
- [Artificial intelligence and computational approaches involving PALB2 gene alterations: a scoping review of variant interpretation and clinical implications.](https://europepmc.org/article/MED/43117627) · 机器建议排除，待抽查 · `p-abfabdd2347d9be47b04`
  该范围综述梳理了16项涉及PALB2基因变异的AI与计算研究，涵盖变异致病性预测、同源重组缺陷检测、遗传性癌症风险建模、影像组学及药物发现，并指出现有模型多为回顾性、缺少外部验证，且很少讨论可解释性、公平性或算法偏倚。
- [Artificial Intelligence in Neglected Tropical Diseases: Current Applications, Challenges, and Opportunities](https://europepmc.org/article/PPR/PPR1371479) · 机器建议排除，待抽查 · `p-b739156d3045cfb0e9ce`
  系统综述289项AI应用于被忽视热带病的研究，总结诊断、预后、监测、暴发预测等应用及方法学、外部验证与地理分布差距，仅在部署考量中泛泛提及公平性。
- [Clinicians' Ethical Considerations Regarding the Use of Prediction Models in Hand and Wrist Care: A Qualitative Study.](https://pubmed.ncbi.nlm.nih.gov/42700941/) · 机器建议排除，待抽查 · `p-beba0c97bbcebb053fda`
  一项质性访谈研究，探讨手外科医生与手部治疗师对在手部与腕部诊疗中使用预测模型的伦理考量，归纳出四个主题：患者参与、临床自主、公平与偏离预测的需要、以及使用模型所需的信任信息。
- [Developing a social vulnerability index for antenatal care screening of risk for adverse maternal and perinatal outcomes.](https://pubmed.ncbi.nlm.nih.gov/42322122/) · 机器建议排除，待抽查 · `p-c1b53ead2dcbbfcb2cb7`
  基于1565名巴西低危初产妇的二次分析，构建三变量社会脆弱性指数（高龄、非白人、完全公立产前保健），并评估其与不良孕产结局的关联及筛查性能；指数呈剂量反应梯度，但未评估算法公平性。
- [Proficiency of artificial intelligence in addressing patient frequently asked questions on oral lichen planus.](https://pubmed.ncbi.nlm.nih.gov/42823233/) · 机器建议排除，待抽查 · `p-c4204599e39182adfdaf`
  该研究评估 ChatGPT-4 与 DeepSeek-v3 回答口腔扁平苔藓常见问题的能力，由专家从准确性、可理解性、逻辑性、公平性和简洁性五个维度评分，并比较两模型在不同问题类别中的表现。
- [Protocol for Conducting a Scoping Review on The Use of AI in Automated Scoring of Short-Answer Questions in Medical Education](https://europepmc.org/article/PPR/PPR1346575) · 机器建议排除，待抽查 · `p-cc8d5c0e4ff2868dbbd2`
  该文是一份范围综述方案，计划系统梳理AI自动评分医学教育简答题的研究，包括模型、评价指标及与人工评分者的比较，但未提供已完成的公平性分析或实证结果。
- [Beyond scales: Artificial intelligence, language, and behavior in suicide risk modeling-a narrative review.](https://europepmc.org/article/MED/43035089) · 机器建议排除，待抽查 · `p-ee87c34c3078786f90ec`
  一篇叙事性综述，梳理AI（机器学习、深度学习、大语言模型）在自杀意念与行为风险预测中的应用，涵盖电子病历与理赔、临床文本与数字文本NLP、语音与面部行为信号、神经影像、被动感知等多模态数据，并讨论区分度/校准、时间与外部验证、类别不平衡、数据漂移及伦理治理等转化障碍。
- [Trustworthy multilevel information fusion for glioma prognosis: A systematic survey and meta-analysis of data, architectures, evaluation, and clinical translation.](https://europepmc.org/article/MED/43204984) · 机器建议排除，待抽查 · `p-f29510fa2cdf66c12a4f`
  该研究为系统综述与荟萃分析，纳入128项以影像（以MRI为主）为预测因子的成人胶质瘤总生存预测AI研究，量化合并1年时间依赖AUC（内部验证0.789、外部验证0.744），并指出融合架构多为特征拼接、缺乏缺失模态鲁棒性，且可信性报告常遗漏校准、不确定性量化与公平性审计。
- [Retinal image analysis for clinical translation: From deep learning to foundation models, generalization, and trustworthy deployment.](https://pubmed.ncbi.nlm.nih.gov/42785152/) · 机器建议排除，待抽查 · `p-f2d121102aa350734d15`
  该综述从临床转化视角梳理视网膜图像分析，涵盖眼底照相、OCT/OCTA及血管造影，比较分类、检测、分割、分级、进展预测与治疗反应评估等任务，以及CNN、U-Net、Transformer、基础模型等范式，并讨论分布偏移、外部验证不足、校准、公平性与工作流整合等转化瓶颈。
- [Neurotechnology in Low-Resource Settings: Affordable Innovations in Diagnosis and Rehabilitation.](https://europepmc.org/article/MED/43115944) · 机器建议排除，待抽查 · `p-18ce35d12bab00fa42b5`
  本文为观点类文章，讨论中低收入国家中低成本神经技术在神经诊断与康复中的应用，强调全生命周期可负担性、人员与基础设施匹配、患者接受度及本地化实施研究，但未针对任何具体算法开展公平性分析。
- [Etiology and Anatomical Level of Lower-Limb Amputations in Two Iranian Referral Hospitals: A Retrospective Record-Based Study.](https://pubmed.ncbi.nlm.nih.gov/42940562/) · 机器建议排除，待抽查 · `p-1f719bc172ff6ac3b1d8`
  该研究为伊朗两家转诊医院的回顾性病历研究，纳入229例下肢截肢住院记录，按预设层级算法从诊断编码重建主要病因，并比较不同病因、截肢平面在年龄和医院间的差异（医院与病因及截肢平面的关联均显著）。全文未涉及算法公平性、亚组公平性指标或偏倚机制评估。
- [Comparative Effects of Pilates, Cognitive Behavioral Therapy, and Their Combination on Serum Cortisol Levels among University Undergraduate Students: A Randomized Controlled Trial Protocol](https://www.medrxiv.org/content/10.64898/2026.12.07.26369890v1) · 机器建议排除，待抽查 · `p-29a5781ba845434bf785`
  该文是一项四臂随机对照试验方案，比较普拉提、认知行为疗法及其联合干预对尼日利亚大学生血清皮质醇水平的影响，主要结局为第6周皮质醇，次要结局包括感知压力与情绪量表。
- [A healthy food prescription incentive program did not improve glycemia in adults with diabetes and food insecurity: A pragmatic randomized controlled trial](https://www.medrxiv.org/content/10.64898/2026.12.16.26370574v1) · 机器建议排除，待抽查 · `p-37da09d1af98ebc68e36`
  一项在加拿大开展的实用随机对照试验，评估健康食品处方激励计划对食物不安全成人2型糖尿病患者A1C的影响，共596人，含73名原住民；未发现主要血糖结局改善，未涉及AI或算法公平性评估。
- [Effect of Varespladib in Patients with Neurotoxic Krait Envenoming: A Subgroup Analysis of the BRAVIO Trial](https://www.medrxiv.org/content/10.64898/2026.11.24.26368895v1) · 机器建议排除，待抽查 · `p-3a76d346d8c0977b0c48`
  该文报告BRAVIO随机对照试验中神经毒性环蛇咬伤患者接受sPLA2抑制剂varespladib的亚组分析，评估神经肌肉恢复时间、病情严重程度及插管时长等临床终点。
- [Brain age in children and adolescents: Test-retest reliability across algorithms and MRI acquisition protocols](https://www.medrxiv.org/content/10.64898/2026.12.02.26369423v1) · 机器建议排除，待抽查 · `p-3cdc00e1bb47ddb9dccd`
  该摘要评估了六种脑龄算法（含部分偏倚校正版本）及脑龄差（BAG）在127名5–22岁青少年中的重测信度，比较HCP与vNavNorm两种T1加权MRI采集协议的ICC、Bland-Altman一致性界限及算法间一致性，发现BAG信度中等且存在比例偏倚。
- [Plasma Metabolomic Profiling of Canine Mammary Tumours: Diagnostic Biomarkers and Metabolic Signatures.](https://europepmc.org/article/MED/43187062) · 机器建议排除，待抽查 · `p-47abb35e10c503254302`
  该研究对健康犬、非转移性犬乳腺肿瘤及转移性犬乳腺肿瘤血浆样本进行非靶向代谢组学分析，结合多变量统计与机器学习ROC评估代谢标志物，健康与肿瘤组间AUC约0.91，而转移与非转移鉴别AUC低于0.60。
- [The healthcare-travel carbon burden of multimorbidity in secondary care, investigations and community dispensing: a closed-cohort study of one million patient-years in NHS Greater Glasgow & Clyde.](https://www.medrxiv.org/content/10.64898/2026.11.26.26368943v1) · 机器建议排除，待抽查 · `p-49739d14cf084f71f3c7`
  基于苏格兰NHS大格拉斯哥与克莱德地区102,934名成年人（1,007,131人年）的回顾性闭合队列，将住院、急诊、化验与社区配药记录建模为出行距离并换算为碳排放，用Tweedie广义线性模型和两部分障碍模型分析多重共病数量与医疗出行碳排放的关联（≥5种 vs 0种调整率比10.72）。
- [Circulating Tsukushi Predicts Incident Sarcopenia and Functional Decline in Older Adults: A Prospective Cohort Study.](https://pubmed.ncbi.nlm.nih.gov/43000212/) · 机器建议排除，待抽查 · `p-4b1e53a5883dd9a56743`
  前瞻性队列研究（1370名≥65岁社区老年人，随访4年）分析血清Tsukushi（TSK）与肌少症发病的关联：TSK每升高1个SD风险降低（HR=0.64），呈非线性剂量反应，女性中关联更明显；TSK单独4年AUC=0.700，联合临床模型0.808。
- [Characterization and Fast Simulation of Geometric Distortions in Low-Field MRI for Machine Learning Applications](https://arxiv.org/abs/2612.24881) · 机器建议排除，待抽查 · `p-555c62ac47a1f715c985`
  提出一种基于体模测量的低场MRI几何畸变快速模拟器，利用弯曲能量约束的B样条先验在GPU上生成畸变场，并与解剖条件合成结合生成配对训练数据；用于高场到低场配准，在两个队列中降低表面距离误差。
- [Natural history and prognostic factors in adults with telomere biology disorders](https://www.medrxiv.org/content/10.64898/2026.12.06.26369786v1) · 机器建议排除，待抽查 · `p-5af9b0924eb552adafc3`
  该摘要报告成人端粒生物学障碍（TBD）观察性队列研究，描述自然史、标准化死亡比及间质性肺病（ILD）与生存的关联，并在外部队列验证。
- [The Ethics of Autonomous Clinical AI: Shifting From Model Accuracy to Model Impact.](https://pubmed.ncbi.nlm.nih.gov/42913471/) · 机器建议排除，待抽查 · `p-5e14e8326ab1970479b8`
  该文为评论性文章，讨论自主临床AI的伦理评估应从模型准确率转向完整诊疗路径与健康系统结局，并介绍Nichol等人提出的9条自主临床AI试验伦理建议，强调预设亚组表现、随访照护与系统故障等义务。
- [Fostering Cultural Safety Through COIL: Evaluating an Indigenous Health Module for Nursing Students in Australia and Canada.](https://pubmed.ncbi.nlm.nih.gov/42423511/) · 机器建议排除，待抽查 · `p-649c24444b3eb4a3e9bd`
  该研究评估了一项面向澳大利亚与加拿大护理学生的COIL原住民健康模块，采用前后测调查、焦点小组、VR模拟与跨国会话，报告文化能力与沟通信心提升。
- [Community-Based Hypertension Screening in Urban and Rural Zimbabwe: A Comparative Analysis and Implementation Lessons (2022-2025)](https://www.medrxiv.org/content/10.64898/2026.11.23.26368728v1) · 机器建议排除，待抽查 · `p-6da038992ae8c5ee99e4`
  本研究比较津巴布韦城市与农村社区由社区卫生工作者开展的高血压筛查项目在2022-2025年分阶段实施中的筛查阳性率，共筛查410568名成人，发现后期阳性率较低主要与年龄纳入标准和人群构成差异有关。
- [An Ontology Extension for Reproducible Workflow Energy and Carbon Accounting](https://arxiv.org/abs/2612.20123) · 机器建议排除，待抽查 · `p-7c93264159a8db732f22`
  该文为VIVO本体扩展，用于记录可复用工作流、运行与步骤执行的能源与碳排放数据，并用SPARQL对Kubernetes和Slurm集群100次运行进行验证，以支持FAIR的可复现资源核算。
- [Effectiveness of typhoid conjugate vaccine among children after national introduction in Malawi: a test-negative design study](https://www.medrxiv.org/content/10.64898/2026.12.09.26370017v1) · 机器建议排除，待抽查 · `p-7dae8ee0d88fe364ba94`
  在马拉维全国引入伤寒结合疫苗（TCV）后，依托前瞻性医疗机构监测开展检测阴性设计研究，纳入2998名9月龄至&lt;15岁发热儿童，估计单剂TCV对血培养确诊伤寒的保护效果约58.8%，仅限有接种记录者时为79.5%。
- [Comparative evaluation of training strategies using partially labelled datasets for segmentation of white matter hyperintensities and stroke lesions in FLAIR MRI.](https://pubmed.ncbi.nlm.nih.gov/42659784/) · 机器建议排除，待抽查 · `p-941651f4cc3f2fc37b20`
  该研究系统评估了六种在部分标注数据下训练联合白质高信号（WMH）与缺血性卒中病灶（ISL）分割模型的策略，汇总了2052例FLAIR MRI数据，发现伪标签策略效果最佳，模型能稳定分割WMH并检出多数FLAIR阳性ISL。
- [A Qualitative Study of African Americans' Experiences with Healthcare: Developing Cultural Competency Training for Cancer Care.](https://pubmed.ncbi.nlm.nih.gov/42995326/) · 机器建议排除，待抽查 · `p-a633a59806919d28b53e`
  该研究通过对30名非裔美国成年人（93.3%为非裔）的半结构式访谈和主题分析，探讨医疗可及性、癌症相关误解、医疗不信任及感知到的种族偏见，并据此开发文化胜任力模拟教学模块。未涉及任何算法、AI模型或算法公平性评估。
- [Automatic cerebral angiographic perfusion analysis](https://www.medrxiv.org/content/10.64898/2026.11.24.26368862v1) · 机器建议排除，待抽查 · `p-aa3e702ee9c51dccac15`
  该研究开发基于DeepLabv3+（ResNet50编码器）的自动解剖定位流程，用于双平面脑血管造影灌注分析，并在外部队列中评估其分割指标及与人工处理的MTT、Tmax一致性。
- [Long-term clinical and patient-reported outcomes after multicomponent interventions for type 2 diabetes: follow-up of the INDICA multiarm cluster randomized controlled trial](https://www.medrxiv.org/content/10.64898/2026.12.18.26370841v1) · 机器建议排除，待抽查 · `p-ae8fb901cd0bb6a27b19`
  INDICA多臂整群随机试验的长期随访，评估患者教育、专业人员培训及联合干预对2型糖尿病患者HbA1c、并发症、住院与患者报告结局的影响，未见算法或公平性内容。
- [Untargeted plasma metabolomic profiling of cognitive impairment in an elderly Latino community-based cohort](https://www.medrxiv.org/content/10.64898/2026.12.17.26370803v1) · 机器建议排除，待抽查 · `p-c3632b532826981f9941`
  该研究对952名老年墨西哥裔美国人血浆样本进行非靶向代谢组学分析，通过代谢组全关联分析识别与认知障碍相关的45种代谢物特征及脂肪酸、膜脂等代谢通路。
- [Efficacy, Immunogenicity, and Safety of an Inactivated Bivalent EV-A71-CVA16 Vaccine in Children: A Randomized Phase 3 Trial](https://www.medrxiv.org/content/10.64898/2026.11.23.26368796v1) · 机器建议排除，待抽查 · `p-cfd2aa3f5e6ee055efe9`
  一项多中心双盲3期随机对照试验，评估二价EV-A71-CVA16灭活疫苗在6-71月龄儿童中的效力、免疫原性与安全性，结果显示对CVA16相关手足口病疫苗效力为90.91%。
- [Impact of Unrestricted Artificial Intelligence Scribe Deployment in a Single Health System on Clinician Workload and Productivity : A Quality Improvement Study.](https://europepmc.org/article/MED/42932880) · 机器建议排除，待抽查 · `p-d4ccac7ce879b6812b7a`
  该回顾性质量改进研究采用中断时间序列，评估14家医院医疗系统中902名门诊临床医生启用AI病历记录助手（Heidi）与病历书写时间、当日/非工作时间完成率、病历长度及wRVU的关系，并按使用强度分组比较。结果显示使用强度高的医生书写时间下降更明显，但当日完成率、非工作时间完成率与wRVU无改善。
- [Health equity was not at the forefront: Characterizing the role of Health Equity in COVID-19 to support pandemic preparedness](https://www.medrxiv.org/content/10.64898/2026.12.22.26371148v1) · 机器建议排除，待抽查 · `p-e86250c2cd6cc25f1193`
  该研究以加拿大安大略省为案例，访谈60名决策者、顾问与社区代表，考察COVID-19公共卫生措施与疫苗政策中健康公平（health equity）的落实方式、障碍与促进因素，指出公平考量多为事后被动引入，并提出应急准备建议。
- [Peer Navigation to Prevent Engagement Failure for Youth with HIV: A Randomized Clinical Trial](https://www.medrxiv.org/content/10.64898/2026.12.08.26369936v1) · 机器建议排除，待抽查 · `p-e8aa0c987ccbff4fb5be`
  肯尼亚三个HIV诊所的617名14-24岁青年HIV感染者随机接受12个月电子同伴导航或标准照护，主要结局为治疗参与失败。干预组失败率较低但未达统计学显著（aRD -0.06），保留失败累积概率差异接近显著。探索性亚组提示男性、年幼及低教育者可能受益。
- [Hard to Halt: Automation Bias in Agent-Driven Sequencing Prior Authorization Workflows](https://www.medrxiv.org/content/10.64898/2026.06.16.26355782v3) · 机器建议排除，待抽查 · `p-f77aa0c0a5e75fcc163a`
  构建模拟测序预授权门户与836份合成电子健康记录，评估三种大语言模型浏览器代理的任务完成、表单准确性与适当扣留；发现代理普遍倾向提交表单，且跨运行波动较大。
- [Peripheral TARC (CCL17) Levels Track Widespread Microstructural Vulnerability in Cognitively Unimpaired Older African Americans](https://www.medrxiv.org/content/10.64898/2026.05.12.26353011v2) · 机器建议排除，待抽查 · `p-f92078e2d59b18b9227f`
  该摘要研究41名认知正常老年非裔美国人血浆炎症趋化因子（TARC/CCL17、Eotaxin-3/CCL26）与扩散MRI微结构指标（MD、RD、MK、RK）的关联，发现TARC与广泛MD/RD升高相关，提示其可作为AD/ADRD风险的可及生物标志物。
- [Brazilian clinicians' perspectives on bacteriophage therapy for bacterial infections: awareness, acceptance, and implementation requirements](https://www.medrxiv.org/content/10.64898/2026.12.14.26370421v1) · 机器建议排除，待抽查 · `p-fe7ba077c4a7e0672126`
  该文通过在线横断面调查评估巴西319名临床医生对噬菌体疗法的认知、接受度及实施需求，发现认知水平因专科而异。
- [Fluorescence Encoding-Enabled Multiplexed Droplet Digital Recombinase Polymerase Amplification-CRISPR/Cas12a Assay for Rapid Screening of Lower Respiratory Tract Infection-Associated Bacterial Pathogens.](https://pubmed.ncbi.nlm.nih.gov/42937587/) · 机器建议排除，待抽查 · `p-0f29043f64118c8a4f09`
  提出FLEMD-CRISPR多重液滴数字RPA-CRISPR/Cas12a检测法，结合荧光编码与机器学习解码，可同时定量8种下呼吸道感染相关细菌，并与培养结果高度一致。
- [Association of bilingual language use with brain age: MRI evidence from bilinguals, translators, and interpreters.](https://pubmed.ncbi.nlm.nih.gov/43041269/) · 机器建议排除，待抽查 · `p-102f2c250012d5cd6b69`
  研究纳入105名捷克语-英语双语者（非专业双语者、笔译员、同声传译员），用六种预训练模型从结构MRI估计脑龄，检验校正后脑龄差（BAGcorr）的组间差异与年龄×组交互。FDR校正后无组间差异或交互显著；结果对模型选择与年龄偏差校正敏感，仅BrainAge出现探索性传译员模式。
- [Longitudinal pre-diagnostic blood samples predict osteoporosis risk.](https://pubmed.ncbi.nlm.nih.gov/42871651/) · 机器建议排除，待抽查 · `p-15ed546d8e15d79fd402`
  该研究利用丹麦献血者队列的538份血浆代谢组学纵向样本（99例骨质疏松前驱病例与99例匹配对照），比较LASSO与随机森林的横断面和纵向建模性能，纵向LASSO的AUC为0.67-0.76优于横断面的0.57-0.63，并发现马尿酸在病例中下降、对照中上升。
- [Worldwide survey on artificial intelligence in occupational therapy.](https://pubmed.ncbi.nlm.nih.gov/42585570/) · 机器建议排除，待抽查 · `p-16d932da8047442b4c63`
  一项面向全球作业治疗师的28题横断面问卷调查（884份、81个国家），了解其对人工智能的知识、使用情况与态度，结果显示多数持积极态度、过半在工作中使用AI，并归纳出公平、实施条件与伦理责任三类主题。
- [Excessive Weight Loss with Zepbound Is Associated with Higher Rates of Adverse Events, Electrolyte Imbalances, and Hospitalization than Moderate Weight Loss](https://europepmc.org/article/PPR/PPR1346607) · 机器建议排除，待抽查 · `p-2857d68b3a9af48583e2`
  该研究利用去重EHR数据比较Zepbound（替尔泊肽）使用者中体重下降≥30%与5%-15%两组，经倾向评分匹配并借助LLM提取医生记录的不良事件，发现过度减重组不良事件、住院、电解质紊乱和低血压等风险更高。
- [Continual learning in oncology AI: A framework for safe clinical translation.](https://pubmed.ncbi.nlm.nih.gov/43063946/) · 机器建议排除，待抽查 · `p-28adaf06b29241ce8db3`
  该文综述持续学习（CL）方法在肿瘤影像与病理中的应用，讨论扫描技术、分期标准与人群变化导致的性能漂移、隐私与标签漂移等转化障碍，并提出安全临床转化的六项标准，其中包括亚组安全性与校准稳定性。
- [Nursing, Artificial Intelligence, and the Algorithmic Time Machine: Safeguarding Techno-Temporal Justice for Person-Centred Care.](https://europepmc.org/article/MED/42952232) · 机器建议排除，待抽查 · `p-29e9e0f870fc81357c24`
  本文为护理领域的概念性论述文章，提出“算法时间机器”与“技术-时间正义”两个概念，讨论AI如何重构护理时间与以人为中心照护的条件，属于哲学/批判性框架而非实证研究。
- [Decision-to-Delivery Interval and Perinatal Outcomes Following Emergency Cesarean Section in Southern Ethiopia](https://europepmc.org/article/PPR/PPR1340265) · 机器建议排除，待抽查 · `p-2a0b7223fe49d5fe9cd3`
  该横断面研究评估埃塞俄比亚Hawassa大学医院284例急诊剖宫产的决策至分娩间隔（DDI）及围产结局，发现仅16.5%达到≤30分钟推荐标准，并分析既往剖宫产、手术物资延迟等与DDI延长的关联及与1分钟Apgar低分的相关性。
- [Navigating barriers: The journey of women surgeons in Türkiye Across decades.](https://pubmed.ncbi.nlm.nih.gov/42648007/) · 机器建议排除，待抽查 · `p-3646728625d955d7bac3`
  该文为观点/评论文章，回顾土耳其女性外科医生数十年来的职业处境，列举了骚扰、手术机会不均、晋升障碍等性别不平等现象，并呼吁导师制、育儿假与反骚扰制度等机构改革。
- [Relapse of ANCA-Associated Vasculitis With Kidney Involvement: A Cohort Study.](https://pubmed.ncbi.nlm.nih.gov/43044903/) · 机器建议排除，待抽查 · `p-517e6927ff88a49bc260`
  一项法国7中心回顾性队列研究（460例ANCA相关性血管炎肾受累患者），描述主要复发的时间模式、相关因素及其与肾衰竭和死亡的关联，并用竞争风险和cause-specific Cox模型及C指数评估已有复发风险评分与新的landmark模型的判别能力。
- [Real-time peri-operative data integration and clinical decision support: an open interoperable platform for patient data.](https://pubmed.ncbi.nlm.nih.gov/42298974/) · 机器建议排除，待抽查 · `p-750bf3589b72386d1cf9`
  该文介绍一个开放、可互操作的围术期数据平台，基于Apache Kafka实时流式采集监护仪、注射泵、呼吸机、EEG和检验数据，采用本地存储与匿名化治理，已覆盖118 915名患者、77张OR/ICU床位，用于实时临床决策支持与长期研究。
- [Green AI for Telehealth.](https://europepmc.org/article/MED/42969789) · 机器建议排除，待抽查 · `p-7b736b8d23744e060972`
  概述加拿大远程医疗现状，提出医疗领域Green AI概念及IoT-fog-cloud资源感知架构，讨论采购、基础设施、工作流程与环境责任，并提及公平可及。
- [Prognostic Factors for Survival in ICI-Treated NSCLC: An Umbrella Review of Evidence Certainty and Clinical Relevance.](https://europepmc.org/article/MED/43033040) · 机器建议排除，待抽查 · `p-85640a44163a7e495a79`
  该文为伞状综述，系统评估ICI治疗的NSCLC中预后因素与总生存相关证据的可信度与临床相关性，涵盖113项关联并按Ioannidis框架分级，提及两项影像/AI风险模型，但未涉及算法公平性分析。
- [Artificial Intelligence in Longevity Research: From Molecular Clocks to Interventional Geroscience](https://europepmc.org/article/PPR/PPR1357971) · 机器建议排除，待抽查 · `p-873f8add702e04deb02e`
  一篇关于AI用于生物学衰老评估的叙述性综述，梳理表观遗传、蛋白组、视网膜、心电和MRI等深度学习时钟在年龄估计、预后关联、干预反应性与替代终点验证四类性质上的证据，并提出证据阶梯与2026-2030年优先事项。
- [Retinal imaging for cerebrovascular risk stratification: evidence, limitations, and practical thresholds for the ophthalmologist.](https://pubmed.ncbi.nlm.nih.gov/42390572/) · 机器建议排除，待抽查 · `p-883b35cbccb829e5d82d`
  一篇叙述性综述，评估视网膜成像（眼底、血管几何、OCT/OCTA及AI oculomics）用于脑血管风险分层的证据成熟度与临床阈值，指出AI模型尚缺乏随机对照结局证据。
- [A multinational pharmacoepidemiology atlas of prescription medication associations with all-cause mortality across six population cohorts](https://europepmc.org/article/PPR/PPR1367355) · 机器建议排除，待抽查 · `p-9320409dfec5a4ff0cd3`
  该研究在六个国家人群队列（约893万人、14.9亿张处方）中，用时间依赖Cox模型筛查处方药与全因死亡的关联，发现多数药物与死亡升高相关（适应证混杂），少数呈负相关（如VZV疫苗、阿托伐醌-氯胍、甲氟喹、雌二醇），并提示健康使用者选择偏倚，建议随机试验验证。
- [Participation in an integrated telemedicine and psychological counseling program and psychological outcomes in patients with HCC: a multicenter retrospective cohort study.](https://europepmc.org/article/MED/42955103) · 机器建议排除，待抽查 · `p-9d5bd94b760b9bad9a79`
  该多中心回顾性队列研究分析了349例肝细胞癌（HCC）患者参与远程医疗联合心理咨询项目的累积程度与12个月心理结局（PHQ-9、GAD-7、PSQI、FACT-Hep等）之间的关联，属临床服务参与度与结局的观察性研究。
- [Modifications of diagnosis-related group payment for hospital care: a systematic review](https://europepmc.org/article/PPR/PPR1351285) · 机器建议排除，待抽查 · `p-9ebb0211c5729745c2dd`
  系统综述评估按疾病诊断相关分组（DRG）支付制度的设计修改（主要为捆绑支付）对患者结局、医疗质量、资源利用、成本与公平性的影响，纳入31项准实验研究，发现捆绑支付降低住院后照护支出且未见明显不良结局，但公平性证据有限、证据确定性极低。
- [Health Care Delays, Mental Health Care, and Discrimination among US Sexual and Gender Minority Adults: Intersectional Analysis of State-level Policies.](https://europepmc.org/article/MED/42913961) · 机器建议排除，待抽查 · `p-a5f1ff2ceb89d9e47906`
  基于All of Us项目21,701名性少数与性别少数成人，将州级种族平等、性取向包容和性别认同包容政策与就医延迟、心理健康服务使用及医疗歧视相关联，采用I-MAIHDA多水平模型分析交叉分层差异，发现政策分层解释的变异较小。
- [Feasibility and equity in the assessment of parent-child interactions: Lessons from three approaches.](https://europepmc.org/article/MED/42956222) · 机器建议排除，待抽查 · `p-a74fb8515fa29c366d7b`
  本文比较三种亲子互动观察与编码方法：视频会议实时编码（N=114）、智能手机App录音结合AI支持编码（N=27）、家用可穿戴录像（N=27），讨论其可行性、成本、临床与伦理意义，并强调促进族裔、语言和地域多样化家庭的公平参与。
- [Prognostic prediction models for psoriatic arthritis in psoriasis: A systematic review.](https://pubmed.ncbi.nlm.nih.gov/42312903/) · 机器建议排除，待抽查 · `p-c26def1ad664f90b88d2`
  该系统综述纳入15项研究、490个预后模型，评估预测银屑病患者进展为银屑病关节炎的风险模型的预测性能、偏倚风险与报告质量；C统计量为0.53–0.99，仅3项开展外部验证。
- [The Prevalence and Clinical Characteristics of Atrial Fibrillation and Reflux Esophagitis Among Individuals Undergoing Health Checkups.](https://europepmc.org/article/MED/42875209) · 机器建议排除，待抽查 · `p-ca3d70e3725b143a1044`
  一项横断面研究，纳入5205名接受常规健康体检并做胃镜的成年人，分析心房颤动与反流性食管炎的患病率及关联；多因素logistic回归显示校正性别、年龄等因素后两者无独立关联。该研究不涉及AI/ML算法或算法公平性问题。
- [Digital Transformation of Rehabilitation Care: A Systems-Based Narrative Review and Conceptual Framework for Connected, Intelligent, and Hybrid Rehabilitation.](https://europepmc.org/article/MED/43028647) · 机器建议排除，待抽查 · `p-cdb91e4a7fe04fb245d1`
  一篇关于康复护理数字化转型的叙述性综述，提出由连接、智能与混合康复三部分构成的系统框架，讨论远程监测、人工智能与居家项目在康复中的作用，并强调互操作性、数据治理与公平性等实施条件。
- [Artificial Intelligence as a Catalyst for Value-Based Care in Vascular Disease.](https://europepmc.org/article/MED/43035227) · 机器建议排除，待抽查 · `p-cf956d481a5b46de9c2b`
  该文为血管疾病AI价值医疗的结构化叙述综述，梳理影像、监测、手术规划、工作流与决策支持工具，提出数据-检测-情境-行动-结局五步价值框架，并指出证据多回顾性且缺乏公平性研究。
- [reFLASH: a proof-of-concept meta-analytic framework to validate surrogate endpoints in the absence of randomized clinical trial data.](https://pubmed.ncbi.nlm.nih.gov/42641770/) · 机器建议排除，待抽查 · `p-d336159d7b8908016928`
  提出reFLASH概念框架：将12项滤泡性淋巴瘤RCT拆分为单臂试验，按预设规则重新配对为人工对照试验，用IPTW模拟随机化，并以BvME与WLS评估CR30对PFS的试验水平替代终点效度，结果与原始RCT基准接近。
- [Short- Versus Long-Course Radiation in Total Neoadjuvant Therapy for Locally Advanced Rectal Cancer: A Propensity-Matched National Cancer Database Analysis.](https://pubmed.ncbi.nlm.nih.gov/42598830/) · 机器建议排除，待抽查 · `p-ef2c73c3a8803f2d0255`
  基于美国国家癌症数据库的回顾性队列研究，采用1:1倾向性评分匹配比较局部晚期直肠癌全程新辅助治疗中长程与短程放疗的总生存及病理结局，两组总生存无差异，长程组淋巴结降期率更高。
- [Striving for Equity in Cystic Fibrosis Research: Perspectives from Black and Hispanic/ Latino(a) Individuals with CF.](https://pubmed.ncbi.nlm.nih.gov/42896705/) · 机器建议排除，待抽查 · `p-fa3ca2ed93703292ee6b`
  该研究通过半结构化访谈，探讨黑人/非裔美国人与西班牙裔/拉丁裔囊性纤维化患者对临床研究的看法、参与障碍（如入组标准狭窄、时间与经济负担、被质疑诊断的种族化经历）及改善包容性的建议。属于定性健康差异研究，未涉及任何AI/ML算法或算法公平性评估。
- [The clinical AI safety gap between diagnostic task performance and safe care.](https://pubmed.ncbi.nlm.nih.gov/43224409/) · 待分析／证据不足 · `p-b33d89df817d9faa885f`
- [Neuroimaging within an Evolving Stroke Care Paradigm: A Year in Review-State of Practice Updates from the March 2026 Brain Attack Coalition Meeting.](https://europepmc.org/article/MED/42288334) · 待分析／证据不足 · `p-ee4663997fe27a6b4ebc`

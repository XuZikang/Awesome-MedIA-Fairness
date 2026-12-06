# 文献候选七日汇总 · 2026-11-29—2026-12-05

主题为规则建议或机器分析结果；候选不等同于正式收录。

## Bias Mechanisms and Measurement

- [Shortcut or Overlap? Separating Demographic Reliance from Genuine Biology in Medical Vision Foundation Models](https://arxiv.org/abs/2611.38022) · 建议纳入，待审核 · `p-1605fb75b17fe1d8c75b`
  提出一种区分医学影像基础模型依赖年龄/性别捷径与真实生物学的检验：按年龄和性别匹配患病与健康者，并用随机重分配人口学特征作对照；在视网膜照片和胸片上评估六个基础模型，发现匹配后多数AUC代价低于0.005，部分数据集仍有残差，且微调可能加深捷径。
- [Sex-specific clinical history improves disease prediction while revealing context-dependent effects on fairness in multimorbid populations.](https://pubmed.ncbi.nlm.nih.gov/42800405/) · 建议纳入，待审核 · `p-496389542d1f90ac8172`
  基于PLCO队列约15.5万人，比较共享预测因子+生物性别模型与加入性别特异性临床史XGBoost模型，评估多病共存下的判别、校准、临床效用及两性公平性。结果显示预测性能提升不必然缩小性别差异，且效应随疾病表型和多病负担变化。
- [Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256) · 建议纳入，待审核 · `p-5ca48dbd0d18fdc259a9`
  基于SEER前列腺腺癌队列，构建并验证多时间跨度竞争风险机器学习预后模型，比较四种机器学习算法与样条回归，并按种族/族裔评估校准；发现剔除种族变量虽不改变区分度，却使Black男性其他原因死亡风险被低估、Asian或Pacific Islander及Hispanic男性被高估。
- [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2) · 建议纳入，待审核 · `p-69b61ef485d01d15abf2`
  该研究基于UK Biobank（N=327,923）与All of Us（N=177,104），评估将多基因风险评分（PRS）纳入心血管疾病风险预测（QRISK3、PCE）时的算法公平性。研究按年龄、性别、族裔和地区剥夺程度分组，采用准确率平等、机会均等、条件使用准确率平等与治疗平等四项指标，比较PRS单独使用及作为中危人群风险增强因素的公平性表现，发现PRS未明显加剧差异。
- [Conformal uncertainty quantification to evaluate predictive fairness of foundation AI model for skin lesion classes across patient demographics.](https://pubmed.ncbi.nlm.nih.gov/41458068/) · 建议纳入，待审核 · `p-6b95c07b99b01631aede`
  该研究用保形分析（conformal analysis）量化ViT基础模型（Google DermFoundation）在皮肤病变分类中对性别、年龄、族裔群体的预测不确定性，论证可将总体覆盖率保证与个体不确定性分数用作公平性评估指标，并对比训练期动态F1采样（类别不平衡缓解）对不确定性量化的影响。
- [Normative Anatomical Modelling for Fair Glaucoma Diagnosis in Vision-Language Models](https://arxiv.org/abs/2612.05130) · 建议纳入，待审核 · `p-71ab3a3377982c7f2da2`
  该研究将青光眼诊断中的算法公平性问题重新表述为规范解剖建模：视盘大小在人群中系统性变化，若以单一群体平均规范训练视觉语言模型，大视盘中的生理性大杯常被误判为青光眼。作者提出Physio-MoE，从眼底图像推断视盘尺寸表型，并据此对冻结主干上的表型特异LoRA专家进行软门控，且推理时无需人口学标签。研究在三个队列、三种主干上，以AUC和人口学差异指标评估。
- [Development and internal validation of a machine learning model for work-related sick leave in Brazilian workers with mental disorders.](https://pubmed.ncbi.nlm.nih.gov/42800406/) · 建议纳入，待审核 · `p-8bc663d2562c0d93629c`
  该研究基于巴西SINAN工作相关精神障碍通报数据（21,601条），构建并内部验证弹性网、随机森林和XGBoost模型预测病假，随机森林为冠军模型；并评估性别、种族/民族、教育程度和地区的亚组公平性，发现黑人及中等教育人群AUC较低，提示需校准与公平审计。
- [Classification of Parkinson's Disease Status From Sustained-Vowel Acoustic Features: A Participant-Level Machine Learning Benchmark](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2) · 建议纳入，待审核 · `p-1522800ab1700f04cf16`
  基于公开持续元音声学特征数据集（252名参与者）构建参与者级帕金森病分类基准，比较五种分类器，采用bootstrap置信区间、重复划分与SHAP稳定性评估，并检验性别混杂：声学特征可预测性别（AUROC 0.96），男性对照被误分类更多，去除性别相关特征均值后XGBoost AUROC降至76.5%。
- [Patient-wise evaluation of sleep-disorder classifiers on the CAP Sleep Database: a benchmark, record-wise inflation, and recording-system and age confounds](https://arxiv.org/abs/2611.39604) · 建议纳入，待审核 · `p-83662fe47b880b9eab76`
  在CAP睡眠数据库上对睡眠障碍分类器进行患者级基准评测：改为患者级交叉验证后，四种已发表方法的平衡准确率从0.680-0.991骤降至0.177-0.415；并量化记录系统与年龄混杂被特征编码的程度（健康对照中识别记录系统的AUC由1.000降至0.852，未被消除）。
- [Dispatch disparities: Neighborhood segregation as a predictor of EMS triage discordance among critically injured trauma patients.](https://pubmed.ncbi.nlm.nih.gov/42246942/) · 建议纳入，待审核 · `p-92083f46fbd685fad9b7`
  利用2018—2022年全国EMS数据，分析3400余万危重创伤患者中社区种族/族裔居住隔离与调度分级同现场严重度不一致的关联；中高隔离社区的 under-triage 风险约高60%。
- [How Much Randomization Does Equity Monitoring Require? A Power Analysis of Control-Arm Evaluation for Deployed Clinical AI](https://europepmc.org/article/PPR/PPR1384401) · 建议纳入，待审核 · `p-cb10426ca6657e724739`
  该文以CLOT试验的对照臂为案例，对已部署临床预测模型的公平性监测开展功效分析，量化种族亚组间C统计量与校准差异的可检测性，并讨论监测面板、多重比较及多站点规模对公平性评估可行性的限制。
- [Covariate-Stratified Model for Cuffless Blood Pressure Estimation.](https://pubmed.ncbi.nlm.nih.gov/43123742/) · 建议纳入，待审核 · `p-facd73c0ce5076a25bcc`
  该研究针对无袖带血压估计中单一全局模型的系统性亚组误差，提出按高血压病史硬分层训练子群模型，并以性别作比较。实验显示分层模型在准确性和推理效率上优于全局模型，亚组误差与偏倚分析表明其缓解了组间预测差异，且仅用PPG即可保持性能。
- [Evaluating algorithmic fairness in the performance of the AHA PREVENT equations versus pooled cohort equations among single-race and multiracial populations.](https://pubmed.ncbi.nlm.nih.gov/42828276/) · 建议纳入，待审核 · `p-45e51f22d54867f305e7`
  该研究基于加州大型整合医疗系统2010–2023年电子健康记录，纳入298,276名40–79岁患者，比较AHA PREVENT与PCE方程在单一种族及细分多种族人群中的ASCVD风险预测性能与算法公平性，采用Disparate Impact、平均几率差(AOD)与机会均等差(EOD)三项指标。结果显示PREVENT在三个公平性指标上均优于PCE，但多种族亚组AUC存在差异（0.692–0.793）。
- [Diagnosing source-nested label confounding in pooled biological data](https://arxiv.org/abs/2611.35330) · 待核验 · `p-9f7eb1fbe97b3682f225`
  提出“来源嵌套标签混杂”这一汇集多研究数据时的偏倚机制：标签嵌套于数据来源，模型可借来源线索而非生物学特征做出预测，使表面性能与误差被误读为生物学发现。作者在小鼠颅骨micro-CT深度学习分类与地标形状分析中演示该现象，并提出仅依赖来源元数据与模型预测的六项审计检查。
- [Diagnosing source-nested label confounding in pooled biological data.](https://pubmed.ncbi.nlm.nih.gov/43134347/) · 待核验 · `p-b143509919ce169e332c`
  论文提出“来源嵌套标签混淆”：汇集多研究数据时，样本来源（研究、批次、位点）与标签嵌套，模型可识别来源而非学习生物学即可预测标签，使性能指标与错误被误读为生物学发现。作者以数千张小鼠标本micro-CT训练深度学习分类器并用形态学标志点分析演示该现象，提出六项仅依赖来源元数据与模型预测的诊断检查，量化固定来源后的剩余性能。
- [Are ECG Foundation Models Always Better? A Study of Heart Failure Risk Prediction and Fairness](https://arxiv.org/abs/2611.40104) · 建议纳入，待审核 · `p-7bbb25847917ad9f5b9d`
  该研究首次按种族分层评估自监督ECG基础模型用于新发心力衰竭风险预测的公平性。基于Harvard-Emory ECG数据库比较监督ResNet1D与ECG-FM，以C-index评估性能、以PG和CV评估性别与种族亚组差异。结果显示预训练ECG-FM总体性能略低，但种族差异最小，提示预训练可能降低亚组性能差距，且总体性能不能代表公平性。
- [Evaluating the impact of social determinants of health on model performance and fairness in artificial intelligence for glaucoma progression prediction.](https://europepmc.org/article/MED/42813648) · 建议纳入，待审核 · `p-94a4ec46e47784fa842f`
  该多中心研究利用12个中心63,268例青光眼患者的电子健康记录及社区社会决定因素特征，构建XGBoost手术进展预测模型，比较纳入SDoH前后AUROC与广义均衡赔率，发现公平性改善但未普遍泛化至人口学差异大的外部站点。
- [Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit](https://europepmc.org/article/PPR/PPR1383506) · 建议纳入，待审核 · `p-847a116b4d481bdee963`
  该研究用24个合成成人神经创伤病例，在中性、低患者过错和高患者过错框架下审计5个开源LLM的手术建议，比较标准提示、显式去偏提示和指南锚定提示；分析21,600次输出，发现平均序数效应小但二元建议翻转呈方向性不对称，指南锚定可改善二元稳定性。
- [Evaluating racial disparities in opioid use disorder: Insights from a pilot digital health intervention.](https://europepmc.org/article/MED/43112283) · 待核验 · `p-bbbc75b696c9d6855277`
  摘要报告某城市急诊物质使用导航项目（Project ASSERT，n=3889）中非裔与白人患者在MOUD转介与启动上的显著差异，并将含AI辅助简短干预的试点数字健康项目RecoveryPad入组者（n=30）与资格匹配对照（n=207）作描述性比较：RecoveryPad入组者更年轻、以非裔为主，但治疗入组率与30天MOUD启动率偏低。摘要未评估AI算法本身的公平性。
- [Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1) · 建议纳入，待审核 · `p-3f85173155408b67cbb3`
  该研究基于HCUP数据开发逻辑回归、随机森林、XGBoost和KNN模型，预测CKD患者90天可预防入院，并按Black与white人群分层比较AuROC、AuPRC及假阴性率，报告了模型性能的种族差异。
- [Out-of-Hospital Cardiac Arrest Detection Using Smartwatches: The BECA-S1 Study](https://www.medrxiv.org/content/10.64898/2026.11.30.26369301v1) · 建议纳入，待审核 · `p-6100a3118dca79bfe809`
  该研究在智能手表PPG与加速度信号上训练循环神经网络检测模拟院外心脏骤停，并采用留一参与者交叉验证评估性能，同时分析性别与时段亚组差异；结果显示男性性别与较低模型性能独立相关，假报警率随时段变化。
- [Epicardial Adipose Tissue and Long-Term Outcomes in CMR-Confirmed MINOCA.](https://pubmed.ncbi.nlm.nih.gov/42663365/) · 待分析／证据不足 · `p-eb2c7ed3686c56eea33b`
- [Speech Heterogeneity and Functional Connectivity in Individuals at Clinical High Risk of Psychosis.](https://pubmed.ncbi.nlm.nih.gov/43117736/) · 待分析／证据不足 · `p-97256bd34bbdbfbc7fa3`
- [Subjective wellbeing and mortality in adults from 25 high-income, middle-income, and low-income countries: a prospective cohort study.](https://pubmed.ncbi.nlm.nih.gov/43139054/) · 待分析／证据不足 · `p-a614a7862e1fe1074621`
- [Age moderates resting-state functional connectivity alterations in chronic low back pain](https://www.medrxiv.org/content/10.64898/2026.11.26.26369098v1) · 待分析／证据不足 · `p-fe0d60e55e16e2b3fbd0`
- [Machine Learning Models for Biological Age Estimation From Routine Blood Biomarkers: Systematic Review and Quality Assessment.](https://europepmc.org/article/MED/43123756) · 待分析／证据不足 · `p-11b8ddf0f7728bda9b34`
- [Clinical speech AI for schizophrenia: Diagnostic accuracy of speech- and language-based digital biomarkers in a PRISMA-DTA systematic review and meta-analysis.](https://pubmed.ncbi.nlm.nih.gov/42691873/) · 待分析／证据不足 · `p-2bc7791f7f1b57ae56c3`
- [Artificial intelligence and computational approaches involving PALB2 gene alterations: a scoping review of variant interpretation and clinical implications.](https://europepmc.org/article/MED/43117627) · 待分析／证据不足 · `p-abfabdd2347d9be47b04`
- [Clinicians' Ethical Considerations Regarding the Use of Prediction Models in Hand and Wrist Care: A Qualitative Study.](https://pubmed.ncbi.nlm.nih.gov/42700941/) · 待分析／证据不足 · `p-beba0c97bbcebb053fda`
- [Proficiency of artificial intelligence in addressing patient frequently asked questions on oral lichen planus.](https://pubmed.ncbi.nlm.nih.gov/42823233/) · 待分析／证据不足 · `p-c4204599e39182adfdaf`
- [Retinal image analysis for clinical translation: From deep learning to foundation models, generalization, and trustworthy deployment.](https://pubmed.ncbi.nlm.nih.gov/42785152/) · 待分析／证据不足 · `p-f2d121102aa350734d15`
- [AI in clinical diagnostics in dermatology: applications, validation, and real-world use cases.](https://pubmed.ncbi.nlm.nih.gov/42386041/) · 待分析／证据不足 · `p-1552776d1c218b2994e3`
- [Depression Measurement in Autistic Adults and Adults Who Did Not Meet Autism Criteria: Retrospective Psychometric Evaluation of the Patient Health Questionnaire-9 in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.11.24.26368910v1) · 待分析／证据不足 · `p-2ad957d26f5c7aee0ec6`
- [Effect of Varespladib in Patients with Neurotoxic Krait Envenoming: A Subgroup Analysis of the BRAVIO Trial](https://www.medrxiv.org/content/10.64898/2026.11.24.26368895v1) · 待分析／证据不足 · `p-3a76d346d8c0977b0c48`
- [The healthcare-travel carbon burden of multimorbidity in secondary care, investigations and community dispensing: a closed-cohort study of one million patient-years in NHS Greater Glasgow & Clyde.](https://www.medrxiv.org/content/10.64898/2026.11.26.26368943v1) · 待分析／证据不足 · `p-49739d14cf084f71f3c7`
- [Circulating Tsukushi Predicts Incident Sarcopenia and Functional Decline in Older Adults: A Prospective Cohort Study.](https://pubmed.ncbi.nlm.nih.gov/43000212/) · 待分析／证据不足 · `p-4b1e53a5883dd9a56743`
- [Psychometric Evaluation of the GAD-7 in Adults Assessed for Autism and Participating in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.12.02.26368924v1) · 待分析／证据不足 · `p-5a6d2b554fa44439e0cc`
- [Fostering Cultural Safety Through COIL: Evaluating an Indigenous Health Module for Nursing Students in Australia and Canada.](https://pubmed.ncbi.nlm.nih.gov/42423511/) · 待分析／证据不足 · `p-649c24444b3eb4a3e9bd`
- [Automatic cerebral angiographic perfusion analysis](https://www.medrxiv.org/content/10.64898/2026.11.24.26368862v1) · 待分析／证据不足 · `p-aa3e702ee9c51dccac15`
- [Peripheral TARC (CCL17) Levels Track Widespread Microstructural Vulnerability in Cognitively Unimpaired Older African Americans](https://www.medrxiv.org/content/10.64898/2026.05.12.26353011v2) · 待分析／证据不足 · `p-f92078e2d59b18b9227f`
- [Development and internal validation of a prognostic meta-model for overall survival after radical cystectomy for bladder cancer: An advance toward individualized postoperative risk stratification and clinical decision-making.](https://pubmed.ncbi.nlm.nih.gov/43131651/) · 待分析／证据不足 · `p-1c8e9394dd2219d89f6b`
- [Attention-Deficit/Hyperactivity Disorder and Late-Life Cognitive Impairment.](https://europepmc.org/article/MED/42842281) · 待分析／证据不足 · `p-33fcac18689811780985`
- [Zero-Dose in Pakistan: A Decadal Investigation of the Roots of Incomplete Immunization](https://www.medrxiv.org/content/10.64898/2026.11.27.26369124v1) · 待分析／证据不足 · `p-3c5774d0696d509cf033`
- [Artificial intelligence and causation: from prediction to causal inference in biomedical research.](https://europepmc.org/article/MED/43085651) · 待分析／证据不足 · `p-a701ca6023facdf50f51`
- [Predictive analytics and risk stratification models in internal medicine: from risk scores to real-time machine learning.](https://pubmed.ncbi.nlm.nih.gov/42386043/) · 待分析／证据不足 · `p-e909136d9d29afa62ecd`
- [Precision medicine in SLE: where we are and where we are going.](https://europepmc.org/article/MED/43106362) · 待分析／证据不足 · `p-5bd1beb980a4e6bfb8e9`
- [The lung as an autoimmune organ: From mucosal tolerance breach to AI-enabled interception.](https://pubmed.ncbi.nlm.nih.gov/42815746/) · 待分析／证据不足 · `p-f1c0e4fb7351dd621e43`
- [Collaborative artificial intelligence for the diagnosis and management of acute ischemic stroke.](https://pubmed.ncbi.nlm.nih.gov/41457873/) · 待分析／证据不足 · `p-46b5b1acae12c613deab`
- [Digital transformation in intensive care: A risk-management framework for AI-enabled safety-critical infrastructure.](https://europepmc.org/article/MED/43123579) · 待分析／证据不足 · `p-0ff27465d98d66456a1b`
- [Large Language Models (LLMs) in Mental Health: Scoping Review of Clinical Promise, Human Factors, and Implementation Challenges.](https://europepmc.org/article/MED/43115015) · 待分析／证据不足 · `p-379849b771510994e115`
- [The Hardest Skill in AI Medicine May Be Knowing When Not to Intervene.](https://pubmed.ncbi.nlm.nih.gov/43113993/) · 待分析／证据不足 · `p-8e25b66e697b20a265c4`
- [Ethical Governance of Open Data Across Biomedical Research, Healthcare, and Public Health: Privacy, Equity, Trust, and Controlled Access.](https://pubmed.ncbi.nlm.nih.gov/42752788/) · 待分析／证据不足 · `p-a41feb08ce1876f25ab2`
- [Baseline Adjustment in Pharmacogenomic Change-from-Baseline Analyses: A Literature Review, Causal Framework, and Estimand-Based Perspective](https://www.medrxiv.org/content/10.64898/2026.11.23.26368790v1) · 待分析／证据不足 · `p-2300e36c1c817e067ffa`
- [Operationalizing low back pain phenotypes across health systems: a translational crosswalk between the Berliner Rückenstudie and UCSF REACH.](https://pubmed.ncbi.nlm.nih.gov/43135491/) · 待分析／证据不足 · `p-7a678ec647222b272857`
- [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446) · 待分析／证据不足 · `p-68c5abdf7119f5f4bcd2`
- [Associations between smart infusion pump-electronic health record interoperability and healthcare outcomes: A systematic review.](https://pubmed.ncbi.nlm.nih.gov/42486746/) · 待分析／证据不足 · `p-bcf31e4c81786347ebd9`
- [Beyond the field of view: Radiomics and artificial intelligence for organ-specific and systemic disease prediction from localized medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42748665/) · 待分析／证据不足 · `p-d8b79700e8a09086f383`

## Clinical NLP and Foundation Models

- [Reliability and relevance of multimodal generative ai for facial surgery indications: an expert panel study.](https://europepmc.org/article/MED/43130790) · 机器建议排除，待抽查 · `p-b69af9630b24b73d5c71`
  该研究评估定制GPT-4o（部分病例改用GPT-5）依据面部照片与简要临床摘要生成面部手术指征的可靠性、质量与安全性，由八位头颈专家对四十三例进行一百七十八次评分，并与真实手术指征比对；结果显示总体可靠性不足，安全性指标少见，亚组表现存在差异。
- [Ambient AI as a Tool for Returning Time to Care.](https://pubmed.ncbi.nlm.nih.gov/43049313/) · 相关，待核实是否纳入 · `p-61deda8b123aff7de295`
  报告某大型整合医疗系统门诊全面部署环境AI书写助手后的运营评估：283,028次就诊、5234名配置医师，记录时长与文书时间下降，患者体验无损害证据；并观察到高级实践护士/助理医师的文书减负约为医师的2.5倍，作者将其解读为「提升底线」式的劳动力公平含义。
- [Scalable frameworks for local evaluation of AI-enabled imaging devices using PACS-integrated large language models](https://www.medrxiv.org/content/10.64898/2026.11.25.26368956v1) · 相关，待核实是否纳入 · `p-c7836e10749ff97a50e0`
  提出基于PACS集成的LLM评判框架，用于本地自动评估AI影像设备：通过三层式系列筛选，以及用LLM从放射报告生成标签，评估两所医院4000例头颅CT上商业颅内出血检测设备与报告的一致性（PPA约87.7%，NPA约94.7%），并分析易出现设备与报告分歧的临床情形。
- [The Personalized Patient Large Language Model (PLLM): A framework for patient-level inference-layer adaptation in clinical AI.](https://europepmc.org/article/MED/43126393) · 机器建议排除，待抽查 · `p-90eb035877868262e3ff`
  提出个性化患者大语言模型（PLLM）四层架构：患者知识图谱、分层记忆、经联邦学习训练的个体化低秩适配器，以及含溯源追踪与公平审计的安全治理层；基于文献综述给出研究规范、数据基础设施与评估框架。
- [Large language models in healthcare: a systematic evaluation on medical Q/A datasets.](https://pubmed.ncbi.nlm.nih.gov/41281608/) · 机器建议排除，待抽查 · `p-d114297b9a30e75e514d`
  该文系统评测GPT-4、Med-PaLM-2、OpenBioLLM等多种大语言模型在PubMedQA、MedQA和MedMCQA医学问答数据集上的准确率，并讨论模型规模、领域微调及医疗应用中的挑战。
- [Clinical speech AI for schizophrenia: Diagnostic accuracy of speech- and language-based digital biomarkers in a PRISMA-DTA systematic review and meta-analysis.](https://pubmed.ncbi.nlm.nih.gov/42691873/) · 待分析／证据不足 · `p-2bc7791f7f1b57ae56c3`
- [Retinal image analysis for clinical translation: From deep learning to foundation models, generalization, and trustworthy deployment.](https://pubmed.ncbi.nlm.nih.gov/42785152/) · 待分析／证据不足 · `p-f2d121102aa350734d15`
- [Hard to Halt: Automation Bias in Agent-Driven Sequencing Prior Authorization Workflows](https://www.medrxiv.org/content/10.64898/2026.06.16.26355782v3) · 待分析／证据不足 · `p-f77aa0c0a5e75fcc163a`
- [Multimodal generative artificial intelligence for dermatologic diagnosis across clinical contexts and skin types.](https://pubmed.ncbi.nlm.nih.gov/42674075/) · 待分析／证据不足 · `p-9be86c64f9a7e41ef217`
- [Mixture-of-experts in medical foundation models: a scoping review.](https://europepmc.org/article/MED/43108600) · 待分析／证据不足 · `p-9be0a69bd4da6d066f12`
- [The lung as an autoimmune organ: From mucosal tolerance breach to AI-enabled interception.](https://pubmed.ncbi.nlm.nih.gov/42815746/) · 待分析／证据不足 · `p-f1c0e4fb7351dd621e43`
- [Artificial intelligence in metabolic and bariatric surgery: current applications and future direction from the ASMBS Emerging Technology and Procedures Committee.](https://pubmed.ncbi.nlm.nih.gov/42869677/) · 待分析／证据不足 · `p-f7f5819650688dabc3f5`
- [Tutorial: guidance on the use of large language models for medical research.](https://pubmed.ncbi.nlm.nih.gov/42498804/) · 待分析／证据不足 · `p-1beaf1891b7a6ca1fd20`
- [Large Language Models (LLMs) in Mental Health: Scoping Review of Clinical Promise, Human Factors, and Implementation Challenges.](https://europepmc.org/article/MED/43115015) · 待分析／证据不足 · `p-379849b771510994e115`
- [High-Stakes Assessment in Anesthesiology: The Design, Evidence, and Governance of American Board of Anesthesiology Certification.](https://pubmed.ncbi.nlm.nih.gov/42896933/) · 待分析／证据不足 · `p-970b5793c869a58c3bff`

## EHR, Physiological Signals and Healthcare

- [AI-Driven Real-Time Hyperlactatemia Prediction in ICU: A Multi-Cohort International Retrospective Study with External Validation.](https://pubmed.ncbi.nlm.nih.gov/42008773/) · 机器建议排除，待抽查 · `p-42f3e47391c0e6863d4a`
  该研究基于AmsterdamUMCdb与MIMIC-III开发并外部验证（eICU、HiRID）两个XGBoost模型，用常规生命体征和化验数据对ICU成人患者做6小时与12小时高乳酸血症（乳酸&gt;2 mmol/L）的逐小时实时预测，报告了判别力、校准与决策曲线效用，AUROC在0.76-0.87之间。摘要仅将“亚组公平性”列为评估维度，未给出任何亚组定义、敏感属性、公平性指标或结果。
- [Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256) · 建议纳入，待审核 · `p-5ca48dbd0d18fdc259a9`
  基于SEER前列腺腺癌队列，构建并验证多时间跨度竞争风险机器学习预后模型，比较四种机器学习算法与样条回归，并按种族/族裔评估校准；发现剔除种族变量虽不改变区分度，却使Black男性其他原因死亡风险被低估、Asian或Pacific Islander及Hispanic男性被高估。
- [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2) · 建议纳入，待审核 · `p-69b61ef485d01d15abf2`
  该研究基于UK Biobank（N=327,923）与All of Us（N=177,104），评估将多基因风险评分（PRS）纳入心血管疾病风险预测（QRISK3、PCE）时的算法公平性。研究按年龄、性别、族裔和地区剥夺程度分组，采用准确率平等、机会均等、条件使用准确率平等与治疗平等四项指标，比较PRS单独使用及作为中危人群风险增强因素的公平性表现，发现PRS未明显加剧差异。
- [Ambient AI as a Tool for Returning Time to Care.](https://pubmed.ncbi.nlm.nih.gov/43049313/) · 相关，待核实是否纳入 · `p-61deda8b123aff7de295`
  报告某大型整合医疗系统门诊全面部署环境AI书写助手后的运营评估：283,028次就诊、5234名配置医师，记录时长与文书时间下降，患者体验无损害证据；并观察到高级实践护士/助理医师的文书减负约为医师的2.5倍，作者将其解读为「提升底线」式的劳动力公平含义。
- [How Much Randomization Does Equity Monitoring Require? A Power Analysis of Control-Arm Evaluation for Deployed Clinical AI](https://europepmc.org/article/PPR/PPR1384401) · 建议纳入，待审核 · `p-cb10426ca6657e724739`
  该文以CLOT试验的对照臂为案例，对已部署临床预测模型的公平性监测开展功效分析，量化种族亚组间C统计量与校准差异的可检测性，并讨论监测面板、多重比较及多站点规模对公平性评估可行性的限制。
- [Machine Learning Models for Biological Age Estimation From Routine Blood Biomarkers: Systematic Review and Quality Assessment.](https://europepmc.org/article/MED/43123756) · 待分析／证据不足 · `p-11b8ddf0f7728bda9b34`
- [Capturing clinical heterogeneity: Towards rigorous, transparent, and equitable clustering in real-world healthcare data.](https://europepmc.org/article/MED/43138269) · 待分析／证据不足 · `p-2c7085ff275de1ce8729`
- [Neurotechnology in Low-Resource Settings: Affordable Innovations in Diagnosis and Rehabilitation.](https://europepmc.org/article/MED/43115944) · 待分析／证据不足 · `p-18ce35d12bab00fa42b5`
- [The healthcare-travel carbon burden of multimorbidity in secondary care, investigations and community dispensing: a closed-cohort study of one million patient-years in NHS Greater Glasgow & Clyde.](https://www.medrxiv.org/content/10.64898/2026.11.26.26368943v1) · 待分析／证据不足 · `p-49739d14cf084f71f3c7`
- [Hard to Halt: Automation Bias in Agent-Driven Sequencing Prior Authorization Workflows](https://www.medrxiv.org/content/10.64898/2026.06.16.26355782v3) · 待分析／证据不足 · `p-f77aa0c0a5e75fcc163a`
- [Attention-Deficit/Hyperactivity Disorder and Late-Life Cognitive Impairment.](https://europepmc.org/article/MED/42842281) · 待分析／证据不足 · `p-33fcac18689811780985`
- [Predictive analytics and risk stratification models in internal medicine: from risk scores to real-time machine learning.](https://pubmed.ncbi.nlm.nih.gov/42386043/) · 待分析／证据不足 · `p-e909136d9d29afa62ecd`
- [The lung as an autoimmune organ: From mucosal tolerance breach to AI-enabled interception.](https://pubmed.ncbi.nlm.nih.gov/42815746/) · 待分析／证据不足 · `p-f1c0e4fb7351dd621e43`
- [Digital transformation in intensive care: A risk-management framework for AI-enabled safety-critical infrastructure.](https://europepmc.org/article/MED/43123579) · 待分析／证据不足 · `p-0ff27465d98d66456a1b`
- [Associations between smart infusion pump-electronic health record interoperability and healthcare outcomes: A systematic review.](https://pubmed.ncbi.nlm.nih.gov/42486746/) · 待分析／证据不足 · `p-bcf31e4c81786347ebd9`

## Fairness Evaluation and Benchmarking

- [Shortcut or Overlap? Separating Demographic Reliance from Genuine Biology in Medical Vision Foundation Models](https://arxiv.org/abs/2611.38022) · 建议纳入，待审核 · `p-1605fb75b17fe1d8c75b`
  提出一种区分医学影像基础模型依赖年龄/性别捷径与真实生物学的检验：按年龄和性别匹配患病与健康者，并用随机重分配人口学特征作对照；在视网膜照片和胸片上评估六个基础模型，发现匹配后多数AUC代价低于0.005，部分数据集仍有残差，且微调可能加深捷径。
- [External Evaluation Reveals Reduced Performance of the PathFX Survival Model in 1018 Patients With Extremity Metastases.](https://pubmed.ncbi.nlm.nih.gov/42171494/) · 建议纳入，待审核 · `p-35131566396e8530a869`
  该研究在外部队列中评估PathFX生存预测模型对长骨转移患者1至24个月生存的预测性能，并按社会人口学、临床和时间亚组比较AUC、校准、Brier评分及决策曲线，发现女性判别较好、非白人患者表现较差且校准斜率更平，提示模型存在亚组性能差异并需重新校准或重建。
- [Sex-specific clinical history improves disease prediction while revealing context-dependent effects on fairness in multimorbid populations.](https://pubmed.ncbi.nlm.nih.gov/42800405/) · 建议纳入，待审核 · `p-496389542d1f90ac8172`
  基于PLCO队列约15.5万人，比较共享预测因子+生物性别模型与加入性别特异性临床史XGBoost模型，评估多病共存下的判别、校准、临床效用及两性公平性。结果显示预测性能提升不必然缩小性别差异，且效应随疾病表型和多病负担变化。
- [Beyond Accuracy: Machine Learning Models for Predicting the Presence of Permanent Molar Caries in U.S. Children and Adolescents With Fairness Consideration.](https://pubmed.ncbi.nlm.nih.gov/42908670/) · 建议纳入，待审核 · `p-5a78499ce24f7fe48dfb`
  基于NHANES 2011-2016数据，构建logistic回归、随机森林与XGBoost模型预测美国儿童及青少年恒磨牙龋齿，并按种族/族裔比较TPR与FPR的组间差距；采用指数梯度下降的均衡赔率约束进行在训练过程缓解，报告了缓解后差异缩小及模型性能权衡。
- [Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256) · 建议纳入，待审核 · `p-5ca48dbd0d18fdc259a9`
  基于SEER前列腺腺癌队列，构建并验证多时间跨度竞争风险机器学习预后模型，比较四种机器学习算法与样条回归，并按种族/族裔评估校准；发现剔除种族变量虽不改变区分度，却使Black男性其他原因死亡风险被低估、Asian或Pacific Islander及Hispanic男性被高估。
- [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2) · 建议纳入，待审核 · `p-69b61ef485d01d15abf2`
  该研究基于UK Biobank（N=327,923）与All of Us（N=177,104），评估将多基因风险评分（PRS）纳入心血管疾病风险预测（QRISK3、PCE）时的算法公平性。研究按年龄、性别、族裔和地区剥夺程度分组，采用准确率平等、机会均等、条件使用准确率平等与治疗平等四项指标，比较PRS单独使用及作为中危人群风险增强因素的公平性表现，发现PRS未明显加剧差异。
- [Conformal uncertainty quantification to evaluate predictive fairness of foundation AI model for skin lesion classes across patient demographics.](https://pubmed.ncbi.nlm.nih.gov/41458068/) · 建议纳入，待审核 · `p-6b95c07b99b01631aede`
  该研究用保形分析（conformal analysis）量化ViT基础模型（Google DermFoundation）在皮肤病变分类中对性别、年龄、族裔群体的预测不确定性，论证可将总体覆盖率保证与个体不确定性分数用作公平性评估指标，并对比训练期动态F1采样（类别不平衡缓解）对不确定性量化的影响。
- [Normative Anatomical Modelling for Fair Glaucoma Diagnosis in Vision-Language Models](https://arxiv.org/abs/2612.05130) · 建议纳入，待审核 · `p-71ab3a3377982c7f2da2`
  该研究将青光眼诊断中的算法公平性问题重新表述为规范解剖建模：视盘大小在人群中系统性变化，若以单一群体平均规范训练视觉语言模型，大视盘中的生理性大杯常被误判为青光眼。作者提出Physio-MoE，从眼底图像推断视盘尺寸表型，并据此对冻结主干上的表型特异LoRA专家进行软门控，且推理时无需人口学标签。研究在三个队列、三种主干上，以AUC和人口学差异指标评估。
- [Instance level analysis of equitable learning via dissimilar variable grouping on healthcare datasets.](https://pubmed.ncbi.nlm.nih.gov/42804997/) · 待核验 · `p-80260e7e3ebed5e8270f`
  提出SHIELD框架：用条件互信息对变量分组以削弱可能编码敏感属性的相关性，结合组特定自编码器与SHAP进行实例级归因；在三个临床数据集上评估六项公平性指标，公平性平均改善17.09%，预测性能下降6.18%，体现实例级公平与可解释性的权衡。
- [FairEnc: A Fair vision-language model with fair vision and text encoders for glaucoma detection.](https://pubmed.ncbi.nlm.nih.gov/42735617/) · 建议纳入，待审核 · `p-8a2e3c69f02146c3f550`
  提出FairEnc，一种面向视觉-语言模型的公平预训练方法，用于青光眼检测。文本编码器借大模型生成改变敏感属性的合成临床描述，并以对比对齐学习人口统计不变表示；视觉编码器采用互信息正则化与多判别器对抗去偏的双层策略。在Harvard-FairVLMed上以DPD、DEOdds衡量差异，并在零样本与线性探针下评估，另在私有FairFundus上检验跨域跨模态泛化。
- [Development and internal validation of a machine learning model for work-related sick leave in Brazilian workers with mental disorders.](https://pubmed.ncbi.nlm.nih.gov/42800406/) · 建议纳入，待审核 · `p-8bc663d2562c0d93629c`
  该研究基于巴西SINAN工作相关精神障碍通报数据（21,601条），构建并内部验证弹性网、随机森林和XGBoost模型预测病假，随机森林为冠军模型；并评估性别、种族/民族、教育程度和地区的亚组公平性，发现黑人及中等教育人群AUC较低，提示需校准与公平审计。
- [Benchmarking electrocardiogram foundation and task-specific models for occlusive myocardial infarction detection and culprit vessel localisation](https://www.medrxiv.org/content/10.64898/2026.12.01.26368299v1) · 建议纳入，待审核 · `p-d9adc80981ad597b6565`
  该研究在17,958份心电图、17,016例冠脉造影患者上基准测试17个ECG基础模型和4个任务特定模型，用于闭塞性心肌梗死检测及罪犯血管定位，并报告年龄/性别亚组公平性差异：4个模型在≥65岁男性中判别力最低。属任务特定模型评估，公平性为次要分析。
- [Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis](https://papers.miccai.org/miccai-2026/0352-Paper4867.html) · 建议纳入，待审核 · `p-c04d10cbe8d546d4a78b`
  提出 RESOLVE：面向重度抑郁症诊断的自监督多域脑连接组表征学习框架，融合相关性与相干性双图编码器、拓扑保持重建，并用最优传输对齐子群分布以学习人口学不变表征，在 REST-meta-MDD 上兼顾诊断性能与人口学偏差。
- [Classification of Parkinson's Disease Status From Sustained-Vowel Acoustic Features: A Participant-Level Machine Learning Benchmark](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2) · 建议纳入，待审核 · `p-1522800ab1700f04cf16`
  基于公开持续元音声学特征数据集（252名参与者）构建参与者级帕金森病分类基准，比较五种分类器，采用bootstrap置信区间、重复划分与SHAP稳定性评估，并检验性别混杂：声学特征可预测性别（AUROC 0.96），男性对照被误分类更多，去除性别相关特征均值后XGBoost AUROC降至76.5%。
- [Patient-wise evaluation of sleep-disorder classifiers on the CAP Sleep Database: a benchmark, record-wise inflation, and recording-system and age confounds](https://arxiv.org/abs/2611.39604) · 建议纳入，待审核 · `p-83662fe47b880b9eab76`
  在CAP睡眠数据库上对睡眠障碍分类器进行患者级基准评测：改为患者级交叉验证后，四种已发表方法的平衡准确率从0.680-0.991骤降至0.177-0.415；并量化记录系统与年龄混杂被特征编码的程度（健康对照中识别记录系统的AUC由1.000降至0.852，未被消除）。
- [Dispatch disparities: Neighborhood segregation as a predictor of EMS triage discordance among critically injured trauma patients.](https://pubmed.ncbi.nlm.nih.gov/42246942/) · 建议纳入，待审核 · `p-92083f46fbd685fad9b7`
  利用2018—2022年全国EMS数据，分析3400余万危重创伤患者中社区种族/族裔居住隔离与调度分级同现场严重度不一致的关联；中高隔离社区的 under-triage 风险约高60%。
- [Scalable frameworks for local evaluation of AI-enabled imaging devices using PACS-integrated large language models](https://www.medrxiv.org/content/10.64898/2026.11.25.26368956v1) · 相关，待核实是否纳入 · `p-c7836e10749ff97a50e0`
  提出基于PACS集成的LLM评判框架，用于本地自动评估AI影像设备：通过三层式系列筛选，以及用LLM从放射报告生成标签，评估两所医院4000例头颅CT上商业颅内出血检测设备与报告的一致性（PPA约87.7%，NPA约94.7%），并分析易出现设备与报告分歧的临床情形。
- [How Much Randomization Does Equity Monitoring Require? A Power Analysis of Control-Arm Evaluation for Deployed Clinical AI](https://europepmc.org/article/PPR/PPR1384401) · 建议纳入，待审核 · `p-cb10426ca6657e724739`
  该文以CLOT试验的对照臂为案例，对已部署临床预测模型的公平性监测开展功效分析，量化种族亚组间C统计量与校准差异的可检测性，并讨论监测面板、多重比较及多站点规模对公平性评估可行性的限制。
- [Covariate-Stratified Model for Cuffless Blood Pressure Estimation.](https://pubmed.ncbi.nlm.nih.gov/43123742/) · 建议纳入，待审核 · `p-facd73c0ce5076a25bcc`
  该研究针对无袖带血压估计中单一全局模型的系统性亚组误差，提出按高血压病史硬分层训练子群模型，并以性别作比较。实验显示分层模型在准确性和推理效率上优于全局模型，亚组误差与偏倚分析表明其缓解了组间预测差异，且仅用PPG即可保持性能。
- [Evaluating algorithmic fairness in the performance of the AHA PREVENT equations versus pooled cohort equations among single-race and multiracial populations.](https://pubmed.ncbi.nlm.nih.gov/42828276/) · 建议纳入，待审核 · `p-45e51f22d54867f305e7`
  该研究基于加州大型整合医疗系统2010–2023年电子健康记录，纳入298,276名40–79岁患者，比较AHA PREVENT与PCE方程在单一种族及细分多种族人群中的ASCVD风险预测性能与算法公平性，采用Disparate Impact、平均几率差(AOD)与机会均等差(EOD)三项指标。结果显示PREVENT在三个公平性指标上均优于PCE，但多种族亚组AUC存在差异（0.692–0.793）。
- [Diagnosing source-nested label confounding in pooled biological data](https://arxiv.org/abs/2611.35330) · 待核验 · `p-9f7eb1fbe97b3682f225`
  提出“来源嵌套标签混杂”这一汇集多研究数据时的偏倚机制：标签嵌套于数据来源，模型可借来源线索而非生物学特征做出预测，使表面性能与误差被误读为生物学发现。作者在小鼠颅骨micro-CT深度学习分类与地标形状分析中演示该现象，并提出仅依赖来源元数据与模型预测的六项审计检查。
- [Diagnosing source-nested label confounding in pooled biological data.](https://pubmed.ncbi.nlm.nih.gov/43134347/) · 待核验 · `p-b143509919ce169e332c`
  论文提出“来源嵌套标签混淆”：汇集多研究数据时，样本来源（研究、批次、位点）与标签嵌套，模型可识别来源而非学习生物学即可预测标签，使性能指标与错误被误读为生物学发现。作者以数千张小鼠标本micro-CT训练深度学习分类器并用形态学标志点分析演示该现象，提出六项仅依赖来源元数据与模型预测的诊断检查，量化固定来源后的剩余性能。
- [Are ECG Foundation Models Always Better? A Study of Heart Failure Risk Prediction and Fairness](https://arxiv.org/abs/2611.40104) · 建议纳入，待审核 · `p-7bbb25847917ad9f5b9d`
  该研究首次按种族分层评估自监督ECG基础模型用于新发心力衰竭风险预测的公平性。基于Harvard-Emory ECG数据库比较监督ResNet1D与ECG-FM，以C-index评估性能、以PG和CV评估性别与种族亚组差异。结果显示预训练ECG-FM总体性能略低，但种族差异最小，提示预训练可能降低亚组性能差距，且总体性能不能代表公平性。
- [Evaluating the impact of social determinants of health on model performance and fairness in artificial intelligence for glaucoma progression prediction.](https://europepmc.org/article/MED/42813648) · 建议纳入，待审核 · `p-94a4ec46e47784fa842f`
  该多中心研究利用12个中心63,268例青光眼患者的电子健康记录及社区社会决定因素特征，构建XGBoost手术进展预测模型，比较纳入SDoH前后AUROC与广义均衡赔率，发现公平性改善但未普遍泛化至人口学差异大的外部站点。
- [Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit](https://europepmc.org/article/PPR/PPR1383506) · 建议纳入，待审核 · `p-847a116b4d481bdee963`
  该研究用24个合成成人神经创伤病例，在中性、低患者过错和高患者过错框架下审计5个开源LLM的手术建议，比较标准提示、显式去偏提示和指南锚定提示；分析21,600次输出，发现平均序数效应小但二元建议翻转呈方向性不对称，指南锚定可改善二元稳定性。
- [Evaluating racial disparities in opioid use disorder: Insights from a pilot digital health intervention.](https://europepmc.org/article/MED/43112283) · 待核验 · `p-bbbc75b696c9d6855277`
  摘要报告某城市急诊物质使用导航项目（Project ASSERT，n=3889）中非裔与白人患者在MOUD转介与启动上的显著差异，并将含AI辅助简短干预的试点数字健康项目RecoveryPad入组者（n=30）与资格匹配对照（n=207）作描述性比较：RecoveryPad入组者更年轻、以非裔为主，但治疗入组率与30天MOUD启动率偏低。摘要未评估AI算法本身的公平性。
- [Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1) · 建议纳入，待审核 · `p-3f85173155408b67cbb3`
  该研究基于HCUP数据开发逻辑回归、随机森林、XGBoost和KNN模型，预测CKD患者90天可预防入院，并按Black与white人群分层比较AuROC、AuPRC及假阴性率，报告了模型性能的种族差异。
- [Out-of-Hospital Cardiac Arrest Detection Using Smartwatches: The BECA-S1 Study](https://www.medrxiv.org/content/10.64898/2026.11.30.26369301v1) · 建议纳入，待审核 · `p-6100a3118dca79bfe809`
  该研究在智能手表PPG与加速度信号上训练循环神经网络检测模拟院外心脏骤停，并采用留一参与者交叉验证评估性能，同时分析性别与时段亚组差异；结果显示男性性别与较低模型性能独立相关，假报警率随时段变化。
- [Design and validation of a responsible artificial intelligence-based system for the referral of diabetic retinopathy patients.](https://pubmed.ncbi.nlm.nih.gov/41399713/) · 建议纳入，待审核 · `p-763e596269be25e1780a`
  提出RAIS-DR责任型AI糖尿病视网膜病变转诊系统，在1046例本地未见数据上与FDA批准的EyeArt对比，按患者和图像两种粒度评估可转诊DR与全因转诊，并报告人口学子群的Disparate Impact（0.984–1.031）与接近零的Equal Opportunity Difference。
- [The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment](https://europepmc.org/article/PPR/PPR1385781) · 待分析／证据不足 · `p-072907431d51b9388a88`
- [Speech Heterogeneity and Functional Connectivity in Individuals at Clinical High Risk of Psychosis.](https://pubmed.ncbi.nlm.nih.gov/43117736/) · 待分析／证据不足 · `p-97256bd34bbdbfbc7fa3`
- [Subjective wellbeing and mortality in adults from 25 high-income, middle-income, and low-income countries: a prospective cohort study.](https://pubmed.ncbi.nlm.nih.gov/43139054/) · 待分析／证据不足 · `p-a614a7862e1fe1074621`
- [Age moderates resting-state functional connectivity alterations in chronic low back pain](https://www.medrxiv.org/content/10.64898/2026.11.26.26369098v1) · 待分析／证据不足 · `p-fe0d60e55e16e2b3fbd0`
- [Machine Learning Models for Biological Age Estimation From Routine Blood Biomarkers: Systematic Review and Quality Assessment.](https://europepmc.org/article/MED/43123756) · 待分析／证据不足 · `p-11b8ddf0f7728bda9b34`
- [Clinical speech AI for schizophrenia: Diagnostic accuracy of speech- and language-based digital biomarkers in a PRISMA-DTA systematic review and meta-analysis.](https://pubmed.ncbi.nlm.nih.gov/42691873/) · 待分析／证据不足 · `p-2bc7791f7f1b57ae56c3`
- [Capturing clinical heterogeneity: Towards rigorous, transparent, and equitable clustering in real-world healthcare data.](https://europepmc.org/article/MED/43138269) · 待分析／证据不足 · `p-2c7085ff275de1ce8729`
- [Artificial intelligence and computational approaches involving PALB2 gene alterations: a scoping review of variant interpretation and clinical implications.](https://europepmc.org/article/MED/43117627) · 待分析／证据不足 · `p-abfabdd2347d9be47b04`
- [Clinicians' Ethical Considerations Regarding the Use of Prediction Models in Hand and Wrist Care: A Qualitative Study.](https://pubmed.ncbi.nlm.nih.gov/42700941/) · 待分析／证据不足 · `p-beba0c97bbcebb053fda`
- [Proficiency of artificial intelligence in addressing patient frequently asked questions on oral lichen planus.](https://pubmed.ncbi.nlm.nih.gov/42823233/) · 待分析／证据不足 · `p-c4204599e39182adfdaf`
- [Retinal image analysis for clinical translation: From deep learning to foundation models, generalization, and trustworthy deployment.](https://pubmed.ncbi.nlm.nih.gov/42785152/) · 待分析／证据不足 · `p-f2d121102aa350734d15`
- [AI in clinical diagnostics in dermatology: applications, validation, and real-world use cases.](https://pubmed.ncbi.nlm.nih.gov/42386041/) · 待分析／证据不足 · `p-1552776d1c218b2994e3`
- [Depression Measurement in Autistic Adults and Adults Who Did Not Meet Autism Criteria: Retrospective Psychometric Evaluation of the Patient Health Questionnaire-9 in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.11.24.26368910v1) · 待分析／证据不足 · `p-2ad957d26f5c7aee0ec6`
- [Effect of Varespladib in Patients with Neurotoxic Krait Envenoming: A Subgroup Analysis of the BRAVIO Trial](https://www.medrxiv.org/content/10.64898/2026.11.24.26368895v1) · 待分析／证据不足 · `p-3a76d346d8c0977b0c48`
- [Psychometric Evaluation of the GAD-7 in Adults Assessed for Autism and Participating in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.12.02.26368924v1) · 待分析／证据不足 · `p-5a6d2b554fa44439e0cc`
- [Automatic cerebral angiographic perfusion analysis](https://www.medrxiv.org/content/10.64898/2026.11.24.26368862v1) · 待分析／证据不足 · `p-aa3e702ee9c51dccac15`
- [Hard to Halt: Automation Bias in Agent-Driven Sequencing Prior Authorization Workflows](https://www.medrxiv.org/content/10.64898/2026.06.16.26355782v3) · 待分析／证据不足 · `p-f77aa0c0a5e75fcc163a`
- [Stakeholder perspectives on AI-assisted pain assessment in pediatrics: A qualitative study of shared needs and divergent priorities.](https://pubmed.ncbi.nlm.nih.gov/42595203/) · 待分析／证据不足 · `p-0c753989557e4ea72fd3`
- [Development and internal validation of a prognostic meta-model for overall survival after radical cystectomy for bladder cancer: An advance toward individualized postoperative risk stratification and clinical decision-making.](https://pubmed.ncbi.nlm.nih.gov/43131651/) · 待分析／证据不足 · `p-1c8e9394dd2219d89f6b`
- [Hypertension Care and Ischemic Stroke Risk: A Mismatch in Normal-Weight Adults](https://www.medrxiv.org/content/10.64898/2026.11.30.26369342v1) · 待分析／证据不足 · `p-26a12b90ccd12a503a47`
- [Zero-Dose in Pakistan: A Decadal Investigation of the Roots of Incomplete Immunization](https://www.medrxiv.org/content/10.64898/2026.11.27.26369124v1) · 待分析／证据不足 · `p-3c5774d0696d509cf033`
- [Task-Based Sampling of Patient Data for Rigorous Machine Learning/AI Performance Assessment.](https://pubmed.ncbi.nlm.nih.gov/41806049/) · 待分析／证据不足 · `p-ae6a209c2fd881ed161d`
- [Racial and ethnic variation in exposure to community violence in the year before birth across California from 2007-2018](https://www.medrxiv.org/content/10.64898/2026.11.30.26368785v1) · 待分析／证据不足 · `p-c30cc8423d6236c31e2d`
- [NeXus as a Community Standard for Data Interoperability in Experimental Materials Science](https://arxiv.org/abs/2612.02200) · 待分析／证据不足 · `p-d757fef5d8837bdf6716`
- [Predictive analytics and risk stratification models in internal medicine: from risk scores to real-time machine learning.](https://pubmed.ncbi.nlm.nih.gov/42386043/) · 待分析／证据不足 · `p-e909136d9d29afa62ecd`
- [Public Lung Cancer CT Datasets for Artificial Intelligence: Mapping Dataset Reuse and Fit-for-Claim Structural Appraisal.](https://europepmc.org/article/MED/43113965) · 待分析／证据不足 · `p-4e18d20f5ec1b9db8115`
- [Mixture-of-experts in medical foundation models: a scoping review.](https://europepmc.org/article/MED/43108600) · 待分析／证据不足 · `p-9be0a69bd4da6d066f12`
- [The lung as an autoimmune organ: From mucosal tolerance breach to AI-enabled interception.](https://pubmed.ncbi.nlm.nih.gov/42815746/) · 待分析／证据不足 · `p-f1c0e4fb7351dd621e43`
- [Artificial intelligence in metabolic and bariatric surgery: current applications and future direction from the ASMBS Emerging Technology and Procedures Committee.](https://pubmed.ncbi.nlm.nih.gov/42869677/) · 待分析／证据不足 · `p-f7f5819650688dabc3f5`
- [Tutorial: guidance on the use of large language models for medical research.](https://pubmed.ncbi.nlm.nih.gov/42498804/) · 待分析／证据不足 · `p-1beaf1891b7a6ca1fd20`
- [Collaborative artificial intelligence for the diagnosis and management of acute ischemic stroke.](https://pubmed.ncbi.nlm.nih.gov/41457873/) · 待分析／证据不足 · `p-46b5b1acae12c613deab`
- [Ethical Risks and Governance Directions of Conversational Artificial Intelligence in Nursing Triage and Patient Education: Shared Foundations and Contextual Differences.](https://pubmed.ncbi.nlm.nih.gov/42535866/) · 待分析／证据不足 · `p-75f3877c99ce552a4912`
- [The Hardest Skill in AI Medicine May Be Knowing When Not to Intervene.](https://pubmed.ncbi.nlm.nih.gov/43113993/) · 待分析／证据不足 · `p-8e25b66e697b20a265c4`
- [Risk Factors and Predictive Models for Gastrostomy Tube Placement After Stroke: A Systematic Review and Meta-Analysis.](https://pubmed.ncbi.nlm.nih.gov/43098281/) · 待分析／证据不足 · `p-0dc76e417e5f7acfc0e8`
- [Baseline Adjustment in Pharmacogenomic Change-from-Baseline Analyses: A Literature Review, Causal Framework, and Estimand-Based Perspective](https://www.medrxiv.org/content/10.64898/2026.11.23.26368790v1) · 待分析／证据不足 · `p-2300e36c1c817e067ffa`
- [The hidden injuries of work: Institutional invisibility, precarity, and the recognition of occupational harm. A scoping review.](https://pubmed.ncbi.nlm.nih.gov/42892086/) · 待分析／证据不足 · `p-d74a3c1d9b0a604887ba`
- [High-Stakes Assessment in Anesthesiology: The Design, Evidence, and Governance of American Board of Anesthesiology Certification.](https://pubmed.ncbi.nlm.nih.gov/42896933/) · 待分析／证据不足 · `p-970b5793c869a58c3bff`
- [Artificial Intelligence in Pharmacovigilance: Guiding Principles from the CIOMS Working Group XIV.](https://pubmed.ncbi.nlm.nih.gov/42645766/) · 待分析／证据不足 · `p-b2a3cad42cdfb649d6d7`
- [Microbial biomarkers of tuberculosis infection and disease in blood: a systematic review and meta-analysis](https://www.medrxiv.org/content/10.64898/2026.03.09.26347934v2) · 待分析／证据不足 · `p-3aadda1c2de33982e799`
- [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446) · 待分析／证据不足 · `p-68c5abdf7119f5f4bcd2`
- [Costs and Quality of Care: Disparities in Heart Failure Diagnosis and Care.](https://pubmed.ncbi.nlm.nih.gov/42991853/) · 待分析／证据不足 · `p-bd81de5dae01f79664c9`

## In-processing Mitigation

- [Beyond Accuracy: Machine Learning Models for Predicting the Presence of Permanent Molar Caries in U.S. Children and Adolescents With Fairness Consideration.](https://pubmed.ncbi.nlm.nih.gov/42908670/) · 建议纳入，待审核 · `p-5a78499ce24f7fe48dfb`
  基于NHANES 2011-2016数据，构建logistic回归、随机森林与XGBoost模型预测美国儿童及青少年恒磨牙龋齿，并按种族/族裔比较TPR与FPR的组间差距；采用指数梯度下降的均衡赔率约束进行在训练过程缓解，报告了缓解后差异缩小及模型性能权衡。
- [Conformal uncertainty quantification to evaluate predictive fairness of foundation AI model for skin lesion classes across patient demographics.](https://pubmed.ncbi.nlm.nih.gov/41458068/) · 建议纳入，待审核 · `p-6b95c07b99b01631aede`
  该研究用保形分析（conformal analysis）量化ViT基础模型（Google DermFoundation）在皮肤病变分类中对性别、年龄、族裔群体的预测不确定性，论证可将总体覆盖率保证与个体不确定性分数用作公平性评估指标，并对比训练期动态F1采样（类别不平衡缓解）对不确定性量化的影响。
- [Normative Anatomical Modelling for Fair Glaucoma Diagnosis in Vision-Language Models](https://arxiv.org/abs/2612.05130) · 建议纳入，待审核 · `p-71ab3a3377982c7f2da2`
  该研究将青光眼诊断中的算法公平性问题重新表述为规范解剖建模：视盘大小在人群中系统性变化，若以单一群体平均规范训练视觉语言模型，大视盘中的生理性大杯常被误判为青光眼。作者提出Physio-MoE，从眼底图像推断视盘尺寸表型，并据此对冻结主干上的表型特异LoRA专家进行软门控，且推理时无需人口学标签。研究在三个队列、三种主干上，以AUC和人口学差异指标评估。
- [Instance level analysis of equitable learning via dissimilar variable grouping on healthcare datasets.](https://pubmed.ncbi.nlm.nih.gov/42804997/) · 待核验 · `p-80260e7e3ebed5e8270f`
  提出SHIELD框架：用条件互信息对变量分组以削弱可能编码敏感属性的相关性，结合组特定自编码器与SHAP进行实例级归因；在三个临床数据集上评估六项公平性指标，公平性平均改善17.09%，预测性能下降6.18%，体现实例级公平与可解释性的权衡。
- [FairEnc: A Fair vision-language model with fair vision and text encoders for glaucoma detection.](https://pubmed.ncbi.nlm.nih.gov/42735617/) · 建议纳入，待审核 · `p-8a2e3c69f02146c3f550`
  提出FairEnc，一种面向视觉-语言模型的公平预训练方法，用于青光眼检测。文本编码器借大模型生成改变敏感属性的合成临床描述，并以对比对齐学习人口统计不变表示；视觉编码器采用互信息正则化与多判别器对抗去偏的双层策略。在Harvard-FairVLMed上以DPD、DEOdds衡量差异，并在零样本与线性探针下评估，另在私有FairFundus上检验跨域跨模态泛化。
- [Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis](https://papers.miccai.org/miccai-2026/0352-Paper4867.html) · 建议纳入，待审核 · `p-c04d10cbe8d546d4a78b`
  提出 RESOLVE：面向重度抑郁症诊断的自监督多域脑连接组表征学习框架，融合相关性与相干性双图编码器、拓扑保持重建，并用最优传输对齐子群分布以学习人口学不变表征，在 REST-meta-MDD 上兼顾诊断性能与人口学偏差。
- [Covariate-Stratified Model for Cuffless Blood Pressure Estimation.](https://pubmed.ncbi.nlm.nih.gov/43123742/) · 建议纳入，待审核 · `p-facd73c0ce5076a25bcc`
  该研究针对无袖带血压估计中单一全局模型的系统性亚组误差，提出按高血压病史硬分层训练子群模型，并以性别作比较。实验显示分层模型在准确性和推理效率上优于全局模型，亚组误差与偏倚分析表明其缓解了组间预测差异，且仅用PPG即可保持性能。
- [Tutorial: guidance on the use of large language models for medical research.](https://pubmed.ncbi.nlm.nih.gov/42498804/) · 待分析／证据不足 · `p-1beaf1891b7a6ca1fd20`
- [Collaborative artificial intelligence for the diagnosis and management of acute ischemic stroke.](https://pubmed.ncbi.nlm.nih.gov/41457873/) · 待分析／证据不足 · `p-46b5b1acae12c613deab`
- [Ethical Governance of Open Data Across Biomedical Research, Healthcare, and Public Health: Privacy, Equity, Trust, and Controlled Access.](https://pubmed.ncbi.nlm.nih.gov/42752788/) · 待分析／证据不足 · `p-a41feb08ce1876f25ab2`

## Mitigation with Unverified Stage

- [Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit](https://europepmc.org/article/PPR/PPR1383506) · 建议纳入，待审核 · `p-847a116b4d481bdee963`
  该研究用24个合成成人神经创伤病例，在中性、低患者过错和高患者过错框架下审计5个开源LLM的手术建议，比较标准提示、显式去偏提示和指南锚定提示；分析21,600次输出，发现平均序数效应小但二元建议翻转呈方向性不对称，指南锚定可改善二元稳定性。

## Post-processing Mitigation

- [Speech Heterogeneity and Functional Connectivity in Individuals at Clinical High Risk of Psychosis.](https://pubmed.ncbi.nlm.nih.gov/43117736/) · 待分析／证据不足 · `p-97256bd34bbdbfbc7fa3`
- [Machine Learning Models for Biological Age Estimation From Routine Blood Biomarkers: Systematic Review and Quality Assessment.](https://europepmc.org/article/MED/43123756) · 待分析／证据不足 · `p-11b8ddf0f7728bda9b34`
- [AI in clinical diagnostics in dermatology: applications, validation, and real-world use cases.](https://pubmed.ncbi.nlm.nih.gov/42386041/) · 待分析／证据不足 · `p-1552776d1c218b2994e3`
- [Development and internal validation of a prognostic meta-model for overall survival after radical cystectomy for bladder cancer: An advance toward individualized postoperative risk stratification and clinical decision-making.](https://pubmed.ncbi.nlm.nih.gov/43131651/) · 待分析／证据不足 · `p-1c8e9394dd2219d89f6b`
- [Predictive analytics and risk stratification models in internal medicine: from risk scores to real-time machine learning.](https://pubmed.ncbi.nlm.nih.gov/42386043/) · 待分析／证据不足 · `p-e909136d9d29afa62ecd`
- [Precision medicine in SLE: where we are and where we are going.](https://europepmc.org/article/MED/43106362) · 待分析／证据不足 · `p-5bd1beb980a4e6bfb8e9`
- [Operationalizing low back pain phenotypes across health systems: a translational crosswalk between the Berliner Rückenstudie and UCSF REACH.](https://pubmed.ncbi.nlm.nih.gov/43135491/) · 待分析／证据不足 · `p-7a678ec647222b272857`
- [From beta thresholds to learned control: machine learning in adaptive deep brain stimulation.](https://pubmed.ncbi.nlm.nih.gov/42777426/) · 待分析／证据不足 · `p-cb14270d1dadaa6172f8`

## Pre-processing Mitigation

- [Speech Heterogeneity and Functional Connectivity in Individuals at Clinical High Risk of Psychosis.](https://pubmed.ncbi.nlm.nih.gov/43117736/) · 待分析／证据不足 · `p-97256bd34bbdbfbc7fa3`
- [Clinical speech AI for schizophrenia: Diagnostic accuracy of speech- and language-based digital biomarkers in a PRISMA-DTA systematic review and meta-analysis.](https://pubmed.ncbi.nlm.nih.gov/42691873/) · 待分析／证据不足 · `p-2bc7791f7f1b57ae56c3`
- [Retinal image analysis for clinical translation: From deep learning to foundation models, generalization, and trustworthy deployment.](https://pubmed.ncbi.nlm.nih.gov/42785152/) · 待分析／证据不足 · `p-f2d121102aa350734d15`
- [AI in clinical diagnostics in dermatology: applications, validation, and real-world use cases.](https://pubmed.ncbi.nlm.nih.gov/42386041/) · 待分析／证据不足 · `p-1552776d1c218b2994e3`
- [Artificial intelligence in metabolic and bariatric surgery: current applications and future direction from the ASMBS Emerging Technology and Procedures Committee.](https://pubmed.ncbi.nlm.nih.gov/42869677/) · 待分析／证据不足 · `p-f7f5819650688dabc3f5`
- [Ethical Risks and Governance Directions of Conversational Artificial Intelligence in Nursing Triage and Patient Education: Shared Foundations and Contextual Differences.](https://pubmed.ncbi.nlm.nih.gov/42535866/) · 待分析／证据不足 · `p-75f3877c99ce552a4912`
- [Large Language Models (LLMs) in Mental Health: Scoping Review of Clinical Promise, Human Factors, and Implementation Challenges.](https://europepmc.org/article/MED/43115015) · 待分析／证据不足 · `p-379849b771510994e115`
- [Ethical Governance of Open Data Across Biomedical Research, Healthcare, and Public Health: Privacy, Equity, Trust, and Controlled Access.](https://pubmed.ncbi.nlm.nih.gov/42752788/) · 待分析／证据不足 · `p-a41feb08ce1876f25ab2`
- [Baseline Adjustment in Pharmacogenomic Change-from-Baseline Analyses: A Literature Review, Causal Framework, and Estimand-Based Perspective](https://www.medrxiv.org/content/10.64898/2026.11.23.26368790v1) · 待分析／证据不足 · `p-2300e36c1c817e067ffa`
- [Operationalizing low back pain phenotypes across health systems: a translational crosswalk between the Berliner Rückenstudie and UCSF REACH.](https://pubmed.ncbi.nlm.nih.gov/43135491/) · 待分析／证据不足 · `p-7a678ec647222b272857`
- [The hidden injuries of work: Institutional invisibility, precarity, and the recognition of occupational harm. A scoping review.](https://pubmed.ncbi.nlm.nih.gov/42892086/) · 待分析／证据不足 · `p-d74a3c1d9b0a604887ba`
- [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446) · 待分析／证据不足 · `p-68c5abdf7119f5f4bcd2`
- [Associations between smart infusion pump-electronic health record interoperability and healthcare outcomes: A systematic review.](https://pubmed.ncbi.nlm.nih.gov/42486746/) · 待分析／证据不足 · `p-bcf31e4c81786347ebd9`
- [Costs and Quality of Care: Disparities in Heart Failure Diagnosis and Care.](https://pubmed.ncbi.nlm.nih.gov/42991853/) · 待分析／证据不足 · `p-bd81de5dae01f79664c9`
- [From beta thresholds to learned control: machine learning in adaptive deep brain stimulation.](https://pubmed.ncbi.nlm.nih.gov/42777426/) · 待分析／证据不足 · `p-cb14270d1dadaa6172f8`
- [Beyond the field of view: Radiomics and artificial intelligence for organ-specific and systemic disease prediction from localized medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42748665/) · 待分析／证据不足 · `p-d8b79700e8a09086f383`

## 待分类

- [Explainable and Trustworthy Machine Learning for Alzheimer’s Disease Detection: A Comprehensive Framework for Predictive Performance, Fairness, Robustness, and Computational Efficiency](https://europepmc.org/article/PPR/PPR1382064) · 机器建议排除，待抽查 · `p-57649cd21e6b85783039`
  该文提出阿尔茨海默病检测的机器学习框架，用F-score选取19个临床、人口学和行为特征，比较9种基分类器与4种集成模型，LightGBM准确率达95.68%，并用SHAP和LIME解释；摘要仅笼统列出公平性指标，未定义受保护群体或报告亚组公平性结果。
- [SBERT-InterpEVAL: A Semantic Evaluation Framework for Large Language Models in Fine-Grained Mental Health Topic Classification](https://arxiv.org/abs/2611.36170) · 机器建议排除，待抽查 · `p-039d5678aca738542e22`
  该摘要提出语义评估框架，将模型输出与主题标签映射到共享嵌入空间，以对RoBERTa（掩码）与Llama-2（因果）语言模型在心理健康细分主题分类上进行零样本等价比较，并对比通用与领域适配模型。结果显示领域适配的结论高度依赖评估策略。
- [Occlusion-aware Disparity Estimation via Depth Prior Embedded Cost Volume for Stereo Endoscopic Images](https://papers.miccai.org/miccai-2026/0721-Paper4567.html) · 机器建议排除，待抽查 · `p-0b739880269111f3d0bf`
  提出DEDENet，用于立体腹腔镜图像的视差估计：先用仿射变换深度图生成初始视差先验（CDE模块），再通过深度先验嵌入代价体（DPCV）以交叉注意力迭代融合相关体，提升遮挡区域匹配鲁棒性，并在SCARED数据集上取得优于多种先进方法的结果。
- [Evaluation of Outpatient Antibiotic Prescribing Patterns Using the 2023 WHO AWaRe Classification in a Tertiary Care Teaching Hospital in Sana'a, Yemen: A Cross-Sectional Study](https://www.medrxiv.org/content/10.64898/2026.12.02.26369545v1) · 机器建议排除，待抽查 · `p-4a53eb04831bd4d79ada`
  该研究为回顾性横断面处方审计，利用WHO/INRUD指标和2023版AWaRe分类评估也门一家三级医院门诊抗生素处方模式，并按儿科与非儿科进行亚组比较，发现儿童接受Watch组广谱抗生素的几率约为成人的三倍。研究不涉及任何AI/ML算法或算法公平性评估。
- [Model Capacity and the Limits of Reconstruction Metrics in ECG and sEMG Denoising](https://arxiv.org/abs/2611.37317) · 机器建议排除，待抽查 · `p-4dd753c9ff0c141a2f82`
  该研究在固定深度可分离卷积骨干与训练配方下，系统扫描ECG与sEMG去噪模型的参数量（392至15万余），结合条件扩散、噪声池与预算控制及七个临床队列的分层下游评估，考察重建指标能否预测下游效用，发现最优容量依赖任务与噪声条件。
- [Causal Machine Learning Analysis of Empirical Relative Biological Effectiveness for Mandible Osteoradionecrosis in Head and Neck Cancer Radiation Therapy.](https://pubmed.ncbi.nlm.nih.gov/42624220/) · 机器建议排除，待抽查 · `p-75364a5e7643e06ad56c`
  该研究采用倾向评分匹配与因果森林方法，比较质子治疗与VMAT在下颌骨放射性骨坏死中的剂量体积约束阈值，并推导经验相对生物效应值，属于因果推理与剂量学建模研究。
- [GUIDE: Guided Unbiased Image Diffusion for Endoscopy](https://arxiv.org/abs/2611.35317) · 机器建议排除，待抽查 · `p-b33734f3c09db11237e6`
  提出 GUIDE，一种面向内窥镜影像的类别与图像条件扩散数据增强框架：先用不确定性选出难样本，再生成多样合成图，以缓解类别不平衡与样本稀缺。在结直肠息肉结肠镜 RGB 数据与胃癌病灶体模视触觉数据上，用三种分类器在低数据条件下验证，准确率最高提升 9.8%，F1 提升 0.086，并优于仅用真实数据、非生成式增强与仅类别引导的合成增强。
- [Interpretable Probabilistic Medical Image Segmentation via Gaussian Process with Explicit Modelling of Annotation Bias and Variability](https://papers.miccai.org/miccai-2026/0506-Paper2379.html) · 机器建议排除，待抽查 · `p-b856d6298dcd05b4e49b`
  提出基于随机变分高斯过程的logit空间概率分割框架，将预测分解为图像相关的参考logit分布与由偏倚和方差参数化的标注者特定扰动，从而显式建模多标注者之间的系统偏倚与变异，并在多标注者医学图像数据集上评估不确定性校准与分割精度。
- [Adaptive Sequence Modeling for Progressive Emergency Medical Service Protocol Prediction Under Streaming Information](https://arxiv.org/abs/2611.38357) · 机器建议排除，待抽查 · `p-db2b4c6d5198dd2d356a`
  本文提出面向急诊医疗服务（EMS）的分阶段协议预测框架：PCFL 将协议排序划分为六个累积工作流阶段，STEP 通过交叉拟合对数池化与时序特征聚合融合各阶段及模态预测，SEP 用于与 LLM 在相同阶段可见性下对比，DPCS 依据验证召回与派遣条件准确率给出置信分层。在 2024 NEMSIS 82 个协议上刻画了随信息累积的准确率提升。
- [Open World MRI Reconstruction with Bias-Calibrated Adaptation](https://papers.miccai.org/miccai-2026/0732-Paper0763.html) · 机器建议排除，待抽查 · `p-ff2ba0ff3c3d599f9ad7`
  提出 BiasRecon，一个面向开放世界 MRI 重建的“偏差校准”自适应框架：通过频率引导的先验校准、基于分数的去噪和 SURE 自适应正则交替优化，仅需少于100个可调参数，在四个数据集上取得最优重建性能。
- [Multivariate Time Series Causal Foundation Model with In-Context Learning](https://arxiv.org/abs/2612.05159) · 机器建议排除，待抽查 · `p-083b3fa60de84ec2ade0`
  提出 MTS-CFM，一种多变量时间序列因果基础模型：基于个体历史、相关轨迹上下文集与治疗计划，一次前向传播预测整个多步时程内所有变量（结局与协变量），无需微调；仅在带显式治疗分配的时间结构因果模型先验生成的合成轨迹上训练。在干预结局预测上与领域训练基线及因果 PFN 相当，协变量预测更准。
- [ReLiF-3D: Prior-Guided Semi-supervised 3D MRI Segmentation via Robust Bias-Consistent Paired Views](https://papers.miccai.org/miccai-2026/0875-Paper1855.html) · 机器建议排除，待抽查 · `p-1b9a623e479d24c96727`
  ReLiF-3D 提出一种基础模型引导的半监督 3D MRI 分割框架：冻结 SAM-Med3D 作为空间先验，训练轻量 3D U-Net，并用平滑正交偏置场（SOBF）成对视图生成器模拟扫描仪强度不均匀，配合置信度门控体素共正则化和病灶感知表示对齐。在 BraTS 与左心房数据集上，1-5 例标注下重叠度与边界指标均有提升。
- [Risk factors and coronary events: attenuation of the association in secondary prevention.](https://pubmed.ncbi.nlm.nih.gov/42556799/) · 机器建议排除，待抽查 · `p-26b57400c278a2969e6d`
  基于英格兰CPRD关联电子健康记录，比较327万无心血管病成人与5.7万冠心病幸存者中15个危险因素与首发/再发冠心病事件的关联，发现幸存者中危险性关联普遍衰减，呈指数事件偏倚特征；初级预防10年风险评分对首发事件AUC约0.84，对再发事件仅约0.55。
- [Spectral Harmonic Routing: A MechanisticInterpretability Framework for Tracing AcousticBiomarkers in Vision Transformers](https://europepmc.org/article/PPR/PPR1382346) · 机器建议排除，待抽查 · `p-2f03ca623865ce225d54`
  提出 Spectral Harmonic Routing（SHR）机制可解释性框架，追踪 Vision Transformer 在声学频谱图中的内部激活通路，构建 ACFG，并通过因果消融与 faithfulness 基准揭示“谐波电路”瓶颈，以提升语音病理诊断的可审计性。
- [LeGend: Lesion-Guided Longitudinal CXR Generation via Gaussian-Biased Causal Attention](https://papers.miccai.org/miccai-2026/0580-Paper3214.html) · 机器建议排除，待抽查 · `p-65cbe518156016b7407b`
  该文提出LeGend，一种用于纵向胸部X光生成的病灶引导框架。作者识别出自回归生成中关注角落/边缘的注意力偏差，并用离线视觉语言模型预测的稀疏病灶坐标构造病灶条件二维高斯先验，注入因果自注意力logits，从而在不改动骨干结构的情况下软性引导解码。实验显示病灶相关注意力、图像保真度与分类器评估的疾病一致性均有提升。
- [Genomic Literacy as a Core Competency for Cancer Education in Precision Oncology.](https://europepmc.org/article/MED/43130683) · 机器建议排除，待抽查 · `p-6b58bbc85dafa35158e3`
  本文提出将基因组素养作为精准肿瘤学癌症教育的核心能力，主张培养区分预后与预测信息、评估证据强度与不确定性、解读临床可操作性并将分子发现与患者目标相连接的能力，并建议通过病例学习、决策辅助、分子肿瘤委员会和床旁决策支持等方式实施，同时将评估扩展到沟通表现、知情选择与公平性等维度。
- [Algorithms for Prospectively Identifying Pregnancies and Their Outcomes in a US Insurance Claims Database](https://www.medrxiv.org/content/10.64898/2026.11.27.26369146v1) · 机器建议排除，待抽查 · `p-b1bf79b078ae5b8fddc5`
  研究在商业保险索赔数据中开发前瞻性妊娠识别算法，比较其与回顾性算法的一致性，并描述失访妊娠与有结局妊娠的差异及失访内部异质性。
- [Welfare regimes and the adoption of artificial intelligence in healthcare.](https://pubmed.ncbi.nlm.nih.gov/42913288/) · 机器建议排除，待抽查 · `p-61c1f1b3bba5de15a2a7`
  概念性理论文章，以福利制度类型分析AI医疗采用的监管与分配差异，未针对具体疾病或临床任务，也未评估算法、亚组指标或实证公平性。
- [Big data in healthcare and medicine revisited design and managerial challenges in the age of artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/41659839/) · 机器建议排除，待抽查 · `p-958deb45af790eca8d77`
  该文回顾十年前提出的医疗大数据框架，梳理从Hadoop架构到云计算、GPU加速AI（含大语言模型与智能体AI）的转变，并讨论生物样本库、AlphaFold、FDA获批AI医疗器械增长等进展，提出将4Vs扩展为含可解释性、公平性与可持续性的新框架，并给出面向机构、开发者与政策方的建议。
- [Rewarding the Heroes: Hierarchical Gradient-Based Shapley for Fair Federated Valuation](https://arxiv.org/abs/2611.40268) · 机器建议排除，待抽查 · `p-b21aab0d3f4db7f967bc`
  提出分层梯度Shapley（HGS-Shapley）框架，用于联邦学习中参与者贡献估值：通过Johnson-Lindenstrauss投影、梯度聚类与分层置换采样降低复杂度，并用幅度感知Gated Softmax在簇内再分配预算，以识别搭便车者、标签翻转攻击者与后门。在CIFAR-10、FEMNIST、CheXpert、StackOverflow四个基准上接近蒙特卡洛精确解的保真度并显著降低计算成本。
- [Addressing free rider issues in academic authorship in medical education.](https://pubmed.ncbi.nlm.nih.gov/41834706/) · 机器建议排除，待抽查 · `p-f55d2cc2a2828d448ed2`
  本文为医学教育领域的评论文章，讨论学术论文署名中的“搭便车”现象，归纳强制、互惠、感恩、购买与特权五类挂名作者形式，并提出通过署名政策、CRediT贡献追踪、伦理培训与贡献验证技术来维护署名诚信。
- [MDCU MedUMORE: a national digital platform for equitable and lifelong medical education in Thailand and beyond.](https://pubmed.ncbi.nlm.nih.gov/42391026/) · 机器建议排除，待抽查 · `p-2d2d6bbc9e03b6a02cb1`
  摘要介绍泰国国家级数字医学教育平台MDCU MedUMORE的建设与运营：整合视频讲座、互动模块、模拟学习等资源，覆盖全国并延伸至邻国，报告注册用户数、视频观看量与学习者满意度、知识提升等成效。平台配有AI辅助搜索与内容推荐，未来计划扩展AI个性化与多语言协作。
- [MedFrame-R1: Reliable Reinforcement Learning Framework for a Baseline Medical MLLM with Multimodal Reasoning](https://arxiv.org/abs/2611.36732) · 机器建议排除，待抽查 · `p-3c82d7916c3b332e0ab0`
  提出 MedFrame-R1 开源框架，用于提升医学多模态大模型强化学习流程的可靠性与可复现性，包含基于评判决策的动态采样、嵌入门控与长度奖励、监督式思维链冷启动以及评测协议，并在17个医学基准上比较4B与8B/9B变体。
- [Subtype-Specific Genetic Liability to Congenital Heart Disease and Late Atrial Fibrillation: A Cross-Cohort Mendelian Randomization Study with Quantification of Same-Cohort Bias](https://www.medrxiv.org/content/10.64898/2026.11.25.26369016v1) · 机器建议排除，待抽查 · `p-580938d8b401d440882c`
  该研究利用跨队列孟德尔随机化，评估四种先天性心脏病亚型遗传易感性与晚年房颤的关联，并量化同队列偏倚；报告BAV和LVOTO/CoA与房颤odds小幅升高相关。
- [The re-Humanization Gap: Ambient Artificial Intelligence Scribes, Nursing Documentation, and the Future of Relational Care.](https://europepmc.org/article/MED/43136157) · 机器建议排除，待抽查 · `p-59694edb320a60e3753c`
  这是一篇护理学立场文章，结合概念分析与叙事性文献综述，讨论环境式AI记录助手减轻护理文书负担后，是否真正改善关系性照护；文章提出“再人化鸿沟”概念、社会生态框架、六项研究优先级及分角色实践议程。
- [Med3D-R1: Mitigating Narrative Bias and Enhancing Reasoning Consistency in 3D Medical Vision-Language Models](https://papers.miccai.org/miccai-2026/0627-Paper0550.html) · 机器建议排除，待抽查 · `p-66b4e409684208eb53a6`
  提出Med3D-R1统一框架，面向3D CT异常诊断，通过异常重加权、残差对齐和带一致性奖励的强化学习，缓解标准化报告中的叙述位置偏置并提升推理一致性；在CT-RATE与RAD-ChestCT基准上报告最优性能。
- [Adversarial Vulnerability of Relational Reasoning in LVLMs](https://arxiv.org/abs/2611.40527) · 机器建议排除，待抽查 · `p-824200a26c2f062ee9b9`
  该文研究大型视觉语言模型在对抗图像扰动下，关系推理与物体识别两类能力的脆弱性差异。作者评测六个LVLM及对抗微调模型，在四个VQA基准上比较两类任务精度损失，提出比值与差值两个诊断指标，并通过配对图像评估和高斯噪声对照验证差异的特异性；文中仅一句提及医学LVLM也存在类似关系性差距。
- [Deterministic Photometric Harmonization and High-Frequency Gradient Preservation in Biomedical Radiography](https://europepmc.org/article/PPR/PPR1382078) · 机器建议排除，待抽查 · `p-86256905676035b98ad1`
  提出确定性光度协调（DPH）信号处理流程，包含VOI LUT归一化、光度反转、百分位裁剪与傅里叶域边缘轮廓完整性分析，在特征提取前标准化放射影像的强度与空间频率分布；采用留一数据集外部部署验证显示其在跨机构分布偏移下比未约束基线更稳定，且具线性复杂度。
- [Prior-Anchored Debiasing for Long-Tailed Multi-Organ Pathology Report Generation](https://papers.miccai.org/miccai-2026/0809-Paper2990.html) · 机器建议排除，待抽查 · `p-8a011ff9e5a9c0f95dd2`
  面向多器官病理全切片图像的报告生成提出 PriOrGen 框架，识别视觉表征偏置与文本解码偏置两类长尾偏置，用信息瓶颈与可学习锚表示抑制头类冗余，并构建器官特定元报告锚库检索文本先验引导解码器；在多器官病理数据集上提升头类与尾类器官的报告生成性能。
- [Data-Driven Tooth Selection Enhances Partial-Mouth Periodontal Screening.](https://pubmed.ncbi.nlm.nih.gov/41947526/) · 机器建议排除，待抽查 · `p-96682872374cfa5c2a7f`
  该研究基于NHANES 2009-2014数据，用XGBoost和LightGBM结合SHAP值排序28颗牙的重要性，构建可解释的数据驱动部分口牙周检查(PMPE)方案，并与CPI及改良Ramfjord方案基准比较，以QWK诊断一致性和患病率估计膨胀因子(IF)评估。还试算了按年龄和性别定制的牙位方案，发现统一方案在各层更稳健。
- [The American College of Rheumatology Updated Recommended Methods for Development of Disease Classification and Response Criteria.](https://pubmed.ncbi.nlm.nih.gov/42148886/) · 机器建议排除，待抽查 · `p-aa464393f3f0b1582dbe`
  该文为美国风湿病学会（ACR）关于风湿病疾病分类标准与应答标准开发方法学的更新指导文件，提出原则、方法路径、示例及供研究者与评审使用的核查清单，并已获ACR相关委员会批准。
- [Korea's National Cancer Control in Transition: Toward Equity, Continuity, and Data-Driven Innovation.](https://europepmc.org/article/MED/43133145) · 机器建议排除，待抽查 · `p-c7f00b9fc0c04051640f`
  本文回顾韩国国家癌症控制规划（NCCP）从1996年至今的演进，评估第4期规划（2021-2025）在癌症监测与数据基础设施、筛查、生存者照护和区域癌症诊疗方面的成果，并介绍2026-2030年第5期规划的四大战略领域。文章指出老龄化、区域可及性差异及多模态癌症数据需求等挑战，提出公平、连续、以患者为中心和数据驱动的政策方向。
- [Efficacy and safety of microsurgical clipping versus endovascular coiling for ruptured intracranial anterior circulation aneurysms with total bleeding volume stratification.](https://europepmc.org/article/MED/43125965) · 机器建议排除，待抽查 · `p-e2498b50631add58aeaa`
  该回顾性队列研究比较夹闭术与介入栓塞术治疗破裂的前循环动脉瘤（727例，倾向评分匹配后260例），按总出血量分层，并用深度学习算法量化出血量；主要结局为12个月不良预后，次要结局包括再出血、脑积水和迟发性脑缺血。
- [Left ventricular systolic dysfunction in long-term aficamten therapy for obstructive HCM is rare, transient, and well-tolerated](https://www.medrxiv.org/content/10.64898/2026.11.23.26360829v1) · 机器建议排除，待抽查 · `p-e966a1624fa08c876785`
  报告FOREST-HCM研究中aficamten治疗梗阻性肥厚型心肌病时左室收缩功能障碍（LVSD）的发生率、严重程度与转归，基于系列超声心动图监测与剂量调整，结果显示LVSD少见、轻微且可逆。
- [EMULATE: an evidence-grounded, human-in-the-loop tool for designing, auditing, and executing target trial emulation protocols](https://europepmc.org/article/PPR/PPR1382931) · 机器建议排除，待抽查 · `p-f2c194e9b5b39aa6b686`
  EMULATE 是一个本地运行、人在回路的目标试验模拟（TTE）方案设计工具：LLM 代理依据文献知识图谱为每个方案决策提出选项，工具按 19 条偏倚规则、数据可行性规则与 TARGET 清单审计方案，并编译为可在本地 EHR 数据上执行的聚合分析。作者以 GLP-1 受体激动剂与肥胖成人癌症的再分析为例，在多站点 EHR 网络执行验证，并测试了审计与选项可辩护性。
- [Can a Large Language Model Replace Human Reviewers in Grading Online Patient Education? A Validation Study Using GI Procedure Webpages](https://www.medrxiv.org/content/10.64898/2026.11.27.26369159v1) · 机器建议排除，待抽查 · `p-ffef5492626b3713765c`
  该验证研究以213个胃肠道操作患者教育网页为样本，检验大语言模型（Claude Opus 5.5）能否替代人工评审者，按DISCERN与CDC CCI量表评分。研究报告了与人类评分者之间的Spearman相关、ICC、Bland-Altman一致性、重测信度及线性校准后误差下降，结论是模型自一致性高、与各评审者的一致性不低于评审者之间的一致性，但绝对分数需校准，纯文本CCI未能复现人工评级。
- [Feasibility, Acceptability, and Safety of a Drug-Free Nasal Spray in Frontline Healthcare Workers During Respiratory Virus Season: A Randomized Pilot Study](https://www.medrxiv.org/content/10.64898/2026.11.30.26369303v1) · 机器建议排除，待抽查 · `p-01a0c9d290a8515416e5`
  一项单中心随机开放标签试点研究，评估无药物鼻腔喷雾（Profi）在127名一线医护人员中连续8周每日两次使用的可行性、可接受性与安全性，并探索性分析暴露后呼吸道症状发生率。
- [Adherence of the Mediterranean diet and risk of breast cancer: a genome-wide association and Mendelian randomisation study](https://www.medrxiv.org/content/10.64898/2026.11.28.26367543v1) · 机器建议排除，待抽查 · `p-04df4304eccb3db7825a`
  该研究利用英国生物样本库开展全基因组关联分析，构建地中海饮食依从性的遗传工具变量，并通过观察性PheWAS及单样本、双样本孟德尔随机化分析，探讨地中海饮食依从性与乳腺癌风险的潜在因果关系。
- [Causal mediation analysis of contact with COVID-19 patients and burnout syndrome in physiotherapists in Japan: secondary analysis of a multicentre observational study.](https://pubmed.ncbi.nlm.nih.gov/42496126/) · 机器建议排除，待抽查 · `p-0567b2c4403d4c3e05fb`
  该研究为日本物理治疗师新冠护理全国多中心调查的二次分析，用反事实中介分析（BCa自助法）检验直接接触新冠患者与职业倦怠之间是否通过「想辞职/休息」这一压力相关行为中介传导，并考察组织资源（被认可/尊重、双人护理报销）对该通路的调节。倦怠患病率19.4%，间接效应小但显著，直接与总效应不显著。
- [Genetic diversity of Multiple Sclerosis patients in the French national OFSEP-HD cohort](https://www.medrxiv.org/content/10.1101/2025.04.28.25326562v5) · 机器建议排除，待抽查 · `p-0facbe9c21ef7b8aebfd`
  法国OFSEP-HD多发性硬化症登记队列（2542份基因样本）的遗传多样性描述：基于PMRA芯片及插补数据，用PCA聚类识别七个祖先聚类，分析遗传祖先与自我报告来源的不一致、HLA单倍型、多基因风险评分及纬度分布，并生成符合GDPR的合成数据集。
- [Cultivating "Everyone as a Caregiver": the five-education flower model for narrative medicine in general education.](https://europepmc.org/article/MED/43120310) · 机器建议排除，待抽查 · `p-1522c791ce29178823c2`
  该研究构建融合“五育并举-花朵模型”的叙事医学通识课程，对283名一年级本科生开展前后测比较，以绘画描述评分、反思性写作质性分析与AI辅助量化评估课程在叙事能力与跨文化生命伦理意识上的效果。
- [Below-Detection-Limit Reporting and the Association of Plasma %p-tau217 With Kidney Function: A PET-Anchored ADNI4 Analysis](https://europepmc.org/article/PPR/PPR1381132) · 机器建议排除，待抽查 · `p-1b4569465e9ab3538bcc`
  基于ADNI4 731份血浆样本，评估p-tau217低于检测限时固定替代值（0.65 pg/mL）对%e p-tau217肾脏相关斜率的影响，并用Tobit模型与五折交叉验证比较浓度与比值对PET淀粉样蛋白阳性的分类性能。
- [Five-year risk of cardiovascular events in women with history of pregnancy complicated by fetal growth restriction.](https://europepmc.org/article/MED/43050674) · 机器建议排除，待抽查 · `p-1de4b4c47fd32c7cf15f`
  该研究基于TriNetX联邦电子病历网络，回顾性分析首次妊娠合并胎儿生长受限（FGR）女性在产后5年内发生心血管复合结局（心衰、急性心梗、缺血性卒中）的风险，采用倾向性评分匹配与Cox回归，发现FGR与风险升高相关。
- [Toward a national framework for AI literacy in healthcare: multi-stakeholder insights, maturity-model gaps, and a proposed readiness survey.](https://europepmc.org/article/MED/43138643) · 机器建议排除，待抽查 · `p-22bcd847649bcc7af3a7`
  该文为视角性文章，提出国家层面的医疗AI素养路线图，并设计可扩展的基线调查，基于网络研讨会、全国会议、工作坊与文献综述的多阶段共识过程，指出现有AI成熟度模型缺乏角色化能力与实施指导。
- [Machine learning approaches to identify rare fungal and tuberculous infections in hospitalized patients.](https://pubmed.ncbi.nlm.nih.gov/42691871/) · 机器建议排除，待抽查 · `p-31f7a8da71eab1371bf0`
  该研究基于Mayo Clinic的EHR数据开发机器学习临床决策支持系统，用于早期识别六种罕见感染；模型使用HistGradientBoosting和SMOTE，并报告总体AUC为0.947。摘要未涉及算法公平性分析。
- [Cross–Bicipital Groove Double-Row Subscapularis Repair Is Associated With a Lower Incidence of Popeye Deformity After Arthroscopic Tenotomy of the Long Head of the Biceps Tendon](https://europepmc.org/article/PPR/PPR1382236) · 机器建议排除，待抽查 · `p-53bb81063715b824a2cb`
  回顾性队列研究评估肱二头肌长头腱切断术后Popeye畸形与影像学肌肉宽度比及肩胛下肌修复的关系，未涉及人工智能或算法公平性。
- [Artificial intelligence-assisted pharmacoepidemiology in pregnancy: a privacy-preserving workflow for bias control in a national primary-care database](https://europepmc.org/article/PPR/PPR1385030) · 机器建议排除，待抽查 · `p-5cad673395593a7e65c7`
  在ADVANCE项目中，研究者提出问题与分析计划，由AI编码代理编写并在本地执行代码，再以Python与Stata双语言实现进行一致性校验。基于THIN Italy妊娠相关记录，围绕19个ATC类别建立统一的妊娠早期暴露窗口与复合结局设计，经5版迭代修正11处缺陷，使可分析人群扩大且漏报率下降。其“bias”指流行病学偏倚，而非算法公平性。
- [Con-sequins 2026: From mission to momentum.](https://pubmed.ncbi.nlm.nih.gov/42751391/) · 机器建议排除，待抽查 · `p-69102af23c0192b90767`
  这是SEQUINS第二届年会（CON-Sequins '26）的会议纪要，汇总了神经病学健康公平领域的会议日程、报告主题、人才培养与传播工作、参会指标及未来优先事项。人工智能仅作为会议主题之一被列举，文中没有针对任何具体算法开展公平性评估、测量或缓解方法研究。
- [Relationship of Colchicine Treatment, C-Reactive Protein, and Recurrence After Stroke: A Secondary Analysis of the CONVINCE Randomized Trial.](https://pubmed.ncbi.nlm.nih.gov/43138537/) · 机器建议排除，待抽查 · `p-6d3fa36044a9958f375c`
  该文为 CONVINCE 随机试验的预设观察性二次分析，评估在接受秋水仙碱治疗的近期非重症卒中/TIA 患者中，28 天 C 反应蛋白（CRP）抑制程度与卒中复发及主要心脑血管事件（MACCE）的关系，使用多变量 Cox 回归并按 CRP 分组比较事件率。
- [Multicentre electrophysiology reveals the limits of auditory prediction responses as biomarkers of chronic tinnitus](https://europepmc.org/article/PPR/PPR1380365) · 机器建议排除，待抽查 · `p-7083d5a0c90cb677f55d`
  研究在六个中心用EEG局部-全局范式比较440名慢性耳鸣者与对照的听觉预期加工，发现多数组间差异在调整人口学与听力学因素后减弱，分类AUC仅0.624–0.689且留出验证未复现。
- [Causal Machine Learning for Comparative Effectiveness of GLP-1 RA versus SGLT2i in Heart Failure Using Real-World EHR Data](https://www.medrxiv.org/content/10.64898/2026.04.06.26350259v2) · 机器建议排除，待抽查 · `p-74686f43ca9a2920fe6e`
  该研究利用某医院电子健康记录，采用双稳健因果机器学习框架，比较心力衰竭患者启用GLP-1受体激动剂与SGLT2抑制剂的疗效，估计1年全因死亡或心衰住院复合结局的人群平均效应，并做异质性/亚组分析（利尿剂使用、BMI、eGFR）。未涉及任何算法公平性、人群差异或偏倚机制分析。
- [Breaking Teacher’s Mean Regression Bias: Boundary-Aware Contrastive Distillation for Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/0128-Paper6393.html) · 机器建议排除，待抽查 · `p-75cc99cb6ada1e0686a3`
  针对内窥镜图像超分辨率中的均值回归问题，提出边界感知对比蒸馏框架：以极端退化样本作为下界排斥模糊伪影，以基于梯度的教师优化输入作为安全上界提取高频先验，从而在知识蒸馏压缩场景下恢复临床细节。
- [Differences in the motor profiles of children and adolescents with ADHD in a clinically referred outpatient sample.](https://pubmed.ncbi.nlm.nih.gov/42484878/) · 机器建议排除，待抽查 · `p-7b5ab905fce6ba7299e2`
  该研究分析临床转诊的ADHD儿童与青少年中不同临床亚型与运动缺陷的关系，并比较性别差异。属于临床观察性研究，未涉及人工智能或算法公平性。
- [Deep learning to overcome human error and bias in electrode position extraction in tDCS-fMRI studies.](https://pubmed.ncbi.nlm.nih.gov/43117606/) · 机器建议排除，待抽查 · `p-844c33bbb17692276175`
  提出3D U-Net从PETRA MRI自动提取tDCS电极坐标，在54例专家分割及4234幅多中心图像上比较五种U-Net变体，并对比自动、半自动与手动提取相对专家金标准的一致性；无门控U-Net的电极坐标有效产出更高。
- [Operative timing predicts postoperative complications after staged reverse total shoulder arthroplasty.](https://pubmed.ncbi.nlm.nih.gov/42248343/) · 机器建议排除，待抽查 · `p-89f9c9d572492abd1497`
  该研究回顾性分析Premier医疗数据库中2016至2020年接受分期双侧反式全肩关节置换术的患者，采用倾向评分匹配及多变量模型，评估两次手术间隔时间与90天手术并发症的关联，并用Metropolis-Hastings算法估计风险转折点（约390天）。
- [Community and stakeholder perspectives on the socioecological factors shaping cholera prevention and control in Zambia: A qualitative study](https://www.medrxiv.org/content/10.64898/2026.12.01.26369361v1) · 机器建议排除，待抽查 · `p-8ab2dd7c509138ddd00a`
  该研究为赞比亚霍乱防控的定性描述性研究，通过焦点小组、深度访谈和关键知情人访谈（56名参与者），基于社会生态框架进行反思性主题分析，探讨社区与利益相关者对霍乱传播、预防和就医行为的认知，以及污名、费用与可及性等公平相关障碍。
- [Plausibly Causal Plasma Proteins in Psychiatric Disorders: A Proteogenomic Appraisal](https://www.medrxiv.org/content/10.64898/2026.07.10.26357744v2) · 机器建议排除，待抽查 · `p-a69100e96ac4063ef781`
  该蛋白基因组学研究结合孟德尔随机化与共定位分析，在UK Biobank 52,615人中评估2,923种血浆蛋白与抑郁、焦虑、双相障碍和精神病性障碍的关联，将1,685个蛋白关联缩减至7个具可信因果证据的蛋白，以CD40最为突出。
- [Care delivery among patients with early-onset versus average-onset cholangiocarcinoma: a nationwide retrospective analysis.](https://pubmed.ncbi.nlm.nih.gov/42787855/) · 机器建议排除，待抽查 · `p-a98a5dce62f4c64586b0`
  该研究利用全国性理赔数据库回顾性比较早发型与平均发病年龄胆管癌患者的诊疗轨迹，发现早发型患者诊断时间更长、≥30天诊断延迟的几率更高，并报告少数族裔与公共保险人群在治疗接受上的差异。
- [Baseline Prognosis and Treatment Benefit From First-Line Immunotherapy Strategies: Target Trial Emulations Across Advanced Solid Tumors](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1) · 机器建议排除，待抽查 · `p-aa1497b8fb9028ca713e`
  利用Flatiron Health电子病历数据，对8,688例晚期实体瘤一线治疗患者开展目标试验模拟，用机器学习模型预测6个月生存作为基线预后，并通过重叠加权伪观测回归检验2年限制平均生存时间（RMST）的疗效差异是否随预测生存变化。结果显示头颈鳞癌和尿路上皮癌中预后较差者从含化疗方案获益更多，而dMMR/MSI-H结直肠癌和BRAF突变黑色素瘤中免疫治疗在各预后层均获益。
- [Geographic disparities and health inequality evolution in the disease burden of tracheal, bronchus, and lung cancer in Asia: a 33-year longitudinal analysis and future projections.](https://pubmed.ncbi.nlm.nih.gov/41630487/) · 机器建议排除，待抽查 · `p-b2f375465411cf1aac7b`
  该研究基于GBD 2023数据分析1990–2023年亚洲气管、支气管和肺癌负担，采用joinpoint回归、年龄-时期-队列分析、Das Gupta分解、DEA、SII/CI及BAPC预测，报告地区、性别和年龄差异及低HDI地区集中趋势。
- [Building sustainable primary healthcare systems: Lessons from Brazil and China.](https://pubmed.ncbi.nlm.nih.gov/42438604/) · 机器建议排除，待抽查 · `p-b834159181bd142c3b0d`
  该文为评论性文章，比较巴西与中国基层医疗体系的可持续性，涉及社区嵌入、筹资、连续性、数字工具及城乡/年龄数字鸿沟，并提出面向中低收入国家的整合框架。
- [Building Bridges: Perspectives of Healthcare Providers and Key Informants on Developing a Peer Navigation Strategy to Improve HIV Care for Latines in a Priority Jurisdiction for the Ending the HIV Epidemic Initiative](https://www.medrxiv.org/content/10.64898/2026.12.01.26369415v1) · 机器建议排除，待抽查 · `p-c50c59acc9067b818c77`
  该研究基于对15名医疗服务提供者和10名关键知情人的深度访谈，探讨在马里兰州一个“终结HIV流行”重点辖区为拉丁裔HIV感染者建立同伴导航策略的障碍、促进因素与机会，并归纳出多层次同伴导航框架。
- [Precision Prevention for Health: The Global Alliance Framework for the Promotion of Physical Activity.](https://pubmed.ncbi.nlm.nih.gov/42768240/) · 机器建议排除，待抽查 · `p-c8269b700002b3865efa`
  这是一篇概念性、面向实施的论文，提出以身体活动促进为核心的精准预防框架，整合多组学、数字健康、可穿戴生物传感器与AI分析，强调跨部门合作、公平与文化适配，并主张将该框架作为可检验的实施路径以降低慢性非传染性疾病负担。
- [Association Between Early In-Patient Laxative Use and Poststroke Mortality: A Real-World Nationwide Cohort Study From Taiwan.](https://europepmc.org/article/MED/43131460) · 机器建议排除，待抽查 · `p-d23c407f6e517d3d6e3f`
  该研究利用台湾全民健康保险数据库，回顾性分析急性缺血性卒中患者入院早期使用泻药与院内死亡、30天死亡及总体死亡之间的关联，采用IPW-ATT加权及双重稳健Cox回归，并按性别、年龄、城市化程度等亚组进行分析。
- [The Resource Gadgets Pedagogical Framework: A conceptual model for lecturer-guided mobile learning in resource-constrained nursing education.](https://pubmed.ncbi.nlm.nih.gov/42401106/) · 机器建议排除，待抽查 · `p-db078b76df2c17a7112f`
  提出资源受限护理教育中的“资源小工具教学框架”（RGPF），以智能手机为媒介、由教师引导的五步教学设计流程，基于六种学习理论与定性学生数据，强调数字公平保障条件，面向LMIC护理教学。
- [Clinical and diagnostic findings, in-hospital outcomes, and long-term survival across encephalitis etiologies: a tertiary center study.](https://europepmc.org/article/MED/43120119) · 机器建议排除，待抽查 · `p-e81565cb6b33e5275fb5`
  回顾性单中心研究，比较336例脑炎患者（自身免疫性、副肿瘤性、感染性、未定型）的临床、MRI、EEG与脑脊液表现、院内结局及长期生存，采用Kaplan-Meier与Cox回归，并行探索性标准化死亡比分析。
- [Finance and fertility forty years after Warnock.](https://pubmed.ncbi.nlm.nih.gov/41395971/) · 待分析／证据不足 · `p-21d7c3a938e20a6b8d8d`
- [A Foundational Exome Resource for Jordan: Regional Ancestry, Novel Variants, and Implications for Clinical Variant Interpretation](https://www.medrxiv.org/content/10.64898/2026.05.23.26353895v2) · 待分析／证据不足 · `p-aafd1a9d60dd6ff1469a`
- [Predictors of internet utilization during pregnancy in selected Sub-Saharan African countries: Evidence from multilevel and machine learning analyses.](https://pubmed.ncbi.nlm.nih.gov/43118091/) · 待分析／证据不足 · `p-768c18f2dca1308ff884`
- [Developing a social vulnerability index for antenatal care screening of risk for adverse maternal and perinatal outcomes.](https://pubmed.ncbi.nlm.nih.gov/42322122/) · 待分析／证据不足 · `p-c1b53ead2dcbbfcb2cb7`
- [Implementation of the Bristol Community Approach to improve vaccine confidence - A realist evaluation](https://www.medrxiv.org/content/10.64898/2026.11.26.26367909v1) · 待分析／证据不足 · `p-b79ce2d7752cae38fdc1`
- [The silent partner: A commentary on how artificial intelligence could redefine surgical team dynamics.](https://pubmed.ncbi.nlm.nih.gov/42777288/) · 待分析／证据不足 · `p-e46ef392fb3eea432a11`
- [Gender, acceptability of medically indicated contraception and implications for equitable access to treatment and clinical research in a leishmaniasis-endemic community in Brazil: a mixed-methods study](https://www.medrxiv.org/content/10.64898/2026.11.26.26369048v1) · 待分析／证据不足 · `p-0cc023129ebcd92a6f32`
- [Democratising PET: Building affordable, sustainable and equitable PET ecosystems worldwide.](https://europepmc.org/article/MED/43132934) · 待分析／证据不足 · `p-a0e6f946f38590d8d8c3`
- [Artificial intelligence in organ transplantation within European healthcare systems: A scoping review of model development, validation and clinical implementation.](https://pubmed.ncbi.nlm.nih.gov/42470837/) · 待分析／证据不足 · `p-b9227876e43a4161209a`
- [What the Smart Hospital Cannot See: Algorithmic Visibility and the Moral Work of Fundamental Nursing Care.](https://europepmc.org/article/MED/43106693) · 待分析／证据不足 · `p-3c70258c932a2197741f`
- [Teleneurocritical Care Beyond the Video Encounter: Building the Geography-Independent Neurocritical Care Unit.](https://europepmc.org/article/MED/43127132) · 待分析／证据不足 · `p-9c1028a67ad4f44ea85c`
- [The Restored Physician: When Artificial Intelligence Serves Healing Instead of Throughput.](https://europepmc.org/article/MED/43123536) · 待分析／证据不足 · `p-0b0ebc9070896b7e0d8f`
- [Is a tiered classification framework needed for sexually transmitted infections?](https://pubmed.ncbi.nlm.nih.gov/42710521/) · 待分析／证据不足 · `p-b8692caa93bd496e91fe`

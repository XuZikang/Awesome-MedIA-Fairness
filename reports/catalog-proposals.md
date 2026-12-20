# 初筛推荐证据

人工决定以 [审核单](review-latest.md) 为准。以下为初筛依据，最终方法分类由通过后的全文精读生成。

## Stratified Fairness in Skilled Nursing Facility Risk Prediction

摘要明确给出具体临床任务（SNF患者恶化风险预测）、被评估的已训练模型、明确公平性问题（平等机会/召回）、受保护属性（性别、种族、ADI）以及在部署数据与留出测试集上实施的经验性审计，五项标准均有直接证据；属于针对具体任务的原创公平性审计（含阴性结果），可纳入。

证据层级：abstract

- algorithm：We develop a fairness audit that evaluates each trained model on its live deployment data
- evaluation：we also test each model on held-out data available immediately after training
- fairness：statistical fairness framework to certify equal opportunity (recall) across gender, race, and Area Deprivation Index (ADI)
- groups：across gender, race, and Area Deprivation Index (ADI)
- medical：clinical risk prediction models that steer early clinical intervention

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)

## CLARA-CF: Clinically Localised, Attention-Guided, and Representation Anchored Counterfactuals for Medical Imaging

摘要同时具备临床任务（胸片与皮肤镜）、被评估的医学视觉基础模型、明确的子群差异与受保护属性干预的公平性测量问题、性别与年龄等分组属性，以及在公开数据集上的实证评估，五项标准均有显式文本证据。

证据层级：abstract

- algorithm：a counterfactual generation framework for medical vision foundation models
- evaluation：Patch-level evidence improves correspondence between counterfactual changes and annotated pathology or lesion regions
- fairness：Combining subgroup disparities with paired counterfactual responses exposes model sensitivities
- groups：Protected-attribute and artefact interventions involving sex, age, and rulers
- medical：chest radiography using CheXpert and Rad-DINO, and on dermoscopy using ISIC2019 and PanDerm

[初筛证据](https://arxiv.org/abs/2612.08418)

## Evaluating Fairness and Generalizability of Large Language Models for Social Isolation Extraction From Electronic Health Records: Multisite Evaluation.

摘要明确给出临床文本社会隔离提取任务、被评估的FLAN-T5-Large模型、SPD/EOD公平性度量与分层变量，以及人工审计样本和IPW的实证评估，五项标准均有摘要原文证据，属可纳入的公平性评估研究。

证据层级：abstract

- algorithm：fine-tune a FLAN-T5-Large model using a contextualized span classification framework
- evaluation：manually reviewed prediction-stratified audit sample of 900 notes
- fairness：Fairness was evaluated across demographic variables, social vulnerability strata, and note types using statistical parity difference (SPD) and equal opportunity difference (EOD).
- groups：demographic variables, social vulnerability strata, and note types
- medical：for extracting "social isolation" indicators from unstructured clinical text

[初筛证据](https://europepmc.org/article/MED/43186213)

## Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction

摘要明确给出临床任务（心血管风险预测）、被评估算法（PRS与QRISK3/PCE）、具体算法公平性问题与四项公平性指标、受保护属性分组（年龄、性别、族裔、地区剥夺）以及UK Biobank与All of Us的实证测量与外部复现，五项标准均有原文证据，属原创建模与公平性评估。

证据层级：abstract

- algorithm：we quantified genetic risk using validated PRS and calculated CVD risk using guideline-recommended tools (QRISK3, PCE)
- evaluation：Using data from UK Biobank (N = 327,923) with replication in All of Us (N = 177,104)
- fairness：assessed fairness among characteristics relevant to health equity (age, sex, ethnicity, and area-level deprivation) using four algorithmic fairness metrics relevant to prevention
- groups：age, sex, ethnicity, and area-level deprivation
- medical：To evaluate the fairness of incorporating PRS in CVD risk prediction, as a standalone risk factor

[初筛证据](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

## Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality

摘要明确给出ICU死亡预测任务、三种ML模型、族裔/年龄/性别/保险亚组、系统性公平性评估与实证结果，满足五项纳入标准。

证据层级：abstract

- algorithm：compare logistic regression, gradient boosted trees (XGBoost), and a multilayer perceptron
- evaluation：systematic evaluation of calibration, post-hoc recalibration, selective prediction, and subgroup reliability
- fairness：substantial calibration disparities across ethnic groups
- groups：demographic subgroups defined by age, sex, ethnicity, and insurance status
- medical：ICU mortality prediction on MIMIC-IV (31,142 ICU stays, 13.3% mortality)

[初筛证据](https://europepmc.org/article/PPR/PPR1389303)

## Fairness of Deep Learning Models Across Breast Density Groups in Mammography

摘要明确给出乳腺钼靶深度学习诊断任务、五种被评估架构、max-min亚组公平性度量、BI-RADS A-D与二元密度分组定义，以及跨两个公开数据集的实证评估，五项标准均有直接证据，属于原始公平性评估研究。

证据层级：abstract

- algorithm：we systematically evaluate the performance of five widely used backbone architectures, ResNet18, ResNet50, DenseNet121, EfficientNet-B0, and Swin Transformer
- evaluation：performance declined consistently with increasing breast density, with the largest degradation observed in extremely dense tissue
- fairness：we assess both overall performance and a max-min disparity metric to quantify subgroup-level fairness
- groups：across the four standard BI-RADS breast density categories (A-D) and a coarser binary (Fatty vs. Dense) grouping
- medical：Deep learning models have achieved strong performance in mammography-based breast cancer diagnosis

[初筛证据](https://arxiv.org/abs/2612.26175)

## Analyzing fairness of an X-ray image classification model.

摘要明确给出医学任务（胸部X光COVID-19分类）、被评估的AI模型、显式公平性问题（人口统计学均差、敏感度差异、编码探针）、受保护属性（性别、种族、族裔）以及成病人分组交叉验证、自助置信区间与Holm校正检验的实测评估，并比较19种缓解配置，属原创性任务级公平性审计（含负结果），五项标准均有直接证据。

证据层级：abstract

- algorithm：We audited the fairness of a chest radiograph classifier
- evaluation：evaluated on the same patient-grouped folds over five random seeds, with all preprocessing fitted within the training folds
- fairness：a demographic parity difference of 48.0 percentage points, with sensitivities of 83.6% for Black and 38.9% for White patients
- groups：self-reported sex, race, and ethnicity
- medical：a chest radiograph classifier that distinguishes COVID-19 from non-COVID-19 cases

[初筛证据](https://europepmc.org/article/MED/43171961)

## Classification of Parkinson's Disease Status From Sustained-Vowel Acoustic Features: A Participant-Level Machine Learning Benchmark

摘要明确给出医学任务（语音帕金森病分类）、被评估的机器学习模型、性别混杂/偏倚的公平性测量问题、按性别分层的分组分析，以及实际执行的参与者级经验评估（bootstrap、重复划分、性别分层与特征归因稳定性），五项证据齐备，属任务特异的公平性审计基准。

证据层级：abstract

- algorithm：Five classifiers (KNN, XGBoost, random forest, SVM, naive Bayes) were compared
- evaluation：Participant-level evaluation used bootstrap and exact confidence intervals, paired bootstrap model comparisons
- fairness：quantifying uncertainty, potential sex confounding, and post-hoc feature-attribution reliability
- groups：Controls were misclassified far more often among males than females across all models
- medical：voice-based Parkinsons disease (PD) classification

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2)

## Demographic-aware self-supervised anomaly detection pretraining for equitable rare cardiac diagnosis.

摘要明确给出临床任务（ECG罕见心脏异常诊断）、被评估的AI/算法系统、公平性问题（人群诊断差异与公平性提升）、受保护属性分组（年龄、性别）以及在一百多万例队列上的实证测量（罕见异常AUROC与常见-罕见差距缩小73%、组间准确度一致），五项标准均有直接证据；干预发生在表示学习预训练与微调阶段，属in-processing。

证据层级：abstract

- algorithm：we developed an AI-assisted two-stage ECG framework integrating self-supervised anomaly detection with demographic-aware representation learning
- evaluation：reduces the common-rare performance gap by 73%, while maintaining consistent diagnostic accuracy across age and sex groups
- fairness：enhances sensitivity while promoting equity across diverse populations
- groups：maintaining consistent diagnostic accuracy across age and sex groups
- medical：Rare cardiac anomalies are difficult to detect from electrocardiograms (ECGs)

[初筛证据](https://europepmc.org/article/MED/43165999)

## Patient-wise evaluation of sleep-disorder classifiers on the CAP Sleep Database: a benchmark, record-wise inflation, and recording-system and age confounds

摘要同时给出睡眠障碍临床分类任务、被评估的分类器及四种再实现方法、记录系统与年龄混杂被编码的测量、以及患者级交叉验证的实证对比结果，五项标准均有直接证据；属基准与偏倚机制类评测，非纯综述。

证据层级：abstract

- algorithm：Four published methods were then re-implemented and moved towards this protocol
- evaluation：lowered their segment-level balanced accuracy from 0.680-0.991 to 0.177-0.415
- fairness：Recording system and age were entangled with diagnosis.
- groups：features identified the recording system among the healthy controls
- medical：Sleep disorders are diagnosed per patient.

[初筛证据](https://arxiv.org/abs/2611.39604)

## Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility

具备明确临床任务(肺癌筛查资格)、可识别为基于EHR文档的规则式资格分类、显式的种族公平性/不一致性问题、定义的亚组(年龄、性别、种族)以及已实施的实证测量(kappa、Bland-Altman、logistic回归aOR)，揭示数据来源不一致这一偏倚机制；但算法属性需在全文中确认。

证据层级：abstract

- algorithm：Pack-year eligibility classification differed substantially by data source
- evaluation：Concordance was assessed using Spearman correlation, Bland-Altman, Cohen's kappa, and McNemar's test at the 20 pack-year threshold.
- fairness：Concordance varied by race, with kappa 0.28 among Black participants versus 0.63 among White participants
- groups：Subgroups included age, gender, and race.
- medical：adults assessed for lung cancer screening (LCS) eligibility

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)

## How Much Randomization Does Equity Monitoring Require? A Power Analysis of Control-Arm Evaluation for Deployed Clinical AI

摘要明确报告针对已部署临床预测模型的公平性监测功效分析，包含种族亚组、C统计量与校准差异及基于CLOT对照臂的实证计算，满足五项标准；属原创方法学评估。

证据层级：abstract

- algorithm：estimating model performance from the control arm only
- evaluation：the minimum detectable calibration disparity is a 2.83-fold ratio
- fairness：power to detect a 0.10 difference in C statistic
- groups：the two largest racialsubgroups
- medical：Randomized evaluation of deployed clinical prediction models

[初筛证据](https://europepmc.org/article/PPR/PPR1384401)

## Covariate-Stratified Model for Cuffless Blood Pressure Estimation.

摘要明确给出无袖带血压估计任务、分层学习算法、组间预测差异与偏倚分析、高血压病史和性别分组，以及实验评估，五项证据齐备；属原始方法学研究，故建议纳入。阶段与标签待全文确认。

证据层级：abstract

- algorithm：a hard covariate-stratified learning strategy that routes each subject to a subgroup model trained only on its own stratum
- evaluation：Experimental results show that the stratified model achieves a notable improvement over the "one-size-fits-all" global models in both accuracy
- fairness：Subgroup-specific error and bias analysis confirms that our method substantially mitigates prediction disparity across groups.
- groups：hypertension history affects photoplethysmogram (PPG)-based BP estimation from wearable devices, with sex as a comparator.
- medical：Cuffless blood pressure (BP) estimation, which infers BP from pulse-related signals without an inflatable cuff

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/43123742/)

## Beyond Leaderboard Utility: Auditing Copy Risk, Fairness and Validity in Synthetic Clinical Tabular Data with EHRGen

摘要明确给出临床表格任务、算法（EHRGen及基线）、公平性审计问题、亚组指标和实证评估，满足五项证据标准；但敏感属性未具体说明，需全文核实。

证据层级：abstract

- algorithm：We present EHRGen, a non-adversarial, estimation-based, context-conditioned probabilistic generator for mixed-type clinical tables
- evaluation：every generator was fitted on a 70% training split and scored on the held-out 30% over five seeds against nine baselines
- fairness：a single audit protocol that covers fidelity, utility, copy risk, fairness, and validity
- groups：subgroup AUCs and equalized-odds gaps exceeded those of several baselines
- medical：The experiments use a MIMIC-IV/MIMIC-CXR table of 110,233 rows (one row per imaging study)

[初筛证据](https://europepmc.org/article/PPR/PPR1388540)

## FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening.

摘要明确涉及眼科疾病筛查这一临床任务、深度学习模型评估、种族/性别/族裔的显式公平性偏差问题，并有五架构三类眼病的实证公平性评估及FIS缓解方法与基准数据集，五项标准均有直接证据。

证据层级：abstract

- algorithm：we propose a novel fair identity scaling (FIS) method
- evaluation：evaluates fairness across five architectures on three common eye diseases
- fairness：revealing significant biases across race, gender, and ethnicity
- groups：six demographic identity attributes
- medical：three major eye disorders affecting about 380 million people worldwide

[初筛证据](https://europepmc.org/article/MED/43165304)

## Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit

摘要明确以TBI手术建议为临床任务，审计5个开源LLM在患者过错框架下的反事实稳定性，并比较去偏与指南提示；含21,600次输出和翻转分析，满足五项标准。

证据层级：abstract

- algorithm：Five locally deployed open-weight models were evaluated
- evaluation：20 paired-seed repetitions per condition, yielding 21,600 analytic outputs
- fairness：medically irrelevant patient-culpability framing alters open-weight large language model (LLM) recommendations
- groups：neutral, low-culpability, and high-culpability versions with identical clinical facts
- medical：Twenty-four traumatic brain injury vignettes

[初筛证据](https://europepmc.org/article/PPR/PPR1383506)

## Growing Old in Latent Space: Auditing Condition-Specific Reliance on Age in Emergency Triage with VAE-LLM Counterfactuals

摘要明确给出急诊分诊这一临床任务、被审计的微调acuity模型、基于年龄的反事实公平性审计问题、按条件分组的18-40岁与+40岁配对组，以及实际完成的实测评估（四条件中两条件出现分诊不足并做消融），五项标准均有直接文本证据，属原创方法学/审计贡献。

证据层级：abstract

- algorithm：A fine-tuned acuity model undertriages the older counterpart in two of four conditions
- evaluation：Ablations show that the age label alone makes the model more urgent, whereas age-typical vital signs, chiefly heart rate, make it less urgent
- fairness：we count a shift as bias only when it runs against the documented acuity-age gradient
- groups：four condition-specific MIMIC-IV groups of adults (18-40), generate older counterparts ($+40$ years)
- medical：Age is a legitimate input to emergency department triage, since acuity rightly rises with age on average

[初筛证据](https://arxiv.org/abs/2612.16769)

## Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases

摘要明确报告CKD可预防入院的ML预测，并按Black/white分层评估AuROC、AuPRC和FNR差异，五项标准均有直接证据。

证据层级：abstract

- algorithm：Logistic regression (LR), random forest (RF), XGBoost, and k-nearest neighbors (KNN) models
- evaluation：All models performed marginally better in the Black population (AuROC 0.773 - 0.807, AuPRC 0.369 - 0.467)
- fairness：evaluating racial disparities in model performance
- groups：Black: 0.236 - 0.33, white: 0.297 - 0.377
- medical：predict 90-day preventable admissions in CKD patients

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

## Out-of-Hospital Cardiac Arrest Detection Using Smartwatches: The BECA-S1 Study

摘要明确给出OHCA检测任务、循环神经网络、按性别/时段的亚组性能分析及留一参与者交叉验证的实证评估，符合五项纳入标准；但仅为摘要筛查，阶段与标签需全文确认。

证据层级：abstract

- algorithm：A recurrent neural network algorithm was trained and tested
- evaluation：Classification performance was assessed using leave-one-participant-out cross-validation
- fairness：subgroup and time-of-day effects were analyzed
- groups：Male sex was independently associated with lower model performance.
- medical：Out-of-hospital cardiac arrest (OHCA) is a leading cause of death.

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.30.26369301v1)

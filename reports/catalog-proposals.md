# 初筛推荐证据

人工决定以 [审核单](review-latest.md) 为准。以下为初筛依据，最终方法分类由通过后的全文精读生成。

## Stratified Fairness in Skilled Nursing Facility Risk Prediction

摘要明确给出临床风险预测（SNF恶化预测）任务、被审计的AI模型、显式公平性问题（跨性别/种族/ADI的召回率机会均等认证）、定义的受保护属性亚组，以及在部署与留出数据上实施的实证审计测量，五项标准均有原文证据；属于任务特异性公平性审计（阴性结果），符合纳入范围。

证据层级：abstract

- algorithm：a fairness audit that evaluates each trained model on its live deployment data
- evaluation：no subgroup is flagged unfair, and recall disparities cluster near zero
- fairness：certify equal opportunity (recall) across gender, race, and Area Deprivation Index (ADI)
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

## Fair-LoRA: A Unified LoRA Framework for Fairness-Aware Medical Vision-Language Model Fine-Tuning

摘要明确涉及医学诊断任务（青光眼、心脏扩大检测）、被评估的算法（LoRA微调的视觉-语言模型）、显式算法公平性问题（子组准确率差距）、定义的敏感属性分组（族裔、种族）以及实证实验结果，五项标准均有直接证据。属于面向医学任务的原创性预处理/训练阶段公平性缓解方法贡献。

证据层级：abstract

- algorithm：incorporates multiple fairness objectives through Low-Rank Adaptation (LoRA)
- evaluation：Experiments on glaucoma detection across ethnicity groups and cardiomegaly detection across race groups
- fairness：Fair-LoRA reduces subgroup accuracy gaps while updating less than 0.5% of model parameters
- groups：glaucoma detection across ethnicity groups and cardiomegaly detection across race groups
- medical：glaucoma detection across ethnicity groups and cardiomegaly detection across race groups

[初筛证据](https://arxiv.org/abs/2612.29898)

## MedBiasBench: Medical Question Benchmark for LLM Bias Estimation

摘要明确给出临床任务、LLM算法评估、社会人口偏置问题、六类受保护/社会属性以及专家标注与基准实验，五项标准均满足，故建议纳入；属于基准与评估类方法学贡献。

证据层级：abstract

- algorithm：We frame bias detection as three-way classification and benchmark automated detectors
- evaluation：Two clinical experts labeled five responses per prompt from four LLMs as biased, unbiased or inconclusive
- fairness：medical benchmark for automatically estimating demographic and social bias in LLMs
- groups：six bias categories (including gender, age, race, disability, occupation, and other)
- medical：comprising 261 clinical prompts written by experts across six bias categories

[初筛证据](https://arxiv.org/abs/2612.32087)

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

## Cross-Institutional Validation of Type 2 Diabetes Risk Models: Evaluating Local Feature Attribution Stability and Demographic Subgroup Calibration Across Two Clinical Cohorts

摘要明确给出医学任务（T2DM筛查预测模型）、被评估的多种树集成与逻辑回归算法、明确的亚组校准公平性问题、按年龄与WHO BMI分层的分组定义，以及跨机构外部验证与配对bootstrap统计检验的实证评估，五项标准均有直接证据，属原创多队列公平性/校准审计研究（含缓解干预）。

证据层级：abstract

- algorithm：we evaluated random forest, XGBoost, histogram-based gradient boosting, and class-weighted logistic regression
- evaluation：unsupervised CORAL reduced subgroup ECE by 68.4% to 78.1% (p &lt; 0.001 via paired bootstrap)
- fairness：exhibited severe subgroup probability miscalibration under distribution shift
- groups：subgroup equity across age (&lt;30, 30-49, &gt;=50 years) and World Health Organization body mass index
- medical：Clinical prediction models for type 2 diabetes mellitus (T2DM) screening

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.18.26370920v1)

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

摘要明确评估肺癌筛查包年资格算法在不同数据源间的一致性，并按种族等亚组报告一致性和不一致资格风险，属于针对具体临床任务的算法公平性审计；五条标准均有摘要原文支持。

证据层级：abstract

- algorithm：Pack-year eligibility classification differed substantially by data source
- evaluation：Of 997 adults, 753 (75.5%) had self-reported and EHR pack-year data.
- fairness：Concordance varied by race, with kappa 0.28 among Black participants versus 0.63 among White participants.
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

## Signal or Spurious? The Diagnostic Trade-off of Debiasing Medical Vision Foundation Models

摘要明确给出医学影像（眼底照片、胸片）基础模型上的算法公平干预（擦除年龄/性别特征），提出新的公平性测量/评估检验，定义年龄与性别分组并报告实证AUC结果，五项标准均有直接证据。

证据层级：abstract

- algorithm：Across six foundation models on retinal photographs and chest radiographs
- evaluation：after age and sex matching no cost exceeds the test's resolution of 0.005 AUC
- fairness：Removing age and sex from a medical foundation model's features is a standard fairness intervention
- groups：pairs diseased and healthy patients of the same age and sex
- medical：as glaucoma and aging both change the optic disc

[初筛证据](https://arxiv.org/abs/2612.41059)

## Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit

摘要明确以TBI手术建议为临床任务，审计5个开源LLM在患者过错框架下的反事实稳定性，并比较去偏与指南提示；含21,600次输出和翻转分析，满足五项标准。

证据层级：abstract

- algorithm：Five locally deployed open-weight models were evaluated
- evaluation：20 paired-seed repetitions per condition, yielding 21,600 analytic outputs
- fairness：medically irrelevant patient-culpability framing alters open-weight large language model (LLM) recommendations
- groups：neutral, low-culpability, and high-culpability versions with identical clinical facts
- medical：Twenty-four traumatic brain injury vignettes

[初筛证据](https://europepmc.org/article/PPR/PPR1383506)

## Skin Disease Prediction and Classification using Deep Learning: A Comparative Study of Four Convolutional Neural Networks and a Hybrid Image–Metadata Model on the HAM10000 Dataset

摘要明确报告了皮肤镜分类任务中对70岁及以上患者亚组的准确率差异，构成具体的算法公平性测量，五项标准均有直接证据；但公平性分析较简略，需全文确认。

证据层级：abstract

- algorithm：I compare four convolutional neural network architectures
- evaluation：Accuracy was lowest for patients aged 70 and over on both image-only models.
- fairness：I also checked fairness and uncertainty.
- groups：patients aged 70 and over
- medical：classify dermatoscopic images into seven lesion types

[初筛证据](https://europepmc.org/article/PPR/PPR1402581)

## Bayesian generative models can flag performance loss and bias in medical imaging.

摘要明确给出医学任务（皮肤科临床影像与皮肤病理）、被评估算法（VAE 不确定性评分）、公平性问题（标记代表性不足偏差与种族偏差）、受保护属性（种族、中心来源）及实证比较评估，五项标准均有直接证据；属于面向医学影像公平性的原创测量方法与评估设计。

证据层级：abstract

- algorithm：We propose SLUG: a new epistemic uncertainty score for VAEs
- evaluation：We compare our method against five baselines spanning a range of posterior approximations
- fairness：reliably flags underrepresentation bias, where the encoder variance and MC-dropout fail
- groups：detection of racial bias in clinical skin image datasets and center bias in dermatopathological datasets
- medical：its real-world utility for dermatological tasks by enabling the detection of racial bias

[初筛证据](https://europepmc.org/article/MED/43241646)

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

## The impact of induced emotions on AI-assisted decision making about mental health emergencies: a human-computer interactions experiment

摘要明确给出医疗机构决策任务、被评估的偏置AI建议、种族公平问题、黑白两组及随机实验的量化结果（OR=1.23，CI），满足五项标准；属任务特定的公平性实证评估，非综述或泛泛提及。

证据层级：abstract

- algorithm：AI recommendations were biased against Black-depicted relative to White-depicted individuals
- evaluation：participants were 23% more likely to deploy police for Black-depicted relative to White-depicted individuals (OR = 1.23, 95% CI \[1.06, 1.43\], p = .005)
- fairness：biased AI recommendations produced inequitable outcomes regardless of emotional state
- groups：Black-depicted relative to White-depicted individuals
- medical：individuals experiencing mental health emergencies and decided between deploying police or medical assistance

[初筛证据](https://europepmc.org/article/PPR/PPR1385781)

## Advancing Equitable and Trustworthy AI in Breast Cancer Detection Through Interpretable Deep Learning

摘要以乳腺X线摄影乳腺癌检测为具体任务，评估CNN/ViT深度学习模型，明确提出跨种族、年龄和乳腺密度的公平性问题，并以PRISMA系统综述50项研究作为综合证据；其“推理偏差”概念和IoU/熵/KS热图指标框架构成针对该任务的实质性公平性分析，符合综述的纳入条件。

证据层级：abstract

- algorithm：Deep learning (DL) methods — particularly Convolutional Neural Networks (CNNs) and Vision Transformers (ViTs)
- evaluation：synthesize evidence from 50 peer-reviewed studies retrieved across seven databases
- fairness：fairness and equity across demographically diverse patient populations
- groups：Black women, elderly patients, and those with high breast density
- medical：Breast cancer remains the most frequently diagnosed cancer among women worldwide

[初筛证据](https://europepmc.org/article/PPR/PPR1361567)

## Machine Learning to Assess Stimulant Therapy Risk for Stimulant Use Disorder.

摘要明确给出临床任务（兴奋剂治疗中StUD风险预测）、机器学习模型构建、按性别与种族/族裔的公平性分层分析及361004例的实测结果，五项证据标准均有直接依据。

证据层级：abstract

- algorithm：Random forest (RF), neural networks (NN), gradient boosting, and elastic net regression were applied
- evaluation：The study comprised 361,004 adults, including 15,373 (4.3%) diagnosed with subsequent StUD.
- fairness：Stratified analyses by gender and race/ethnicity showed no evidence of performance bias, supporting model fairness.
- groups：by gender and race/ethnicity showed no evidence of performance bias
- medical：applied to predict StUD risk using 55 demographic, clinical, and health care utilization predictors

[初筛证据](https://europepmc.org/article/MED/43186166)

## Automated Clinical Summary Generation from interRAI Assessments Using Large Language Models: A Multi-Method Evaluation of Quality, Safety, and Equity

摘要明确报告了针对老年照护LLM摘要的族裔公平性评估，含族裔分层设计、自动与专家评测及实证结果，满足五项标准；虽未发现系统性族裔偏差，仍属原创任务特异性公平性审计。

证据层级：abstract

- algorithm：we generated 560 summaries across Home Care (HC) and Long-Term Care Facility (LTCF) settings
- evaluation：Evaluation combined automated error analysis, a modified PDQI-9 instrument, semantic similarity, and expert clinical review.
- fairness：whether summaries differ by patient ethnicity
- groups：equal Māori and European representation
- medical：interRAI assessments are mandated for all publicly funded home and residential aged care in New Zealand

[初筛证据](https://arxiv.org/abs/2612.34436)

## Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template

摘要明确提出单一加拿大模板会对其他人群分析引入偏倚，并构建、实证评估了本地人群模板这一数据层面缓解手段；文中给出明确人群分组（智利对比加拿大、印度、中国、韩国）及形变统计比较（p等于0.010），五项证据均有依据，属人群代表性偏倚的原创方法学/资源工作。

证据层级：abstract

- algorithm：Images were preprocessed and iteratively registered via rigid and non-linear steps to generate a Chilean template
- evaluation：Deformation of a test population onto CL76 was significantly lower (p = 0.010)
- fairness：the use of a unique Canadian template may introduce biases in analyses for other populations
- groups：dimensional comparisons with Canadian, Indian, Chinese, and Korean templates
- medical：construct a brain template that accurately represents our local population in Chile

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1)

## Evaluating four consumer artificial intelligence chatbots on smartphone dermatology images: diagnostic accuracy, the contribution of clinical context, and skin-tone equity

针对皮肤科诊断任务，实证评估四款AI聊天机器人的诊断准确性与Fitzpatrick肤色公平性，报告了肤色组间差异及统计检验，满足五项标准。

证据层级：abstract

- algorithm：GPT-5.4-Pro, Claude-Opus-4.6, Gemini-3.1-Pro and Grok-4.20-Reasoning were evaluated
- evaluation：evaluated on 3,005 cases from the crowdsourced Skin Condition Image Network (SCIN) dataset
- fairness：For top-1 accuracy, Fitzpatrick skin tone disparity was significant only for Grok
- groups：56.0% light versus 45.1% dark skin
- medical：consumer artificial intelligence (AI) chatbots seeking dermatological diagnoses

[初筛证据](https://europepmc.org/article/PPR/PPR1365867)

## Measurement of performance bias in an AI based Type II Diabetes co-morbidity decision support tool

摘要明确描述了临床任务（2型糖尿病共病决策支持）、被评估的AI模型、针对社会经济剥夺群体的算法公平性问题、明确分组方式以及对假阳性/假阴性率的实证测量，并发现插补会放大偏倚，五项标准均有原文证据支持。

证据层级：abstract

- algorithm：Two different versions of the AI model were created
- evaluation：measure the false positive (FP) and false negative (FN) rates across both patient groups
- fairness：exhibited bias for patients with different socio-economic backgrounds
- groups：Test sets were divided across two groups of the most deprived and more affluent patients
- medical：AI-based Type II diabetes (T2D) co-morbidity decision support tool

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.04.26369667v1)

## Reproducing Bias? A Systematic Review and Meta-Analysis of Race and Ethnicity Reporting and Representation in AI-Based Prediction of Maternal Mortality.

属综述，但明确聚焦孕产妇死亡预测这一具体医学任务，并对该领域给出实质性公平性分析：报告率统计、按种族/族裔分层的性能指标、与CDC对比的代表性荟萃分析及CARE-CPM偏倚评估框架，满足五项证据要求。

证据层级：abstract

- algorithm：AI/ML algorithm intended to assist healthcare providers in diagnosing or predicting maternal mortality outcomes
- evaluation：11 (38%) stratified algorithm performance metrics by race, and 7 (24%) by ethnicity
- fairness：race and ethnicity reporting and representation in AI/ML models related to maternal mortality
- groups：White and Black/African American women were over-represented by 8.5%
- medical：prediction of conditions associated with maternal mortality

[初筛证据](https://europepmc.org/article/MED/43154283)

## Predicting PANSS symptoms in schizophrenia spectrum disorders using speech only: an international, multi-centre, computational secondary analysis across multiple languages.

基于多中心语音数据评估精神分裂症症状预测模型，并明确对年龄、性别、教育程度和症状严重度开展偏倚检查，符合医学算法公平性评估类研究的纳入条件。

证据层级：abstract

- algorithm：we compared 16 algorithms in separate item-specific models
- evaluation：We found no bias by age, sex, or education, aside from reduced N4 accuracy in males
- fairness：Best model per item underwent bias checks for age, sex, education, and symptom severity.
- groups：bias checks for age, sex, education, and symptom severity
- medical：compiled data from 453 patients with schizophrenia spectrum disorders

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42991136/)

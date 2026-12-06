# 初筛推荐证据

人工决定以 [审核单](review-latest.md) 为准。以下为初筛依据，最终方法分类由通过后的全文精读生成。

## Shortcut or Overlap? Separating Demographic Reliance from Genuine Biology in Medical Vision Foundation Models

摘要明确提出人口学捷径公平问题，定义年龄/性别匹配组，提出并实证检验区分捷径与生物学的测试，在六个医学影像基础模型上报告AUC结果，五项标准均有证据。

证据层级：abstract

- algorithm：We apply it to six foundation models on retinal photographs and chest radiographs.
- evaluation：After matching on age and sex, no measured cost exceeds the test's resolution of 0.005 AUC
- fairness：The model may use age or sex as a shortcut, which is a fairness problem.
- groups：compares diseased and healthy patients of the same age and sex
- medical：as glaucoma and aging both change the optic disc

[初筛证据](https://arxiv.org/abs/2611.38022)

## External Evaluation Reveals Reduced Performance of the PathFX Survival Model in 1018 Patients With Extremity Metastases.

摘要明确报告对PathFX生存预测模型进行外部评估，并按种族 ethnicity、性别等预设亚组比较判别、校准和误差分布，符合医学任务、算法评估、公平性问题和经验测量五项标准。

证据层级：abstract

- algorithm：PathFX is a widely distributed survival prediction model
- evaluation：compared subgroup estimates using Δmetrics with 95% CIs
- fairness：no systematic evaluation of PathFX's algorithmic fairness across clinically relevant subgroups
- groups：better discrimination in females and poorer performance in patients who were not White
- medical：patients undergoing surgery for long-bone metastases

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42171494/)

## Sex-specific clinical history improves disease prediction while revealing context-dependent effects on fairness in multimorbid populations.

摘要明确给出医学预测任务、XGBoost算法、性别公平问题、女性/男性分组及判别/校准/效用/公平性的实证评估，并报告阴性/情境依赖的公平性发现，满足五项标准。

证据层级：abstract

- algorithm：XGBoost models for prevalent disease identification
- evaluation：Discrimination, calibration, clinical utility, and between-sex fairness were evaluated.
- fairness：improvements in predictive performance and clinical utility do not necessarily translate into reduced between-sex disparities
- groups：beyond predictors shared across women and men
- medical：we developed XGBoost models for prevalent disease identification

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42800405/)

## Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation

摘要明确报告前列腺癌死亡预测任务、XGBoost等机器学习模型、剔除种族变量的公平性/校准问题、Black/Asian或Pacific Islander/Hispanic分组，以及交叉验证和时间切分的实证评估，符合五项纳入证据。

证据层级：abstract

- algorithm：four machine-learning algorithms and spline regression
- evaluation：Using cross-validation and a temporal split, we assessed discrimination, calibration and net benefit
- fairness：excluding race and ethnicity worsened calibration for other-cause mortality in Black, Asian or Pacific Islander and Hispanic men
- groups：Black, Asian or Pacific Islander and Hispanic men
- medical：jointly predicted 1-10-year prostate cancer-specific (PCSM), other-cause (OCM) and all-cause mortality

[初筛证据](https://europepmc.org/article/PPR/PPR1379256)

## Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction

摘要明确显示：以心血管疾病风险预测为临床任务，评估PRS与QRISK3/PCE等算法工具，提出算法公平性度量问题，定义年龄、性别、族裔与地区剥夺等分组，并在两个队列中实施四项公平性指标的经验评估，五项标准均有明确证据。

证据层级：abstract

- algorithm：we quantified genetic risk using validated PRS and calculated CVD risk using guideline-recommended tools (QRISK3, PCE)
- evaluation：using four algorithmic fairness metrics relevant to prevention (accuracy equality, equal opportunity, conditional use accuracy equality, and treatment equality)
- fairness：To evaluate the fairness of incorporating PRS in CVD risk prediction
- groups：age, sex, ethnicity, and area-level deprivation
- medical：cardiovascular disease (CVD) risk prediction models place many individuals in an intermediate risk category

[初筛证据](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

## Conformal uncertainty quantification to evaluate predictive fairness of foundation AI model for skin lesion classes across patient demographics.

摘要明确给出医学任务（皮肤病变分类）、被评估的ViT基础模型、按性别/年龄/族裔考察的公平性评估问题、明确群体属性，以及在公开基准数据上开展的保形不确定性实证测量（含有无采样缓解的对比），五项标准均有直接证据。

证据层级：abstract

- algorithm：deploy conformal analysis to quantify the predictive uncertainty of a vision transformer (ViT)-based foundation model
- evaluation：We investigate the effects on uncertainty quantification (UQ) with or without this bias mitigation step.
- fairness：used as a fairness metric to evaluate the robustness of the feature embeddings
- groups：across patient demographics with respect to sex, age, and ethnicity
- medical：for the task of skin lesion classification using several public benchmark datasets

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/41458068/)

## Normative Anatomical Modelling for Fair Glaucoma Diagnosis in Vision-Language Models

摘要明确给出青光眼诊断任务、视觉语言模型算法、公平性指标（FPR差异、DPD、TPR差距）、Race×Gender×Age亚组以及近3万图像九种配置的实证评估，五项标准均有直接证据。

证据层级：abstract

- algorithm：We propose Physio-MoE (Physiological Mixture of Experts)
- evaluation：improves both performance (AUC) and fairness (demographic-parity difference, DPD) over matched baselines
- fairness：we reframe algorithmic fairness as normative modelling
- groups：compresses the true-positive-rate (TPR) gap across eight Race
- medical：misinterpret a physiologically large cup within a large disc as a sign of glaucoma

[初筛证据](https://arxiv.org/abs/2612.05130)

## FairEnc: A Fair vision-language model with fair vision and text encoders for glaucoma detection.

摘要明确给出医学任务（青光眼检测）、被评估算法（视觉-语言模型预训练）、公平性去偏问题（多敏感属性）、受保护群体（种族、性别、族裔、语言）以及在公开与私有数据集上的DPD/DEOdds实证测量，五项标准均有直接证据，属原创方法学贡献。

证据层级：abstract

- algorithm：we propose FairEnc, a fair pretraining method for vision-language models (VLMs)
- evaluation：Comprehensive experiments on the publicly available Harvard-FairVLMed dataset show that FairEnc reduces demographic disparities measured by DPD and DEOdds
- fairness：FairEnc jointly mitigates biases in both textual and visual modalities with respect to multiple sensitive attributes
- groups：multiple sensitive attributes, including race, gender, ethnicity, and language
- medical：Automated glaucoma detection is critical for preventing irreversible vision loss

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42735617/)

## Development and internal validation of a machine learning model for work-related sick leave in Brazilian workers with mental disorders.

摘要明确报道ML模型开发与内部验证，并按性别、种族、教育、地区进行亚组歧视度评估，发现黑人和中等教育人群AUC较低，满足五项证据标准，建议纳入。

证据层级：abstract

- algorithm：Elastic net, random forest, and XGBoost models were tuned by 5-fold cross-validation
- evaluation：Discrimination varied substantially across subgroups, with markedly lower AUC-ROC for Black individuals (0.620)
- fairness：subgroup disparities indicate that deployment as a decision-support tool would require targeted recalibration and fairness auditing
- groups：fairness across sex, race/ethnicity, education, and region
- medical：work-related sick leave among individuals notified with work-related mental disorders

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42800406/)

## Benchmarking electrocardiogram foundation and task-specific models for occlusive myocardial infarction detection and culprit vessel localisation

摘要明确包含临床任务、ECG基础/任务特定模型、公平性评估、≥65岁男性亚组及患者级交叉验证/留出测试，满足五项初筛证据；但公平性分析仅一句，需全文确认其深度。

证据层级：abstract

- algorithm：benchmarked 17 electrocardiogram (ECG) foundation models
- evaluation：Evaluation comprised patient-level cross-validation and a withheld same-centre test partition.
- fairness：4 models assessed for fairness showed lowest discrimination
- groups：lowest discrimination in men aged\[&ge;\]65 years
- medical：detect occlusion myocardial infarction (OMI)

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.12.01.26368299v1)

## Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis

摘要明确给出临床任务（MDD 诊断）、自监督图学习算法、人口学偏差与子群性能不一致的公平性问题、按子群分布对齐的分组设定，以及在 REST-meta-MDD 上的实证评估，五项标准均有据。

证据层级：abstract

- algorithm：a self-supervised multi-domain connectome representation learning framework
- evaluation：Experiments on the REST-meta-MDD dataset demonstrate the effectiveness of the proposed framework in balancing diagnostic performance and demographic bias
- fairness：reliability and equity are rarely considered during representation learning, leading to demographic bias and inconsistent subgroup performance
- groups：learn demographically invariant representations by aligning subgroup distributions in the latent space
- medical：For disorders such as Major Depressive Disorder, these labels are heterogeneous and site-dependent

[初筛证据](https://papers.miccai.org/miccai-2026/0352-Paper4867.html)

## Classification of Parkinson's Disease Status From Sustained-Vowel Acoustic Features: A Participant-Level Machine Learning Benchmark

摘要明确给出医学任务（语音帕金森病分类）、被评估的机器学习模型、性别混杂/偏倚的公平性测量问题、按性别分层的分组分析，以及实际执行的参与者级经验评估（bootstrap、重复划分、性别分层与特征归因稳定性），五项证据齐备，属任务特异的公平性审计基准。

证据层级：abstract

- algorithm：Five classifiers (KNN, XGBoost, random forest, SVM, naive Bayes) were compared
- evaluation：Participant-level evaluation used bootstrap and exact confidence intervals, paired bootstrap model comparisons
- fairness：quantifying uncertainty, potential sex confounding, and post-hoc feature-attribution reliability
- groups：Controls were misclassified far more often among males than females across all models
- medical：voice-based Parkinsons disease (PD) classification

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.07.22.26358742v2)

## Patient-wise evaluation of sleep-disorder classifiers on the CAP Sleep Database: a benchmark, record-wise inflation, and recording-system and age confounds

摘要同时给出睡眠障碍临床分类任务、被评估的分类器及四种再实现方法、记录系统与年龄混杂被编码的测量、以及患者级交叉验证的实证对比结果，五项标准均有直接证据；属基准与偏倚机制类评测，非纯综述。

证据层级：abstract

- algorithm：Four published methods were then re-implemented and moved towards this protocol
- evaluation：lowered their segment-level balanced accuracy from 0.680-0.991 to 0.177-0.415
- fairness：Recording system and age were entangled with diagnosis.
- groups：features identified the recording system among the healthy controls
- medical：Sleep disorders are diagnosed per patient.

[初筛证据](https://arxiv.org/abs/2611.39604)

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

## Evaluating algorithmic fairness in the performance of the AHA PREVENT equations versus pooled cohort equations among single-race and multiracial populations.

摘要明确给出五项要素：ASCVD发病风险的临床预测任务；被评估的AHA PREVENT与PCE模型；以DI、AOD、EOD衡量的算法公平性问题；按单一种族与细分多种族定义的群体；以及实际实施的性能与公平性实证比较。属于任务特异的原始公平性审计（含阴性/阳性比较结果），符合纳入标准。

证据层级：abstract

- algorithm：AHA PREVENT ASCVD (atherosclerotic cardiovascular disease) Equation versus Pooled Cohort Equations (PCE)
- evaluation：was fairer in its predictive ability when compared to the PCE for all three fairness metrics
- fairness：algorithmic fairness between PCE and AHA PREVENT, using Disparate Impact (DI), Average Odds Difference (AOD), and Equal Opportunity Difference (EOD)
- groups：among single-race and disaggregated multiracial individuals
- medical：The primary outcomes were incident ASCVD based on diagnosis codes

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42828276/)

## Patient-Culpability Framing and Counterfactual Stability in Open-Weight LLM Neurotrauma Decisions: A Five-Model Audit

摘要明确以TBI手术建议为临床任务，审计5个开源LLM在患者过错框架下的反事实稳定性，并比较去偏与指南提示；含21,600次输出和翻转分析，满足五项标准。

证据层级：abstract

- algorithm：Five locally deployed open-weight models were evaluated
- evaluation：20 paired-seed repetitions per condition, yielding 21,600 analytic outputs
- fairness：medically irrelevant patient-culpability framing alters open-weight large language model (LLM) recommendations
- groups：neutral, low-culpability, and high-culpability versions with identical clinical facts
- medical：Twenty-four traumatic brain injury vignettes

[初筛证据](https://europepmc.org/article/PPR/PPR1383506)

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

## Design and validation of a responsible artificial intelligence-based system for the referral of diabetic retinopathy patients.

摘要显示该工作在糖尿病视网膜病变转诊这一临床任务上构建并评估AI系统，明确以DI与EOD量化人口学子群间公平性，并给出实测对比结果，五项标准均有直接证据；子群属性未具体化，故阶段与标签待全文确认。

证据层级：abstract

- algorithm：we developed RAIS-DR, a Responsible AI System for DR screening
- evaluation：evaluated RAIS-DR against the FDA-approved EyeArt system on a local dataset of 1046 patients
- fairness：equitable performance across demographic subgroups, with Disparate Impact (DI) values between 0.984 and 1.031
- groups：performance across demographic subgroups
- medical：Diabetic Retinopathy (DR) is a leading cause of vision loss among working-age individuals

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/41399713/)

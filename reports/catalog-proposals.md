# 初筛推荐证据

人工决定以 [审核单](review-latest.md) 为准。以下为初筛依据，最终方法分类由通过后的全文精读生成。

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

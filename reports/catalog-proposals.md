# 初筛推荐证据

人工决定以 [审核单](review-latest.md) 为准。以下为初筛依据，最终方法分类由通过后的全文精读生成。

## Implications of Image-Level Duplication in Public Glaucoma Datasets.

摘要明确给出临床任务（青光眼AI）、被评估算法（跨数据集训练的AUC对比）、公平性评估问题（数据集独立性影响公平性结论）、分组（种族亚组）与实测结果（1302眼匹配、AUC虚高0.12），五项标准均有明确证据，属原创数据集审计类评估研究。

证据层级：abstract

- algorithm：a classifier trained on 1 dataset and evaluated on the other
- evaluation：Harvard-GF and Harvard-FairVision matched on 1302 eyes against 1.9 expected by chance.
- fairness：Treating them as independent benchmarks inflates reported performance and might mask fairness gaps
- groups：Inflation occurred in every racial subgroup and was larger where out-of-sample performance was lower
- medical：In glaucoma AI, a few public datasets from 1 laboratory serve as those independent cohorts.

[初筛证据](https://europepmc.org/article/MED/43018943)

## FSD-Net: A Unified Skin-Tone-Aware Framework for Fair Skin Lesion Segmentation and Classification

摘要明确给出皮肤病变分割/分类任务、ViT/Swin深度学习模型、Fitzpatrick肤色分层、Equalized Opportunity差距及多数据集/消融/统计检验，五项标准均有直接证据。

证据层级：abstract

- algorithm：ViT-B/16 segmenta-tion backbone conditioned on a continuous skin tone score
- evaluation：Evaluated on ISIC-2017, ISIC-2018, PH2, and the patient-disjoint HAM10000 benchmark
- fairness：Equalized Opportunity gap of 0.025
- groups：underrepresentation of darker Fitzpatrick types
- medical：skin lesion segmentation and classification

[初筛证据](https://europepmc.org/article/PPR/PPR1370450)

## A Benchmark Protocol and Fairness Analysis Towards Open-Set EEG Seizure Type Classification

摘要明确给出临床任务（EEG癫痫类型分类）、被评估算法（EEG基础模型加七种开放集评分器）、显式公平性问题（逐受试者拒绝率不均、GHOST未显著改善逐受试者公平性）、分组定义（按受试者）及实证测量（AUROC、跨种子差异、Wilcoxon检验），五项标准均有据可查，属于带公平性审计的基准评估。

证据层级：abstract

- algorithm：applied to a partially fine-tuned EEG Foundation Model (EFM)
- evaluation：the best scorer (Mahalanobis) reaches a mean AUROC of 0.66
- fairness：GHOST does not significantly improve per-subject fairness over energy scoring
- groups：Per-subject rejection rates are highly uneven for all scorers
- medical：open-set recognition protocol for EEG seizure type classification on the Temple University Hospital Seizure Corpus

[初筛证据](https://arxiv.org/abs/2611.27783)

## Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness

摘要明确报告医疗分类任务、AI模型比较、性别公平性指标及交叉验证实证评估，符合五项纳入标准；属基准评测而非新方法。

证据层级：abstract

- algorithm：compare four TFMs: TabFM, TabPFN, TabDPT, and TabICL, against Logistic Regression and XGBoost
- evaluation：All models were evaluated using identical five-fold stratified cross-validation partitions
- fairness：20 metrics spanning predictive discrimination, sex-based fairness, probability calibration, and robustness
- groups：standardized protected sex attributes and outcome targets
- medical：ten WHO-aligned healthcare classification datasets across diverse disease domains

[初筛证据](https://europepmc.org/article/PPR/PPR1378235)

## Reliable Skin-Tone Fairness in Dermatology AI: From Lesion-Level Leakage to Tone-Adaptive Learning

摘要明确给出皮肤科AI、肤色分组、病灶级公平评估与预处理干预及定量结果，五项标准均有证据，建议纳入全文复核。

证据层级：abstract

- algorithm：tone-adaptive pipeline combining selective contrast enhancement with a novel risk-aware augmentation strategy
- evaluation：the tone-adaptive pipeline improved darker-skin sensitivity on PAD-UFES-20 from 0.655 to 0.714
- fairness：Skin-tone fairness remains a challenge in dermatology AI
- groups：both clinician-assigned and image-derived skin-tone information
- medical：particularly for darker skin where reduced lesion visibility and limited representation can affect classification performance

[初筛证据](https://europepmc.org/article/PPR/PPR1345750)

## Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation

摘要明确报道前列腺腺癌预后预测任务、机器学习算法、种族/族裔公平性问题（是否排除种族及亚组校准）、亚组定义以及交叉验证和时间划分的实证评估，五项标准均有直接证据。

证据层级：abstract

- algorithm：Discrete-time competing-risk models (four machine-learning algorithms and spline regression)
- evaluation：we assessed discrimination, calibration and net benefit against five established tools
- fairness：whether excluding race and ethnicity improves model fairness
- groups：compared subgroup performance with and without race and ethnicity
- medical：men diagnosed with prostate adenocarcinoma in 2010-2015

[初筛证据](https://europepmc.org/article/PPR/PPR1379256)

## Governed Auditing of Hidden Failure Slice Discovery in Emergency Department Admission Models Agnostic to Sensitive Attributes

摘要明确涉及急诊入院预测、多种机器学习模型、无敏感属性的失败切片审计与样本加权，并含嵌套及外部实证评估，五项标准均有直接证据。

证据层级：abstract

- algorithm：logistic regression, random forest, XGBoost and LightGBM
- evaluation：We analysed 204,247 Kaggle encounters using logistic regression
- fairness：Bias-aware Auditable Slices in Clinical Pre-processing
- groups：linking clinical rules and out-of-fold error signals to candidate qualification
- medical：localized failures in clinical models

[初筛证据](https://europepmc.org/article/PPR/PPR1363950)

## Predicting Depression Risk Using Machine Learning Among Students

摘要明确给出医学任务（学生抑郁风险预测）、被评估的机器学习模型、显式公平性问题（事后性别公平性评估）、分组属性（男/女学生）以及已实施的实证测量（跨组性能差异），属于任务特定的公平性审计且为阴性或无差异结果，符合入选条件。

证据层级：abstract

- algorithm：Three models were evaluated which are Logistic Regression, Random Forest, and XGBoost.
- evaluation：showed minimal performance differences across male and female students
- fairness：a transparent and fairness aware framework
- groups：performance differences across male and female students
- medical：predict the risk of non-clinical depression using publicly available Kaggle Dataset

[初筛证据](https://europepmc.org/article/PPR/PPR1362751)

## Design-based fairness monitoring for healthcare prediction with complex survey data.

摘要明确涉及医疗支出预测模型、随机森林算法、公平性指标、性别/种族/贫困分组以及基于MEPS的实证测量与趋势检验，五项证据齐全。

证据层级：abstract

- algorithm：Within each year, a Random Forest predicted high annual healthcare expenditure
- evaluation：We analyzed nine annual waves (2015-2023) of the Medical Expenditure Panel Survey (MEPS)
- fairness：We evaluated demographic parity and equalized odds for sex, race/ethnicity, and poverty status.
- groups：for sex, race/ethnicity, and poverty status
- medical：predicted high annual healthcare expenditure, defined as the top quartile among individuals with positive spending

[初筛证据](https://europepmc.org/article/MED/42914067)

## Routine to Emergency: A Machine Learning Approach for Predicting ED Visits Among Patients with T2D

摘要明确报告T2D患者急诊就诊预测模型，并对性别、种族和族裔亚组进行公平性评估，显示Hispanic/Latino及不同种族召回率差异，属于原始任务特定公平性评估，五项标准均有摘要证据。

证据层级：abstract

- algorithm：Six ML models were developed and compared.
- evaluation：Discrimination and recall were lower for Hispanic or Latino patients in the 0–30 day window.
- fairness：Fairness evaluation revealed consistent performance across sex subgroups.
- groups：largest groups being White (48.1%) and Black or African American (37.8%)
- medical：Emergency department (ED) visits among patients with type 2 diabetes (T2D)

[初筛证据](https://europepmc.org/article/PPR/PPR1358206)

## ECG foundation models share an age-related performance disparity that originates in the data, not the models

摘要明确报告临床ECG任务、四种基础模型、年龄/性别/种族分层评估及大规模外部验证，并测试多种缓解方法与对照，符合五项纳入标准；属原创任务特异性公平性评估而非综述。

证据层级：abstract

- algorithm：We probed frozen embeddings of four architecturally distinct ECG foundation models
- evaluation：thirteen cohorts on four continents (5.4 million analysed ECGs, 31 endpoints, six held-out cohorts)
- fairness：We measured demographic disparities across four ECG foundation models, tested whether mitigation removes them
- groups：stratified by age, sex and race
- medical：Electrocardiogram (ECG) foundation models are proposed for clinical use

[初筛证据](https://europepmc.org/article/PPR/PPR1357796)

## FairPneum: Improving Fairness in Pneumonia Diagnosis and Lesion Segmentation

摘要明确给出肺炎诊断/分割任务、FairPneum算法、公平性目标、敏感属性维度及在两个数据集上的实证评估，符合五条筛查标准；具体属性类别待全文确认。

证据层级：abstract

- algorithm：Machine learning-based computer-aided diagnostic systems
- evaluation：demonstrate significant improvements in both performance and fairness on the public COVID-19 chest X-ray dataset and an in-house pneumonia CT dataset
- fairness：enhance fairness in learning from biased datasets
- groups：across different attributes while addressing the dependency between different sensitive attributes
- medical：pneumonia diagnosis and lesion segmentation

[初筛证据](https://papers.miccai.org/miccai-2026/0371-Paper0602.html)

## MelanoFusion: An Explainable and Uncertainty-Aware Hybrid CNN–Transformer Framework for Dermoscopic Melanoma Detection

摘要明确为黑色素瘤皮肤镜检测AI框架，包含公平性表征学习与年龄/性别亚组敏感性分析，并报告多数据集实证评估，满足五项纳入标准。

证据层级：abstract

- algorithm：It combines EfficientNetV2-S and Swin Transformer encoders with cross-attention
- evaluation：subgroup analysis showed significant sensitivity differences across age groups but not sex
- fairness：integrating explainability, uncertainty estimation, and fairness-oriented representation learning for melanoma detection
- groups：significant sensitivity differences across age groups but not sex
- medical：Melanoma is an aggressive skin cancer requiring early detection

[初筛证据](https://europepmc.org/article/PPR/PPR1370178)

## A Multi-Model Framework for Explainable Sepsis Mortality Prediction With Dynamic Fairness and Drift Analysis.

摘要明确给出临床任务（脓毒症死亡预测）、被评估的多种机器学习模型、动态公平性/差距监测问题、16个交叉子群设定，以及在MIMIC-IV与eICU上实施的量化评估（TPR/FPR/FOR差距、Wilson区间、漂移实验），五项标准均有原文证据。

证据层级：abstract

- algorithm：the LSTM achieves an AUC of 0.884 (95% CI: 0.859-0.908) on a held-out test set
- evaluation：A cross-institutional eICU fairness audit reveals measurable per-hospital variability (TPR gap 0.134, FPR gap 0.060, FOR gap 0.032)
- fairness：reframes algorithmic fairness as a dynamic, lifecycle property rather than a static deployment checkpoint
- groups：across 15 retraining cycles and 16 intersectional subgroups
- medical：improve risk prediction and resource allocation in critical care

[初筛证据](https://europepmc.org/article/MED/43056270)

## AEGIS: Anatomy-Embedded Group-Invariant Segmentation for Fair Medical Foundation Models

摘要明确涉及HNSCC分割、SAM类基础模型适配、亚组差异与群体公平、性别/部位属性及多中心与OOD实验，五项纳入标准均有直接证据。

证据层级：abstract

- algorithm：we propose AEGIS Anatomy-Embedded Group-Invariant Segmentation, a novel framework
- evaluation：Extensive experiments on an in-house multi-center HNSCC cohort and external out-of-distribution (OOD) benchmarks demonstrate
- fairness：favorable empirical trade-off between segmentation accuracy and group fairness
- groups：preserving essential biological variations (e.g., gender-specific anatomy) while suppressing non-biological noise (e.g., site-specific scanner variations)
- medical：adapting generalist models for equitable Head and Neck Squamous Cell Carcinoma (HNSCC) segmentation

[初筛证据](https://papers.miccai.org/miccai-2026/0036-Paper0597.html)

## FairGE: Gated Expert Routing for Intersectional Fairness in Medical Foundation Models

摘要明确针对医学基础模型的交叉子群公平性，提出训练期缓解方法并在两个医学基准上实证评估，五项标准均有直接证据；但结论仍需全文复核。

证据层级：abstract

- algorithm：we propose Fair Gated-Expert adaptation with multi-attribute gating (FairGE), a fairness-aware adaptation framework for medical foundation models
- evaluation：Experiments on two representative medical benchmarks, HAM10000 and Harvard-FairVLMed
- fairness：demonstrate that FairGE consistently reduces both marginal and intersectional disparities, improves worst-group performance
- groups：intersectional subgroups defined by multiple demographics
- medical：Medical foundation models are increasingly used as generic visual backbones for downstream diagnosis

[初筛证据](https://papers.miccai.org/miccai-2026/0369-Paper2301.html)

## Controllable Generation of Diverse Dermatological Imagery for Fair and Efficient Malignancy Classification

摘要明确给出皮肤恶性肿瘤分类、生成式算法、肤色公平性、肤色分组及 DDI/F17k 实证评估，五项标准均有证据，故建议纳入。

证据层级：abstract

- algorithm：We introduce cgDDI (Controllable Generation of Diverse Dermatological Imagery), a hybrid framework
- evaluation：we achieve malignancy classification accuracy of 86.4% under synthetic-only training and 90.9% state-of-the-art performance with real data fine-tuning, alongside leading fairness metrics
- fairness：equitable performance across diverse populations
- groups：especially for underrepresented skin tones and rare diseases
- medical：malignancy classification accuracy of 86.4% under synthetic-only training

[初筛证据](https://papers.miccai.org/miccai-2026/0203-Paper1473.html)

## BMR-Restormer: A transformer-based blind inpainting network for ultrasound marker removal.

摘要明确报告超声标记伪影导致模型关注伪特征并在下游任务出现性能差异，同时提出预处理式标记去除方法并给出实证评估；但未涉及人口学公平属性，需全文确认。

证据层级：abstract

- algorithm：we propose the BMR-Restormer network specifically optimized for ultrasound marker removal
- evaluation：we conducted three downstream tasks (classification, segmentation, and detection) under different training-testing configurations
- fairness：these overlays introduce substantial bias in deep learning models
- groups：models trained on marker-containing data had markedly lower generalization performance when applied to marker-free images
- medical：commonly embedded in clinical ultrasound images to aid visual diagnosis

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42551183/)

## When multi-institutional dataset aggregation masks shortcut-like behavior in Foundation Models for medical imaging.

摘要明确以乳腺X线摄影分类为临床任务，评估基础模型嵌入和下游分类器的数据集/年龄相关差异，报告捷径样机制并实证比较多种缓解方法，满足五项证据标准。

证据层级：abstract

- algorithm：pretrained image encoders as feature extractors
- evaluation：dataset identity is readily recoverable from Foundation Model embeddings
- fairness：substantial disparities in error rates, confidence, and calibration across datasets
- groups：ten datasets spanning diverse acquisition pipelines, populations, and geographic regions
- medical：mammography classification across ten datasets

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42641372/)

## Anatomical and spectral foundation of skin pigmentation bias in optical oximetry

摘要明确以脉搏血氧为临床任务，按Fitzpatrick皮肤类型评估色素相关测量偏差，并用3016次光声扫描在41个波长上做实证机制分析，符合偏见机制与公平性评估的纳入条件。

证据层级：abstract

- algorithm：OA spectra, oxygen saturation estimates, responses to physiological interventions, and associations with skin pigmentation were evaluated
- evaluation：A total of 3016 spatially resolved scans were obtained.
- fairness：Skin pigmentation was strongly associated with superficial optoacoustic signal intensities and oxygenation measurements, with the greatest bias at shorter wavelengths.
- groups：n=46 healthy volunteers representing all 6 Fitzpatrick skin types
- medical：Monitoring hemoglobin oxygen saturation is a cornerstone of patient care across a wide range of clinical settings

[初筛证据](https://europepmc.org/article/PPR/PPR1376789)

## CIPHER: Causal Intervention Pathways for Healthcare Equity and Robustness

摘要明确以医学诊断深度学习为对象，针对race/sex等敏感子组差异，提出扩散生成反事实数据增强方法，并在胸片和皮肤镜基准上实证降低最差组差异35.8%，五项标准均有直接证据。

证据层级：abstract

- algorithm：CIPHER utilizes a diffusion backbone equipped with classifier-free guidance and null-text inversion
- evaluation：We tested CIPHER using chest X-ray and dermoscopy benchmarks across both standard and shifted data distributions
- fairness：substantial performance disparities across sensitive subgroups
- groups：sensitive subgroups (e.g., race, sex)
- medical：Deep learning models for medical diagnosis

[初筛证据](https://papers.miccai.org/miccai-2026/0168-Paper2601.html)

## Transforming Pixels to Phenomics-based Representations for Generalizable Medical AI: Findings from the International AID-MRI Study

摘要给出HCM分类、AI分类器、按性别/种族及扫描仪域的压力测试与AUC结果，并用4D表型表征缓解捷径学习；五项证据均可定位，建议纳入全文复核。

证据层级：abstract

- algorithm：We trained HCM classifiers using both original CMR pixel data and 4D phenomics representations
- evaluation：4D phenomics models maintained robust performance (AUC, 0.97–0.99) across all stress tests
- fairness：systematically tested their ability to generalize across scanner vendor, scanner model, and the sex and race of participants
- groups：the sex and race of participants
- medical：644 with hypertrophic cardiomyopathy \[HCM\] and 447 without cardiomyopathy

[初筛证据](https://europepmc.org/article/PPR/PPR1377424)

## Robust Mitigation of Age-Dependent Confounding Effects via Sample-Difficulty Decorrelation

摘要明确涉及医学影像分类、年龄相关性能差异、训练期去相关方法及两套数据集的实证评估，五项标准均有直接证据。

证据层级：abstract

- algorithm：we characterize model-perceived difficulty and model its age-dependent trends
- evaluation：Across two radiology datasets, our approach reduces age-dependent true- and false-positive disparities
- fairness：mitigates the effects of age-dependent confounding
- groups：age acts as a confounder, linking imaging morphology with disease prevalence
- medical：Age-dependent performance disparities in medical image classification

[初筛证据](https://papers.miccai.org/miccai-2026/0904-Paper2145.html)

## Fair Curriculum Learning for Concept Bottleneck Models in Dermatology

摘要明确给出皮肤科CBM的肤色组间差异、训练中公平干预及SkinCon分组量化结果，五项证据齐全，建议纳入。

证据层级：abstract

- algorithm：We introduce Fair Curriculum CBM, a four-phase curriculum learning approach
- evaluation：improves lowest-group F1 by 63% (0.270→0.441, p&lt;0.001) and reduces performance gaps by 44%
- fairness：orders training by fairness objectives, including balanced foundation, demographic parity, equalized odds, and performance parity
- groups：On SkinCon (3230 images, 6 Fitzpatrick types)
- medical：Black box deep learning models for dermatology show performance disparities across skin types, with darker-skinned patients experiencing lower diagnostic performance.

[初筛证据](https://papers.miccai.org/miccai-2026/0368-Paper3379.html)

## Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias

摘要明确给出多视网膜病变筛查任务、基础模型评估、年龄/性别/居住地公平性维度及全国基准实证评估，符合五项纳入标准；但具体亚组结果需全文确认。

证据层级：abstract

- algorithm：We evaluate three foundation model families
- evaluation：We evaluate three foundation model families—retina-specific models, general medical vision-language models (VLMs), and general-purpose backbones across three dimensions
- fairness：Algorithmic Fairness (age, sex, and residency)
- groups：age, sex, and residency
- medical：early multi-retinopathy screening using color fundus photographs

[初筛证据](https://papers.miccai.org/miccai-2026/0094-Paper4580.html)

## Group-Conditioned Representation Modulation for Fair Skin Disease Diagnosis

摘要同时给出皮肤病诊断任务、模型性能差异、群体条件公平干预和实证结果，五项纳入标准均有直接证据，建议进入全文复核。

证据层级：abstract

- algorithm：Training models on heterogeneous medical data often results in performance disparities across demographic groups.
- evaluation：Experiment results demonstrate that the proposed approach consistently reduces inter-group performance gaps
- fairness：consistently reduces inter-group performance gaps while maintaining competitive overall accuracy
- groups：each group defines a performance objective within a shared backbone
- medical：In skin disease diagnosis, these disparities are particularly challenging

[初筛证据](https://papers.miccai.org/miccai-2026/0436-Paper1968.html)

## Fairness Beyond Demographics: Optimizing Performance Across Appearance-Based Hidden Cohorts in Medical Imaging

摘要明确针对医学影像模型，提出LHCF训练范式并以图像外观聚类发现隐藏队列、优化公平性，且在HIDFairBench上评估单/多人口属性，五项标准均有明确证据；具体任务与实验细节待全文确认。

证据层级：abstract

- algorithm：introducing the label-free hidden-cohort fairness (LHCF) training paradigm
- evaluation：We demonstrate on our proposed fairness benchmark, HIDFairBench, that LHCF provides state-of-the-art fairness results
- fairness：optimizes fairness across latent subpopulations discovered from image appearance
- groups：clustering images into $K$ appearance‑based cohorts
- medical：Medical image analysis models can exhibit performance disparities across patient subgroups

[初筛证据](https://papers.miccai.org/miccai-2026/0370-Paper4959.html)

## Demographic Encoding is Not Exposure: Fairness and Privacy in Chest X-ray Foundation Models

摘要明确给出胸片诊断任务、基础模型与分类头、人口学编码及年龄相关诊断公平性差距、年龄亚组和统计性实证评估，五项标准均有直接证据。

证据层级：abstract

- algorithm：trained 200 linear or multilayer-perceptron (MLP) heads on frozen BiomedCLIP, DINOv2 and RAD-DINO embeddings
- evaluation：all 72 CheXpert associations were statistically equivalent to zero
- fairness：measuring demographic encoding, diagnostic fairness gaps and membership-inference vulnerability
- groups：Erasing linearly decodable demographics left leakage unchanged but reduced age-related underdiagnosis gaps
- medical：audited them on CheXpert and NIH ChestX-ray14

[初筛证据](https://arxiv.org/abs/2611.31014)

## Machine Learning Classification of Psychosis Using Acoustic Speech Features: Illustrating the Assessment Methodology in a Correctional Setting.

摘要明确给出临床任务（语音识别精神病性症状/抗精神病药处方）、被评估的ML模型、以子组一致性为目标的公平性评估、按人口学子组划分的分析单元，以及准确率/AUC与子组SHAP的经验性测量，五项标准均有直接证据，故建议纳入并交由人工核验全文。

证据层级：abstract

- algorithm：Performances of different algorithms and an ensemble model were evaluated overall
- evaluation：The ensemble model produced the highest overall accuracy (76.1%, AUC = 0.826) and generally performed consistently across subgroups (75.2%-78.3%)
- fairness：as a fairness evaluation of consistency across groups
- groups：each full-sample model was evaluated separately within demographic subgroups
- medical：train speech-based ML models to distinguish individuals who were prescribed antipsychotic treatment

[初筛证据](https://europepmc.org/article/MED/43079883)

## Leakage-Free Is Not Confounder-Free: What a Patient-Level Split Cannot Certify About a Medical Imaging Benchmark

摘要同时给出乳腺热成像诊断任务、被评估的影像模型、对混杂变量可解码性与诊断分数依赖的偏倚测量问题、按采集日期定义的组别，以及236例患者级实证审计，五项证据均有明确摘录，属原创的基准偏倚审计，阴性结论亦可。

证据层级：abstract

- algorithm：above every imaging arm we evaluated (best 0.949)
- evaluation：On 236 patients under a strict patient-disjoint protocol, the acquisition date alone predicts malignancy at AUROC 0.980
- fairness：whether it can be decoded from the images, whether diagnostic scores depend on it
- groups：which limits reliable evaluation within recorded acquisition-date groups
- medical：the public dataset on which most machine-learning results in breast thermography rest

[初筛证据](https://arxiv.org/abs/2611.27585)

## Are Foundational Models Less Biased Than Specialized Models? An Ultrasound Study

摘要明确报告产前超声任务、基础模型与监督模型对比、临床/采集亚组偏差画像及实证评估，符合五项纳入标准；属于原创任务特异性公平性评估。

证据层级：abstract

- algorithm：SSL-pretrained FMs and a CS baseline fine-tuned on identical data
- evaluation：Using visual radar-based bias profiles spanning a comprehensive set of clinical and acquisition subgroups
- fairness：FMs reproduce the bias profile of their CS counterpart
- groups：a comprehensive set of clinical and acquisition subgroups
- medical：spontaneous preterm birth (sPTB) prediction and fetal scan weight estimation

[初筛证据](https://papers.miccai.org/miccai-2026/0069-Paper4565.html)

## Evidence of limited biases in probed language-based assessments.

摘要明确包含临床心理病理评估任务、LLM嵌入+岭回归算法、偏差检验问题、既定社会人口学分组及实证误差分析，并报告降采样缓解结果，五项标准均有直接证据。

证据层级：abstract

- algorithm：converted these descriptions to numeric representations using large-language-model-generated embeddings and applied ridge regression to predict symptom severity
- evaluation：We collected open-ended mental health descriptions from 1,260 participants
- fairness：exhibit systematic biases that could undermine their clinical utility
- groups：sociodemographic factors (gender, age, education, employment, and income)
- medical：validated depression (Patient Health Questionnaire-9) and anxiety (Generalized Anxiety Disorder Scale-7) scores

[初筛证据](https://europepmc.org/article/MED/43002526)

## Large Language Models' Simulation of Patient Comprehension of Discharge Summaries: Multimodel Evaluation Study.

摘要明确给出临床任务（出院小结患者理解）、被评估算法（4个LLM）、公平性问题（模拟性能是否在人口亚组间公平）、定义的分组属性（教育、性别、就医使用）以及实际实施的量化评估（MAE与序数距离的亚组比较），五项标准均有直接证据，且属原创的亚组公平性评测设计。

证据层级：abstract

- algorithm：We evaluated 4 contemporary LLMs, GPT-4.1, GPT-5.2, Claude Sonnet 4.5, and Opus 4.6
- evaluation：Model-human alignment was measured using modal mean absolute error and expected absolute ordinal distance.
- fairness：We further examined whether persona-based simulation performance was equitable across subgroups
- groups：personas defined by education, gender, and health care use
- medical：Participants answered 10 questions for discharge summaries that varied in length and medical complexity.

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42912964/)

## Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases

摘要明确给出CKD可预防住院预测任务、四种ML模型、种族公平性评估问题、黑人/白人分组及分亚组AuROC与FNR实测结果，五项证据均具备，属原始任务特异公平性审计（含负向/差异发现）。

证据层级：abstract

- algorithm：Logistic regression (LR), random forest (RF), XGBoost, and k-nearest neighbors (KNN) models were used
- evaluation：FNRs are more significant in white patients
- fairness：while evaluating racial disparities in model performance
- groups：The false negative rates (FNR) in the white population were higher across different models
- medical：predict 90-day preventable admissions in CKD patients

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

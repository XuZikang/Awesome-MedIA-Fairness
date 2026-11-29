# 文献候选七日汇总 · 2026-11-22—2026-11-28

主题为规则建议或机器分析结果；候选不等同于正式收录。

## Bias Mechanisms and Measurement

- [Implications of Image-Level Duplication in Public Glaucoma Datasets.](https://europepmc.org/article/MED/43018943) · 建议纳入，待审核 · `p-13cc881c6ffbf754dbd7`
  该研究审计了三个哈佛青光眼公开数据集（Harvard-GDP、Harvard-GF、Harvard-FairVision）的独立性：通过记录链接与逐张图像比对，确认大量OCT视盘体积在不同数据集间重复分发（至少占Harvard-GF的31%）；并量化数据泄漏对分类器AUC的虚高影响，发现该虚高在各种族亚组中普遍存在，可能掩盖公平性差距。
- [Applications of Fairness Training in Artificial Intelligence to Ophthalmic Disease Diagnosis using External Eye Photographs](https://europepmc.org/article/PPR/PPR1363752) · 建议纳入，待审核 · `p-21b44eb38a70c944169c`
  该研究利用马萨诸塞眼耳医院9,878名患者的40,687张外眼照片，构建并评估深度学习与视觉语言模型（WResNet、EfficientNet、ViT、LLaVA）用于糖尿病视网膜病变、晚期AMD和青光眼的二分类诊断，以AUC衡量性能，并以公平性缩放AUC（ES-AUC）量化性别、种族和族裔差异，同时比较五种公平性训练策略的缓解效果。
- [Pixel-based skin tone estimation on dermoscopy: A dual-rater MST benchmark and feasibility study on lighter skin tones.](https://europepmc.org/article/MED/43084496) · 建议纳入，待审核 · `p-3c38e4d1084942aeb323`
  发布MST-Derm：500张ISIC 2018皮肤镜图像的双标注者Monk肤色（MST）标注基准，并评估三种像素级MST估计流程（调色板匹配、稳健颜色统计、一维色度标量投影）。结果显示仅达中等一致性，且因皮肤镜光照压缩色域、数据集偏向浅肤色，现有方法不足以自动标注；作者指出肤色标注是皮肤科AI公平性审计与偏差缓解的前提。
- [FSD-Net: A Unified Skin-Tone-Aware Framework for Fair Skin Lesion Segmentation and Classification](https://europepmc.org/article/PPR/PPR1370450) · 建议纳入，待审核 · `p-3daf0c4282bca4f685cf`
  提出FSD-Net，在皮肤病变分割与分类两阶段同时考虑肤色公平性：用连续肤色评分经FiLM调制ViT分割骨干，并以分割ROI训练Swin分类器；在ISIC、PH2和HAM10000上报告Dice、分类准确率及Equalized Opportunity差距，并做消融和统计检验。
- [A Benchmark Protocol and Fairness Analysis Towards Open-Set EEG Seizure Type Classification](https://arxiv.org/abs/2611.27783) · 建议纳入，待审核 · `p-42d870d33e88b77adb87`
  该文针对EEG癫痫发作类型分类，提出首个开放集识别基准协议，基于TUSZ v2.0.3按临床分类学以受试者数量划分已知/未知类别，在部分微调的EEG基础模型上比较七种事后开放集评分器，采用受试者不相交的留一类协议并报告逐受试者拒绝率差异与Wilcoxon检验等公平性分析。
- [Reliable Skin-Tone Fairness in Dermatology AI: From Lesion-Level Leakage to Tone-Adaptive Learning](https://europepmc.org/article/PPR/PPR1345750) · 建议纳入，待审核 · `p-53d198d32447f559a258`
  提出面向皮肤色调的预处理流程（选择性对比增强与风险感知增强），并在HAM10000、PAD-UFES-20和Fitzpatrick17k上评估。建立病灶分组分层评估协议，量化病灶级泄漏对性能的影响，指出亮度代理不可靠，并发布leakaudit工具。
- [Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256) · 建议纳入，待审核 · `p-5ca48dbd0d18fdc259a9`
  基于SEER 130,634例前列腺腺癌患者，构建离散时间竞争风险机器学习模型（四种算法及样条回归），联合预测1–10年前列腺癌特异、其他原因和全因死亡，并在交叉验证与时间划分下评估判别、校准与净获益；重点检验纳入/排除种族和族裔变量对模型公平性及各族裔亚组校准的影响。
- [Governed Auditing of Hidden Failure Slice Discovery in Emergency Department Admission Models Agnostic to Sensitive Attributes](https://europepmc.org/article/PPR/PPR1363950) · 建议纳入，待审核 · `p-802f852b1e8f331fe15d`
  提出BASiC与ASAP可审计流程，在急诊入院预测模型中不依赖敏感人口学属性，利用临床规则与折外误差信号发现失败切片，并进行候选筛选和样本加权；在Kaggle、RIPAS与NHAMCS数据上评估多种模型并做外部验证。
- [HIV-PrivFed: Privacy-Utility-Fairness-Aware Federated Learning for HIV Risk Stratification and Testing Prioritization Under Non-IID Clinical Heterogeneity.](https://europepmc.org/article/MED/43028461) · 建议纳入，待审核 · `p-a4d951a2b8b867906d60`
  在Sialon-II（13个欧洲城市男男性行为者队列，13个自然客户端）上，比较本地训练、FedAvg、FedProx与所提出的差分隐私FedProx算法HIV-PrivFed，用于HIV风险分层与检测优先级排序，并进行客户端级公平性审计（仅审计不施加约束）。结果显示隐私预算远松于名义目标，客户端级公平性估计不确定性高，效用与有意义的隐私保证难以兼得。
- [Design-based fairness monitoring for healthcare prediction with complex survey data.](https://europepmc.org/article/MED/42914067) · 建议纳入，待审核 · `p-afe7ffeed3546c2df3d8`
  该研究提出基于复杂抽样设计的公平性监测框架，利用2015-2023年MEPS数据预测高额医疗支出，并按性别、种族/族裔和贫困状态评估demographic parity与equalized odds，估计设计基础置信区间及时间趋势。
- [Explainable, Uncertainty-Aware Ensemble Learning for Brain Tumor Classification from MRI with a Simulated Fairness Audit](https://europepmc.org/article/PPR/PPR1365579) · 待核验 · `p-c081b58879d4f9838b0c`
  该工作将五种CNN与ViT-B/16经逻辑回归元学习器集成为脑MRI肿瘤分类模型，报告准确率、AUC与校准误差，并用定位准确率、Pointing Game与AOPC对LIME/SHAP/Grad-CAM解释打分，辅以蒙特卡洛Dropout不确定性。因缺少患者元数据，作者按流行病学先验模拟年龄与性别标签开展公平性审计，报告各模型亚组差距约1%–4%。
- [Routine to Emergency: A Machine Learning Approach for Predicting ED Visits Among Patients with T2D](https://europepmc.org/article/PPR/PPR1358206) · 建议纳入，待审核 · `p-cc9092de484d4c94f075`
  基于电子健康记录的多类特征构建六种机器学习模型，预测2型糖尿病患者30/60/90天急诊就诊，比较AUC等性能并开展性别、种族和族裔亚组公平性评估，发现Hispanic/Latino及部分种族群体的召回率差异。
- [ECG foundation models share an age-related performance disparity that originates in the data, not the models](https://europepmc.org/article/PPR/PPR1357796) · 建议纳入，待审核 · `p-e68fcceb7a02de0b9211`
  该研究在四大洲13个队列、540万份心电图上评估四种ECG基础模型的年龄、性别和种族差异，发现差异主要集中在年龄且外部可复现；后处理校正、扩大训练集和低秩微调均未消除，未训练网络与经典模型也可复现，提示差异源于数据与任务而非模型。
- [MelanoFusion: An Explainable and Uncertainty-Aware Hybrid CNN–Transformer Framework for Dermoscopic Melanoma Detection](https://europepmc.org/article/PPR/PPR1370178) · 建议纳入，待审核 · `p-fd455cc2a36673f35d55`
  提出MelanoFusion混合CNN–Transformer框架，结合可解释性、不确定性估计与面向公平性的表征学习用于皮肤镜黑色素瘤检测，并在三个数据集上评估判别、校准、不确定性和年龄/性别亚组表现。
- [A Multi-Model Framework for Explainable Sepsis Mortality Prediction With Dynamic Fairness and Drift Analysis.](https://europepmc.org/article/MED/43056270) · 建议纳入，待审核 · `p-3f9a2ee2dec669d59e15`
  该研究将算法公平性重构为随模型重训练演化的动态生命周期属性，基于MIMIC-IV构建多模型脓毒症死亡预测框架（LSTM AUC 0.884），在15轮重训练与16个交叉子群上同步监测TPR/FPR/FOR差距，比较静态重加权与动态自适应公平控制器，并在eICU做跨机构公平审计与SHAP稳定性分析。
- [FairGE: Gated Expert Routing for Intersectional Fairness in Medical Foundation Models](https://papers.miccai.org/miccai-2026/0369-Paper2301.html) · 建议纳入，待审核 · `p-d8402c52ef989994698a`
  提出FairGE，一种面向医学基础模型的多属性门控专家适配框架，通过分布感知混合专家与多属性对抗净化，缓解交叉子群样本稀疏和敏感属性泄漏，在HAM10000与Harvard-FairVLMed上降低边缘及交叉群体差异并提升最差组性能。
- [Multiview Integration for Robust Echocardiographic Embeddings: Accessible AI for Clinical Practice.](https://pubmed.ncbi.nlm.nih.gov/43050803/) · 建议纳入，待审核 · `p-0aed599c7fa1f8e12a36`
  该研究构建基于transformer的多视角超声心动图编码器，将多个视频整合为统一的检查级向量嵌入，并在21项二分类任务上评估。作者引入对抗学习以降低嵌入对人口学捷径（性别、种族）的依赖，并系统改变对抗权重，考察可预测性与临床性能之间的权衡，结果为仅在强权重下降低性别与种族可预测性且临床性能显著受损。
- [Artificial intelligence for equitable precision in head and neck cancer care](https://europepmc.org/article/PPR/PPR1374734) · 机器建议排除，待抽查 · `p-25b3f6f3cdfa6f263c8b`
  致编辑信，讨论AI在头颈癌放疗自动分割、自适应放疗、口腔癌筛查及HPV分层中的应用，并笼统建议跨人群、设备和亚组验证与监测，但未提供具体公平性指标或实证评估。
- [BMR-Restormer: A transformer-based blind inpainting network for ultrasound marker removal.](https://pubmed.ncbi.nlm.nih.gov/42551183/) · 建议纳入，待审核 · `p-3295b40be2839e3ffd5b`
  提出BMR-Restormer用于超声图像人工标记去除，结合MGTA/MWSA与渐进学习；并评估标记造成的模型偏倚，显示含标记训练模型在无标记图像上分类、分割和检测性能显著下降。
- [Development and validation of early warning scores predicting 24 h mortality addressing intercurrent medical interventions in Denmark: a multicentre retrospective cohort study of 2·08 million hospital encounters.](https://pubmed.ncbi.nlm.nih.gov/42988715/) · 待核验 · `p-515324d349beb4aea4b7`
  丹麦15家医院208万次成人就诊的回顾性队列，比较NEWS、简化NEWS、DEWS与XGBoost模型预测24小时全因死亡的临床净获益，并用倾向评分加权缓解干预偏倚；按初始NEWS风险层分析效果异质性。
- [Self-report label bias in machine learning screening for undiagnosed diabetes: development, validation and offline on-device deployment of an interpretable HbA1c-anchored tool.](https://pubmed.ncbi.nlm.nih.gov/43033525/) · 待核验 · `p-8e1089bbb872533b5f51`
  基于NHANES与BRFSS数据，量化自报糖尿病诊断标签如何改变筛查模型优先人群，发现该标签部分编码就医可及性；采用正-未标记学习校正BRFSS模型，并开发、验证可解释的HbA1c锚定筛查工具（EBM），在同等转诊率下与指南规则比较并做外部验证。
- [When multi-institutional dataset aggregation masks shortcut-like behavior in Foundation Models for medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42641372/) · 建议纳入，待审核 · `p-b450c1e3be8d7e77257b`
  研究乳腺X线摄影分类中基础模型特征在十个异质数据集聚合训练下的捷径样行为：数据集身份可从嵌入中恢复，临床标签可分性较低，并出现数据集依赖的错误率、置信度与校准差异；进一步比较对抗训练、最差组优化和平衡微调的缓解效果。
- [Anatomical and spectral foundation of skin pigmentation bias in optical oximetry](https://europepmc.org/article/PPR/PPR1376789) · 建议纳入，待审核 · `p-dbb8ad0d041291c72225`
  该研究用深度分辨光声成像，在46名覆盖6种Fitzpatrick皮肤类型的健康志愿者中，评估41个波长下血氧测定的皮肤色素相关偏差；发现表皮信号与黑色素吸收及皮肤类型强相关，短波长偏差最大，而肌肉氧合受皮肤类型影响较小。
- [CIPHER: Causal Intervention Pathways for Healthcare Equity and Robustness](https://papers.miccai.org/miccai-2026/0168-Paper2601.html) · 建议纳入，待审核 · `p-eeaf2cb426e9dc3b77fa`
  提出CIPHER框架，用结构因果模型刻画敏感属性影响医学影像的四条路径，并借助扩散模型与无分类器引导生成反事实样本进行多路径干预。在胸片和皮肤镜基准上，最差组差异平均降低35.8%，总体诊断准确率提升。
- [Out-of-Distribution Generalization of Pretrained Multi-Label Chest X-Ray Classifiers: A Retrospective External Validation of Seven Models.](https://pubmed.ncbi.nlm.nih.gov/43088946/) · 待核验 · `p-f5cf16c3a35d51ee6416`
  回顾性外部验证7个预训练胸片多标签分类器在巴西BRAX 18,424例研究上的分布外表现：宏AUROC较同分布下降6.0–11.4个百分点，默认输出校准与操作点无法迁移，重校准后ECE降至0.001–0.003；另报告年龄组及前后位、后前位摄片的分层AUROC差异，并建议本地验证与分层报告。
- [Transforming Pixels to Phenomics-based Representations for Generalizable Medical AI: Findings from the International AID-MRI Study](https://europepmc.org/article/PPR/PPR1377424) · 建议纳入，待审核 · `p-f601c24e9402da55151a`
  研究利用国际AID-MRI队列的cine CMR，比较原始像素与4D心脏形态/形变表型表征训练的HCM分类器，在扫描仪厂商、型号及参与者性别和种族等压力测试下评估泛化，报告表型表征保持较高AUC。
- [Robust Mitigation of Age-Dependent Confounding Effects via Sample-Difficulty Decorrelation](https://papers.miccai.org/miccai-2026/0904-Paper2145.html) · 建议纳入，待审核 · `p-f8792168c048c56497d6`
  提出针对医学影像分类中年龄混杂的稳健缓解框架：按标签条件建模样本难度并对年龄–难度趋势去相关，结合Huber加权与年龄覆盖分数，在两套放射学数据上降低年龄相关的真阳性/假阳性差异并保持AUC。
- [Correcting historical bias in machine learning predictions of healthcare utilization in India.](https://europepmc.org/article/MED/43050464) · 建议纳入，待审核 · `p-7abe2e1b40324a466501`
  该研究使用印度LASI队列55,698名老年人数据，分别在全人群与无未满足医疗需求子样本上训练梯度提升模型，预测门诊与住院服务利用，并按收入、种姓等社会经济亚组比较预测差异，结合SHAP解释与WHO-CHOICE单位成本估算全国费用影响，指出历史就医可及性不平等可能造成预测偏差。
- [Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias](https://papers.miccai.org/miccai-2026/0094-Paper4580.html) · 建议纳入，待审核 · `p-9cb5ea11e1ab547a2ef9`
  提出OphFM-bench全国性眼底照片基准，覆盖27省逾50万成人，评估视网膜专用、通用医学视觉语言及通用骨干三类基础模型在筛查效率、地理泛化和算法公平性（年龄、性别、居住地）上的表现，并揭示低患病率地区高AUC掩盖假阳性负担的校准差距。
- [Group-Conditioned Representation Modulation for Fair Skin Disease Diagnosis](https://papers.miccai.org/miccai-2026/0436-Paper1968.html) · 建议纳入，待审核 · `p-aaa2c7f2ea357cdbb78f`
  提出组条件表征调制框架，针对共享骨干下群体特定特征表达不足的问题，识别与群体缺乏稳定对齐的表征成分并选择性调制，在不改变网络结构的情况下缩小皮肤病诊断的组间性能差距，实验显示总体准确率仍具竞争力。
- [Fairness Beyond Demographics: Optimizing Performance Across Appearance-Based Hidden Cohorts in Medical Imaging](https://papers.miccai.org/miccai-2026/0370-Paper4959.html) · 建议纳入，待审核 · `p-093d51b952e8b4d0c97a`
  提出无标签隐藏队列公平性（LHCF）训练范式：按图像外观将样本聚类为K个队列，在隐藏子群上优化公平性，以缓解多人口属性组合稀疏问题；并构建HIDFairBench，报告单/多人口属性上的公平性结果。
- [Demographic Encoding is Not Exposure: Fairness and Privacy in Chest X-ray Foundation Models](https://arxiv.org/abs/2611.31014) · 建议纳入，待审核 · `p-0d1d397a10b629728f60`
  该研究在CheXpert与NIH ChestX-ray14上，用200个线性/MLP头探测BiomedCLIP、DINOv2和RAD-DINO冻结嵌入的人口学编码、诊断公平性差距与成员推断泄漏。人口学编码几乎不能解释患者脆弱性差异；擦除线性可解码人口学信息未改变泄漏，却缩小年龄相关诊断不足差距，泄漏更依赖头容量与训练时长。作者据此主张公平性与隐私应分开审计。
- [Mind the Gap: Data Completeness and Federated Medical AI for Equitable Transplant Optimization](https://europepmc.org/article/PPR/PPR1375659) · 相关，待核实是否纳入 · `p-1e8fa096e2e945443db7`
  该文以美国器官分配登记数据做回顾性描述性案例，考察在肾脏分配中纠正含种族的估算肾小球滤过率计算后的公平性变化：黑人成人等待名单候选者死亡供肾移植率从2021年每100患者年20.8升至2024年26.5，14,701例等待时间修正恢复中位1.7年。作者据此主张联邦医学AI需在隐私保护协作之外同时解决决策相关信息完整性问题。
- [AI, Bias, and Inclusion: A Two-Phase Mixed-Methods Study of Gender Bias, Awareness, and Trust in Artificial Intelligence](https://arxiv.org/abs/2611.32869) · 机器建议排除，待抽查 · `p-72beeced9ebb28d42abb`
  该研究以ChatGPT生成的四国职业叙事为对象，结合计算内容分析与学生认知调查，考察职业性别关联及对AI偏见、信任和EDI的看法；属于通用AI公平性研究，不涉及临床任务。
- [Machine Learning Classification of Psychosis Using Acoustic Speech Features: Illustrating the Assessment Methodology in a Correctional Setting.](https://europepmc.org/article/MED/43079883) · 建议纳入，待审核 · `p-8d909e34930f49d314e1`
  利用监狱常规健康筛查的自然语音录音训练语音机器学习模型，区分是否被处方抗精神病药物，以筛查精神病性症状。比较多种算法与集成模型的整体性能，并对每个全样本模型在人口学子组内单独重评，作为跨组一致性公平性评估；集成模型总体准确率76.1%、AUC 0.826，各组75.2%–78.3%。SHAP显示MFCC为主要预测特征，且子组间特征排序高度一致。
- [Development and regional validation of a literacy-fair verbal cognitive screen for older adults in India.](https://europepmc.org/article/MED/43042671) · 建议纳入，待审核 · `p-04210e1f154be8b67c44`
  研究在印度LASI-DAD队列中开发并验证完全口语化、无文字依赖的认知筛查模型Verbal-4，比较其与HMSE、Mini-Cog等工具的判别力，并按识字水平及地区验证，报告识字组间AUC相近及对临床CDR标准的验证结果。
- [Leakage-Free Is Not Confounder-Free: What a Patient-Level Split Cannot Certify About a Medical Imaging Benchmark](https://arxiv.org/abs/2611.27585) · 建议纳入，待审核 · `p-199ff41b32e4c0c6796a`
  针对DMR-IR乳腺热成像公开基准提出“五问混杂审计”框架：采集日期单独预测恶性的AUROC达0.980，高于所有影像模型；采集年份可从像素中解码，并进入部分模型的诊断分数；控制该混杂后判别力大幅下降。独立第二队列以年龄为主导通道复现上述结论，说明患者级划分无法保证无混杂，基准残留判别力难以归因于病理。
- [Are Foundational Models Less Biased Than Specialized Models? An Ultrasound Study](https://papers.miccai.org/miccai-2026/0069-Paper4565.html) · 建议纳入，待审核 · `p-2da32ad6d26bca4e7b9c`
  该研究在两项产前超声任务中受控比较自监督预训练基础模型与经典监督基线，利用覆盖临床与采集亚组的雷达式偏差画像，发现基础模型复现基线偏差；预训练数据与任务对齐比规模更能影响亚组公平性。
- [Context is all you need: A causal framework for governing bias in clinical AI.](https://pubmed.ncbi.nlm.nih.gov/42993732/) · 相关，待核实是否纳入 · `p-4d615fab90a24703edd1`
  文章主张用因果与规范监督区分临床AI中“临床合理”与“不公正”的群体差异：若特征经由临床合理通路起作用，差异可接受；若只是标记某群体被对待的方式，则不公。作者提出六条准则的评判框架、四种实现途径，以及同时报告临床敏感度保持与偏差下降的双侧评估方案。
- [Med3D-R1: Mitigating Narrative Bias and Enhancing Reasoning Consistency in 3D Medical Vision-Language Models](https://papers.miccai.org/miccai-2026/0627-Paper0550.html) · 机器建议排除，待抽查 · `p-66b4e409684208eb53a6`
  提出 Med3D-R1 框架，用于 3D CT 视觉语言模型的异常诊断。通过异常重加权（ARW）缓解标准放射报告中的位置性叙述偏差，用残差对齐机制（RAM）稳定体素特征与文本嵌入的跨模态映射，并加入带一致性奖励的推理感知强化学习。在 CT-RATE 与 RAD-ChestCT 选择题 VQA 上报告了最优性能与推理一致性提升。
- [Prior-Anchored Debiasing for Long-Tailed Multi-Organ Pathology Report Generation](https://papers.miccai.org/miccai-2026/0809-Paper2990.html) · 机器建议排除，待抽查 · `p-8a011ff9e5a9c0f95dd2`
  针对多器官病理报告生成的长尾分布问题，提出PriOrGen框架：视觉原型锚定瓶颈模块抑制编码器对头类器官模式的偏好，器官特异性元报告锚定库检索文本先验以引导解码器，并在多器官病理数据集上头/尾类别报告生成均优于现有方法。
- [Ethical guidelines for deploying artificial intelligence applications in the pathology field: Lessons learned from a prospective framework in a large tertiary care academic medical center.](https://pubmed.ncbi.nlm.nih.gov/42761742/) · 待核验 · `p-a9324f28d8acd70d333c`
  文章指出病理AI算法存在年龄、性别、种族和民族偏见并造成不同人群性能差异，提出涵盖治理领导、预处理、处理、部署和持续监测的伦理框架，以促进病理AI公平使用。
- [Background Bias Assessment and Mitigation in Plant Disease Detection Using EfficientNet-B0 with Image Processing](https://arxiv.org/abs/2611.00049) · 机器建议排除，待抽查 · `p-af26ec6de648c002a857`
  该文研究植物病害检测中的背景偏倚（shortcut bias），基于 EfficientNet-B0 提出三条件评估协议（原图、仅叶片、仅背景）量化背景依赖，并在 PlantVillage 上给出背景偏倚系数。研究对象为农业图像，非医学临床任务。
- [Evidence of limited biases in probed language-based assessments.](https://europepmc.org/article/MED/43002526) · 建议纳入，待审核 · `p-c3083ca58bc9a9905bcc`
  该研究用大语言模型嵌入和岭回归，对1,260名参与者的开放式心理健康描述进行抑郁/焦虑评估，并检验性别、年龄、教育、就业、收入及语言特征相关偏差；发现总体偏差有限，但症状严重度与更大评估误差相关，降采样训练数据可消除该偏差。
- [Is it possible to vaccinate AI against bias? An exploratory study in epilepsy.](https://europepmc.org/article/MED/43014131) · 建议纳入，待审核 · `p-ec7c0f5cb541d6dacee9`
  癫痫临床情景（诊断与治疗）中的探索性概念验证：对6个大型语言模型施加“重新考虑无关信息”的提示指令，比较富有与弱势复合人设下的应答准确率与组间差距，并用二值评分规则重新计算汇总结果，显示准确率提升与差距缩小，但个体模型结果不一致。
- [Large Language Models' Simulation of Patient Comprehension of Discharge Summaries: Multimodel Evaluation Study.](https://pubmed.ncbi.nlm.nih.gov/42912964/) · 建议纳入，待审核 · `p-ee8b2a7189a3d8b4887f`
  该研究用4个大语言模型（GPT-4.1、GPT-5.2、Claude Sonnet 4.5、Opus 4.6）通过人格提示模拟不同教育程度、性别与就医经历患者对出院小结的理解，并与99名真实受试者的回答进行对照；以众数平均绝对误差和期望序数距离衡量模型与人类的一致性，并按亚组比较公平性。结果显示教育是最稳定的分层轴，所有模型对高教育亚组的信息类题目拟合更好；基于感知的题目与不确定性表达拟合较差，模型普遍少选“不知道”。
- [One algorithm, tenfold range: measurement non-equivalence makes cross-national dementia prevalence unidentifiable](https://www.medrxiv.org/content/10.64898/2026.11.20.26368574v1) · 相关，待核实是否纳入 · `p-0af170f3b5304019a19b`
  在美国、英国、欧洲19国和中国共66,890名≥65岁人群中，用同一Langa-Weir 27分简版认知算法估计痴呆患病率；通过1,152种设定、测量不变性与等值模型、潜类别分析及美国金标准偏倚校正，发现跨国患病率差异可达10倍，标量不变性被拒绝，绝对患病率不可识别，并提出七项最低报告标准。
- [Confronting the Twin Divides: Data Bias and Infrastructure Gaps in AI-Driven Nutrition for the Global South.](https://pubmed.ncbi.nlm.nih.gov/42988168/) · 机器建议排除，待抽查 · `p-2e0706f35cfba2dd0a08`
  该评论讨论全球南方AI营养应用中的数据偏差与基础设施差距，涉及非多样数据集、文化不匹配的食物识别及部署不公平，并呼吁本地数据主权与治理。
- [Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1) · 建议纳入，待审核 · `p-3f85173155408b67cbb3`
  基于HCUP马里兰州2016-2023年CKD患者数据，构建LR、随机森林、XGBoost与KNN模型预测90天可预防住院，并按黑人与白人亚组比较AuROC、AuPRC与假阴性率。结果显示模型在黑人群体略优，白人患者FNR更高，作者将其与整体利用率较低相联系，属任务特异的种族公平性审计。
- [Toward equitable fidelity measurement of evidence-based psychosocial interventions.](https://europepmc.org/article/MED/42956225) · 机器建议排除，待抽查 · `p-90e758f61454cf309cc5`
  该文为心理健康心理社会循证干预中临床医生保真度测量的视角文章，讨论观察性保真度编码成本高、编码方案源于以白人及中产样本为主的临床试验所带来的公平性问题，并介绍与社区合作开发标准化病人、片段编码、人工智能自动生成保真度评分等ongoing策略。
- [Critical Validation of Deep Learning-Based Cervical Vertebral Fracture Detection on Computed Tomography Localizer Radiographs.](https://europepmc.org/article/MED/42970201) · 相关，待核实是否纳入 · `p-1346d065a32670a53db3`
  该研究在346例创伤患者的CT定位片上比较整图二分类与先定位颈椎再分类的两阶段深度学习骨折检测流程，并通过置换检验、遮挡测试、Grad-CAM、混杂因素分析及按骨折解剖部位的分组分析验证模型行为，发现整图模型PR-AUC更高（0.477 vs 0.349），但并不主要依赖骨折区域，属捷径学习案例。
- [Substance Use, Mental Health, and Health care Disparities in Transgender Adolescents.](https://europepmc.org/article/MED/43102452) · 待分析／证据不足 · `p-280b09970b4acd990ff4`
- [Early Postoperative NLR Change and Breast Cancer Recurrence: A Retrospective Day-30 Landmark Cohort Study.](https://europepmc.org/article/MED/43068077) · 待分析／证据不足 · `p-afc8f01de52bcdee3f90`
- [Mortality and In-Hospital Costs After Surgical Treatment of Periprosthetic Femoral Fractures Following Hip Arthroplasty: A Retrospective Single-Centre Cohort Study.](https://europepmc.org/article/MED/43091652) · 待分析／证据不足 · `p-dae01bfbcd68295e55a8`
- [Concern seriousness quantified in regulatory decisions as a main factor in questioning safe, trustworthy medical practice: a cross-sectional study](https://www.medrxiv.org/content/10.64898/2026.11.09.26366477v2) · 待分析／证据不足 · `p-14eaf136c89976d17a6c`
- [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442) · 待分析／证据不足 · `p-4f1962ced04b96b8b71a`
- [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review and a Proposed Minimum Evaluation Checklist.](https://europepmc.org/article/MED/42933376) · 待分析／证据不足 · `p-8133fbf008b01c6049b4`
- [Beyond scales: Artificial intelligence, language, and behavior in suicide risk modeling-a narrative review.](https://europepmc.org/article/MED/43035089) · 待分析／证据不足 · `p-ee87c34c3078786f90ec`
- [Depression Measurement in Autistic Adults and Adults Who Did Not Meet Autism Criteria: Retrospective Psychometric Evaluation of the Patient Health Questionnaire-9 in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.11.24.26368910v1) · 待分析／证据不足 · `p-2ad957d26f5c7aee0ec6`
- [Community-Based Hypertension Screening in Urban and Rural Zimbabwe: A Comparative Analysis and Implementation Lessons (2022-2025)](https://www.medrxiv.org/content/10.64898/2026.11.23.26368728v1) · 待分析／证据不足 · `p-6da038992ae8c5ee99e4`
- [Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1) · 待分析／证据不足 · `p-6edcca7f896ef73b933f`
- [Automatic cerebral angiographic perfusion analysis](https://www.medrxiv.org/content/10.64898/2026.11.24.26368862v1) · 待分析／证据不足 · `p-aa3e702ee9c51dccac15`
- [Efficacy, Immunogenicity, and Safety of an Inactivated Bivalent EV-A71-CVA16 Vaccine in Children: A Randomized Phase 3 Trial](https://www.medrxiv.org/content/10.64898/2026.11.23.26368796v1) · 待分析／证据不足 · `p-cfd2aa3f5e6ee055efe9`
- [Phenome-wide associations of polygenic scores for anorexia nervosa and binge eating in the UK Biobank](https://www.medrxiv.org/content/10.64898/2026.11.25.26368946v1) · 待分析／证据不足 · `p-229b9574f43c96185a4e`
- [Effect of Varespladib in Patients with Neurotoxic Krait Envenoming: A Subgroup Analysis of the BRAVIO Trial](https://www.medrxiv.org/content/10.64898/2026.11.24.26368895v1) · 待分析／证据不足 · `p-3a76d346d8c0977b0c48`
- [Evidence sufficiency assessment enables cost-effective review allocation in on-premise clinical AI agents](https://arxiv.org/abs/2611.27390) · 待分析／证据不足 · `p-47bfdff79ce836890d5e`
- [Estimated effects of plant- and animal-based protein food strategies on muscle function, strength and lean mass after 6 years: a target trial emulation in the Canadian Longitudinal Study on Aging](https://www.medrxiv.org/content/10.64898/2026.11.20.26368611v1) · 待分析／证据不足 · `p-5b54bd636d5ee82e372f`
- [Missing Outcomes and Treatment Effect Estimates in the A4 Study of Solanezumab](https://www.medrxiv.org/content/10.64898/2026.11.20.26368608v1) · 待分析／证据不足 · `p-87170aca6d0dc102d603`
- [Rapid species-specific molecular diagnosis of amoebic liver abscess by isothermal RNA amplification: a case report](https://www.medrxiv.org/content/10.64898/2026.11.24.26368577v1) · 待分析／证据不足 · `p-a1c2ddddc576f62a8e28`
- [Artificial intelligence and causation: from prediction to causal inference in biomedical research.](https://europepmc.org/article/MED/43085651) · 待分析／证据不足 · `p-a701ca6023facdf50f51`
- [Prediction Models for Frailty in People Living with HIV: Systematic Review.](https://pubmed.ncbi.nlm.nih.gov/43083745/) · 待分析／证据不足 · `p-e77b4e8ec31690f430b1`
- [Hitchhiker bias can distort inference of pathogen severity and pathogen-pathogen interactions from symptom-based surveillance: A modeling study](https://www.medrxiv.org/content/10.64898/2026.03.13.26348325v2) · 待分析／证据不足 · `p-ebd9a6e354da8839e341`
- [Plasma proteomic markers of cognitive and brain aging in a multi-ethnic cohort](https://www.medrxiv.org/content/10.64898/2026.11.22.26368682v1) · 待分析／证据不足 · `p-f08bda6ea917f1aa3456`
- [Peripheral TARC (CCL17) Levels Track Widespread Microstructural Vulnerability in Cognitively Unimpaired Older African Americans](https://www.medrxiv.org/content/10.64898/2026.05.12.26353011v2) · 待分析／证据不足 · `p-f92078e2d59b18b9227f`
- [Machine learning-based risk prediction of hepatocellular carcinoma in patients with chronic hepatitis B: current evidence and future directions.](https://europepmc.org/article/MED/43064890) · 待分析／证据不足 · `p-b7ac23993de63dc9a3e9`
- [Integrating Artificial Intelligence into Medication Prescribing in Hospital Pharmacy Practice: A Critical Review and Proposed Stewardship Framework.](https://europepmc.org/article/MED/43089268) · 待分析／证据不足 · `p-8465dbdd7449014b97c6`
- [Towards causal prediction models to guide personalised clinical decisions.](https://pubmed.ncbi.nlm.nih.gov/43078942/) · 待分析／证据不足 · `p-6bc437920f0b7f2b854b`
- [A Narrative Review on Cleft Lip and/or Palate: Epidemiology, Burden, Outcome Measurement and the Imperative for a Region-Specific Utility Index in Ghana.](https://europepmc.org/article/MED/43095072) · 待分析／证据不足 · `p-df6f67e4424bb7655357`
- [Widening racial and ethnic disparities in Helicobacter pylori infection in the United States: a Bayesian meta-analytic catalytic model of age-specific forces of infection.](https://pubmed.ncbi.nlm.nih.gov/43100421/) · 待分析／证据不足 · `p-12cf8d4345fb9430579f`
- [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446) · 待分析／证据不足 · `p-68c5abdf7119f5f4bcd2`
- [How do we measure clinical alignment for AI?](https://pubmed.ncbi.nlm.nih.gov/43101097/) · 待分析／证据不足 · `p-37812a662673e2f31cd4`
- [Early patient-level quality of care and in-hospital outcomes among preterm and low-birth-weight newborns in Western Kenya: a multicentre retrospective record-review study](https://www.medrxiv.org/content/10.64898/2026.11.16.26368257v1) · 待分析／证据不足 · `p-54fd6d0e38687961a27a`
- [The Caffeinated Brain Part 4: Effects of Caffeine on Human Functional MRI-Task-Evoked Brain Activity and Intrinsic Functional Networks: A Systematic and Mechanistic Review.](https://europepmc.org/article/MED/43092952) · 待分析／证据不足 · `p-93ee7fb9315966a0abbf`

## Clinical NLP and Foundation Models

- [AI-powered radiology report simplification in Arabic: A prospective evaluation of patient-perceived understandability and clinical safety.](https://pubmed.ncbi.nlm.nih.gov/42546532/) · 机器建议排除，待抽查 · `p-9d65abc11d11465e0b29`
  该研究在阿拉伯语门诊场景前瞻性评估本地部署的两阶段LLM放射报告简化系统（Qwen3-14B结构化提示做英文简化，微调Hala-1.2B做阿拉伯语翻译），98名患者按随机顺序比较传统报告与AI简化英文/阿拉伯文报告的易懂性，并由三名放射科医生按七域量表评估临床安全性与幻觉率。
- [PVminerLLM: structured extraction of patient voice from patient-generated text using large language models.](https://europepmc.org/article/MED/42952888) · 机器建议排除，待抽查 · `p-c1f95a81a24c991508ae`
  提出PVminer基准与PVminerLLM：一个经监督微调的大语言模型，用于从患者生成文本中结构化抽取“患者声音”（社会处境、就医体验等）。在多个数据集与模型规模上显著优于提示基线，代码预测F1达84.18%，子代码81.39%，证据片段抽取88.24%，并显示小模型亦可取得良好效果。
- [Demographic Encoding is Not Exposure: Fairness and Privacy in Chest X-ray Foundation Models](https://arxiv.org/abs/2611.31014) · 建议纳入，待审核 · `p-0d1d397a10b629728f60`
  该研究在CheXpert与NIH ChestX-ray14上，用200个线性/MLP头探测BiomedCLIP、DINOv2和RAD-DINO冻结嵌入的人口学编码、诊断公平性差距与成员推断泄漏。人口学编码几乎不能解释患者脆弱性差异；擦除线性可解码人口学信息未改变泄漏，却缩小年龄相关诊断不足差距，泄漏更依赖头容量与训练时长。作者据此主张公平性与隐私应分开审计。
- [Med3D-R1: Mitigating Narrative Bias and Enhancing Reasoning Consistency in 3D Medical Vision-Language Models](https://papers.miccai.org/miccai-2026/0627-Paper0550.html) · 机器建议排除，待抽查 · `p-66b4e409684208eb53a6`
  提出 Med3D-R1 框架，用于 3D CT 视觉语言模型的异常诊断。通过异常重加权（ARW）缓解标准放射报告中的位置性叙述偏差，用残差对齐机制（RAM）稳定体素特征与文本嵌入的跨模态映射，并加入带一致性奖励的推理感知强化学习。在 CT-RATE 与 RAD-ChestCT 选择题 VQA 上报告了最优性能与推理一致性提升。
- [Evidence of limited biases in probed language-based assessments.](https://europepmc.org/article/MED/43002526) · 建议纳入，待审核 · `p-c3083ca58bc9a9905bcc`
  该研究用大语言模型嵌入和岭回归，对1,260名参与者的开放式心理健康描述进行抑郁/焦虑评估，并检验性别、年龄、教育、就业、收入及语言特征相关偏差；发现总体偏差有限，但症状严重度与更大评估误差相关，降采样训练数据可消除该偏差。
- [Is it possible to vaccinate AI against bias? An exploratory study in epilepsy.](https://europepmc.org/article/MED/43014131) · 建议纳入，待审核 · `p-ec7c0f5cb541d6dacee9`
  癫痫临床情景（诊断与治疗）中的探索性概念验证：对6个大型语言模型施加“重新考虑无关信息”的提示指令，比较富有与弱势复合人设下的应答准确率与组间差距，并用二值评分规则重新计算汇总结果，显示准确率提升与差距缩小，但个体模型结果不一致。
- [Large Language Models' Simulation of Patient Comprehension of Discharge Summaries: Multimodel Evaluation Study.](https://pubmed.ncbi.nlm.nih.gov/42912964/) · 建议纳入，待审核 · `p-ee8b2a7189a3d8b4887f`
  该研究用4个大语言模型（GPT-4.1、GPT-5.2、Claude Sonnet 4.5、Opus 4.6）通过人格提示模拟不同教育程度、性别与就医经历患者对出院小结的理解，并与99名真实受试者的回答进行对照；以众数平均绝对误差和期望序数距离衡量模型与人类的一致性，并按亚组比较公平性。结果显示教育是最稳定的分层轴，所有模型对高教育亚组的信息类题目拟合更好；基于感知的题目与不确定性表达拟合较差，模型普遍少选“不知道”。
- [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442) · 待分析／证据不足 · `p-4f1962ced04b96b8b71a`
- [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review and a Proposed Minimum Evaluation Checklist.](https://europepmc.org/article/MED/42933376) · 待分析／证据不足 · `p-8133fbf008b01c6049b4`
- [Beyond scales: Artificial intelligence, language, and behavior in suicide risk modeling-a narrative review.](https://europepmc.org/article/MED/43035089) · 待分析／证据不足 · `p-ee87c34c3078786f90ec`
- [SimCHW: ABrowser-Based, Multi-Modal AI Simulation Platform for Community Health Worker Communication Training](https://europepmc.org/article/PPR/PPR1374041) · 待分析／证据不足 · `p-61abe6360f23eaf69007`
- [Machine learning-based risk prediction of hepatocellular carcinoma in patients with chronic hepatitis B: current evidence and future directions.](https://europepmc.org/article/MED/43064890) · 待分析／证据不足 · `p-b7ac23993de63dc9a3e9`
- [In-context learning for medical artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/43008739/) · 待分析／证据不足 · `p-62e5a416316a8b47bef5`
- [Integrating Artificial Intelligence into Medication Prescribing in Hospital Pharmacy Practice: A Critical Review and Proposed Stewardship Framework.](https://europepmc.org/article/MED/43089268) · 待分析／证据不足 · `p-8465dbdd7449014b97c6`
- [Artificial Intelligence and Large Language Models Across the Heart Failure Care Pathway: A Narrative Review.](https://europepmc.org/article/MED/43082831) · 待分析／证据不足 · `p-ab4efeacd54e3349a616`
- [The Caffeinated Brain Part 4: Effects of Caffeine on Human Functional MRI-Task-Evoked Brain Activity and Intrinsic Functional Networks: A Systematic and Mechanistic Review.](https://europepmc.org/article/MED/43092952) · 待分析／证据不足 · `p-93ee7fb9315966a0abbf`

## EHR, Physiological Signals and Healthcare

- [Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness](https://europepmc.org/article/PPR/PPR1378235) · 建议纳入，待审核 · `p-489c864cec1997116ea0`
  该研究构建WHO对齐的多维医疗表格预测基准，在10个疾病数据集上比较四种表格基础模型与逻辑回归/XGBoost，评估预测性能、性别公平性、概率校准和稳健性，并公开数据与代码。
- [Synthetic tabular healthcare data in health informatics: fixed-size substitution and incremental-value controls for predictive utility Application Paper](https://europepmc.org/article/PPR/PPR1358040) · 机器建议排除，待抽查 · `p-8fc7d8cd62a109859e45`
  该文针对合成表格医疗数据构建基准，用固定训练规模替代（0%–100%）与增量对照（RR-N、RB-2N、RSADD-2N）两种设计，在三个公开糖尿病相关数据集上比较高斯Copula、CTGAN、TVAE与三种分类器，发现合成数据在多数对比中AUC显著更低，未带来普遍预测效用收益。
- [Causal-Weighted Machine Learning for RRT Prediction in Acute Kidney Injury: Development, External Validation, and Clinical Decision Support](https://europepmc.org/article/PPR/PPR1367120) · 机器建议排除，待抽查 · `p-9bbed0421308d7921eb5`
  开发并外部验证用于预测KDIGO 3期急性肾损伤患者48小时内启动肾脏替代治疗的因果加权堆叠集成模型；报告AUC、SHAP风险因素及原型临床决策支持系统，并称公平性评估未发现具有临床意义的亚组差异。
- [Machine Learning Prediction of Unsuccessful Tuberculosis Treatment Outcomes Using National Registry Data in Malaysia, 2014-2021.](https://europepmc.org/article/MED/43089223) · 机器建议排除，待抽查 · `p-c2f2fffa1501249d7695`
  该研究使用马来西亚国家结核病登记系统（2014-2021年，n=193,862）构建并比较 logistic 回归、决策树、kNN、随机森林、梯度提升、XGBoost、LightGBM 与堆叠集成模型，预测结核病治疗失败结局。梯度提升在时间外部测试集上 ROC-AUC 0.753，仅比 logistic 回归高约 0.01，并用 SHAP 识别民族/公民身份、HIV、年龄、性别与胸片为重要预测因子。
- [Routine to Emergency: A Machine Learning Approach for Predicting ED Visits Among Patients with T2D](https://europepmc.org/article/PPR/PPR1358206) · 建议纳入，待审核 · `p-cc9092de484d4c94f075`
  基于电子健康记录的多类特征构建六种机器学习模型，预测2型糖尿病患者30/60/90天急诊就诊，比较AUC等性能并开展性别、种族和族裔亚组公平性评估，发现Hispanic/Latino及部分种族群体的召回率差异。
- [An Open, Reproducible Implementation of the CMS Hospital-Wide Readmission Measure on MIMIC-IV](https://europepmc.org/article/PPR/PPR1347611) · 待核验 · `p-d5f34822605251a88ec8`
  该文在 MIMIC-IV 上开源、可复现地实现了 CMS 医院全因再入院（HWR）测量：采用计划性再入院算法、专科队列与排除规则，将30天事件率由17.6%校正为15.9%（n=192,879），并发布队列逻辑、编码表、合并症编码器与防泄漏特征规范；同时给出校准基线模型（AUC 0.730）。摘要称模型已做子群公平性与时间漂移评估，并报告摘要嵌入消融无增益（+0.001 AUC）的负结果。
- [Radiology No-Show Calculator: A Social Determinants of Health-Enriched Machine Learning Prediction Model With Financial Analysis.](https://pubmed.ncbi.nlm.nih.gov/42660476/) · 待核验 · `p-1582a8a2e3798f9bf7f2`
  该研究开发并内部验证一个纳入Area Deprivation Index等社会健康决定因素的随机森林模型，用于预测门诊放射预约爽约，并分析风险分层、经济负担及健康公平影响。
- [Development and validation of early warning scores predicting 24 h mortality addressing intercurrent medical interventions in Denmark: a multicentre retrospective cohort study of 2·08 million hospital encounters.](https://pubmed.ncbi.nlm.nih.gov/42988715/) · 待核验 · `p-515324d349beb4aea4b7`
  丹麦15家医院208万次成人就诊的回顾性队列，比较NEWS、简化NEWS、DEWS与XGBoost模型预测24小时全因死亡的临床净获益，并用倾向评分加权缓解干预偏倚；按初始NEWS风险层分析效果异质性。
- [Substance Use, Mental Health, and Health care Disparities in Transgender Adolescents.](https://europepmc.org/article/MED/43102452) · 待分析／证据不足 · `p-280b09970b4acd990ff4`
- [Early Postoperative NLR Change and Breast Cancer Recurrence: A Retrospective Day-30 Landmark Cohort Study.](https://europepmc.org/article/MED/43068077) · 待分析／证据不足 · `p-afc8f01de52bcdee3f90`
- [DiabetIA: A Longitudinal Electronic Health Record Dataset for Diabetes Research from Mexico](https://www.medrxiv.org/content/10.64898/2026.11.24.26368871v1) · 待分析／证据不足 · `p-b1fb4470bfdcf4342ee3`
- [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442) · 待分析／证据不足 · `p-4f1962ced04b96b8b71a`
- [Beyond scales: Artificial intelligence, language, and behavior in suicide risk modeling-a narrative review.](https://europepmc.org/article/MED/43035089) · 待分析／证据不足 · `p-ee87c34c3078786f90ec`
- [Ambient digital scribes in health care: a scoping review and evaluation checklist.](https://europepmc.org/article/MED/43103916) · 待分析／证据不足 · `p-7d9bf947a4316969cc46`
- [Artificial Intelligence and Large Language Models Across the Heart Failure Care Pathway: A Narrative Review.](https://europepmc.org/article/MED/43082831) · 待分析／证据不足 · `p-ab4efeacd54e3349a616`
- [Towards causal prediction models to guide personalised clinical decisions.](https://pubmed.ncbi.nlm.nih.gov/43078942/) · 待分析／证据不足 · `p-6bc437920f0b7f2b854b`
- [The Caffeinated Brain Part 4: Effects of Caffeine on Human Functional MRI-Task-Evoked Brain Activity and Intrinsic Functional Networks: A Systematic and Mechanistic Review.](https://europepmc.org/article/MED/43092952) · 待分析／证据不足 · `p-93ee7fb9315966a0abbf`

## Fairness Evaluation and Benchmarking

- [Reducing Demographic Bias in Medical Imaging Using Siamese Representation Learning.](https://europepmc.org/article/MED/43073644) · 建议纳入，待审核 · `p-0a390b95349dfe653b38`
  提出基于孪生网络与三元组损失的医学影像去偏框架，将人口学属性纳入三元组选择，在胸腔积液胸片和阿尔茨海默病脑MRI上评估，并以AUROC、TPR及equalized odds差异衡量，报告种族、年龄和性别TPR差距下降。
- [Implications of Image-Level Duplication in Public Glaucoma Datasets.](https://europepmc.org/article/MED/43018943) · 建议纳入，待审核 · `p-13cc881c6ffbf754dbd7`
  该研究审计了三个哈佛青光眼公开数据集（Harvard-GDP、Harvard-GF、Harvard-FairVision）的独立性：通过记录链接与逐张图像比对，确认大量OCT视盘体积在不同数据集间重复分发（至少占Harvard-GF的31%）；并量化数据泄漏对分类器AUC的虚高影响，发现该虚高在各种族亚组中普遍存在，可能掩盖公平性差距。
- [Applications of Fairness Training in Artificial Intelligence to Ophthalmic Disease Diagnosis using External Eye Photographs](https://europepmc.org/article/PPR/PPR1363752) · 建议纳入，待审核 · `p-21b44eb38a70c944169c`
  该研究利用马萨诸塞眼耳医院9,878名患者的40,687张外眼照片，构建并评估深度学习与视觉语言模型（WResNet、EfficientNet、ViT、LLaVA）用于糖尿病视网膜病变、晚期AMD和青光眼的二分类诊断，以AUC衡量性能，并以公平性缩放AUC（ES-AUC）量化性别、种族和族裔差异，同时比较五种公平性训练策略的缓解效果。
- [Pixel-based skin tone estimation on dermoscopy: A dual-rater MST benchmark and feasibility study on lighter skin tones.](https://europepmc.org/article/MED/43084496) · 建议纳入，待审核 · `p-3c38e4d1084942aeb323`
  发布MST-Derm：500张ISIC 2018皮肤镜图像的双标注者Monk肤色（MST）标注基准，并评估三种像素级MST估计流程（调色板匹配、稳健颜色统计、一维色度标量投影）。结果显示仅达中等一致性，且因皮肤镜光照压缩色域、数据集偏向浅肤色，现有方法不足以自动标注；作者指出肤色标注是皮肤科AI公平性审计与偏差缓解的前提。
- [FSD-Net: A Unified Skin-Tone-Aware Framework for Fair Skin Lesion Segmentation and Classification](https://europepmc.org/article/PPR/PPR1370450) · 建议纳入，待审核 · `p-3daf0c4282bca4f685cf`
  提出FSD-Net，在皮肤病变分割与分类两阶段同时考虑肤色公平性：用连续肤色评分经FiLM调制ViT分割骨干，并以分割ROI训练Swin分类器；在ISIC、PH2和HAM10000上报告Dice、分类准确率及Equalized Opportunity差距，并做消融和统计检验。
- [A Benchmark Protocol and Fairness Analysis Towards Open-Set EEG Seizure Type Classification](https://arxiv.org/abs/2611.27783) · 建议纳入，待审核 · `p-42d870d33e88b77adb87`
  该文针对EEG癫痫发作类型分类，提出首个开放集识别基准协议，基于TUSZ v2.0.3按临床分类学以受试者数量划分已知/未知类别，在部分微调的EEG基础模型上比较七种事后开放集评分器，采用受试者不相交的留一类协议并报告逐受试者拒绝率差异与Wilcoxon检验等公平性分析。
- [Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness](https://europepmc.org/article/PPR/PPR1378235) · 建议纳入，待审核 · `p-489c864cec1997116ea0`
  该研究构建WHO对齐的多维医疗表格预测基准，在10个疾病数据集上比较四种表格基础模型与逻辑回归/XGBoost，评估预测性能、性别公平性、概率校准和稳健性，并公开数据与代码。
- [Reliable Skin-Tone Fairness in Dermatology AI: From Lesion-Level Leakage to Tone-Adaptive Learning](https://europepmc.org/article/PPR/PPR1345750) · 建议纳入，待审核 · `p-53d198d32447f559a258`
  提出面向皮肤色调的预处理流程（选择性对比增强与风险感知增强），并在HAM10000、PAD-UFES-20和Fitzpatrick17k上评估。建立病灶分组分层评估协议，量化病灶级泄漏对性能的影响，指出亮度代理不可靠，并发布leakaudit工具。
- [Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256) · 建议纳入，待审核 · `p-5ca48dbd0d18fdc259a9`
  基于SEER 130,634例前列腺腺癌患者，构建离散时间竞争风险机器学习模型（四种算法及样条回归），联合预测1–10年前列腺癌特异、其他原因和全因死亡，并在交叉验证与时间划分下评估判别、校准与净获益；重点检验纳入/排除种族和族裔变量对模型公平性及各族裔亚组校准的影响。
- [Governed Auditing of Hidden Failure Slice Discovery in Emergency Department Admission Models Agnostic to Sensitive Attributes](https://europepmc.org/article/PPR/PPR1363950) · 建议纳入，待审核 · `p-802f852b1e8f331fe15d`
  提出BASiC与ASAP可审计流程，在急诊入院预测模型中不依赖敏感人口学属性，利用临床规则与折外误差信号发现失败切片，并进行候选筛选和样本加权；在Kaggle、RIPAS与NHAMCS数据上评估多种模型并做外部验证。
- [Predicting Depression Risk Using Machine Learning Among Students](https://europepmc.org/article/PPR/PPR1362751) · 建议纳入，待审核 · `p-8ba36d760ea51eb05928`
  该研究基于Kaggle公开的27,900份匿名学生问卷数据，构建预测非临床抑郁风险的“透明且公平感知”框架，比较逻辑回归、随机森林与XGBoost（准确率约84.5%–84.8%，AUC约0.92）。研究事后评估性别公平性，发现男女学生间性能差异很小；并用SHAP/LIME识别出心理社会压力因素为主要的预测贡献因素。
- [Causal-Weighted Machine Learning for RRT Prediction in Acute Kidney Injury: Development, External Validation, and Clinical Decision Support](https://europepmc.org/article/PPR/PPR1367120) · 机器建议排除，待抽查 · `p-9bbed0421308d7921eb5`
  开发并外部验证用于预测KDIGO 3期急性肾损伤患者48小时内启动肾脏替代治疗的因果加权堆叠集成模型；报告AUC、SHAP风险因素及原型临床决策支持系统，并称公平性评估未发现具有临床意义的亚组差异。
- [HIV-PrivFed: Privacy-Utility-Fairness-Aware Federated Learning for HIV Risk Stratification and Testing Prioritization Under Non-IID Clinical Heterogeneity.](https://europepmc.org/article/MED/43028461) · 建议纳入，待审核 · `p-a4d951a2b8b867906d60`
  在Sialon-II（13个欧洲城市男男性行为者队列，13个自然客户端）上，比较本地训练、FedAvg、FedProx与所提出的差分隐私FedProx算法HIV-PrivFed，用于HIV风险分层与检测优先级排序，并进行客户端级公平性审计（仅审计不施加约束）。结果显示隐私预算远松于名义目标，客户端级公平性估计不确定性高，效用与有意义的隐私保证难以兼得。
- [Design-based fairness monitoring for healthcare prediction with complex survey data.](https://europepmc.org/article/MED/42914067) · 建议纳入，待审核 · `p-afe7ffeed3546c2df3d8`
  该研究提出基于复杂抽样设计的公平性监测框架，利用2015-2023年MEPS数据预测高额医疗支出，并按性别、种族/族裔和贫困状态评估demographic parity与equalized odds，估计设计基础置信区间及时间趋势。
- [Explainable, Uncertainty-Aware Ensemble Learning for Brain Tumor Classification from MRI with a Simulated Fairness Audit](https://europepmc.org/article/PPR/PPR1365579) · 待核验 · `p-c081b58879d4f9838b0c`
  该工作将五种CNN与ViT-B/16经逻辑回归元学习器集成为脑MRI肿瘤分类模型，报告准确率、AUC与校准误差，并用定位准确率、Pointing Game与AOPC对LIME/SHAP/Grad-CAM解释打分，辅以蒙特卡洛Dropout不确定性。因缺少患者元数据，作者按流行病学先验模拟年龄与性别标签开展公平性审计，报告各模型亚组差距约1%–4%。
- [Routine to Emergency: A Machine Learning Approach for Predicting ED Visits Among Patients with T2D](https://europepmc.org/article/PPR/PPR1358206) · 建议纳入，待审核 · `p-cc9092de484d4c94f075`
  基于电子健康记录的多类特征构建六种机器学习模型，预测2型糖尿病患者30/60/90天急诊就诊，比较AUC等性能并开展性别、种族和族裔亚组公平性评估，发现Hispanic/Latino及部分种族群体的召回率差异。
- [An Open, Reproducible Implementation of the CMS Hospital-Wide Readmission Measure on MIMIC-IV](https://europepmc.org/article/PPR/PPR1347611) · 待核验 · `p-d5f34822605251a88ec8`
  该文在 MIMIC-IV 上开源、可复现地实现了 CMS 医院全因再入院（HWR）测量：采用计划性再入院算法、专科队列与排除规则，将30天事件率由17.6%校正为15.9%（n=192,879），并发布队列逻辑、编码表、合并症编码器与防泄漏特征规范；同时给出校准基线模型（AUC 0.730）。摘要称模型已做子群公平性与时间漂移评估，并报告摘要嵌入消融无增益（+0.001 AUC）的负结果。
- [ECG foundation models share an age-related performance disparity that originates in the data, not the models](https://europepmc.org/article/PPR/PPR1357796) · 建议纳入，待审核 · `p-e68fcceb7a02de0b9211`
  该研究在四大洲13个队列、540万份心电图上评估四种ECG基础模型的年龄、性别和种族差异，发现差异主要集中在年龄且外部可复现；后处理校正、扩大训练集和低秩微调均未消除，未训练网络与经典模型也可复现，提示差异源于数据与任务而非模型。
- [FairPneum: Improving Fairness in Pneumonia Diagnosis and Lesion Segmentation](https://papers.miccai.org/miccai-2026/0371-Paper0602.html) · 建议纳入，待审核 · `p-fa33ff74e94399d2f0e4`
  FairPneum 针对肺炎诊断与病灶分割中的数据集偏差，提出分层嵌入解耦与对抗训练，并结合反事实嵌入的反偏差训练，以及两个评估多敏感属性全局公平性的指标；在 COVID-19 胸片和内部肺炎 CT 数据集上报告公平性与性能提升。
- [MelanoFusion: An Explainable and Uncertainty-Aware Hybrid CNN–Transformer Framework for Dermoscopic Melanoma Detection](https://europepmc.org/article/PPR/PPR1370178) · 建议纳入，待审核 · `p-fd455cc2a36673f35d55`
  提出MelanoFusion混合CNN–Transformer框架，结合可解释性、不确定性估计与面向公平性的表征学习用于皮肤镜黑色素瘤检测，并在三个数据集上评估判别、校准、不确定性和年龄/性别亚组表现。
- [A Multi-Model Framework for Explainable Sepsis Mortality Prediction With Dynamic Fairness and Drift Analysis.](https://europepmc.org/article/MED/43056270) · 建议纳入，待审核 · `p-3f9a2ee2dec669d59e15`
  该研究将算法公平性重构为随模型重训练演化的动态生命周期属性，基于MIMIC-IV构建多模型脓毒症死亡预测框架（LSTM AUC 0.884），在15轮重训练与16个交叉子群上同步监测TPR/FPR/FOR差距，比较静态重加权与动态自适应公平控制器，并在eICU做跨机构公平审计与SHAP稳定性分析。
- [AEGIS: Anatomy-Embedded Group-Invariant Segmentation for Fair Medical Foundation Models](https://papers.miccai.org/miccai-2026/0036-Paper0597.html) · 建议纳入，待审核 · `p-bc4b6d09d8998f726af9`
  提出AEGIS框架，在参数高效微调下为HNSCC分割引入属性条件特征对齐与历史感知动态加权，在保持通用模型精度的同时改善亚组公平性。
- [Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis](https://papers.miccai.org/miccai-2026/0352-Paper4867.html) · 待核验 · `p-c04d10cbe8d546d4a78b`
  提出RESOLVE自监督多域功能连接组表征学习框架，双图编码器融合相关与相干连接，并用最优传输对齐亚组分布，在REST-meta-MDD上评估诊断性能与人口学偏差。
- [Controllable Generation of Diverse Dermatological Imagery for Fair and Efficient Malignancy Classification](https://papers.miccai.org/miccai-2026/0203-Paper1473.html) · 建议纳入，待审核 · `p-ecb66669bd8fa0326b87`
  提出 cgDDI 混合生成框架，合成多样化皮肤色调与部位的健康及罕见病变皮肤图像，用于提升皮肤恶性肿瘤分类的公平性与效率；在 DDI 与 Fitzpatrick17k 上验证分类准确率和公平性指标，并公开大规模合成图像、代码与生成模型。
- [Radiology No-Show Calculator: A Social Determinants of Health-Enriched Machine Learning Prediction Model With Financial Analysis.](https://pubmed.ncbi.nlm.nih.gov/42660476/) · 待核验 · `p-1582a8a2e3798f9bf7f2`
  该研究开发并内部验证一个纳入Area Deprivation Index等社会健康决定因素的随机森林模型，用于预测门诊放射预约爽约，并分析风险分层、经济负担及健康公平影响。
- [Artificial intelligence for equitable precision in head and neck cancer care](https://europepmc.org/article/PPR/PPR1374734) · 机器建议排除，待抽查 · `p-25b3f6f3cdfa6f263c8b`
  致编辑信，讨论AI在头颈癌放疗自动分割、自适应放疗、口腔癌筛查及HPV分层中的应用，并笼统建议跨人群、设备和亚组验证与监测，但未提供具体公平性指标或实证评估。
- [When multi-institutional dataset aggregation masks shortcut-like behavior in Foundation Models for medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42641372/) · 建议纳入，待审核 · `p-b450c1e3be8d7e77257b`
  研究乳腺X线摄影分类中基础模型特征在十个异质数据集聚合训练下的捷径样行为：数据集身份可从嵌入中恢复，临床标签可分性较低，并出现数据集依赖的错误率、置信度与校准差异；进一步比较对抗训练、最差组优化和平衡微调的缓解效果。
- [Memory-guided mutual information optimization in retinal imaging for early stroke detection and subtyping.](https://europepmc.org/article/MED/43014078) · 机器建议排除，待抽查 · `p-e325d3be42451c51b6cb`
  提出RetCEVD框架，利用无创视网膜OCT血管成像（OCTA）辅助检测缺血性脑血管病（ICVD），通过记忆引导的互信息优化策略约束类内共享信息、抑制类间冗余依赖，学习细微视网膜微血管异常表征。在24,438张多中心图像上验证ICVD检测、病因亚型分型及症状状态分类，并提供两年随访的纵向验证与可解释性分析。
- [CIPHER: Causal Intervention Pathways for Healthcare Equity and Robustness](https://papers.miccai.org/miccai-2026/0168-Paper2601.html) · 建议纳入，待审核 · `p-eeaf2cb426e9dc3b77fa`
  提出CIPHER框架，用结构因果模型刻画敏感属性影响医学影像的四条路径，并借助扩散模型与无分类器引导生成反事实样本进行多路径干预。在胸片和皮肤镜基准上，最差组差异平均降低35.8%，总体诊断准确率提升。
- [Out-of-Distribution Generalization of Pretrained Multi-Label Chest X-Ray Classifiers: A Retrospective External Validation of Seven Models.](https://pubmed.ncbi.nlm.nih.gov/43088946/) · 待核验 · `p-f5cf16c3a35d51ee6416`
  回顾性外部验证7个预训练胸片多标签分类器在巴西BRAX 18,424例研究上的分布外表现：宏AUROC较同分布下降6.0–11.4个百分点，默认输出校准与操作点无法迁移，重校准后ECE降至0.001–0.003；另报告年龄组及前后位、后前位摄片的分层AUROC差异，并建议本地验证与分层报告。
- [Transforming Pixels to Phenomics-based Representations for Generalizable Medical AI: Findings from the International AID-MRI Study](https://europepmc.org/article/PPR/PPR1377424) · 建议纳入，待审核 · `p-f601c24e9402da55151a`
  研究利用国际AID-MRI队列的cine CMR，比较原始像素与4D心脏形态/形变表型表征训练的HCM分类器，在扫描仪厂商、型号及参与者性别和种族等压力测试下评估泛化，报告表型表征保持较高AUC。
- [Fair Curriculum Learning for Concept Bottleneck Models in Dermatology](https://papers.miccai.org/miccai-2026/0368-Paper3379.html) · 建议纳入，待审核 · `p-675a97ae8de0bf2b708b`
  提出Fair Curriculum CBM，以四阶段课程学习在训练中按公平目标排序并引入对抗去偏；在SkinCon的6个Fitzpatrick类型上，最低组F1提高63%，性能差距降低44%，总体F1提高5.3%。
- [Correcting historical bias in machine learning predictions of healthcare utilization in India.](https://europepmc.org/article/MED/43050464) · 建议纳入，待审核 · `p-7abe2e1b40324a466501`
  该研究使用印度LASI队列55,698名老年人数据，分别在全人群与无未满足医疗需求子样本上训练梯度提升模型，预测门诊与住院服务利用，并按收入、种姓等社会经济亚组比较预测差异，结合SHAP解释与WHO-CHOICE单位成本估算全国费用影响，指出历史就医可及性不平等可能造成预测偏差。
- [Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias](https://papers.miccai.org/miccai-2026/0094-Paper4580.html) · 建议纳入，待审核 · `p-9cb5ea11e1ab547a2ef9`
  提出OphFM-bench全国性眼底照片基准，覆盖27省逾50万成人，评估视网膜专用、通用医学视觉语言及通用骨干三类基础模型在筛查效率、地理泛化和算法公平性（年龄、性别、居住地）上的表现，并揭示低患病率地区高AUC掩盖假阳性负担的校准差距。
- [Fairness Beyond Demographics: Optimizing Performance Across Appearance-Based Hidden Cohorts in Medical Imaging](https://papers.miccai.org/miccai-2026/0370-Paper4959.html) · 建议纳入，待审核 · `p-093d51b952e8b4d0c97a`
  提出无标签隐藏队列公平性（LHCF）训练范式：按图像外观将样本聚类为K个队列，在隐藏子群上优化公平性，以缓解多人口属性组合稀疏问题；并构建HIDFairBench，报告单/多人口属性上的公平性结果。
- [Demographic Encoding is Not Exposure: Fairness and Privacy in Chest X-ray Foundation Models](https://arxiv.org/abs/2611.31014) · 建议纳入，待审核 · `p-0d1d397a10b629728f60`
  该研究在CheXpert与NIH ChestX-ray14上，用200个线性/MLP头探测BiomedCLIP、DINOv2和RAD-DINO冻结嵌入的人口学编码、诊断公平性差距与成员推断泄漏。人口学编码几乎不能解释患者脆弱性差异；擦除线性可解码人口学信息未改变泄漏，却缩小年龄相关诊断不足差距，泄漏更依赖头容量与训练时长。作者据此主张公平性与隐私应分开审计。
- [Machine Learning Classification of Psychosis Using Acoustic Speech Features: Illustrating the Assessment Methodology in a Correctional Setting.](https://europepmc.org/article/MED/43079883) · 建议纳入，待审核 · `p-8d909e34930f49d314e1`
  利用监狱常规健康筛查的自然语音录音训练语音机器学习模型，区分是否被处方抗精神病药物，以筛查精神病性症状。比较多种算法与集成模型的整体性能，并对每个全样本模型在人口学子组内单独重评，作为跨组一致性公平性评估；集成模型总体准确率76.1%、AUC 0.826，各组75.2%–78.3%。SHAP显示MFCC为主要预测特征，且子组间特征排序高度一致。
- [fairGATE: traceable least-well-served group fairness correction of prediction models for binary and continuous outcomes](https://europepmc.org/article/PPR/PPR1376412) · 机器建议排除，待抽查 · `p-f589ac782cd8ad31ebda`
  提出 fairGATE，一种针对偏差朴素预测模型的处理中公平校正方法，以 R 包实现，聚焦服务最差群体的错误率差距，支持二分类与连续结局及任意群体或交叉群体，并在 11 项留出任务上与公平树集成方法比较；5 项以种族为保护属性的人口普查任务中，最差群体差异降低 33%–61%。
- [Development and regional validation of a literacy-fair verbal cognitive screen for older adults in India.](https://europepmc.org/article/MED/43042671) · 建议纳入，待审核 · `p-04210e1f154be8b67c44`
  研究在印度LASI-DAD队列中开发并验证完全口语化、无文字依赖的认知筛查模型Verbal-4，比较其与HMSE、Mini-Cog等工具的判别力，并按识字水平及地区验证，报告识字组间AUC相近及对临床CDR标准的验证结果。
- [Leakage-Free Is Not Confounder-Free: What a Patient-Level Split Cannot Certify About a Medical Imaging Benchmark](https://arxiv.org/abs/2611.27585) · 建议纳入，待审核 · `p-199ff41b32e4c0c6796a`
  针对DMR-IR乳腺热成像公开基准提出“五问混杂审计”框架：采集日期单独预测恶性的AUROC达0.980，高于所有影像模型；采集年份可从像素中解码，并进入部分模型的诊断分数；控制该混杂后判别力大幅下降。独立第二队列以年龄为主导通道复现上述结论，说明患者级划分无法保证无混杂，基准残留判别力难以归因于病理。
- [Are Foundational Models Less Biased Than Specialized Models? An Ultrasound Study](https://papers.miccai.org/miccai-2026/0069-Paper4565.html) · 建议纳入，待审核 · `p-2da32ad6d26bca4e7b9c`
  该研究在两项产前超声任务中受控比较自监督预训练基础模型与经典监督基线，利用覆盖临床与采集亚组的雷达式偏差画像，发现基础模型复现基线偏差；预训练数据与任务对齐比规模更能影响亚组公平性。
- [Context is all you need: A causal framework for governing bias in clinical AI.](https://pubmed.ncbi.nlm.nih.gov/42993732/) · 相关，待核实是否纳入 · `p-4d615fab90a24703edd1`
  文章主张用因果与规范监督区分临床AI中“临床合理”与“不公正”的群体差异：若特征经由临床合理通路起作用，差异可接受；若只是标记某群体被对待的方式，则不公。作者提出六条准则的评判框架、四种实现途径，以及同时报告临床敏感度保持与偏差下降的双侧评估方案。
- [Building and Validating a Data-Governance Workflow for Artificial Intelligence-Based Tuberculosis Detection from Chest Radiographs, and Quantifying the Impact of Data Leakage.](https://europepmc.org/article/MED/42888308) · 机器建议排除，待抽查 · `p-a036330c773f5ab14093`
  提出七步数据治理流程（多源标准化、溯源管理、三种哈希去重、患者级划分、不变性核查、肺部分割、指纹版本冻结），在46,410张胸部X线片上构建多源结核数据集，并用配对重复实验量化重复影像与非患者级划分导致的数据泄漏对AUC的影响。
- [Evidence of limited biases in probed language-based assessments.](https://europepmc.org/article/MED/43002526) · 建议纳入，待审核 · `p-c3083ca58bc9a9905bcc`
  该研究用大语言模型嵌入和岭回归，对1,260名参与者的开放式心理健康描述进行抑郁/焦虑评估，并检验性别、年龄、教育、就业、收入及语言特征相关偏差；发现总体偏差有限，但症状严重度与更大评估误差相关，降采样训练数据可消除该偏差。
- [Is it possible to vaccinate AI against bias? An exploratory study in epilepsy.](https://europepmc.org/article/MED/43014131) · 建议纳入，待审核 · `p-ec7c0f5cb541d6dacee9`
  癫痫临床情景（诊断与治疗）中的探索性概念验证：对6个大型语言模型施加“重新考虑无关信息”的提示指令，比较富有与弱势复合人设下的应答准确率与组间差距，并用二值评分规则重新计算汇总结果，显示准确率提升与差距缩小，但个体模型结果不一致。
- [Large Language Models' Simulation of Patient Comprehension of Discharge Summaries: Multimodel Evaluation Study.](https://pubmed.ncbi.nlm.nih.gov/42912964/) · 建议纳入，待审核 · `p-ee8b2a7189a3d8b4887f`
  该研究用4个大语言模型（GPT-4.1、GPT-5.2、Claude Sonnet 4.5、Opus 4.6）通过人格提示模拟不同教育程度、性别与就医经历患者对出院小结的理解，并与99名真实受试者的回答进行对照；以众数平均绝对误差和期望序数距离衡量模型与人类的一致性，并按亚组比较公平性。结果显示教育是最稳定的分层轴，所有模型对高教育亚组的信息类题目拟合更好；基于感知的题目与不确定性表达拟合较差，模型普遍少选“不知道”。
- [Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1) · 建议纳入，待审核 · `p-3f85173155408b67cbb3`
  基于HCUP马里兰州2016-2023年CKD患者数据，构建LR、随机森林、XGBoost与KNN模型预测90天可预防住院，并按黑人与白人亚组比较AuROC、AuPRC与假阴性率。结果显示模型在黑人群体略优，白人患者FNR更高，作者将其与整体利用率较低相联系，属任务特异的种族公平性审计。
- [Can LLMs Follow Medical Expert Logic? A Benchmark for Hierarchical Logical Consistency in Risk-of-Bias Assessment](https://aclanthology.org/2026.emnlp-main.1866/) · 待分析／证据不足 · `p-47eaf8d74b18ff04f7fb`
- [Auditing Intersectional Bias in Clinical LLMs: Sparse Autoencoders Reveal Race-HIV Stigma Circuits](https://aclanthology.org/2026.emnlp-main.2687/) · 待分析／证据不足 · `p-7b9ff4c0f8764f93bcf5`
- [Substance Use, Mental Health, and Health care Disparities in Transgender Adolescents.](https://europepmc.org/article/MED/43102452) · 待分析／证据不足 · `p-280b09970b4acd990ff4`
- [Concern seriousness quantified in regulatory decisions as a main factor in questioning safe, trustworthy medical practice: a cross-sectional study](https://www.medrxiv.org/content/10.64898/2026.11.09.26366477v2) · 待分析／证据不足 · `p-14eaf136c89976d17a6c`
- [Beyond Outcome Gaps: Process-Aware Fairness Diagnosis for LLM-based Multi-Agent Decision Systems](https://aclanthology.org/2026.emnlp-main.1066/) · 待分析／证据不足 · `p-30a2d73f803615d16476`
- [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442) · 待分析／证据不足 · `p-4f1962ced04b96b8b71a`
- [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review and a Proposed Minimum Evaluation Checklist.](https://europepmc.org/article/MED/42933376) · 待分析／证据不足 · `p-8133fbf008b01c6049b4`
- [Beyond scales: Artificial intelligence, language, and behavior in suicide risk modeling-a narrative review.](https://europepmc.org/article/MED/43035089) · 待分析／证据不足 · `p-ee87c34c3078786f90ec`
- [Depression Measurement in Autistic Adults and Adults Who Did Not Meet Autism Criteria: Retrospective Psychometric Evaluation of the Patient Health Questionnaire-9 in Telehealth Psychotherapy](https://www.medrxiv.org/content/10.64898/2026.11.24.26368910v1) · 待分析／证据不足 · `p-2ad957d26f5c7aee0ec6`
- [Is Latin American brain anatomy "normal"? Construction and evaluation of a Chilean brain template](https://www.medrxiv.org/content/10.64898/2026.11.15.26368168v1) · 待分析／证据不足 · `p-6edcca7f896ef73b933f`
- [Automatic cerebral angiographic perfusion analysis](https://www.medrxiv.org/content/10.64898/2026.11.24.26368862v1) · 待分析／证据不足 · `p-aa3e702ee9c51dccac15`
- [Efficacy, Immunogenicity, and Safety of an Inactivated Bivalent EV-A71-CVA16 Vaccine in Children: A Randomized Phase 3 Trial](https://www.medrxiv.org/content/10.64898/2026.11.23.26368796v1) · 待分析／证据不足 · `p-cfd2aa3f5e6ee055efe9`
- [Phenome-wide associations of polygenic scores for anorexia nervosa and binge eating in the UK Biobank](https://www.medrxiv.org/content/10.64898/2026.11.25.26368946v1) · 待分析／证据不足 · `p-229b9574f43c96185a4e`
- [Effect of Varespladib in Patients with Neurotoxic Krait Envenoming: A Subgroup Analysis of the BRAVIO Trial](https://www.medrxiv.org/content/10.64898/2026.11.24.26368895v1) · 待分析／证据不足 · `p-3a76d346d8c0977b0c48`
- [Evidence sufficiency assessment enables cost-effective review allocation in on-premise clinical AI agents](https://arxiv.org/abs/2611.27390) · 待分析／证据不足 · `p-47bfdff79ce836890d5e`
- [How Cognitive Biases Propagate in LLM Clinical Differential Diagnosis](https://aclanthology.org/2026.emnlp-main.2434/) · 待分析／证据不足 · `p-571adf5881b83b061c2f`
- [Missing Outcomes and Treatment Effect Estimates in the A4 Study of Solanezumab](https://www.medrxiv.org/content/10.64898/2026.11.20.26368608v1) · 待分析／证据不足 · `p-87170aca6d0dc102d603`
- [Rapid species-specific molecular diagnosis of amoebic liver abscess by isothermal RNA amplification: a case report](https://www.medrxiv.org/content/10.64898/2026.11.24.26368577v1) · 待分析／证据不足 · `p-a1c2ddddc576f62a8e28`
- [Tokenization as Structural Inductive Bias: Grapheme-Constrained Subwords for Multilingual Modeling and Vocabulary Surgery](https://aclanthology.org/2026.emnlp-main.972/) · 待分析／证据不足 · `p-b90e609dcbb890fc0158`
- [Prediction Models for Frailty in People Living with HIV: Systematic Review.](https://pubmed.ncbi.nlm.nih.gov/43083745/) · 待分析／证据不足 · `p-e77b4e8ec31690f430b1`
- [Hitchhiker bias can distort inference of pathogen severity and pathogen-pathogen interactions from symptom-based surveillance: A modeling study](https://www.medrxiv.org/content/10.64898/2026.03.13.26348325v2) · 待分析／证据不足 · `p-ebd9a6e354da8839e341`
- [Machine learning-based risk prediction of hepatocellular carcinoma in patients with chronic hepatitis B: current evidence and future directions.](https://europepmc.org/article/MED/43064890) · 待分析／证据不足 · `p-b7ac23993de63dc9a3e9`
- [Nurse academics' experiences and perceptions of artificial intelligence in education, research, clinical practice and nursing management: a qualitative descriptive study](https://europepmc.org/article/PPR/PPR1377304) · 待分析／证据不足 · `p-a32ef1d9039b99e3a452`
- [In-context learning for medical artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/43008739/) · 待分析／证据不足 · `p-62e5a416316a8b47bef5`
- [Artificial Intelligence and Large Language Models Across the Heart Failure Care Pathway: A Narrative Review.](https://europepmc.org/article/MED/43082831) · 待分析／证据不足 · `p-ab4efeacd54e3349a616`
- [Risk Factors and Predictive Models for Gastrostomy Tube Placement After Stroke: A Systematic Review and Meta-Analysis.](https://pubmed.ncbi.nlm.nih.gov/43098281/) · 待分析／证据不足 · `p-0dc76e417e5f7acfc0e8`
- [Widening racial and ethnic disparities in Helicobacter pylori infection in the United States: a Bayesian meta-analytic catalytic model of age-specific forces of infection.](https://pubmed.ncbi.nlm.nih.gov/43100421/) · 待分析／证据不足 · `p-12cf8d4345fb9430579f`
- [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446) · 待分析／证据不足 · `p-68c5abdf7119f5f4bcd2`
- [Targeted Muscle Reinnervation (TMR) or Regenerative Peripheral Nerve Interface (RPNI) for pain prevention in patients with limb amputation: A systematic review and meta-analysis](https://www.medrxiv.org/content/10.64898/2026.11.15.26368167v1) · 待分析／证据不足 · `p-2de5de1edcd6ef87fdd9`
- [Early patient-level quality of care and in-hospital outcomes among preterm and low-birth-weight newborns in Western Kenya: a multicentre retrospective record-review study](https://www.medrxiv.org/content/10.64898/2026.11.16.26368257v1) · 待分析／证据不足 · `p-54fd6d0e38687961a27a`
- [The Caffeinated Brain Part 4: Effects of Caffeine on Human Functional MRI-Task-Evoked Brain Activity and Intrinsic Functional Networks: A Systematic and Mechanistic Review.](https://europepmc.org/article/MED/43092952) · 待分析／证据不足 · `p-93ee7fb9315966a0abbf`

## In-processing Mitigation

- [Reducing Demographic Bias in Medical Imaging Using Siamese Representation Learning.](https://europepmc.org/article/MED/43073644) · 建议纳入，待审核 · `p-0a390b95349dfe653b38`
  提出基于孪生网络与三元组损失的医学影像去偏框架，将人口学属性纳入三元组选择，在胸腔积液胸片和阿尔茨海默病脑MRI上评估，并以AUROC、TPR及equalized odds差异衡量，报告种族、年龄和性别TPR差距下降。
- [Applications of Fairness Training in Artificial Intelligence to Ophthalmic Disease Diagnosis using External Eye Photographs](https://europepmc.org/article/PPR/PPR1363752) · 建议纳入，待审核 · `p-21b44eb38a70c944169c`
  该研究利用马萨诸塞眼耳医院9,878名患者的40,687张外眼照片，构建并评估深度学习与视觉语言模型（WResNet、EfficientNet、ViT、LLaVA）用于糖尿病视网膜病变、晚期AMD和青光眼的二分类诊断，以AUC衡量性能，并以公平性缩放AUC（ES-AUC）量化性别、种族和族裔差异，同时比较五种公平性训练策略的缓解效果。
- [FSD-Net: A Unified Skin-Tone-Aware Framework for Fair Skin Lesion Segmentation and Classification](https://europepmc.org/article/PPR/PPR1370450) · 建议纳入，待审核 · `p-3daf0c4282bca4f685cf`
  提出FSD-Net，在皮肤病变分割与分类两阶段同时考虑肤色公平性：用连续肤色评分经FiLM调制ViT分割骨干，并以分割ROI训练Swin分类器；在ISIC、PH2和HAM10000上报告Dice、分类准确率及Equalized Opportunity差距，并做消融和统计检验。
- [FairPneum: Improving Fairness in Pneumonia Diagnosis and Lesion Segmentation](https://papers.miccai.org/miccai-2026/0371-Paper0602.html) · 建议纳入，待审核 · `p-fa33ff74e94399d2f0e4`
  FairPneum 针对肺炎诊断与病灶分割中的数据集偏差，提出分层嵌入解耦与对抗训练，并结合反事实嵌入的反偏差训练，以及两个评估多敏感属性全局公平性的指标；在 COVID-19 胸片和内部肺炎 CT 数据集上报告公平性与性能提升。
- [MelanoFusion: An Explainable and Uncertainty-Aware Hybrid CNN–Transformer Framework for Dermoscopic Melanoma Detection](https://europepmc.org/article/PPR/PPR1370178) · 建议纳入，待审核 · `p-fd455cc2a36673f35d55`
  提出MelanoFusion混合CNN–Transformer框架，结合可解释性、不确定性估计与面向公平性的表征学习用于皮肤镜黑色素瘤检测，并在三个数据集上评估判别、校准、不确定性和年龄/性别亚组表现。
- [AEGIS: Anatomy-Embedded Group-Invariant Segmentation for Fair Medical Foundation Models](https://papers.miccai.org/miccai-2026/0036-Paper0597.html) · 建议纳入，待审核 · `p-bc4b6d09d8998f726af9`
  提出AEGIS框架，在参数高效微调下为HNSCC分割引入属性条件特征对齐与历史感知动态加权，在保持通用模型精度的同时改善亚组公平性。
- [Equity-Aware Self-supervised Multi-domain Connectome Representation Learning for Major Depressive Disorder Diagnosis](https://papers.miccai.org/miccai-2026/0352-Paper4867.html) · 待核验 · `p-c04d10cbe8d546d4a78b`
  提出RESOLVE自监督多域功能连接组表征学习框架，双图编码器融合相关与相干连接，并用最优传输对齐亚组分布，在REST-meta-MDD上评估诊断性能与人口学偏差。
- [FairGE: Gated Expert Routing for Intersectional Fairness in Medical Foundation Models](https://papers.miccai.org/miccai-2026/0369-Paper2301.html) · 建议纳入，待审核 · `p-d8402c52ef989994698a`
  提出FairGE，一种面向医学基础模型的多属性门控专家适配框架，通过分布感知混合专家与多属性对抗净化，缓解交叉子群样本稀疏和敏感属性泄漏，在HAM10000与Harvard-FairVLMed上降低边缘及交叉群体差异并提升最差组性能。
- [Multiview Integration for Robust Echocardiographic Embeddings: Accessible AI for Clinical Practice.](https://pubmed.ncbi.nlm.nih.gov/43050803/) · 建议纳入，待审核 · `p-0aed599c7fa1f8e12a36`
  该研究构建基于transformer的多视角超声心动图编码器，将多个视频整合为统一的检查级向量嵌入，并在21项二分类任务上评估。作者引入对抗学习以降低嵌入对人口学捷径（性别、种族）的依赖，并系统改变对抗权重，考察可预测性与临床性能之间的权衡，结果为仅在强权重下降低性别与种族可预测性且临床性能显著受损。
- [When multi-institutional dataset aggregation masks shortcut-like behavior in Foundation Models for medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42641372/) · 建议纳入，待审核 · `p-b450c1e3be8d7e77257b`
  研究乳腺X线摄影分类中基础模型特征在十个异质数据集聚合训练下的捷径样行为：数据集身份可从嵌入中恢复，临床标签可分性较低，并出现数据集依赖的错误率、置信度与校准差异；进一步比较对抗训练、最差组优化和平衡微调的缓解效果。
- [Transforming Pixels to Phenomics-based Representations for Generalizable Medical AI: Findings from the International AID-MRI Study](https://europepmc.org/article/PPR/PPR1377424) · 建议纳入，待审核 · `p-f601c24e9402da55151a`
  研究利用国际AID-MRI队列的cine CMR，比较原始像素与4D心脏形态/形变表型表征训练的HCM分类器，在扫描仪厂商、型号及参与者性别和种族等压力测试下评估泛化，报告表型表征保持较高AUC。
- [Robust Mitigation of Age-Dependent Confounding Effects via Sample-Difficulty Decorrelation](https://papers.miccai.org/miccai-2026/0904-Paper2145.html) · 建议纳入，待审核 · `p-f8792168c048c56497d6`
  提出针对医学影像分类中年龄混杂的稳健缓解框架：按标签条件建模样本难度并对年龄–难度趋势去相关，结合Huber加权与年龄覆盖分数，在两套放射学数据上降低年龄相关的真阳性/假阳性差异并保持AUC。
- [Fair Curriculum Learning for Concept Bottleneck Models in Dermatology](https://papers.miccai.org/miccai-2026/0368-Paper3379.html) · 建议纳入，待审核 · `p-675a97ae8de0bf2b708b`
  提出Fair Curriculum CBM，以四阶段课程学习在训练中按公平目标排序并引入对抗去偏；在SkinCon的6个Fitzpatrick类型上，最低组F1提高63%，性能差距降低44%，总体F1提高5.3%。
- [Group-Conditioned Representation Modulation for Fair Skin Disease Diagnosis](https://papers.miccai.org/miccai-2026/0436-Paper1968.html) · 建议纳入，待审核 · `p-aaa2c7f2ea357cdbb78f`
  提出组条件表征调制框架，针对共享骨干下群体特定特征表达不足的问题，识别与群体缺乏稳定对齐的表征成分并选择性调制，在不改变网络结构的情况下缩小皮肤病诊断的组间性能差距，实验显示总体准确率仍具竞争力。
- [Fairness Beyond Demographics: Optimizing Performance Across Appearance-Based Hidden Cohorts in Medical Imaging](https://papers.miccai.org/miccai-2026/0370-Paper4959.html) · 建议纳入，待审核 · `p-093d51b952e8b4d0c97a`
  提出无标签隐藏队列公平性（LHCF）训练范式：按图像外观将样本聚类为K个队列，在隐藏子群上优化公平性，以缓解多人口属性组合稀疏问题；并构建HIDFairBench，报告单/多人口属性上的公平性结果。
- [fairGATE: traceable least-well-served group fairness correction of prediction models for binary and continuous outcomes](https://europepmc.org/article/PPR/PPR1376412) · 机器建议排除，待抽查 · `p-f589ac782cd8ad31ebda`
  提出 fairGATE，一种针对偏差朴素预测模型的处理中公平校正方法，以 R 包实现，聚焦服务最差群体的错误率差距，支持二分类与连续结局及任意群体或交叉群体，并在 11 项留出任务上与公平树集成方法比较；5 项以种族为保护属性的人口普查任务中，最差群体差异降低 33%–61%。
- [Prior-Anchored Debiasing for Long-Tailed Multi-Organ Pathology Report Generation](https://papers.miccai.org/miccai-2026/0809-Paper2990.html) · 机器建议排除，待抽查 · `p-8a011ff9e5a9c0f95dd2`
  针对多器官病理报告生成的长尾分布问题，提出PriOrGen框架：视觉原型锚定瓶颈模块抑制编码器对头类器官模式的偏好，器官特异性元报告锚定库检索文本先验以引导解码器，并在多器官病理数据集上头/尾类别报告生成均优于现有方法。
- [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442) · 待分析／证据不足 · `p-4f1962ced04b96b8b71a`
- [In-context learning for medical artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/43008739/) · 待分析／证据不足 · `p-62e5a416316a8b47bef5`

## Mitigation with Unverified Stage

- [A Multi-Model Framework for Explainable Sepsis Mortality Prediction With Dynamic Fairness and Drift Analysis.](https://europepmc.org/article/MED/43056270) · 建议纳入，待审核 · `p-3f9a2ee2dec669d59e15`
  该研究将算法公平性重构为随模型重训练演化的动态生命周期属性，基于MIMIC-IV构建多模型脓毒症死亡预测框架（LSTM AUC 0.884），在15轮重训练与16个交叉子群上同步监测TPR/FPR/FOR差距，比较静态重加权与动态自适应公平控制器，并在eICU做跨机构公平审计与SHAP稳定性分析。
- [Self-report label bias in machine learning screening for undiagnosed diabetes: development, validation and offline on-device deployment of an interpretable HbA1c-anchored tool.](https://pubmed.ncbi.nlm.nih.gov/43033525/) · 待核验 · `p-8e1089bbb872533b5f51`
  基于NHANES与BRFSS数据，量化自报糖尿病诊断标签如何改变筛查模型优先人群，发现该标签部分编码就医可及性；采用正-未标记学习校正BRFSS模型，并开发、验证可解释的HbA1c锚定筛查工具（EBM），在同等转诊率下与指南规则比较并做外部验证。
- [Recoverability-Centered Trajectory Governance for Long-Horizon Clinical AI Agents.](https://europepmc.org/article/MED/43066768) · 机器建议排除，待抽查 · `p-a7799d62e7ff28b673f4`
  提出以“可恢复性”为中心的长程临床AI智能体轨迹治理框架，区分“可逆性”（动作属性）与“可恢复性”（演化轨迹属性），定义恢复裕度与再授权边界，并设想持续义务追踪、独立监测、权限收缩、降级运行与人工接管等机制，以及轨迹压力测试、恢复裕度指标与中断接管测试等评估手段。
- [Context is all you need: A causal framework for governing bias in clinical AI.](https://pubmed.ncbi.nlm.nih.gov/42993732/) · 相关，待核实是否纳入 · `p-4d615fab90a24703edd1`
  文章主张用因果与规范监督区分临床AI中“临床合理”与“不公正”的群体差异：若特征经由临床合理通路起作用，差异可接受；若只是标记某群体被对待的方式，则不公。作者提出六条准则的评判框架、四种实现途径，以及同时报告临床敏感度保持与偏差下降的双侧评估方案。
- [Ethical guidelines for deploying artificial intelligence applications in the pathology field: Lessons learned from a prospective framework in a large tertiary care academic medical center.](https://pubmed.ncbi.nlm.nih.gov/42761742/) · 待核验 · `p-a9324f28d8acd70d333c`
  文章指出病理AI算法存在年龄、性别、种族和民族偏见并造成不同人群性能差异，提出涵盖治理领导、预处理、处理、部署和持续监测的伦理框架，以促进病理AI公平使用。

## Post-processing Mitigation

- [Evidence sufficiency assessment enables cost-effective review allocation in on-premise clinical AI agents](https://arxiv.org/abs/2611.27390) · 待分析／证据不足 · `p-47bfdff79ce836890d5e`
- [Prediction Models for Frailty in People Living with HIV: Systematic Review.](https://pubmed.ncbi.nlm.nih.gov/43083745/) · 待分析／证据不足 · `p-e77b4e8ec31690f430b1`

## Pre-processing Mitigation

- [Reliable Skin-Tone Fairness in Dermatology AI: From Lesion-Level Leakage to Tone-Adaptive Learning](https://europepmc.org/article/PPR/PPR1345750) · 建议纳入，待审核 · `p-53d198d32447f559a258`
  提出面向皮肤色调的预处理流程（选择性对比增强与风险感知增强），并在HAM10000、PAD-UFES-20和Fitzpatrick17k上评估。建立病灶分组分层评估协议，量化病灶级泄漏对性能的影响，指出亮度代理不可靠，并发布leakaudit工具。
- [Governed Auditing of Hidden Failure Slice Discovery in Emergency Department Admission Models Agnostic to Sensitive Attributes](https://europepmc.org/article/PPR/PPR1363950) · 建议纳入，待审核 · `p-802f852b1e8f331fe15d`
  提出BASiC与ASAP可审计流程，在急诊入院预测模型中不依赖敏感人口学属性，利用临床规则与折外误差信号发现失败切片，并进行候选筛选和样本加权；在Kaggle、RIPAS与NHAMCS数据上评估多种模型并做外部验证。
- [Controllable Generation of Diverse Dermatological Imagery for Fair and Efficient Malignancy Classification](https://papers.miccai.org/miccai-2026/0203-Paper1473.html) · 建议纳入，待审核 · `p-ecb66669bd8fa0326b87`
  提出 cgDDI 混合生成框架，合成多样化皮肤色调与部位的健康及罕见病变皮肤图像，用于提升皮肤恶性肿瘤分类的公平性与效率；在 DDI 与 Fitzpatrick17k 上验证分类准确率和公平性指标，并公开大规模合成图像、代码与生成模型。
- [BMR-Restormer: A transformer-based blind inpainting network for ultrasound marker removal.](https://pubmed.ncbi.nlm.nih.gov/42551183/) · 建议纳入，待审核 · `p-3295b40be2839e3ffd5b`
  提出BMR-Restormer用于超声图像人工标记去除，结合MGTA/MWSA与渐进学习；并评估标记造成的模型偏倚，显示含标记训练模型在无标记图像上分类、分割和检测性能显著下降。
- [CIPHER: Causal Intervention Pathways for Healthcare Equity and Robustness](https://papers.miccai.org/miccai-2026/0168-Paper2601.html) · 建议纳入，待审核 · `p-eeaf2cb426e9dc3b77fa`
  提出CIPHER框架，用结构因果模型刻画敏感属性影响医学影像的四条路径，并借助扩散模型与无分类器引导生成反事实样本进行多路径干预。在胸片和皮肤镜基准上，最差组差异平均降低35.8%，总体诊断准确率提升。
- [Correcting historical bias in machine learning predictions of healthcare utilization in India.](https://europepmc.org/article/MED/43050464) · 建议纳入，待审核 · `p-7abe2e1b40324a466501`
  该研究使用印度LASI队列55,698名老年人数据，分别在全人群与无未满足医疗需求子样本上训练梯度提升模型，预测门诊与住院服务利用，并按收入、种姓等社会经济亚组比较预测差异，结合SHAP解释与WHO-CHOICE单位成本估算全国费用影响，指出历史就医可及性不平等可能造成预测偏差。
- [Development and regional validation of a literacy-fair verbal cognitive screen for older adults in India.](https://europepmc.org/article/MED/43042671) · 建议纳入，待审核 · `p-04210e1f154be8b67c44`
  研究在印度LASI-DAD队列中开发并验证完全口语化、无文字依赖的认知筛查模型Verbal-4，比较其与HMSE、Mini-Cog等工具的判别力，并按识字水平及地区验证，报告识字组间AUC相近及对临床CDR标准的验证结果。
- [Evidence of limited biases in probed language-based assessments.](https://europepmc.org/article/MED/43002526) · 建议纳入，待审核 · `p-c3083ca58bc9a9905bcc`
  该研究用大语言模型嵌入和岭回归，对1,260名参与者的开放式心理健康描述进行抑郁/焦虑评估，并检验性别、年龄、教育、就业、收入及语言特征相关偏差；发现总体偏差有限，但症状严重度与更大评估误差相关，降采样训练数据可消除该偏差。
- [Is it possible to vaccinate AI against bias? An exploratory study in epilepsy.](https://europepmc.org/article/MED/43014131) · 建议纳入，待审核 · `p-ec7c0f5cb541d6dacee9`
  癫痫临床情景（诊断与治疗）中的探索性概念验证：对6个大型语言模型施加“重新考虑无关信息”的提示指令，比较富有与弱势复合人设下的应答准确率与组间差距，并用二值评分规则重新计算汇总结果，显示准确率提升与差距缩小，但个体模型结果不一致。
- [Mortality and In-Hospital Costs After Surgical Treatment of Periprosthetic Femoral Fractures Following Hip Arthroplasty: A Retrospective Single-Centre Cohort Study.](https://europepmc.org/article/MED/43091652) · 待分析／证据不足 · `p-dae01bfbcd68295e55a8`
- [Large Language Models for Electronic Health Records in Emergency Department (ED) and ED-Adjacent Emergency Care-Technical Strategies, Clinical Tasks, and Workflow Integration: Systematic Review.](https://europepmc.org/article/MED/43071442) · 待分析／证据不足 · `p-4f1962ced04b96b8b71a`
- [Trustworthiness Evaluation of Medical Vision-Language Models: A Scoping Review and a Proposed Minimum Evaluation Checklist.](https://europepmc.org/article/MED/42933376) · 待分析／证据不足 · `p-8133fbf008b01c6049b4`
- [Beyond scales: Artificial intelligence, language, and behavior in suicide risk modeling-a narrative review.](https://europepmc.org/article/MED/43035089) · 待分析／证据不足 · `p-ee87c34c3078786f90ec`
- [SimCHW: ABrowser-Based, Multi-Modal AI Simulation Platform for Community Health Worker Communication Training](https://europepmc.org/article/PPR/PPR1374041) · 待分析／证据不足 · `p-61abe6360f23eaf69007`
- [Prediction Models for Frailty in People Living with HIV: Systematic Review.](https://pubmed.ncbi.nlm.nih.gov/43083745/) · 待分析／证据不足 · `p-e77b4e8ec31690f430b1`
- [The Role of Ethics in the Use of Big Data in Healthcare Information Management.](https://europepmc.org/article/MED/43089248) · 待分析／证据不足 · `p-004ba623cc2e6001aabe`
- [In-context learning for medical artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/43008739/) · 待分析／证据不足 · `p-62e5a416316a8b47bef5`
- [A Narrative Review on Cleft Lip and/or Palate: Epidemiology, Burden, Outcome Measurement and the Imperative for a Region-Specific Utility Index in Ghana.](https://europepmc.org/article/MED/43095072) · 待分析／证据不足 · `p-df6f67e4424bb7655357`
- [Widening racial and ethnic disparities in Helicobacter pylori infection in the United States: a Bayesian meta-analytic catalytic model of age-specific forces of infection.](https://pubmed.ncbi.nlm.nih.gov/43100421/) · 待分析／证据不足 · `p-12cf8d4345fb9430579f`
- [Data-Driven Methods Supporting Mental Health and Well-Being Service Delivery: Umbrella Review.](https://europepmc.org/article/MED/43097446) · 待分析／证据不足 · `p-68c5abdf7119f5f4bcd2`
- [Targeted Muscle Reinnervation (TMR) or Regenerative Peripheral Nerve Interface (RPNI) for pain prevention in patients with limb amputation: A systematic review and meta-analysis](https://www.medrxiv.org/content/10.64898/2026.11.15.26368167v1) · 待分析／证据不足 · `p-2de5de1edcd6ef87fdd9`
- [The Caffeinated Brain Part 4: Effects of Caffeine on Human Functional MRI-Task-Evoked Brain Activity and Intrinsic Functional Networks: A Systematic and Mechanistic Review.](https://europepmc.org/article/MED/43092952) · 待分析／证据不足 · `p-93ee7fb9315966a0abbf`

## 待分类

- [Deep Survival Analysis with Temporal Trajectory Embedding for Substandard Life Insurance Pricing: A DeepSurv Modeling Study of Type 2 Diabetes Mellitus](https://europepmc.org/article/PPR/PPR1360391) · 机器建议排除，待抽查 · `p-12f4eff61a09eab3bddf`
  基于约184万条2型糖尿病住院理赔记录构建DeepSurv深度生存定价框架，引入Elastic Net正则化、LSTM时序轨迹与SHAP归因，将生存概率映射为次标准体保费，并对比EM、GLM/Tweedie等传统精算模型的费率倒挂与线性假设局限。
- [DRLCI: Dual-view Representation Learning Framework for Predicting Drug-Gene Interactions via Causal Intervention.](https://europepmc.org/article/MED/43013439) · 机器建议排除，待抽查 · `p-009e12912fe734931786`
  提出 DRLCI 双视图表示学习框架，用于药物-基因相互作用预测：关系感知图卷积自适应加权邻居贡献，引入因果干预掩码与因果去偏对比损失抑制难负样本混杂，并通过门控融合纳入外部医学先验文本知识；在 DrugBank 与 DGIdb 上取得最优性能。
- [DINOv3-SAM: Fusing Semantic and Anatomical Foundation Models for Robust Medical Image Classification.](https://europepmc.org/article/MED/42972189) · 机器建议排除，待抽查 · `p-025d4680a20363b0f28f`
  提出DINOv3-SAM双编码器框架，融合自监督DINOv3语义特征与SAM解剖感知特征，经CBAM注意力精炼后进行胸部X线与皮肤病变分类，在五个公开数据集上验证稳健性与性能。
- [Occlusion-aware Disparity Estimation via Depth Prior Embedded Cost Volume for Stereo Endoscopic Images](https://papers.miccai.org/miccai-2026/0721-Paper4567.html) · 机器建议排除，待抽查 · `p-0b739880269111f3d0bf`
  提出DEDENet，利用单目深度先验构建深度先验嵌入代价体，改善内窥镜立体图像在遮挡区域的视差估计，并在SCARED数据集上评估。
- [Entropy Minimization without Model Collapse: Mitigating Prediction Bias in Medical Imaging](https://neurips.cc/virtual/2026/poster/149828) · 机器建议排除，待抽查 · `p-13f54aea84bf39dd101a`
  提出DSBR偏差校正目标，用于缓解熵最小化测试时适应中的预测类别分布偏置与模型崩溃，并在四个医学影像数据集及ImageNet-C上评估适应稳定性。
- [A preregistered simulation study provided evidence on the appropriate use of data-driven variable selection in descriptive multivariable regression modeling.](https://pubmed.ncbi.nlm.nih.gov/42486194/) · 机器建议排除，待抽查 · `p-2076a6e307f6e08acb19`
  该预注册模拟研究比较了后向消除法与Lasso等数据驱动变量选择方法在流行病学描述性多变量回归中的表现，以真阳性率、假阳性率、模型选择率和回归系数偏倚为评价指标，覆盖结局类型、样本量与信噪比等情景，并提出实用的选择决策框架。
- [Computational Nutrition 2.0: From Static Models to Closed-Loop Agentic Systems for Personalized Nutrition.](https://pubmed.ncbi.nlm.nih.gov/42805435/) · 机器建议排除，待抽查 · `p-220234c949e46cfa70a4`
  本文提出“计算营养2.0”框架，主张用具备持续学习、自主感知与对话能力的AI智能体，推动个性化代谢响应预测、营养因果推断、饮食相关疾病风险动态监测与营养政策仿真四个方向从静态模型转向闭环智能体系统。文中明确承认数字孪生等设想仍属愿景，需依赖智能体技术、传感器可靠性与监管审批的进一步突破。
- [Structure-Biased Graph Learning for Multimodal Survival on EHR](https://neurips.cc/virtual/2026/poster/155436) · 机器建议排除，待抽查 · `p-2e9e35ce1c4be18c0e3a`
  提出M-CADENCE多模态生存预测模型，为每种EHR模态构建稀疏、无环的加权图并以跨模态图控制参数量，在五个EHR基准（ICU死亡、循环衰竭、急诊竞争风险）上取得最佳一致性指数，并用十种语言模型评估学到的边在生理上是否合理。
- [Improving Target-Adverse Event Association Prediction via Inverse Node Frequency Transformation to Mitigate Knowledge Graph Topological Bias](https://europepmc.org/article/PPR/PPR1373652) · 机器建议排除，待抽查 · `p-3f6acf4e270b22ab1a5d`
  该文面向治疗性蛋白靶点-不良事件关联预测，提出逆节点频率（INF）归一化方法，用于缓解知识图谱中度数偏置（少数枢纽节点主导预测信号）的问题，并在外部未使用过的关联集上验证低度靶点召回率与排序指标表现。
- [Cohort Versus Nested Case-Control Designs for Predicting Early-Onset Gastrointestinal Cancer Using Electronic Health Records](https://www.medrxiv.org/content/10.64898/2026.10.16.26365758v2) · 机器建议排除，待抽查 · `p-4501774405f48d459bfb`
  该研究比较队列设计与嵌套病例对照设计对基于电子健康档案的早发性胃肠道肿瘤（EOGIC）预测模型的影响，评估AUPRC、AUROC、等渗重校准前后的校准度以及特征排序的稳定性，并比较LASSO、XGBoost与多层感知机。结论认为队列设计更贴近真实发病率与时间关系，病例对照设计所得排序更依赖算法，模型应在发病代表性队列中重新评估与校准。
- [ARBITER: retrieval-augmented generation for automated PROBAST+AI risk-of-bias assessment of HIV, HBV and HCV prediction models: a proof-of-concept validation study](https://europepmc.org/article/PPR/PPR1351930) · 机器建议排除，待抽查 · `p-48b9e5d40beb02d005ae`
  ARBITER是一项基于检索增强生成的风险偏倚评估工具，用于HIV、HBV和HCV预测模型的PROBAST+AI评估，并与Claude Sonnet 4.6及人类统计专家比较一致性。
- [Development and internal validation of a CSF-free machine-learning model to distinguish immune checkpoint inhibitor-induced encephalitis from HSV-1 and anti-LGI1 encephalitis](https://europepmc.org/article/PPR/PPR1354554) · 机器建议排除，待抽查 · `p-4d243e183a986cc09be8`
  研究开发并内部验证一个不含脑脊液特征的随机森林模型，用于区分免疫检查点抑制剂相关脑炎与HSV-1脑炎及抗LGI1脑炎，比较含与不含CSF特征的判别、校准和决策曲线表现，并分析MRI等特征贡献。
- [Comparative effectiveness of initiating nifedipine versus labetalol in early gestation for chronic hypertension in pregnancy.](https://europepmc.org/article/MED/43072612) · 机器建议排除，待抽查 · `p-61e05492485eb59d2377`
  基于Merative MarketScan商业理赔数据库的目标试验模拟，比较妊娠23周前开始使用硝苯地平与拉贝洛尔的孕妇在妊娠丢失、早产及子痫前期风险上的差异，采用加权Aalen-Johansen估计处理混杂、信息性删失与竞争风险。
- [Development and internal validation of a CSF-free machine-learning model to distinguish immune checkpoint inhibitor-induced encephalitis from HSV-1 and anti-LGI1 encephalitis](https://europepmc.org/article/PPR/PPR1355264) · 机器建议排除，待抽查 · `p-66a0131f9ccb7890785d`
  该研究在51例中开发并内部验证随机森林模型，用于区分免疫检查点抑制剂相关脑炎、HSV-1脑炎和抗LGI1脑炎，比较含与不含CSF特征的判别和校准，并报告MRI与CRP为主要贡献。
- [Antibiotic Choice for Community-Acquired Pneumonia in Children With Medical Complexity.](https://europepmc.org/article/MED/42838530) · 机器建议排除，待抽查 · `p-72d2098ba0d9a6374d16`
  本研究采用目标试验模拟的队列设计，在学术医疗系统内比较医学复杂儿童（CMC）因非重症社区获得性肺炎（CAP）住院时，初始使用广谱抗生素与窄谱抗生素的疗效差异。研究纳入847次住院记录，采用逆概率治疗加权控制混杂，并以Royston-Parmar生存模型分析出院时间，结果显示两组在出院时间、进展为重症CAP及30天再就诊方面均无显著差异。
- [A multimodal CT-based machine-learning model for differentiating pulmonary sarcomatoid carcinoma from conventional non-small cell lung cancer: an internally validated study](https://europepmc.org/article/PPR/PPR1348078) · 机器建议排除，待抽查 · `p-7d6abfecd7636ea459d5`
  该研究基于三个中心的397例患者，构建临床-CT语义、放射组学和深度学习特征的多模态融合模型，用于在病理诊断前区分肺肉瘤样癌（PSC）与普通非小细胞肺癌，并采用重复嵌套交叉验证评估判别力、校准与工作点表现。
- [Mediterranean Diet, Physical Activity, and Sleep in Endometriosis: An Age-Comparable Case-Control Study with Exploratory Machine Learning Discrimination.](https://pubmed.ncbi.nlm.nih.gov/43030256/) · 机器建议排除，待抽查 · `p-871ab9f4cc09b5f81ad5`
  该横断面病例对照研究比较177名女性（77例自报并经操作确诊的子宫内膜症患者与100名年龄更接近的对照）的地中海饮食、体力活动与睡眠情况，用年龄校正逻辑回归和三种机器学习算法评估自我报告数据对子宫内膜症的区分能力（最优AUC-ROC 0.933，仅用前置与饮食变量为0.67–0.73）。结论认为校正年龄与多重检验后饮食和体力活动无组间差异。
- [Anthropometric and Psychological Variables Associated with Body Mass Index: A Sex-Stratified Evaluation of Students from a Romanian University.](https://pubmed.ncbi.nlm.nih.gov/43028626/) · 机器建议排除，待抽查 · `p-923f4ac4a8b6eae7cf82`
  该研究为罗马尼亚奥拉迪亚大学445名学生的横断面研究，按性别分层分析颈围、体质指数肥胖指数（BAI）、右手2D:4D指长比及生活满意度、社会支持等心理社会变量与BMI分组的关联，采用多变量线性回归与探索性ROC分析；结果颈围与BAI为主要显著正相关指标，指长比单独分类AUC在男性0.745、女性0.805。
- [CHARMS and PROBAST+AI: an updated template for Data Extraction and Risk of Bias Assessment in systematic reviews of prediction models](https://www.medrxiv.org/content/10.64898/2026.08.26.26361189v2) · 机器建议排除，待抽查 · `p-924cebecd0e2a9924572`
  该文介绍更新版CHARMS与PROBAST+AI Excel数据提取与偏倚风险评估模板，用于系统评价传统统计与AI/ML临床预测模型，新增预测变量预处理、类别不平衡处理、重校准与数据泄漏等信号问题，并自动生成汇总表与图形。
- [Learning from Maternal Mortality Confidential Enquiries: Sociodemographic Determinants Relevant to Equitable Guideline Development](https://europepmc.org/article/PPR/PPR1359271) · 机器建议排除，待抽查 · `p-97c54bcea3ab95e0c708`
  该综述比较高收入国家孕产妇死亡保密调查报告，提取与孕产妇死亡相关的社会人口学决定因素，并为16个国家制定公平清单以支持女性健康指南制定。
- [Association between patients’ knee posture and patient satisfaction in primary care consultations](https://europepmc.org/article/PPR/PPR1365698) · 机器建议排除，待抽查 · `p-b1c2ba955b21e73bf64e`
  该研究为探索性观察研究，纳入东京女子医科大学综合内科门诊患者，通过对问诊录像最后30秒双膝姿势（屈曲/中立/伸展）进行人工目视分类，并以12条目患者满意度问卷评估满意度，用单因素方差分析和Bonferroni校正比较组间差异。结果显示中立膝姿势组满意度显著高于伸展组，但作者强调结果仅为探索性，不能推断因果。
- ["Independent Predictors of Early Mortality among TB/HIV Co-infected Patients in Northern Cameroon: A Multivariate Logistic Regression and Sensitivity Analysis"](https://www.medrxiv.org/content/10.64898/2026.11.17.26368275v1) · 机器建议排除，待抽查 · `p-b285bb46f70ad453d388`
  该研究分析喀麦隆北部TB/HIV合并感染者早期死亡的危险因素，使用多变量logistic回归及地理分层敏感性分析，发现偏远地区、WHO III/IV期、依从性差和高病毒载量相关。
- [AI-Based Prediction of Total Porosity Volume Fraction from 3D CT Volumes: A Volumetric Regression Approach](https://europepmc.org/article/PPR/PPR1370350) · 机器建议排除，待抽查 · `p-b34d58a13643bfcc986f`
  提出基于3D CNN的工业CT孔隙体积分数直接回归方法，绕过分割；用合成体模和噪声水平比较Otsu与随机森林，并指出合成数据中的捷径学习问题。
- [Interpretable Probabilistic Medical Image Segmentation via Gaussian Process with Explicit Modelling of Annotation Bias and Variability](https://papers.miccai.org/miccai-2026/0506-Paper2379.html) · 机器建议排除，待抽查 · `p-b856d6298dcd05b4e49b`
  提出基于随机变分高斯过程的logit空间概率分割框架，将预测分解为图像相关参考logit分布与标注者特定的偏置/方差扰动，从而显式刻画标注者间与标注者内变异对预测分布的影响；在多标注者医学图像数据集上校准改善而分割精度相当。
- [A deep learning model for detection and staging of osteonecrosis of the femoral head on x-ray images: a retrospective, large-scale, multicentre study in China.](https://europepmc.org/article/MED/42934014) · 机器建议排除，待抽查 · `p-b93a39c7c0676b99e9b3`
  该回顾性多中心研究基于YOLOv8开发了OsteoAID模型，用16家中国三级医院的髋部正位X线图像实现股骨头坏死（ONFH）的自动检出与Ficat-Arlet分期，并与影像科医生、骨科医生及MRI金标准进行比较，报告了较高准确率及辅助诊断带来的提升。
- [Explainable Classification Models for Identifying Elevated Gastrointestinal Symptom Burden in Honduran Communities: A Cross-Sectional Study.](https://pubmed.ncbi.nlm.nih.gov/43028313/) · 机器建议排除，待抽查 · `p-c4d939a39c87bfe230c4`
  该研究在洪都拉斯5省85个社区1838名12–49岁居民中，用人口学与生活方式数据构建可解释模型，识别同时存在多种胃肠道症状负担者。比较逻辑回归与六种机器学习分类器，采用重复嵌套交叉验证与社区分组交叉验证，评估区分度、校准、决策曲线、SHAP及亚组表现，结论为简约逻辑回归性能与复杂模型相当。
- [Scalable frameworks for local evaluation of AI-enabled imaging devices using PACS-integrated large language models](https://www.medrxiv.org/content/10.64898/2026.11.25.26368956v1) · 机器建议排除，待抽查 · `p-c7836e10749ff97a50e0`
  该研究在符合HIPAA的PACS环境中部署LLM作为评判者，构建两套可扩展框架（序列筛选、报告衍生标签生成），用于颅内出血检测设备的本地评估；在两家医院4000例平扫头颅CT上比较报告与设备输出的一致性，并按临床情境分析不一致来源。
- [Machine learning for maternal risk prediction in resource- constrained antenatal care: evidence-to-implementation gaps and implications for Sustainable Development Goal 3](https://europepmc.org/article/PPR/PPR1365530) · 机器建议排除，待抽查 · `p-ebc11a06a333203c74b7`
  该研究笔记梳理资源受限产前保健中的孕产妇风险机器学习预测证据，比较判别性能、外部验证、校准、亚组评估与实施转化，并以卢旺达随机森林和乌干达子痫前期模型说明准确率与召回率的落差。
- [A Dual-Criterion Variable Inclusion Strategy for Improved Confounder Inclusion in Small-Sample Trauma Cohorts: An Empirical Methodological Study](https://europepmc.org/article/PPR/PPR1348111) · 机器建议排除，待抽查 · `p-f352228a5c9bd18d0291`
  该研究在88例脑挫裂伤行去骨瓣减压术的小样本队列中，提出“双准则”变量纳入策略（基线不均衡检验或单因素结局检验取并集），与单一P值筛选对比，并用岭回归作敏感性分析、随机森林作对照，预测创伤后肺部感染。结果显示双准则可纳入更多混杂因素，减少遗漏偏倚，简约模型表观AUC 0.712、校正AUC 0.693，校准MAE 0.033。
- [Interpretable competing-risk prediction of hepatocellular carcinoma in cirrhosis from region-wide routine health data](https://www.medrxiv.org/content/10.64898/2026.11.19.26368516v1) · 机器建议排除，待抽查 · `p-f7f8ebbc02fa24dd6bd1`
  研究基于安达卢西亚区域电子健康记录开发可解释三分类竞争风险模型，预测肝硬化患者12个月内HCC、死亡/移植或无事件，并与aMAP和THRI比较，显示HCC判别力更优且能区分癌症与肝衰竭信号。
- [Simulation-Based Development, Stress Testing, and External Physiological Benchmarking of a DKA Early-Warning Framework Intended for Future Nurse-Facing Evaluation.](https://pubmed.ncbi.nlm.nih.gov/43028810/) · 机器建议排除，待抽查 · `p-fc980d34ff004464f5b8`
  研究用两万条合成DKA时序数据开发并压力测试早期预警框架，比较BHB规则与XGBoost，并通过表型一致化、反事实生命体征和IOBP2外部数据检验模拟器捷径与分布不匹配，发现模型优势依赖模拟器构建，仍需前瞻性临床验证。
- [Open World MRI Reconstruction with Bias-Calibrated Adaptation](https://papers.miccai.org/miccai-2026/0732-Paper0763.html) · 机器建议排除，待抽查 · `p-ff2ba0ff3c3d599f9ad7`
  提出 BiasRecon，一个面向开放世界 MRI 重建的“偏差校准”自适应框架：以最小干预原则，在测试时通过频率引导的先验校准变量、基于分数的去噪以及利用 SURE 的自适应正则化交替优化，仅需不到 100 个可调参数即可适应未见中心、解剖部位或采集协议，并在四个数据集上取得最优性能。
- [Hierarchical detection of neonatal brain pathologies using a two-stage deep learning framework from magnetic resonance imaging.](https://pubmed.ncbi.nlm.nih.gov/43031676/) · 机器建议排除，待抽查 · `p-05c60193f5811117e901`
  提出基于新生儿脑MRI的两阶段层级深度学习流程：Stage-1用3-D ResNet-18回归脑龄并据脑龄差距阈值筛查髓鞘化延迟，Stage-2再用3-D ResNet-18完成正常、HIE与脑积水三分类，报告Stage-2 AUC 0.919±0.024。
- [Responsible Artificial Intelligence: Guiding Principles for Orthopaedic Surgery.](https://europepmc.org/article/MED/43037611) · 机器建议排除，待抽查 · `p-11142b1729015cc61ea3`
  该文为骨科领域的负责任AI原则性评论，提出透明可解释、临床可靠与价值导向、符合人类价值、算法公平、公平照护问责及临床专家监督六项指导原则，呼吁在肌肉骨骼照护中安全、公平地采用AI，未涉及具体疾病或任务的公平性实证分析。
- [ReLiF-3D: Prior-Guided Semi-supervised 3D MRI Segmentation via Robust Bias-Consistent Paired Views](https://papers.miccai.org/miccai-2026/0875-Paper1855.html) · 机器建议排除，待抽查 · `p-1b9a623e479d24c96727`
  提出 ReLiF-3D，一种基于 SAM-Med3D 先验的半监督 3D MRI 分割框架，通过 Smooth Orthogonal Bias Field 生成配对视图，并用置信度门控体素共正则化提升低标注下的分割稳健性。
- [SIGHT: A Methodological Appraisal Framework for Evaluating Large Language Models in Ophthalmology](https://arxiv.org/abs/2610.15958) · 机器建议排除，待抽查 · `p-1d69c85a37b528600868`
  该文批判性综述眼科大语言模型评估研究，提出SIGHT五域、20项方法学评价框架，关注样本来源、盲法、对照公平性、配对数据处理与透明度。其“fairness”主要指对照与方法学公平，而非群体差异或算法公平测量。
- [Amino acid-based formula and &lt;i&gt;Clostridioides difficile&lt;/i&gt;-associated disease in infants: concerns regarding causal interpretation.](https://europepmc.org/article/MED/43018394) · 机器建议排除，待抽查 · `p-1e7d50a645f4a3f54c29`
  本文是针对Wang等关于氨基酸配方奶（AAF）喂养与婴幼儿艰难梭菌相关疾病（CDAD）关联研究的评论。作者指出指征混杂、婴幼儿中定植与临床致病难以区分、年龄与辅食发育差异、粪便菌群移植供体选择偏倚，以及每变量事件数仅约4.5导致校正比值比不稳定；强调横断面菌群数据无法确定时序，建议将结果解读为关联而非因果，并提出决定性前瞻研究要素（约60例裁定CDAD病例、盲法分级诊断流程、详细AAF暴露测量）。
- [Healthcare providers' use and acceptance of translation technologies in multilingual healthcare settings: a cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/42919266/) · 机器建议排除，待抽查 · `p-2f7dce3877d44026419f`
  该横断面调查研究面向德语区（n=258）与罗马尼亚（n=185）共443名医疗与社会心理服务提供者，调查其在多语言临床环境中使用翻译技术的经验与接受度。基于技术接受模型，采用OLS回归（HC3稳健推断）分析行为意向的相关因素，发现65.0%的受访者近三个月使用过翻译工具，感知有用性与行为意向关联最强（β=0.44）。
- [Acute Stroke Classification Using Asymmetric Data Standardization and Orthogonal-Focal Loss Optimized CNN-ViT Cross-Attention Fusion: A Multicenter External Validation Study](https://arxiv.org/abs/2610.34529) · 机器建议排除，待抽查 · `p-57d9615bd4c80bff0bd7`
  该文提出一种分层计算机辅助诊断系统：采用3通道放射学预处理，将HU窗以非对称格式输入CNN与ViT，并用正交焦点损失优化的交叉注意力融合进行急性缺血性与出血性卒中分类；内部F1为95.48%，多中心外部验证降至58-62%，缺血性卒中敏感度仅57%。
- [LeGend: Lesion-Guided Longitudinal CXR Generation via Gaussian-Biased Causal Attention](https://papers.miccai.org/miccai-2026/0580-Paper3214.html) · 机器建议排除，待抽查 · `p-65cbe518156016b7407b`
  提出 LeGend 框架，用于基于参考影像和进展描述生成随访胸部X光片。作者识别并量化了自回归生成中此前未被发现的角落/边缘注意力偏置，即随访查询过度关注非病变周边区域；进而引入高斯偏置因果注意力（GBCA），用离线视觉语言模型预测的稀疏病变坐标构造病变条件二维高斯先验，注入因果自注意力 logits，在不改动主干的前提下软性引导解码。实验显示病变相关注意力、图像保真度与分类器评估的疾病一致性有所提升。
- [Interrater Reliability of Clinical Resting-State fMRI Network Classification: Comparison of Human Raters and an AI Algorithm](https://www.medrxiv.org/content/10.64898/2026.11.24.26368595v1) · 机器建议排除，待抽查 · `p-903c91a4cce7ece0bc2e`
  该研究评估5名人类评分者与1个AI算法对269例临床静息态fMRI网络分类的评分者间信度，使用百分比一致率和Kappa；发现人类-AI一致性低于人类间，尤其非典型网络和噪声成分。
- [Association of Immunomodulatory Treatment with Long-Term Visual Outcomes in Behçet Uveitis: A Single-Center Retrospective Study.](https://europepmc.org/article/MED/43001002) · 机器建议排除，待抽查 · `p-c2c763dae41b68b833ad`
  该研究为单中心回顾性队列，描述30例白塞病相关葡萄膜炎患者的临床特征与治疗模式，并在患者层面比较免疫调节治疗暴露组与非暴露组的长期logMAR视力结局，探索性多因素回归提示IMT暴露与更好终末视力相关。
- [Integrating CRISPRi perturbation responses and transcription-factor binding priors for regulatory network inference in triple-negative breast cancer](https://europepmc.org/article/PPR/PPR1375407) · 机器建议排除，待抽查 · `p-dd9c50cf7aac7d174b20`
  提出整合单细胞CRISPRi扰动与转录因子结合先验的TNBC基因调控网络推断框架，重建调控网络并用SHAP和AUROC/AUPRC基准评估，提名表观遗传靶点；不涉及算法公平性。
- [Augmentation Leakage in Dental Radiograph Classification: Source-Grouped Evaluation and an External Cross-Institution, Cross-Modality Output-Shift Stress Test](https://europepmc.org/article/PPR/PPR1376179) · 机器建议排除，待抽查 · `p-18ce2c93c94e6fbf1c21`
  该研究评估牙科全景X线片多标签分类中的增强图像泄漏问题：采用按源分组的五折交叉验证与受控实验，发现同源增强图像同时出现在训练/测试集时龋齿平均精度由0.558升至0.787，并在58张外部根尖片上观察到预测概率分布显著收缩。属测量效度与外部迁移研究，未开展算法公平性分析。
- [Beyond accuracy: fragmented safety and implementation reporting in surgical AI, 2022-2026 A pan-surgical meta-research study of 3,126 surgical AI publications across seven databases (2022-2026).](https://europepmc.org/article/MED/43085077) · 机器建议排除，待抽查 · `p-4277c918fc4ccd0a55cc`
  该研究对3126篇外科人工智能文献摘要开展横断面元研究，用十项词法规则统计外部验证、可解释性、失败分析、偏倚/公平/亚组、数据代码等主题在摘要中的可发现率（公平/偏倚语言仅5.3%），并检验匹配规则与期刊删减对估计值的影响。
- [Latent profiles of artificial intelligence ethical awareness and their association with professional identity among nursing interns: A multicentre cross-sectional study](https://europepmc.org/article/PPR/PPR1369288) · 机器建议排除，待抽查 · `p-4e22d89fc1a2a51893ed`
  研究对550名护理实习生开展多中心横断面调查，用潜在剖面分析识别其AI伦理意识的三类特征，并比较专业认同及关联因素；未评估任何医疗算法、公平性指标或受保护群体差异。
- [Advancing FAIR sharing for epidemiological, clinical and public health study data: the German National Research Data Infrastructure (NFDI4Health).](https://europepmc.org/article/MED/43037923) · 机器建议排除，待抽查 · `p-85c646041c7ede02228d`
  该文介绍德国NFDI4Health基础设施，旨在提升流行病学、公共卫生与临床研究数据的FAIR共享，涵盖元数据互操作、数据访问、匿名化与合成数据工具及联邦分析框架，未涉及医疗算法公平性评估。
- [Knowledge of antimicrobial Resistance in Bangladeshi Caregivers of School-going Children: A Cross-sectional study.](https://www.medrxiv.org/content/10.64898/2026.11.21.26368630v1) · 机器建议排除，待抽查 · `p-0069413d6ec96b5c470d`
  该横断面调查研究评估孟加拉国225名学龄儿童照护者对 antimicrobial resistance 的认知与抗生素使用行为，发现认知不足、自行用药及社会经济群体间的知识差异，并提出教育干预建议。
- [Beyond clinical symptoms: A psychosocial and machine learning approach to understanding suicidal ideation.](https://europepmc.org/article/MED/43072525) · 机器建议排除，待抽查 · `p-04db38e6535b39a1fdf1`
  该研究用心理社会量表和五种机器学习模型预测自杀意念，在人口学匹配样本及外部样本中验证，并用SHAP解释预测因子。
- [A Relational Framework for Artificial Intelligence-Assisted Shared Decision Making.](https://europepmc.org/article/MED/43028666) · 机器建议排除，待抽查 · `p-0c8552b1982b0a8ff7f6`
  本文通过定性框架综合（21 项临床、实证、概念与治理来源），提出 AI 辅助共享决策的可观察关系性框架，包含五个领域（角色与影响披露、独立核验与可质疑性、直接偏好引出、可操作的 uncertainty 与可修订性、分布式问责与连续性），并配套区分技术性能、决策过程、关系质量、公平性、安全与治理结果的测量框架。作者指出该框架尚需利益相关者与前瞻性临床验证，不确立临床有效性。
- [Automated CTA-Based Assessment of Aortic Remodeling Through Volumetric Biomarkers in Type B Aortic Dissection](https://www.medrxiv.org/content/10.64898/2026.11.23.26368738v1) · 机器建议排除，待抽查 · `p-0d2b68cecb11bc3a6cff`
  提出AORTA-SCAN分层多阶段框架，用于CTA上B型主动脉夹层（TBAD）的主动脉、真腔与假腔自动分割，通过金属伪影感知三输入策略扩展至支架术后解剖，并结合迁移学习与部分标签学习做域适配，输出直径与灌注夹层指数（PDI）等体积生物标志物；与原方法nnU-Net比较FL分割Dice提升。
- [Effect of a feedback loop on clinical prediction model performance](https://europepmc.org/article/PPR/PPR1378248) · 机器建议排除，待抽查 · `p-1e1d6fa198f950b9d649`
  该模拟研究量化了临床预测模型在指导治疗后、用受其影响患者数据更新时产生的反馈回路问题，评估治疗变量纳入与未测混杂对校准度（校准截距、校准斜率）、c统计量及风险阈值分配正确性的影响，并讨论因果推断与实施后监测的潜在价值。
- [Improving the impact of medical student research through structured mentorship: a clinical research enterprise model.](https://europepmc.org/article/MED/42209435) · 机器建议排除，待抽查 · `p-2ffcd2507b0c8b7fa267`
  本文描述一个于2019年在城市学术医学中心启动的医学生结构化临床研究培养项目：通过四年纵向导师制、标准化入组流程、多学科项目与集中式数字基础设施，培养医学生科研能力。报告2019—2025年共发表28篇同行评审论文，篇均引用5.0次，并与既往文献计量基准比较。
- [Application of Explainable Machine Learning for Individualized Risk Stratification and Surgical Optimization in Geriatric Intertrochanteric Fractures.](https://pubmed.ncbi.nlm.nih.gov/42980212/) · 机器建议排除，待抽查 · `p-4403cfa217b51b32b9c0`
  该研究基于628例股骨粗隆间骨折髓内钉固定患者，构建随机森林模型预测内固定失效，并用SHAP分析内侧化进钉点与尖顶距（TAD）的非线性交互，发现内侧化进钉点在TAD超过25 mm时具有风险“缓冲”效应，测试集AUC为0.877。
- [Simple, general strategies for correcting the upward bias of calibration summaries of prediction models](https://arxiv.org/abs/2611.33846) · 机器建议排除，待抽查 · `p-5a27be15b2a5218c23bc`
  针对临床预测模型校准度量（如ICI）存在有限样本上偏的问题，揭示该偏倚的机理并将其量化为真实校准误差与方差的函数，提出可局部或全局应用的插件法与反演法进行偏倚校正，适用于连续、二分类、生存及反事实结局，并通过数值与案例研究验证效果。
- [Preconception diabetes and hypertension and severe maternal-neonatal morbidity among non-Hispanic Black women in the United States: a national retrospective cohort study of risk pathways](https://europepmc.org/article/PPR/PPR1378815) · 机器建议排除，待抽查 · `p-62d32b6c83db50c5cfae`
  基于2022–2023年美国国家卫生统计中心关联出生/婴儿死亡文件的国家回顾性队列研究，聚焦非西班牙裔黑人女性（n=491,753），以白人女性为参照，评估孕前糖尿病、孕前高血压、妊娠期高血压/糖尿病及辅助生殖技术对新生儿危重疾病、严重孕产妇发病率代理指标及母婴复合结局的风险差异，并用DAG、g计算、E值、干预性中介分析和双重稳健机器学习分解通路，估计可避免病例。
- [Observed, Curated, Reused: Observation Bias in Clinical AI Evaluation](https://arxiv.org/abs/2611.27301) · 机器建议排除，待抽查 · `p-6882234e6bd55e521b8e`
  该研究追踪6,503例临床病例在六个HPO版本中的来源文献收录时点，量化临床AI评测中的观察偏倚与知识库自我引用泄漏；Resnik、IC-cosine和LIRICAL诊断排序器在来源文献被HPO收录后排名显著提升，反事实移除来源断言后骤降。
- [Width Confounding in Label-Free Cross-Architecture Model Selection: Diagnosis and Subspace Correction](https://neurips.cc/virtual/2026/poster/151354) · 机器建议排除，待抽查 · `p-96a4ab447d6680a981c8`
  提出子空间校正排序（SCR/SSR‡），用于缓解跨架构、无标签预训练编码器选择中由特征宽度导致的排序混淆，在22个池–任务单元上降低选择遗憾，并分析分数与宽度的相关性。
- [Rethinking University Mental Health for the AI Era: From Crisis Response to Core Mission.](https://europepmc.org/article/MED/43013291) · 机器建议排除，待抽查 · `p-99104d3f909768840511`
  该文为评述性综述，主张把大学生心理健康视为大学核心使命，提出由普及预防、数字导航员、低强度数字干预、精准治疗算法与明确AI治理组成的两步式分层照护体系，强调可扩展、安全与公平，但未针对具体算法开展公平性评估。
- [Development and external validation of SHARP-WA: A later-life dementia risk prediction model for community-dwelling older women.](https://pubmed.ncbi.nlm.nih.gov/43101943/) · 机器建议排除，待抽查 · `p-99bcfb0852760853fc08`
  该研究开发并外部验证了针对社区老年女性的SHARP-WA痴呆风险预测模型，使用LASSO-Cox筛选人口学、生活方式和临床预测因子，并在ELSA队列中评估判别与校准。
- [Theoretical analysis of transfer learning for temporally dependent observations.](https://pubmed.ncbi.nlm.nih.gov/43023018/) · 机器建议排除，待抽查 · `p-a3955dfee5639efddf72`
  该文研究高维向量自回归模型下的迁移学习理论，提出利用辅助数据集的两步流程、信息辅助集选择方法，以及两种去偏（统计去偏）推断技术，并在模拟数据与EEG数据上验证。全文关注统计推断与收敛速率，不涉及算法公平性。
- [AI-Assisted Voice Analysis for Laryngeal Cancer: Primary Care Perspectives on Clinical Implementation](https://europepmc.org/article/PPR/PPR1371788) · 机器建议排除，待抽查 · `p-a837a6597aee491abb27`
  该混合方法研究通过15次访谈和16份问卷，考察基层医生对语音AI用于喉癌风险分层的接受度、实施障碍与临床整合条件；结果显示接受度取决于准确性、工作流影响、临床监督、转诊路径及公平可及性等因素。
- [Distinguishing evidence of absence from absence of evidence in claims of safety: A methodological study with application to diagnostic hysteroscopy in endometrial cancer](https://www.medrxiv.org/content/10.64898/2026.11.20.26368573v1) · 机器建议排除，待抽查 · `p-af57cd3d7740e887be3f`
  提出八步框架，用于审计“安全”声明，区分无证据与证据缺失，并在子宫内膜癌诊断性宫腔镜场景中通过模拟及18项研究进行应用评估。
- [Causal gradient intervention for debiased and evidence-grounded medical visual question answering.](https://pubmed.ncbi.nlm.nih.gov/42526079/) · 机器建议排除，待抽查 · `p-b0b37535e71cc95770d9`
  提出 DE-CaGI 因果梯度干预框架，在优化层面构建辅助分支估计语言与视觉先验驱动的捷径梯度，并在更新主干时抑制之；同时引入多任务证据监督的视觉证据梯度与证据一致性约束。在 VQA-RAD 与 SLAKE 上提升开放式与封闭式问题表现，并改善证据对齐。
- [Equipping the next generation: addressing the unmet need for artificial intelligence education at research performing organizations.](https://europepmc.org/article/MED/42888462) · 机器建议排除，待抽查 · `p-bd98d28296dc8ae83062`
  该文讨论科研机构中生成式人工智能教育的缺失，基于国际调查强调将AI素养纳入医学与生命科学教育，并关注学术诚信、公平获取与机构政策。
- [Is postoperative adjuvant therapy necessary for esophageal cancer patients with pathological complete response after neoadjuvant treatment?](https://pubmed.ncbi.nlm.nih.gov/42731259/) · 机器建议排除，待抽查 · `p-c2d58d64ab882a71dc49`
  回顾性比较食管癌新辅助治疗后pCR患者接受辅助治疗与观察的生存差异，并基于cT4a、cN+等风险因素提出风险分层辅助治疗决策算法。
- [C3E-RRG:Confounder-Aware Causal Evidence Coupling and Evolution for Chest X-Ray Report Generation.](https://europepmc.org/article/MED/42970651) · 机器建议排除，待抽查 · `p-d62b2748ad6ed04dbe11`
  提出C3E-RRG因果去偏框架用于胸片报告生成：以点互信息语言先验与疾病共现统计构建混杂变量并做混杂调整，设计跨模态证据一致性耦合模块，并用动态双向因果演化机制迭代校正语义漂移，在IU-XRay和MIMIC-CXR上验证各组件有效性。
- [Clinical AI in Canadian Community Hospitals: A Framework for Implementation Readiness.](https://europepmc.org/article/MED/42880210) · 机器建议排除，待抽查 · `p-e91c09dd8b3e74599212`
  文章提出加拿大社区医院临床AI实施准备框架，围绕情境有效性、社会技术工作流整合、人机依赖校准及安全公平治理四个维度，并以CHARTwatch早期预警系统为例说明。属实施治理视角，未提供算法公平性测量或亚组分析。
- [Left ventricular systolic dysfunction in long-term aficamten therapy for obstructive HCM is rare, transient, and well-tolerated](https://www.medrxiv.org/content/10.64898/2026.11.23.26360829v1) · 机器建议排除，待抽查 · `p-e966a1624fa08c876785`
  该摘要报告FOREST-HCM研究中aficamten治疗梗阻性肥厚型心肌病期间左室收缩功能障碍（LVEF&lt;50%）的发生率、可逆性及临床相关性，属药物安全性监测分析，未涉及任何AI/ML算法或算法公平性问题。
- [Progressing From Association to Causation: Examining Prior Antibiotic Exposure and Antimicrobial Resistance Across Three US Health Systems Using Causal Machine Learning.](https://europepmc.org/article/MED/42878671) · 机器建议排除，待抽查 · `p-ef01908a70510b22bc66`
  该研究使用双机器学习因果推断框架，在三个美国医疗系统的116万余次培养发作中估计既往90天抗生素暴露对同类药物不耐药的因果效应，并比较经验性治疗无效的比例。
- [Crossing the Divide: From AI Awareness to AI Assurance in Nursing Administration.](https://europepmc.org/article/MED/43036953) · 机器建议排除，待抽查 · `p-f1ccea6d3b9e79ddd33c`
  该文为护理管理领域的评论/框架文章，主张从“AI意识”转向“AI保证”，整合国际政策、监管与技术标准，提出护理管理监督框架的五个领导力域，其中包括公平与偏见缓解，但未针对任何具体疾病、临床任务或算法开展公平性分析。
- [Child Opportunity Index 3.0 and Health Care Use in Children With Complex Chronic Disease.](https://pubmed.ncbi.nlm.nih.gov/43068709/) · 机器建议排除，待抽查 · `p-006bcddc9bc229bffcd6`
  单中心回顾性队列（3535例复杂慢性病患儿）发现，低社区机会指数与更长住院时间和更多门诊就诊相关，提示社区社会经济因素影响医疗服务利用。
- [Deep Learning-based Semantic Segmentation of Dental Radiographs: Comparative Evaluation of PSPNet, DeepLabv3, UNet, and UNet++](https://arxiv.org/abs/2610.15061) · 机器建议排除，待抽查 · `p-0a7ab584ceef7f910746`
  该研究在1269张牙科X线影像上对比PSPNet、DeepLabV3、UNet与UNet++四种分割模型，在统一预处理、不同图像尺寸与批大小下进行受控实验，以DICE、IoU、准确率等指标评估，UNet++取得最佳结果。
- [An LLM-assisted Pipeline for Identifying ClinicalTrials.gov Registry Changes and Their Association with Primary Endpoint Positivity](https://www.medrxiv.org/content/10.64898/2026.11.17.26368319v1) · 机器建议排除，待抽查 · `p-0afc869e196236a91fb6`
  该文构建了一条自动化流水线，利用确定性文本分析和大语言模型辅助分类，从ClinicalTrials.gov提取随机对照试验记录并检测相邻版本间的变更，进而分析登记变更与主要终点阳性结果之间的关联（主要终点变更OR 1.91，臂与干预变更OR 2.10），用于支持研究诚信与元研究。
- [Catalysing system reforms in Pakistan’s Healthcare and Health Professions Education: National Stakeholder priorities for strengthening policy and system Governance](https://europepmc.org/article/PPR/PPR1368269) · 机器建议排除，待抽查 · `p-116d132a6a15a073e809`
  该文为巴基斯坦医学与口腔教育治理的定性描述研究，通过2026年全国健康与教育峰会的焦点小组访谈14名利益相关者，用框架分析法归纳出教育质量与胜任力、治理与认证、 workforce与公平三大领域九个主题，并提出以结果为导向的认证与跨机构治理平台等改革建议。
- [Direct Effects Multiplicative Inference (DEMI): causal prediction from pairwise clinical relationships, applied to antidepressant response.](https://europepmc.org/article/MED/42892463) · 机器建议排除，待抽查 · `p-1423f020303a662753a5`
  提出DEMI因果算法，利用All of Us中成对医学概念关系预测15种抗抑郁药反应，并与逻辑回归比较AUC，表现相当。
- [Connecting risk prediction to intervention: evidence from a randomized trial testing patient navigation and education to improve postpartum outcomes.](https://pubmed.ncbi.nlm.nih.gov/42705386/) · 机器建议排除，待抽查 · `p-18c55d52c86dda3044c3`
  该文报告一项试点随机对照试验：使用已验证的产品后住院使用（PHU）风险计算器，在费城一家学术医疗中心招募自述为黑人且预测风险≥5.5%的产妇，随机分组接受产后教育与患者导航干预或标准护理，评估干预可行性、参与度及30天内PHU初步效果。结果显示干预组与对照组PHU发生率无显著差异（20.0% vs 16.4%），并记录了风险计算器实时应用的困难。
- [Anatomic Classifications and Functional Outcomes in Preaxial Polydactyly of the Hand.](https://pubmed.ncbi.nlm.nih.gov/42598942/) · 机器建议排除，待抽查 · `p-1cf7f8e7a97808d0cb3c`
  回顾58例（59拇指）术前轴多指畸形的手术重建，比较Wassel-Flatt与JK分型及JSSH/Rotterdam评分与术后结局的关系。未涉及AI/ML算法或算法公平性。
- [Five-year risk of cardiovascular events in women with history of pregnancy complicated by fetal growth restriction.](https://europepmc.org/article/MED/43050674) · 机器建议排除，待抽查 · `p-1de4b4c47fd32c7cf15f`
  该研究利用TriNetX联邦健康网络回顾性队列，纳入2006—2020年单胎初产、无既往心血管疾病的孕妇，按有无胎儿生长受限（ICD-10-CM O36.5）分组，经两套倾向评分匹配后各约8.4万例，用Cox回归评估产后5年母亲复合心血管结局（心衰、急性心梗、脑梗死/缺血性卒中）风险。结果显示FGR与复合结局及各项组分风险升高相关（HR约1.3），提示FGR可能是早期心血管易感性的标志。
- [Age, tumor size, and therapy timing are associated with survival in primary spinal Ewing sarcoma: a nationwide analysis.](https://europepmc.org/article/MED/42928284) · 机器建议排除，待抽查 · `p-1f518fcb9c579e3639fe`
  利用美国国家癌症数据库（2004–2017）413例原发性脊柱尤文肉瘤患者，训练五种机器学习生存模型，以Extra Survival Trees表现最佳（C-index 0.80），并用SHAP分析年龄、肿瘤大小、转移与化疗启动时机对总生存的预后意义，给出儿童与成人不同的肿瘤大小阈值。
- [Leveraging AI-ECG Technology for Early Notification and Tracking of AF Development (LATENT): A Randomized Controlled Trial.](https://pubmed.ncbi.nlm.nih.gov/42998297/) · 机器建议排除，待抽查 · `p-263284ee8b9a724f7139`
  LATENT 是一项单中心开放标签随机对照试验，评估 AI-ECG 风险分层引导的动态心电图监测能否更早发现房颤、房扑或房前状态。14 665 名无房颤史的成人随机分为干预组与常规护理组，主要复合终点在 90 天内检测率略有升高（0.74% vs 0.48%），但结果不够稳健；研究按年龄和性别配对是为了控制监测偏倚，而非公平性分析。
- [Digital twin control framework uncovers individualized cross-scale links between functional connectivity deviations, communication impairment, and molecular mechanisms in autism.](https://pubmed.ncbi.nlm.nih.gov/42918437/) · 机器建议排除，待抽查 · `p-28fd16540d52d28aa2c6`
  提出基于深度对比学习的数字孪生对照分析框架，量化自闭症个体的功能连接偏差，并将其与ADOS沟通评分、转录组、神经递质及线粒体等跨尺度机制相关联。
- [Prediction of Systemic Lupus Erythematosus from Genotype and Gene-Expression Data: Batch Correction and Leakage-Free Evaluation](https://europepmc.org/article/PPR/PPR1349594) · 机器建议排除，待抽查 · `p-3d223ee6ca3da41000e6`
  该研究用南印度30个候选SNP（n=425）与六个GEO系列的表达数据（n=642）预测系统性红斑狼疮，采用均值ComBat批次校正、训练折内重估预处理与同个体不跨折的无泄漏交叉验证，并以SHAP与标签置换检验流程；发现仅用研究标签即可达AUC 0.857，提示批次与标签强混杂。
- [It’s about time: Specifying time zero for target trial emulation in psychological research](https://europepmc.org/article/PPR/PPR1363496) · 机器建议排除，待抽查 · `p-408fcf2c00db10ff8789`
  该文是面向心理学研究者的教程，介绍目标试验模拟（TTE）及其核心概念“时间零点”，通过心理学实例列举时间零点各要素错配所导致的偏倚（选择偏倚、治疗后混杂、永生时间偏倚等），并给出决策框架与实践建议，示例为工作场所AI使用与员工倦怠。
- [Social work informatics: an equity framework for health informatics.](https://europepmc.org/article/MED/43081832) · 机器建议排除，待抽查 · `p-478232dde0b8a8318993`
  文章提出社会工作信息学（SWI）公平框架，涵盖反身性系统共同设计、健康社会决定因素数据整合、训练数据质量与代表性、AI输出语境解释、社区领导及公平问责六个领域，主张社会工作者参与健康信息学全生命周期治理。
- [Adoption and perception of artificial intelligence by corresponding authors in orthopaedic research: A global cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/41825826/) · 机器建议排除，待抽查 · `p-4aa4395b22cef533ddeb`
  该研究为一项国际横断面问卷调查，面向2024年1月至2025年6月发表骨科研究论文的通讯作者，评估其对生成式人工智能（AI）在科研写作中的使用情况、认知、培训需求与披露实践，并用logistic回归分析职业阶段与性别等因素与积极认知的关联。
- [Association between Alzheimer's disease and related dementias and postoperative outcomes after geriatric hip fracture surgery.](https://europepmc.org/article/MED/43013143) · 机器建议排除，待抽查 · `p-4af28d0a37e706d529ca`
  回顾性队列研究纳入3312例老年髋部骨折手术患者，按ADRD状态分组，发现ADRD与并发症、ICU入住、再入院及死亡率升高独立相关。该研究属于临床预后分析，未涉及AI/ML算法或算法公平性。
- [International Consensus on Artificial Intelligence in Undergraduate Dental Student Assessment: A Two-Round Modified Delphi and Live Consensus Study](https://europepmc.org/article/PPR/PPR1359981) · 机器建议排除，待抽查 · `p-4f82f9f44262ebd27f40`
  该研究采用两轮改良德尔菲法与现场共识投票，就本科牙科学生评估中使用生成式AI的原则与评估形式许可形成国际共识；结果显示治理原则共识度高，但复杂评估形式的统一许可标签难以达成一致。
- [It’s about time: Specifying time zero for target trial emulation in psychological research](https://europepmc.org/article/PPR/PPR1363497) · 机器建议排除，待抽查 · `p-58c16252ff091a586ebd`
  文章介绍目标试验模拟（TTE）及其“时间零点”概念，讨论观察性心理研究中时间零点错配导致的偏倚，并提出决策框架和实用建议；未涉及医学算法公平性评估或缓解。
- [On Length Bias in EEG-to-Text Decoding](https://neurips.cc/virtual/2026/poster/149964) · 机器建议排除，待抽查 · `p-5fb04d6da8a828c6fd2c`
  该文提出EEG到文本解码中的“长度偏置”：变长神经信号被填充到固定窗口，使片段时长与句子身份相关。作者用长度匹配高斯噪声基线、三个英语聆听EEG数据集和受试者留出协议，评估十个句子分类器与三个生成模型，发现解码分数被长度线索显著抬高，并考察了架构依赖与缓解方向。
- [Longitudinal AI-based home-cage monitoring of locomotor aging in C57BL/6J mice: An exploratory pilot study.](https://pubmed.ncbi.nlm.nih.gov/43052603/) · 机器建议排除，待抽查 · `p-61addd093647a7caaf49`
  该探索性试点研究利用DOME笼内AI监测系统，对两批部分重叠的C57BL/6J小鼠进行各9个月的连续行为记录，筛选出四项跨队列一致性最高的运动学参数，并做性别特异性归一化，构建候选运动行为衰弱指数（bFI），并在27月龄亚组中与临床衰弱指数（CFI）做关联分析。
- [Medical leadership between motivation and organisational support: findings from a contemporary survey.](https://pubmed.ncbi.nlm.nih.gov/42814092/) · 机器建议排除，待抽查 · `p-6e502862f36dba96cf40`
  该文基于国际横断面调查，分析临床与非临床医疗领导者的领导动机、组织支持缺口、感知影响及压力/倦怠之间的关系，并提出共享治理对齐指数。
- [Multicentre electrophysiology reveals the limits of auditory prediction responses as biomarkers of chronic tinnitus](https://europepmc.org/article/PPR/PPR1380365) · 机器建议排除，待抽查 · `p-7083d5a0c90cb677f55d`
  多中心脑电研究评估慢性耳鸣的听觉预测反应生物标志物：纳入440名成人（226例耳鸣、214例对照），比较组间电生理差异；校正人口学与听力因素后多数差异明显减弱，仅两个时间簇在未校正多重比较前显著，探索性分类交叉验证AUC为0.624（加入人口学与听力预测因子后升至0.689），但在留出验证中未复现。
- [Formation of calcium oxalate kidney stones is related to consumption of some ultra-processed foods: a case-control study.](https://pubmed.ncbi.nlm.nih.gov/42470774/) · 机器建议排除，待抽查 · `p-71348eabce0902da8421`
  该研究为病例对照研究，分析超加工食品摄入与草酸钙肾结石的关系，未涉及人工智能、算法评估或算法公平性。
- [SGLT2 Inhibitors and Risk of Postmenopausal Bleeding in Women: An Active-Comparator, New-User Cohort Study.](https://europepmc.org/article/MED/42957436) · 机器建议排除，待抽查 · `p-743354216635218b0792`
  该研究利用All of Us数据开展活性对照、新用药者队列研究，比较55–90岁女性启动SGLT2抑制剂与DPP-4抑制剂后绝经后出血风险，采用倾向评分匹配及Cox/泊松回归，未发现风险显著升高（HR 1.14，95%CI 0.70–1.84）。
- [Breaking Teacher’s Mean Regression Bias: Boundary-Aware Contrastive Distillation for Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/0128-Paper6393.html) · 机器建议排除，待抽查 · `p-75cc99cb6ada1e0686a3`
  针对内窥镜图像超分辨率中L1/L2优化导致的均值回归（纹理过度平滑）问题，提出边界感知对比蒸馏框架。以极端退化样本作为下界排斥模糊伪影，以基于梯度的教师优化输入作为安全上界提取高频先验，重塑优化空间，使轻量学生网络在知识蒸馏压缩下恢复高保真临床细节。
- [Circulating miRNA profiling identifies hsa-miR-23a-3p and a three-miRNA signature associated with serous ovarian cancer](https://europepmc.org/article/PPR/PPR1373555) · 机器建议排除，待抽查 · `p-9248ffc4421b28b6931d`
  该研究在卵巢癌患者与无癌对照的血浆中检测8种候选miRNA，发现hsa-miR-23a-3p差异表达并具中等判别性能，并探索三miRNA逻辑回归模型；同时讨论样本来源、技术变异与过拟合对标志物验证的影响。
- [Treatment intensity and survival benefit among older adults with glioblastoma: A population-based analysis.](https://pubmed.ncbi.nlm.nih.gov/42710195/) · 机器建议排除，待抽查 · `p-a11377379ca4050b6b0d`
  基于SEER数据库回顾性分析≥65岁胶质母细胞瘤患者的治疗强度与生存，发现高龄与较低治疗强度相关，但未涉及AI/ML算法或算法公平性评估。
- [Systemic ethics framework for artificial intelligence in nursing and healthcare.](https://pubmed.ncbi.nlm.nih.gov/42989488/) · 机器建议排除，待抽查 · `p-a13199f8b00c3ef3f702`
  该文通过整合性综述构建护理与医疗AI的系统伦理框架，提出微观、中观、宏观三层模型，强调问责、人类监督、数据正义与生命周期治理，但未针对具体疾病或算法开展公平性测量。
- [Plausibly Causal Plasma Proteins in Psychiatric Disorders: A Proteogenomic Appraisal](https://www.medrxiv.org/content/10.64898/2026.07.10.26357744v2) · 机器建议排除，待抽查 · `p-a69100e96ac4063ef781`
  该研究结合孟德尔随机化、共定位分析及eQTL/罕见变异验证，评估2,923种血浆蛋白与抑郁、焦虑、双相障碍和精神病性障碍的因果关系，最终仅7种蛋白（以CD40为首）获得可信因果证据。
- [Evaluation of chromosome-level structural variation for acute myocardial infarction risk prediction](https://europepmc.org/article/PPR/PPR1362124) · 机器建议排除，待抽查 · `p-aa065ed711d05a970047`
  该研究在All of Us研究计划数据（N=3,290）中，按出生性别、自报种族和年龄进行1:1匹配病例与对照，以全基因组微阵列Log R Ratio分布的统计矩构建染色体级结构变异（CLSV）特征，并用随机森林在10次分层交叉验证中预测急性心肌梗死。CLSV模型平均AUC为0.529，与置换标签对照0.491及随机水平相当，作者认为宏观结构变异不能解释AMI缺失遗传度。
- [Baseline Prognosis and Treatment Benefit From First-Line Immunotherapy Strategies: Target Trial Emulations Across Advanced Solid Tumors](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1) · 机器建议排除，待抽查 · `p-aa1497b8fb9028ca713e`
  利用Flatiron EHR对8,688例晚期实体瘤患者进行目标试验模拟，以机器学习预测6个月生存并按预后分层，评估一线免疫治疗策略的2年RMST差异。发现头颈癌和尿路上皮癌中预后较差者从含化疗方案获益更多，而dMMR/MSI-H结直肠癌和BRAF突变黑色素瘤中ICI获益不随预后明显变化。
- [Efficacy and Safety of Stent-Assisted Coiling Versus Coiling Alone for Ruptured Multilobed Aneurysms: A Multicenter Study.](https://pubmed.ncbi.nlm.nih.gov/42974369/) · 机器建议排除，待抽查 · `p-b1770139d184f1002ae3`
  该研究基于中国多中心前瞻性SANE注册队列（627例破裂多叶颅内动脉瘤），比较支架辅助栓塞与单纯栓塞的围手术期安全性、功能预后及血管造影闭塞分级，采用重叠权重与双稳健logistic回归控制混杂。
- [Analisi dell’appropriatezza prescrittiva ed evoluzione digitale: integrazione tra ricetta dematerializzata, intelligenza artificiale e manuale Rao.](https://europepmc.org/article/MED/42979883) · 机器建议排除，待抽查 · `p-b1f1c2e8dcbc74c8d6c7`
  研究使用 NotebookLM 分析意大利 Marche 地区 36,465 份去材料化处方，对照 RAO 优先级标准评估眼科、乳腺诊断和肌电图检查的处方适当性，发现 30% 不一致且异常集中于少数开方者，并推动区域平台建设。
- [Reproductive genetic literacy and health equity: barriers to access and informed decision-making across the reproductive care trajectory.](https://pubmed.ncbi.nlm.nih.gov/43085370/) · 机器建议排除，待抽查 · `p-b75db80905b1e3a2dbce`
  系统综述生殖遗传检测中认知、情感与系统障碍，提出健康素养框架，强调文化响应咨询与公平决策支持；未涉及AI/ML算法或算法公平性评估。
- [Brain Cell-Type-Specific X-Chromosome Gene Regulation Reveals Sex-Biased Candidate Genes in Neurodegeneration](https://www.medrxiv.org/content/10.64898/2026.11.18.26368437v1) · 机器建议排除，待抽查 · `p-b9928ec714c8efb1b9d2`
  该研究在423名老年人的七种脑细胞类型中定位X染色体cis-eQTL，发现细胞类型特异的遗传调控、性别异质调控及女性上调基因，并整合TWAS、孟德尔随机化和共定位分析，为阿尔茨海默病、帕金森病和多系统萎缩提名候选因果基因。
- [Oxidation over omega-3: Reinterpreting the paradoxical link between fish oil supplements and accelerated cognitive decline.](https://pubmed.ncbi.nlm.nih.gov/42612547/) · 机器建议排除，待抽查 · `p-be1ec4309a4ce2fb4aa3`
  该致编辑信重新解释鱼油补充与认知下降的关联，指出暴露错分、残余混杂、FDG-PET机制过度推断和情境依赖，并建议生物标志物建模与敏感性分析；不涉及医疗算法公平性。
- [MRCP-derived radiomics features associated with biliary dilation: a multi-step feature reduction, multivariable regression, and diagnostic classification study.](https://pubmed.ncbi.nlm.nih.gov/42138743/) · 机器建议排除，待抽查 · `p-c481c3634d23e0326c99`
  该研究基于MRCP影像提取三维CBD radiomics特征，经ICC可重复性、低方差、相关性、FDR与Cliff's delta多步降维，并用多变量线性回归校正年龄、性别和胆囊切除状态，再用随机森林等三种分类器做胆管扩张诊断分类，并在6-10 mm临界病例中做探索性分析。
- [Comparing Lightweight Models for Physician-Consensus Pharyngitis Classification from Primary-Care Smartphone Images.](https://europepmc.org/article/MED/43028421) · 机器建议排除，待抽查 · `p-c52d73c3e19f9160643a`
  研究比较五种轻量模型在智能手机咽部图像上预测医生共识细菌性咽炎标签的性能与效率；PR-AUC 0.317–0.372、AUROC 0.663–0.708，并报告采集设备间标签患病率差异及设备混杂，PPV较低。
- [Cross-cohort analyses of OLFML2B cellular distribution and stromal associations in gastric adenocarcinoma.](https://pubmed.ncbi.nlm.nih.gov/43040151/) · 机器建议排除，待抽查 · `p-c7d769f27ffccb863361`
  该摘要报告胃癌中OLFML2B的跨队列表达与细胞分布分析，整合TCGA、单细胞、空间转录组与蛋白组数据，评估其与成纤维细胞、细胞外基质及TGF-β程序的相关性，并考察复发与总生存关联。全文属肿瘤分子标志物研究，未涉及算法公平性评估。
- [Four Imperatives for US Health Systems Governing Racial Bias in Health Care AI.](https://europepmc.org/article/MED/43097714) · 机器建议排除，待抽查 · `p-c8b60eb84fdc677d2ec4`
  这是一篇面向美国卫生系统领导者的观点文章，提出治理医疗AI种族偏见的四项要务：部署前治理、要求供应商透明、将公平嵌入临床流程、使差异可见。文章自述是对CHAI蓝图、NIST风险管理框架与Rajkomar公平框架的领导层操作化，附带采购前公平审计清单、合同条款示例与是否保留种族/祖源变量的标准等工具。
- [Association of objectively measured physical activity with incident spinal stenosis in a Fitbit-linked cohort from the All of Us Research Program.](https://europepmc.org/article/MED/43050913) · 机器建议排除，待抽查 · `p-d577bfdc715f5d3350d6`
  该研究利用All of Us项目中Fitbit可穿戴设备数据与电子健康记录，回顾性分析客观测量的体力活动（日均步数、中高强度活动分钟数）与新发椎管狭窄（颈椎、腰椎）风险的关联，采用时变Cox模型调整多项混杂因素。
- [EXPRESS: Brain Age Gap from Non-Contrast CT Is Independently Associated with Functional Outcome after Acute Ischemic Stroke.](https://europepmc.org/article/MED/43015642) · 机器建议排除，待抽查 · `p-d5df31f2d791fe9c70ba`
  该研究利用非对比CT训练深度学习模型估计脑龄，并在1173例急性缺血性卒中患者中评估脑龄差与90天功能结局的关联，发现脑龄差较高与较差结局独立相关，但仅带来有限的增量预后价值。
- [Association of Cumulative Pharmacist Interventions and Interprofessional Adherence With Survival Among Patients Requiring Pharmacotherapeutic Optimization in a Pediatric Intensive Care Unit: A Retrospective Time-Dependent Cohort Study.](https://europepmc.org/article/MED/43000161) · 机器建议排除，待抽查 · `p-e6d3c6428f1e2c8de26d`
  回顾性时间依赖队列研究，纳入565例儿科重症监护病房患者，评估累计药师干预数及团队对建议的依从性与ICU生存的关联，使用扩展Cox模型并校正PIM-2疾病严重度。结果提示累计干预与依从性同较低死亡风险相关。该研究属临床药学与预后流行病学，不涉及AI/ML算法或算法公平性。
- [Tenecteplase vs Alteplase in Basilar Artery Occlusion Treated with Endovascular Thrombectomy: A Propensity Score-Matched Analysis of 90- and 180-Day Outcomes.](https://europepmc.org/article/MED/42217837) · 机器建议排除，待抽查 · `p-e9bbb6c62205518a6b32`
  基于TriNetX多机构回顾性队列，采用倾向评分匹配比较替奈普酶与阿替普酶作为基底动脉闭塞血管内取栓桥接溶栓的90天与180天安全性及功能结局，未发现显著差异，仅康复利用信号未通过多重检验校正。
- [Artificial intelligence, health literacy, and sex and gender specific medicine: navigating the new paradigm in the physician-patient relationship.](https://europepmc.org/article/MED/42979871) · 机器建议排除，待抽查 · `p-ea3b2e02ee0a3aa3db56`
  评论性文章讨论生成式AI、健康素养与性别特异医学对医患关系的影响，泛泛提及训练数据偏倚可能影响女性及少数群体的诊断适当性，未针对具体疾病或任务开展公平性分析或评估。
- [Robust Forest-based Estimation of Heterogeneous Treatment Effect Under High-dimensional Confounding](https://arxiv.org/abs/2611.28662) · 机器建议排除，待抽查 · `p-f03ffe5b230b026c1b6f`
  提出正交Huber随机森林（OHRF），用于在高维混杂和重尾结局下估计异质性治疗效应，并在ADNI中分析多奈哌齐剂量与12个月认知表现的关联；方法具备理论保证与模拟评估。
- [Morphology-based selvester QRS score for phenotyping acute heart failure in patients with native left bundle branch block.](https://pubmed.ncbi.nlm.nih.gov/42721639/) · 机器建议排除，待抽查 · `p-f2b6a21e012418a77837`
  该回顾性单中心研究纳入318例伴原生左束支传导阻滞的急性心衰患者，评估基于形态学的Selvester QRS评分（SQS）在区分HFrEF、HFmrEF、HFpEF与右心衰表型中的诊断价值，并与常规QRS指标比较；结果显示SQS对HFrEF的判别能力中等（AUC=0.768），对右心衰为0.710。
- [Association of C-reactive protein to albumin ratio with progression of CKD and all-cause mortality in diabetic CKD.](https://pubmed.ncbi.nlm.nih.gov/42412363/) · 机器建议排除，待抽查 · `p-f497b8eb950e521f7701`
  该研究在231例糖尿病合并慢性肾脏病（CKD）患者中回顾性评估C反应蛋白与白蛋白比值（CAR）与CKD进展及全因死亡的关联，采用Kaplan-Meier、多因素Cox回归、限制性立方样条及SHAP机器学习分析，并按年龄、性别、BMI做亚组稳健性检验，发现CAR为独立预测因子并可提升C统计量、IDI与NRI。
- [Clinical and sociodemographic predictors of AI use for mental health among college students.](https://pubmed.ncbi.nlm.nih.gov/42217639/) · 机器建议排除，待抽查 · `p-faa1ff8cf33578158f1a`
  该研究基于2024-2025年Healthy Minds Study两个美国高校的675名大学生样本，用分层与多项逻辑回归分析大学生将生成式AI用于心理健康支持的社会人口学与临床预测因素，发现重度抑郁、重度焦虑、自杀倾向、亚裔身份及既往治疗经历与更高的AI使用几率相关。
- [Association Between MIA3 and Coronary Collateral Circulation Formation in Patients with Chronic Total Occlusion](https://europepmc.org/article/PPR/PPR1354723) · 机器建议排除，待抽查 · `p-ff7c424314366178daee`
  该研究在489例冠状动脉慢性完全闭塞（CTO）患者中检测血浆MIA3与VEGFA水平，按Rentrop分级分为侧支循环良好组与不良组，用多因素logistic回归、ROC曲线、NRI/IDI评估MIA3对良好侧支形成的预测价值，并做临床亚组与交互分析。结果显示高MIA3是良好侧支形成的独立相关因素。
- [Ethical Decision-Making in Nursing Management: Comparing Nurse Managers and Generative Artificial Intelligence](https://europepmc.org/article/PPR/PPR1359832) · 机器建议排除，待抽查 · `p-2a813b12a1e170b90af2`
  该研究在模拟护理管理情境中比较护士管理者的伦理决策与三个生成式AI模型的回答一致性及重复稳定性，分析人类回答分布、管理层级差异、模型一致性与模型内稳定性，并指出总体一致性掩盖了情境特异的分歧模式。
- [Concurrent cognitive, behavioral and systemic physiological features mark preclinical Alzheimer’s disease](https://europepmc.org/article/PPR/PPR1354470) · 机器建议排除，待抽查 · `p-2d4258f545c1b26784f5`
  该研究在644名自报认知正常、无系统或神经系统疾病的老年人中，以血浆p-tau217界定临床前阿尔茨海默病亚组，比较其认知、行为与生理指标差异，并构建整合常规多域临床数据的AI分类器以提升高风险个体识别。
- [Early Catheter Ablation for Patients With Atrial Fibrillation and a Stroke History: A Target Trial Emulation Analysis.](https://pubmed.ncbi.nlm.nih.gov/42821842/) · 机器建议排除，待抽查 · `p-481a4db85e5cf700e6a2`
  该文为回顾性目标试验模拟研究，纳入6家中国中心431例房颤合并缺血性卒中患者，比较早期导管消融与药物治疗对MACE、再住院、死亡及mRS/AD8功能认知结局的影响，采用克隆-删失-加权与倾向评分匹配。
- [Value-Based Care in Neurosurgery: Results from Maryland’s Global Budget Revenue Program](https://europepmc.org/article/PPR/PPR1344342) · 机器建议排除，待抽查 · `p-596a0bc151428ccc8ae7`
  该回顾性研究利用马里兰州行政数据库，比较2014年全球预算收入（GBR）实施前后垂体手术的住院费用、住院时长、再入院及不同年龄和保险人群比例，发现费用下降且低社会经济地位患者可及性提高，临床结局未见恶化。
- [How to tackle inequities in bereavement support for ethnically diverse communities: a national qualitative study using experience-based co-design.](https://pubmed.ncbi.nlm.nih.gov/42902353/) · 机器建议排除，待抽查 · `p-7d86f34b5b0505602795`
  该研究为多阶段全国定性研究，采用经验型共同设计方法，访谈和焦点小组覆盖13个族裔背景的121名丧亲者及12家服务机构，考察少数族裔群体获得丧亲支持服务时的障碍与促进因素，识别种族主义与交叉性主题，并产出逻辑模型和系统性改进建议。
- [Clinical equipoise as inclusion criterion to control for confounding in observational studies.](https://pubmed.ncbi.nlm.nih.gov/42854534/) · 机器建议排除，待抽查 · `p-875da7d10afd9f30ec2b`
  该研究利用LADON肱骨近端骨折前瞻性队列，检验以专家小组意见分歧程度（作为临床均势的代理指标）设定的纳入标准能否改善手术与非手术治疗组的基线可比性，并考察逐步收紧纳入标准对标准化差异（年龄、性别、ASA评分、AO分型）及样本量的影响。
- [Propensity Score Matching Unmasks Core Predictors of Psychosis Conversion in Clinical High-Risk Individuals.](https://pubmed.ncbi.nlm.nih.gov/42960986/) · 机器建议排除，待抽查 · `p-9a0944cda37da259a878`
  研究随访920例临床高危精神病个体3年，用倾向评分匹配平衡人口学与认知变量，比较转化者与非转化者，并以逻辑回归和ROC评估预测因子，报告匹配后临床与功能指标的预测力提高。
- [Extracapsular and joint-dominant hand and wrist MRI patterns in psoriatic and rheumatoid arthritis: an exploratory case-control study.](https://pubmed.ncbi.nlm.nih.gov/42978735/) · 机器建议排除，待抽查 · `p-9ea0a6100ead36f59229`
  该研究回顾性比较银屑病关节炎与类风湿关节炎患者手/腕MRI特征，包括关节外炎症、附着点相关表现、关节积液及腕部滑膜炎/骨侵蚀，并报告读者间与读者内信度；属于临床影像学判别研究。
- [Same day discharge following bimaxillary osteotomy surgery a single center retrospective study.](https://pubmed.ncbi.nlm.nih.gov/42993311/) · 机器建议排除，待抽查 · `p-d6abeded64d1a68e9115`
  该研究为单中心回顾性队列，比较80例双颌骨截骨术后患者当日出院与留院过夜的记录并发症比例，仅描述可行性，明确不确立比较安全性。
- [Transcriptomic and Genomic Sequencing of South African Colorectal Cancer Patients Reveal Population-Specific Insights and Variants](https://www.medrxiv.org/content/10.64898/2026.11.19.26368287v1) · 待分析／证据不足 · `p-e6b93890dd296d0551c1`
- [Ethics of Surveillance in the Public Health Response to the Opioid Crisis.](https://pubmed.ncbi.nlm.nih.gov/43096238/) · 待分析／证据不足 · `p-0c1ca259681286c61509`
- [A pilot study of the mutational landscape of colorectal cancer in Black South Africans](https://www.medrxiv.org/content/10.64898/2026.11.18.26368225v1) · 待分析／证据不足 · `p-492e8450a14546aa9671`
- [Emergency Department Visits and Hospitalizations for Controlled Substance Use Among Youth With Chronic Medical Conditions.](https://europepmc.org/article/MED/43102453) · 待分析／证据不足 · `p-5f241a5fe34effec1d6b`
- [Proceedings from the 2025 precision public health transdisciplinary conference: capacity building.](https://pubmed.ncbi.nlm.nih.gov/43086884/) · 待分析／证据不足 · `p-62c160fda0bf60455355`
- [Enhancing Access to and Utilization of Maternal and Child Health Service through Implementation of a District-led Integrated Mobile Health Service Delivery Model in Pastoral Ethiopia: A Multi-Method Implementation Research](https://www.medrxiv.org/content/10.64898/2026.11.18.26368458v1) · 待分析／证据不足 · `p-6483530f879a7f9c4ab2`
- [Equity gaps in the genetic diagnosis of monogenic cardiomyopathy: an intersectional analysis of race and gender in the All of Us Research Program](https://europepmc.org/article/PPR/PPR1378275) · 待分析／证据不足 · `p-92184dc4e146f0b77ef5`
- [Newborn Screening Equity in Spain: Progress and Persistent Gaps.](https://europepmc.org/article/MED/43081535) · 待分析／证据不足 · `p-a1ba4f1581cf2767ddcb`
- [Amyotrophic lateral sclerosis progression is tracked in plasma by systemic proteins independent of motor neurons](https://www.medrxiv.org/content/10.64898/2026.11.15.26368153v1) · 待分析／证据不足 · `p-dc12628b38c2a0af9f38`
- [Procedure composition, age and race/color in gender-affirming surgical authorizations of the Brazilian public health system, 2014-2025](https://europepmc.org/article/PPR/PPR1378261) · 待分析／证据不足 · `p-e9fe30afdb4c894e04b1`
- [Reappraisal of Blood Markers in Sudden Sensorineural Hearing Loss Using a Single-Center OMOP Common Data Model: Associations with Onset, Baseline Severity, and Recovery Across Clinical Axes and Sampling Timings.](https://pubmed.ncbi.nlm.nih.gov/43088924/) · 待分析／证据不足 · `p-f318124202de82aeb7bc`
- [Assessing and Labeling Digital Medical Devices in Orthopedic Surgery: A Comprehensive Methodology from Technology to Practice.](https://europepmc.org/article/MED/43085543) · 待分析／证据不足 · `p-2d7895d36be45254f95b`

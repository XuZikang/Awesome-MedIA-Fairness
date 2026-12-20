# 医疗算法公平性文献摘要 · 2026-12-19

机器整理的候选与收录建议；未代表人工审核或实验复现。

候选库：735 篇；当日发现、更新或完成分析：163 篇。

已有有效中文分析：500 篇；待分析或缺少摘要证据：235 篇。

## 检索覆盖

- arxiv / 查询 4d95054412d0：1 条；完整
- arxiv / 查询 1d928560eb85：3 条；完整
- arxiv / 查询 1bb76ffa3406：1 条；完整
- arxiv / 查询 ab649b821460：5 条；完整
- arxiv / 查询 889f8ece294d：7 条；完整
- europepmc / 查询 d71eee65c043：6 条；完整
- europepmc / 查询 0013545bb3c4：5 条；完整
- europepmc / 查询 c227ae0068a5：6 条；完整
- europepmc / 查询 98f731ea147a：0 条；完整
- europepmc / 查询 f392a780813e：64 条；完整
- europepmc / 查询 4fbe2719fd72：28 条；完整
- pubmed / 查询 6d3220d57721：6 条；完整
- pubmed / 查询 a53b390db83d：5 条；完整
- pubmed / 查询 76fa0a7789bf：5 条；完整
- pubmed / 查询 4e705cd230bc：0 条；完整
- pubmed / 查询 12b1793035a0：70 条；完整
- pubmed / 查询 77caa6b8d3e4：33 条；完整
- medrxiv / 查询 027a22a01175：83 条；完整
- conference / 查询 18b18ca38cd4：0 条；完整
- conference / 查询 a2e11e536501：5 条；完整
- conference / 查询 693f34183ea2：4 条；完整

## 当日候选

### [Trade-Offs in Cardiovascular Risk Prediction Using Race and Social Determinants of Health in US Adults: Findings From CARDIA.](https://europepmc.org/article/MED/43146467)

- 标识：`p-07d1e5c977ea240d982a`；发表：2026-12-07；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

基于CARDIA黑人/白人队列，比较含种族、以社会决定因素替代种族、二者均排除的三类心血管风险模型，评估区分度、校准、组间分类与错误率、7.5%阈值再分类及净获益；结果显示无种族模型总体公平性指标改善，但Black人群假阳性上升或漏诊增加。

限制：仅基于摘要；单队列回顾性研究，摘要未提供建模细节、组间差异的统计检验、代码或数据可用性信息，具体临床影响需全文核实。

判断：摘要明确给出心血管风险预测任务、三类模型及种族/社会决定因素分组、组间错误率与再分类等实证公平性测量，五项标准均有直接证据，属任务特异性公平性评估，建议纳入。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43146467)；模型：qoder-cn/dfmodel。

### [Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)

- 标识：`p-0abdc4d1cad06ce3734f`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究对养老护理机构（SNF）临床风险预测模型开展公平性审计，基于Cherian & Candes统计公平框架在实时部署数据与留出测试集上检验性别、种族和区域剥夺指数（ADI）分组的平等机会（召回率），并主张按住院类型分层审计。结果显示无亚组被判定为不公平，召回差异接近零，并提供源代码。

限制：仅有摘要：未报告样本量、事件数、模型结构与部署时间窗；不确定性区间较宽的亚组被归为“不确定”，缺乏置信区间与效应量的具体数值；分层审计的实证对比结果未在摘要中给出；未经全文核实。

判断：摘要明确给出具体临床任务（SNF患者恶化风险预测）、被评估的已训练模型、明确公平性问题（平等机会/召回）、受保护属性（性别、种族、ADI）以及在部署数据与留出测试集上实施的经验性审计，五项标准均有直接证据；属于针对具体任务的原创公平性审计（含阴性结果），可纳入。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1)；模型：qoder-cn/dfmodel。

### [CLARA-CF: Clinically Localised, Attention-Guided, and Representation Anchored Counterfactuals for Medical Imaging](https://arxiv.org/abs/2612.08418)

- 标识：`p-2fe9f4db0fccfbd27809`；发表：2026-12-04；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

提出 CLARA-CF 反事实生成框架，结合 patch 级预测、空间引导与真实目标类样例的表征锚定，在胸片（CheXpert/Rad-DINO）与皮肤镜（ISIC2019/PanDerm）生成临床局部化的反事实；并通过性别、年龄等受保护属性干预与子群差异配对反事实响应，暴露单看子群指标难以发现的模型敏感性。

限制：仅为摘要级证据：未报告子群差异、目标达成率或伪影干预的量化数值与样本量；框架主体是反事实生成，其公平性测量贡献占比及是否包含任何缓解措施需全文确认。

判断：摘要同时具备临床任务（胸片与皮肤镜）、被评估的医学视觉基础模型、明确的子群差异与受保护属性干预的公平性测量问题、性别与年龄等分组属性，以及在公开数据集上的实证评估，五项标准均有显式文本证据。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.08418)；模型：qoder-cn/dfmodel。

### [Evaluating Fairness and Generalizability of Large Language Models for Social Isolation Extraction From Electronic Health Records: Multisite Evaluation.](https://europepmc.org/article/MED/43186213)

- 标识：`p-64689504d59ba916cd15`；发表：2026-12-14；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

在多中心电子健康记录临床文本中微调FLAN-T5-Large模型抽取“社会隔离”指标，并采用SPD、EOD及IPW审计样本评估跨人口学、社会脆弱性分层和笔记类型的公平性与泛化性，另以Gemma-2-2B作敏感性分析。

限制：摘要仅提供摘要级证据，未提供全文、代码或数据链接；EOD受部分子群社会隔离病例稀疏影响，需更大子群样本验证；模型干预阶段与属性标签须经全文确认。

判断：摘要明确给出临床文本社会隔离提取任务、被评估的FLAN-T5-Large模型、SPD/EOD公平性度量与分层变量，以及人工审计样本和IPW的实证评估，五项标准均有摘要原文证据，属可纳入的公平性评估研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43186213)；模型：qoder-cn/dfmodel。

### [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)

- 标识：`p-69b61ef485d01d15abf2`；发表：2026-12-04；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

在UK Biobank（N=327,923）与All of Us（N=177,104）中评估将多基因风险评分（PRS）纳入心血管风险预测（QRISK3、PCE）的算法公平性，按年龄、性别、族裔与地区剥夺程度，用准确率平等、机会平等、条件使用准确率平等与治疗平等四项指标衡量单用与风险增强两种用法。结果显示极端阈值下族裔间存在一定差异，但PRS作为风险增强因子提升敏感性且对公平性指标影响极小。

限制：仅基于摘要：未提供代码或数据链接，未说明PRS阈值、校准细节及四类公平性指标的具体数值；族裔间差异仅在极端阈值出现，其机制与临床影响未阐明；摘要结论为外推性推断，属机器初筛。

判断：摘要明确给出临床任务（心血管风险预测）、被评估算法（PRS与QRISK3/PCE）、具体算法公平性问题与四项公平性指标、受保护属性分组（年龄、性别、族裔、地区剥夺）以及UK Biobank与All of Us的实证测量与外部复现，五项标准均有原文证据，属原创建模与公平性评估。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2)；模型：qoder-cn/dfmodel。

### [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1391583)

- 标识：`p-7bd9e5d41f066de515c9`；发表：2026-12-14；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation
- 状态：建议纳入，待审核

在MIMIC-IV与eICU-CRD上评估ICU死亡预测模型的校准、事后重校准、选择性预测及亚组可靠性，发现亚裔/西班牙裔与老年患者存在校准误差与转诊偏差，并提出分组感知温度缩放以缓解差异扩大。

限制：仅摘要可得，缺少统计显著性、亚组样本量、温度缩放实现细节及代码/数据链接，需全文核实方法细节与缓解效果。

判断：摘要明确给出ICU死亡预测任务、四种模型、种族与年龄亚组的校准差异实证评估，以及后处理缓解方法，五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1391583)；模型：qoder-cn/dfmodel。

### [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1389303)

- 标识：`p-85950b995e18cbdbcd47`；发表：2026-12-09；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation
- 状态：建议纳入，待审核

该研究在MIMIC-IV ICU死亡率预测中系统评估逻辑回归、XGBoost和多层感知机的校准、事后重校准、选择性预测及亚组可靠性，发现族裔间校准误差显著不等，重校准未均匀缩小差距，且高不确定性转诊存在年龄与族裔偏差。

限制：仅依据摘要，未提供各亚组样本量、置信区间、具体ECE数值、模型调参细节或代码数据；无法核实事后重校准与选择性预测的具体实现及公平性改善幅度。

判断：摘要明确给出ICU死亡预测任务、三种ML模型、族裔/年龄/性别/保险亚组、系统性公平性评估与实证结果，满足五项纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1389303)；模型：qoder-cn/dfmodel。

### [Fairness of Deep Learning Models Across Breast Density Groups in Mammography](https://arxiv.org/abs/2612.26175)

- 标识：`p-8ca378e6fa127d9b5077`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

在CBIS-DDSM和TOMPEI-CMMD两个乳腺钼靶数据集上，系统评估五种主干网络（ResNet18/50、DenseNet121、EfficientNet-B0、Swin Transformer）在四种BI-RADS乳腺密度分组及二元（脂肪型vs致密型）分组下的表现，并用max-min差异度量量化亚组公平性。结果显示随密度升高性能持续下降，致密型退化最大；密度相关差异是架构无关的，但幅度随主干而异，DenseNet121在特异度差异上最窄。

限制：仅依据摘要，缺少数据集样本量、训练细节、置信区间与统计检验信息；仅考察乳腺密度这一临床亚组，未涉及种族、年龄等属性；摘要未说明是否提供代码或数据链接。

判断：摘要明确给出乳腺钼靶深度学习诊断任务、五种被评估架构、max-min亚组公平性度量、BI-RADS A-D与二元密度分组定义，以及跨两个公开数据集的实证评估，五项标准均有直接证据，属于原始公平性评估研究。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.26175)；模型：qoder-cn/dfmodel。

### [Analyzing fairness of an X-ray image classification model.](https://europepmc.org/article/MED/43171961)

- 标识：`p-bf0e7d6f36fa6ca62f72`；发表：2026-12-11；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation、Post-processing Mitigation、Mitigation with Unverified Stage
- 状态：建议纳入，待审核

对MIDRC的5999张胸部X光片（5095例患者）训练COVID-19与非COVID-19分类器进行公平性审计：未缓解模型按性别无差异，但族裔人口统计学均差达48.0个百分点（黑人敏感度83.6%，白人38.9%），模型放大患病率差异1.57倍；移除族裔输入使差异减半，图像特征仍可分族裔（探针AUC 0.69–0.74）；比较Fairlearn与AIF360的19种缓解配置及四种输入消融，多数缓解以“向下拉平”为代价，无一提升最差组敏感度，序贯缓解均不优于单一组件的组合，两库配置相同时预测一致。

限制：仅有摘要级证据，未见全文、代码或数据链接；族裔为自报标签，人群构成与单一开放数据集限制可推广性；仅覆盖两种开源公平性库的19种配置与四种消融，最差组敏感度未见改善，缓解结果主要为负向发现。

判断：摘要明确给出医学任务（胸部X光COVID-19分类）、被评估的AI模型、显式公平性问题（人口统计学均差、敏感度差异、编码探针）、受保护属性（性别、种族、族裔）以及成病人分组交叉验证、自助置信区间与Holm校正检验的实测评估，并比较19种缓解配置，属原创性任务级公平性审计（含负结果），五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43171961)；模型：qoder-cn/dfmodel。

### [Explainable and Fair Deep Learning for TrustworthyIntelligent Systems: A Comprehensive Survey of Methods, Evaluation,and Responsible AI](https://europepmc.org/article/PPR/PPR1397420)

- 标识：`p-f90bb742a5867749de8e`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Mitigation with Unverified Stage
- 状态：机器建议排除，待抽查

该系统综述以PRISMA式筛选纳入50篇研究，围绕可解释性、公平性与责任治理三方面梳理可信深度学习，涵盖事后归因、内在可解释架构、Transformer机制可解释性，以及前/中/后处理阶段的偏见缓解与审计协议，并提出四层可信框架与六维评估矩阵。

限制：仅有摘要；医学仅作为“医学诊断”等应用场景顺带提及，未指明具体疾病或临床任务，也未给出任何医学场景下的亚组指标、偏见机制或缓解方法对比。

判断：属于通用可信AI/可解释性综述，公平性讨论面向跨行业（自主导航、金融、工业）而非具体医学任务；摘要未指明具体疾病或临床任务，也无该场景下实质性的算法公平性分析，按综述类排除规则不推荐。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1397420)；模型：qoder-cn/dfmodel。

### [Fair Multi-Dimensional Classification](https://arxiv.org/abs/2612.06947)

- 标识：`p-6d89652e27e08c40b404`；发表：2026-12-04；发现：2026-12-12
- 主题：Bias Mechanisms and Measurement、In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

提出FARM，面向多维分类的类别级与维度级最坏情况公平性，利用结构语义知识原型和跨维度依赖，为代表性不足类别提供更稳定表示。

限制：摘要仅将临床决策支持作为动机示例，未给出具体疾病或临床任务、医学数据集或临床评估；属于通用机器学习公平性方法，医学适用性未验证。

判断：五项标准中医学任务不成立：仅在动机层面提及临床决策支持，无具体生物医学/临床任务、医学数据或临床评估，按范围排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.06947)；模型：qoder-cn/dfmodel。

### [From Local Predictors to a Hybrid EuroSCORE II: Development and Validation of an Adapted Risk Model for Isolated Coronary Artery Bypass Grafting in Algeria](https://www.medrxiv.org/content/10.64898/2026.12.15.26370524v1)

- 标识：`p-018b66f38c6dfddff35c`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

在阿尔及利亚单中心252例孤立CABG患者中评估EuroSCORE II等国际风险模型的校准，并用Firth惩罚回归整合本地预测因子构建混合EuroSCORE II，改善院内死亡预测的区分度与校准。

限制：仅为摘要；属单中心、小样本的临床预测模型更新研究，未报告按种族、性别、社会经济地位等属性的亚组公平性指标或差异分析。

判断：研究聚焦国际风险评分在非西方人群校准不佳及本地模型更新，属临床预测模型校准与迁移问题，未提出明确算法公平性问题，未定义受保护群体或开展公平性测量，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370524v1)；模型：qoder-cn/dfmodel。

### [Causal Machine Learning for Radiation Risk Estimation: A Proof-of-Principle Application to Mortality in Japanese Atomic-Bomb Survivors](https://www.medrxiv.org/content/10.1101/2025.09.03.25335009v2)

- 标识：`p-25ad9cf7b443cb3a19b3`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该文将因果森林双重/去偏机器学习（CF-DML）应用于日本原子弹幸存者寿命研究数据，估计全因与实体癌死亡率的辐射剂量因果效应，并与泊松广义线性模型比较，辅以混杂敏感性分析。全文聚焦因果剂量-反应估计，未涉及算法公平性或亚组差异问题。

限制：仅有摘要，缺少方法细节与代码数据可及性信息；摘要中无任何人群亚组、公平性指标或差异评估证据。

判断：研究主题为辐射流行病学的因果剂量-反应建模与混杂敏感性分析，未提出算法公平性、偏倚或缓解问题，也未定义受保护群体或亚组比较，故不属医学算法公平性范畴。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.1101/2025.09.03.25335009v2)；模型：qoder-cn/dfmodel。

### [Demographic-aware self-supervised anomaly detection pretraining for equitable rare cardiac diagnosis.](https://europepmc.org/article/MED/43165999)

- 标识：`p-27e32afe52bc77a2a2f3`；发表：2026-12-03；发现：2026-12-12
- 主题：In-processing Mitigation、Fairness Evaluation and Benchmarking
- 状态：建议纳入，待审核

提出两阶段心电（ECG）AI框架：先以掩码重建与患者属性预测进行人口学感知的自监督异常检测预训练，再用非对称损失微调多标签分类，并输出异常定位图；在超百万例ECG队列上报告罕见异常AUROC 94.7%、常见-罕见性能差距缩小73%，在年龄与性别组间保持一致的诊断准确度。

限制：仅提供摘要：分组公平性仅以年龄、性别报告的总体准确度一致性体现，缺少各组具体指标与置信区间、统计检验、阈值/校准分析及外部验证细节；公平性与性能提升的归因（预训练 vs 非对称损失）未分离。

判断：摘要明确给出临床任务（ECG罕见心脏异常诊断）、被评估的AI/算法系统、公平性问题（人群诊断差异与公平性提升）、受保护属性分组（年龄、性别）以及在一百多万例队列上的实证测量（罕见异常AUROC与常见-罕见差距缩小73%、组间准确度一致），五项标准均有直接证据；干预发生在表示学习预训练与微调阶段，属in-processing。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43165999)；模型：qoder-cn/dfmodel。

### [Substantive-Model-Compatible Multiple Imputation for Cox Regression with a Diverging Number of Covariates.](https://europepmc.org/article/MED/43163942)

- 标识：`p-2896c628617cf81aab44`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

提出面向协变量维数随样本量发散的Cox回归缺失协变量半参数多重插补框架，结合SMC-FCS、拒绝采样与岭正则化后验抽样，并建立合并估计量的渐近性质；模拟与波士顿肺癌生存队列应用显示有限样本性能。

限制：摘要仅涵盖统计方法、模拟和肺癌生存队列应用，未报告任何公平性分析、敏感属性分组或差异评估。

判断：本文是高维缺失协变量下Cox回归的多重插补统计方法，研究目标是生存模型推断与算法稳定性，不涉及算法公平性、群体差异、敏感属性编码或公平性缓解问题，故不属于医学算法公平性范围。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43163942)；模型：qoder-cn/dfmodel。

### [Prediction of Early Thrombosis After Adult Liver Transplantation: Development and Internal Evaluation of Regression and Machine Learning Models](https://europepmc.org/article/PPR/PPR1389512)

- 标识：`p-295c61ad61d9eb154ec3`；发表：2026-12-10；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究针对成人肝移植术后7天内超声检出的早期血栓，基于143例回顾性队列开发并内部评估了5个回归与机器学习预测模型，使用SHAP解释，并探索血栓与术后住院时长等恢复指标的关联。

限制：仅有摘要；样本量小（143例）、内部留出集仅36例，AUC置信区间宽；未涉及任何公平性或亚组差异分析。

判断：全文为肝移植后血栓的临床预测模型开发与内部验证，评估指标为区分度、校准与决策曲线，未提出算法公平性、亚组差异、编码偏差或缓解方法等问题，也无按人群属性的分组分析，不属于医学算法公平性研究。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1389512)；模型：qoder-cn/dfmodel。

### [Deep learning-based discovery of chronic and acute inflammation as histomorphological biomarkers of pathologic complete response to neoadjuvant chemoradiotherapy in locally advanced rectal cancer.](https://europepmc.org/article/MED/43211774)

- 标识：`p-3a5b515d9b121066a163`；发表：2026-12-18；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用Phikon-v2基础模型分析213例局部进展期直肠癌治疗前活检全切片图像，预测新辅助放化疗后病理完全缓解；模型平均AUC 0.84、平衡准确率0.85，优于临床变量基线（AUC 0.65），并经病理医师复核识别出慢性炎症与粒细胞浸润为主要组织形态学标志物。

限制：仅摘要；未涉及任何算法公平性、亚组差异、敏感属性或缓解措施；未提及代码、数据或外部验证；样本为单一中心回顾性队列。

判断：摘要聚焦于直肠癌活检组织形态学标志物与pCR预测模型性能，虽有深度学习与交叉验证评估，但全文未提出或测量任何算法公平性/偏倚问题，无按人群或敏感属性的分组比较，也无亚组发现协议，属与公平性无关的临床预测研究。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43211774)；模型：qoder-cn/dfmodel。

### [Participant-aware nested benchmarking of the Istanbul Parkinson's speech-feature dataset: leakage, sex confounding and group weighting schemes.](https://pubmed.ncbi.nlm.nih.gov/43202418/)

- 标识：`p-464815a7ac251042ddf3`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

对Istanbul帕金森语音特征数据集进行参与者级嵌套交叉验证基准评测，量化记录级划分导致的泄漏与性别混杂，并比较组加权、PCA与筛选流程。结果显示严格参与者级下ROC-AUC约0.870，记录级划分虚高约0.103；性别单独AUC为0.582，男性特异性更低。

限制：仅摘要可得，未提供代码或数据链接；分析限于单一UCI表格数据集、样本量较小，性别差异与组加权比较为次要分析，未见外部或性别均衡验证。

判断：摘要明确报告在帕金森语音分类任务中量化性别混杂与性别亚组性能差异（男性特异性更低），并实施参与者级嵌套交叉验证与聚类自助法评估，符合医学算法公平性评测的原始研究标准；组加权等缓解比较未显示获益。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43202418/)；模型：qoder-cn/dfmodel。

### [Evaluation of Outpatient Antibiotic Prescribing Patterns Using the 2023 WHO AWaRe Classification in a Tertiary Care Teaching Hospital in Sana'a, Yemen: A Cross-Sectional Study](https://www.medrxiv.org/content/10.64898/2026.12.02.26369545v1)

- 标识：`p-4a53eb04831bd4d79ada`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该横断面研究评估也门萨那某三级教学医院门诊抗生素处方模式，使用WHO/INRUD核心处方指标与2023 WHO AWaRe分类，比较儿科（&lt;18岁）与非儿科患者的Access/Watch/Reserve处方差异，发现儿童接受Watch类广谱抗生素的比值比为2.80。

限制：摘要未涉及任何AI/ML算法或算法公平性评估；仅为处方模式的描述性统计与年龄亚组比较，不能作为算法公平性证据。

判断：研究主题为门诊抗生素处方模式与AWaRe分类监测，属抗菌药物管理与处方流行病学，未见任何AI/ML算法被评估、也无算法层面的公平性/偏倚/编码或缓解问题，仅按年龄比较处方比例，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.02.26369545v1)；模型：qoder-cn/dfmodel。

### [OnEdge-Net: A Pre-Deployment Quantization-Triage Safety Audit and Feasibility Study for Edge Pneumonia Screening in Low-Resource Clinical Settings](https://europepmc.org/article/PPR/PPR1389117)

- 标识：`p-4af4fd1786ed9af95fec`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

提出 OnEdge-Net 轻量 CNN（54,213 参数）用于低资源环境离线胸片肺炎筛查，报告 AUC 0.957，并审计两种边缘部署失效：int8 量化使近边界病例向低级别下移；在尼日利亚本地数据集零样本特异性降至 0.203，Grad-CAM 溯源为边框/标记捷径学习；提出零重训升级人工复核带。

限制：仅基于摘要。审计聚焦量化稳健性与跨站点域偏移，未定义种族/性别等受保护群体，也未给出公平性指标、分组偏差机制分析或缓解方法比较；非洲元数据为合成表格字段。

判断：该文是边缘部署的量化安全与零样本泛化审计，关注决策边界下移与站点偏移导致的特异性崩溃，未提出算法公平性问题，也无受保护群体分组或公平性度量。按规则，单纯的稳健性、域偏移/站点偏移不足以构成公平性研究，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1389117)；模型：qoder-cn/dfmodel。

### [Cross-site major depressive disorder identification from resting-state fMRI via Invariant Hypergraph Neural Diffusion.](https://pubmed.ncbi.nlm.nih.gov/43160565/)

- 标识：`p-6983bbca348a061883df`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

提出不变超图神经扩散（IHND）框架，用于静息态fMRI跨站点重性抑郁障碍识别：以时间导数乘积构建含二阶与三区域交互的超图，通过超边分解与跨站点捷径干预分离站点相关模式。在3001名被试上，跨站点与受控偏移比较优于对比方法，探针显示站点可预测性降低、诊断可预测性提高，并给出可解释的脑区与超边基元。

限制：仅摘要级证据：无保护属性（如性别、年龄、种族）分组指标，跨站点捷径抑制属域泛化而非算法公平性；缺乏独立队列验证与代码/数据可用性说明。

判断：工作聚焦多站点异质性与站点捷径去除以提升跨站点泛化，属域适应/鲁棒性问题，摘要未提出算法公平性、差异或受保护人群分组测量问题；按规则仅站点偏移与泛化不足以构成公平性研究。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43160565/)；模型：qoder-cn/dfmodel。

### [Deep Learning of SEEG High-Frequency Oscillations Predicts Postsurgical Seizure Outcomes Best in Lesional Epilepsy](https://www.medrxiv.org/content/10.64898/2026.12.16.26370483v1)

- 标识：`p-6c86e749f2dc7b1a0f85`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于121例药物难治性局灶性癫痫患者的立体定向脑电图（SEEG）高频振荡/棘波特征，构建双分支卷积神经网络预测术后癫痫持续发作，并在中美两个中心外部验证，同时按MRI可见病灶及病理病因进行亚组性能比较。

限制：仅有摘要：亚组分析集中于MRI可见病灶、皮质发育畸形、内侧颞叶硬化等病因学分层，未报告按种族、性别、年龄等人口学属性的公平性指标、差异机制或任何去偏/缓解方法。

判断：研究主体为SEEG高频振荡特征的深度学习预后模型开发与地理外部验证；亚组比较仅评估按病灶/病因分层的判别性能差异，属临床性能异质性分析而非明确算法公平性问题（无 disparity/公平性指标或缓解设计），故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.16.26370483v1)；模型：qoder-cn/dfmodel。

### [UPFinder-beta, a large language model to automatically classify food processing levels and identify ultra-processed foods in NHANES according to the Nova framework: a cross-sectional validation study](https://www.medrxiv.org/content/10.64898/2026.12.07.26369905v1)

- 标识：`p-73c577b3ed088e600b3e`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究开发并评估了UPFinder-beta（基于Llama-3.2-1B微调）大语言模型，用于按Nova框架自动判定NHANES 24小时膳食回顾中食物的加工等级并识别超加工食品及其18个亚组，报告了94.4%至97.9%的分类准确率，并分析超加工食品能量占比与五种心血管代谢疾病的关联。

限制：仅有摘要；未涉及任何算法公平性、亚组公平性评估或缓解方法。文中“18个亚组”指食物分类亚组，并非按人群敏感属性划分的组别。

判断：研究属于膳食评估与营养流行病学任务的LLM分类工具验证，未提出或评估任何算法公平性/偏倚/缓解问题，也未定义人群敏感属性或亚组公平性评价，故不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.07.26369905v1)；模型：qoder-cn/dfmodel。

### [Confound-Aware Phishing-Domain Detection on Certificate-Transparency Streams](https://arxiv.org/abs/2612.17509)

- 标识：`p-79fe2dc2ee30714bd35a`；发表：2026-12-10；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

本文针对证书透明度（CT）流中的钓鱼域名检测，提出“测量-去除”的混杂感知评估协议，用信息论指标量化语料构建造成的伪信号（如字符串长度、熵、TLD 混合），并评估字符级词法模型与五信号多模态融合；结果显示约三分之二的朴素准确率来自语料构造，注册年龄匹配后基础设施特征的增益大幅缩小。

限制：仅为摘要级证据，且研究对象是网络安全钓鱼域名检测，不涉及任何生物医学或临床任务；文中亦未涉及受保护人群属性、亚组公平性指标或算法公平性缓解。

判断：该文属于网络安全领域的语料混杂/伪特征测量研究，不属于医学影像或临床预测等生物医学任务，且关注的是语料构建偏差而非面向人群群体的算法公平性、差异或缓解问题，故按范围规则排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.17509)；模型：qoder-cn/dfmodel。

### [Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)

- 标识：`p-8489ba4f4ef26b228c2a`；发表：2026-12-17；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

在肺癌筛查资格评估中比较自报与电子健康记录(EHR)吸烟包年史的一致性，并按年龄、性别、种族亚组分析。997名成人中27.2%的资格分类不一致；黑人参与者一致性更低(kappa 0.28 vs 0.63)，不一致资格的调整OR为2.34。作者认为这是有别于资格标准差异的数据来源不一致性问题。

限制：仅为摘要；横断面观察性分析，样本来自单一务实临床试验，未报告数据抽取细节或具体机构；摘要未说明所评估对象为AI/ML模型，更接近基于EHR的规则式资格分类；无代码或数据链接信息。

判断：具备明确临床任务(肺癌筛查资格)、可识别为基于EHR文档的规则式资格分类、显式的种族公平性/不一致性问题、定义的亚组(年龄、性别、种族)以及已实施的实证测量(kappa、Bland-Altman、logistic回归aOR)，揭示数据来源不一致这一偏倚机制；但算法属性需在全文中确认。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1)；模型：qoder-cn/dfmodel。

### [Pre-Infection Brain Structure Carries Little Information About Post-COVID Condition Whereas Depression and Anxiety Predict It: A Population-Based Cohort Study in the German National Cohort (NAKO)](https://www.medrxiv.org/content/10.64898/2026.09.09.26362611v3)

- 标识：`p-8ebea4e5ce0d4c6d28bd`；发表：2026-12-11；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

在德国国家队列（NAKO）8462名感染者中，用感染前十种模态（九个脑MRI结构区块、基线精神健康、人口学及生物医学与社会经济域）构建堆叠集成模型预测新冠后状态（PCC）。基线精神健康是最强预测因子（特征重要性37.0%，单独ROC-AUC 0.640），脑MRI各区块接近随机（ROC-AUC 0.497-0.524），多模态模型ROC-AUC 0.664，非影像四模态版本可迁移。

限制：摘要未涉及任何算法公平性、亚组差异、偏差机制或缓解方法；仅报告总体预测性能与影像特征可恢复年龄和性别，未提供公平性指标或分组评估。

判断：该文是PCC预测模型构建与验证研究，虽涉及临床任务与算法评估，但全文未提出算法公平性、偏倚、编码、缓解或公平性测量问题，未定义受保护群体或亚组发现方案；仅报告影像特征可恢复性别与年龄（编码证据），不足以构成公平性研究，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.09.09.26362611v3)；模型：qoder-cn/dfmodel。

### [CHARMS and PROBAST+AI: an updated template for Data Extraction and Risk of Bias Assessment in systematic reviews of prediction models](https://www.medrxiv.org/content/10.64898/2026.08.26.26361189v2)

- 标识：`p-924cebecd0e2a9924572`；发表：2026-11-19；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

该文介绍更新版CHARMS与PROBAST+AI Excel模板，用于系统评价中临床预测模型（含AI/ML方法）的数据提取与偏倚风险评估，新增模型开发质量与评价偏倚分离、预处理、类别不平衡与校准、数据泄漏等评估项，并自动生成汇总表和汇总图。

限制：仅有摘要；未涉及算法公平性、差异、亚组或缓解措施，也未报告针对具体临床任务的实证公平性评估或亚组指标分析。

判断：摘要介绍的是预测模型系统评价的数据提取与偏倚风险评估工具，未提出算法公平性研究问题，也未定义受保护群体或开展公平性测量，不属于医学算法公平性研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.08.26.26361189v2)；模型：qoder-cn/dfmodel。

### [Developing accurate risk prediction models using biased electronic health record data](https://arxiv.org/abs/2612.08273)

- 标识：`p-959267aaebedc60e3728`；发表：2026-12-04；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

提出一种半参数风险预测方法：利用基模型风险估计约束似然最大化以保证校准，并通过匹配外部源数据子集使其更接近目标人群，从而在存在 EHR 数据偏倚时更准确评估外部预测因子；以模拟和 Penn Mammography Cohort 乳腺癌研究验证。

限制：摘要仅报告模拟与单一乳腺癌队列应用，未说明代码或数据可得性；未涉及受保护人群、亚组差异或公平性指标，所述偏倚为源数据与目标人群代表性差异。

判断：该文关注EHR风险预测中外部预测因子的统计偏倚、校准与人群代表性，属于选择偏倚/域偏移问题；未提出算法公平性问题，未定义受保护群体或亚组、未开展公平性测量或缓解评估。按规则，仅代表性或人群偏移不足以构成医学算法公平性工作。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.08273)；模型：qoder-cn/dfmodel。

### [Large-scale evaluation of \[&lt;sup&gt;18&lt;/sup&gt;F\]FET PET radiomics for the characterization of IDH mutation status in newly diagnosed gliomas.](https://europepmc.org/article/MED/43199688)

- 标识：`p-a4cef9899f67de4921db`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在702例新诊断胶质瘤患者中构建\[18F\]FET PET放射组学流程预测IDH突变状态，评估ComBat特征级与GAN图像级数据协调、纳入无摄取病灶及患者年龄对跨扫描仪鲁棒性的影响，AUC可达0.80-0.83。

限制：摘要仅涉及扫描仪间数据协调与特征工程，未涉及任何算法公平性、亚组差异、偏差度量或缓解措施，缺乏公平性相关证据。

判断：该文为放射组学IDH突变预测的跨设备协调与性能评估，不含算法公平性/偏差问题，也无亚组比较或公平性度量，属通用稳健性研究而非医学算法公平性工作。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43199688)；模型：qoder-cn/dfmodel。

### [Fast α-synuclein seeding kinetics and amyloid-β co-pathology predict accelerated cognitive decline in Parkinson's Disease: A Cross-Sectional and Longitudinal Analysis](https://www.medrxiv.org/content/10.64898/2026.12.07.26369817v1)

- 标识：`p-e056b2f58879ef642111`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于PPMI队列，分析帕金森病患者脑脊液α-突触核蛋白种子扩增试验动力学（TTT）与AD生物标志物的横断面及纵向关联，发现快速TTT与Aβ阳性并存亚型认知下降更快，用于生物标志物分型。

限制：摘要未涉及任何算法公平性、亚组差异测量、敏感属性或缓解方法；仅为生物标志物关联与临床轨迹分析，缺乏公平性评价证据。

判断：研究对象为帕金森病脑脊液生物标志物动力学与认知下降的关联，未提出AI/ML算法公平性问题，也无群体公平性指标、亚组发现协议或反事实/个体相似性公平定义，属于明确偏离范围的生物医学预后研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.07.26369817v1)；模型：qoder-cn/dfmodel。

### [Age estimation using thoracic bone attenuation on multidetector computed tomography: A multivariable regression study in an Egyptian sample.](https://pubmed.ncbi.nlm.nih.gov/43205081/)

- 标识：`p-e0f2a02a6316c48fa3a8`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于240例胸部MDCT测量7个骨性部位的CT衰减值，建立性别合并及性别特异性多变量年龄估计模型，并采用留一交叉验证评估预测误差与年龄相关偏差。

限制：仅提供摘要，缺少模型校准、亚组公平性指标及外部验证细节；性别仅作为生物学分组变量，未涉及算法公平性定义或缓解评估。

判断：研究为CT骨衰减年龄推断的回归建模与验证，虽按性别建模并报告年龄相关预测偏差，但未提出算法公平性、差异或编码问题，也未进行公平性测量或缓解评估，不属于医学算法公平性研究。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43205081/)；模型：qoder-cn/dfmodel。

### [Early dynamic arterial blood gas trajectories to identify clinical phenotypes and predict outcomes in acute hypoxemic respiratory failure: A retrospective cohort study.](https://pubmed.ncbi.nlm.nih.gov/42636614/)

- 标识：`p-e8d8cb125334865da863`；发表：2026-08-14；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该单中心回顾性队列纳入2793例急性低氧性呼吸衰竭患者，基于入ICU 24小时内动脉血气动态轨迹用K-means聚类识别三种临床表型，并以Kaplan-Meier、Cox回归和C-index评估其与28天死亡率的关联及增量预测价值。

限制：仅摘要可读；未涉及算法公平性、亚组差异或偏倚分析；单中心回顾性设计；性别仅作为校正变量；未报告聚类稳定性或外部验证。

判断：研究为无监督聚类表型识别与预后预测，未提出算法公平性、差异、编码或缓解问题，也未定义受保护群体或开展亚组公平性评估，属常规临床预测研究，不满足公平性准入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42636614/)；模型：qoder-cn/dfmodel。

### [Underreporting Bias in Medical Vision-Language Models When Reporting Intracranial Hemorrhage on Head CT](https://arxiv.org/abs/2612.26134)

- 标识：`p-e9d802fe56ff8e827b8b`；发表：2026-12-16；发现：2026-12-19
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

评估头CT视觉语言模型（NeuroVFM-LLM、MedGemma 2 26B/E4B）在自由文本报告中漏报颅内出血的程度，并检验是/否回答概率评分能否在限定假阳性下找回漏报，同时考察概率校准与阈值设定。

限制：仅有摘要，方法细节有限；未报告任何敏感属性或亚组公平性分析；模型概率校准不佳，阈值需在使用人群中重新设定；摘要未提供代码或数据链接。

判断：该研究评估头CT视觉语言模型对颅内出血的漏报偏差及概率评分找回漏报的能力，实质是模型敏感性、阈值与校准评估；未定义受保护群体、无亚组比较或公平性度量/缓解框架，不符合算法公平性筛选标准。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.26134)；模型：qoder-cn/dfmodel。

### [Preserving a decade of machine-learning validity across a ground-up: a five-tier automated validation of RCT-Reviewer, an independent modernization of RobotReviewer](https://www.medrxiv.org/content/10.64898/2026.09.08.26362546v2)

- 标识：`p-f233c426953cc3b54158`；发表：2026-12-19；发现：2026-12-19
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

提出五层自动化验证框架，对现代化改造后的RobotReviewer（RCT-Reviewer v4.0）进行验证，覆盖风险偏倚评估组件的位级一致性、预测有效性、解析器稳健性及外部人评一致性，并与已发表结果对比。

限制：摘要仅报告风险偏倚评估工具的性能验证结果，未涉及算法公平性、亚组差异、敏感属性或缓解措施；无法据此判断是否存在公平性分析。

判断：文章为临床NLP工具现代化后的验证研究，评估风险偏倚预测性能与实现一致性，但缺乏明确的算法公平性、差异、编码或缓解问题及分组分析，属于非公平性工作。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.09.08.26362546v2)；模型：qoder-cn/dfmodel。

### [Multimodal integration reveals complementary imaging and genetic predictors of coronary artery disease risk](https://www.medrxiv.org/content/10.1101/2025.10.09.25337677v2)

- 标识：`p-0db6894e83f72116ce4f`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究开发多模态AI框架，整合多器官MRI、遗传风险评分、代谢生物标志物、心电图及人口学数据，用于预测UK Biobank队列5年新发冠心病风险；发现心脏MRI与遗传信息具有互补预测价值，但未开展算法公平性分析。

限制：仅有摘要；未报告按种族、性别、年龄或社会经济地位等亚组的公平性评估、偏倚机制或缓解方法；“diverse demographics”和城乡中心验证仅涉及泛化性能，不构成公平性证据。

判断：摘要聚焦多模态冠心病风险预测模型的构建与验证，未提出明确的算法公平性、差异、编码或缓解问题，也未定义公平性亚组或报告公平性指标，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.1101/2025.10.09.25337677v2)；模型：qoder-cn/dfmodel。

### [Beyond Leaderboard Utility: Auditing Copy Risk, Fairness and Validity in Synthetic Clinical Tabular Data with EHRGen](https://europepmc.org/article/PPR/PPR1388540)

- 标识：`p-15aec226f97e19f1c64d`；发表：2026-12-09；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare
- 状态：建议纳入，待审核

提出EHRGen及差分隐私变体EHRGen-DP，用于混合型临床表格数据合成，并在MIMIC-IV/MIMIC-CXR数据上以统一审计协议评估保真度、效用、复制风险、公平性与有效性；报告亚组AUC和均衡赔率差距等公平性指标。

限制：摘要仅报告亚组AUC和均衡赔率差距，未说明敏感属性、亚组定义及完整公平性结果；生成器与审计协议的代码/数据可得性未提及，需全文确认。

判断：摘要明确给出临床表格任务、算法（EHRGen及基线）、公平性审计问题、亚组指标和实证评估，满足五项证据标准；但敏感属性未具体说明，需全文核实。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1388540)；模型：qoder-cn/dfmodel。

### [FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening.](https://europepmc.org/article/MED/43165304)

- 标识：`p-5d12e7cc8199cad0dd54`；发表：2026-12-10；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Mitigation with Unverified Stage
- 状态：建议纳入，待审核

提出FairVision研究：系统评估2D与3D眼科影像模型在种族、性别、族裔等受保护属性上的公平性，发现显著偏差；提出公平身份缩放（FIS）方法以同时提升总体性能与公平性，并发布含3万受试者、2D/3D影像与六类人口属性的Harvard-FairVision数据集。

限制：仅基于摘要：FIS的具体干预阶段（预处理/训练中/后处理）、成像模态、公平性指标与量化增益均未说明；未提供代码或数据链接信息；结论需全文核实。

判断：摘要明确涉及眼科疾病筛查这一临床任务、深度学习模型评估、种族/性别/族裔的显式公平性偏差问题，并有五架构三类眼病的实证公平性评估及FIS缓解方法与基准数据集，五项标准均有直接证据。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43165304)；模型：qoder-cn/dfmodel。

### [Defining data-driven synovial pathotypes in psoriatic arthritis through multi-modal histology and machine learning (The PSYNOVIUM Study)](https://www.medrxiv.org/content/10.64898/2026.11.06.26367442v2)

- 标识：`p-6bbdf44a4aebb2ffa33c`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究对61例关节炎患者（含PsA）的超声引导滑膜活检进行多模态染色与数字病理定量，用无监督层次聚类定义出PsA特异的三种滑膜病理型（致密髓系、纤维基质、血管淋巴），并关联临床活动度与治疗反应。

限制：摘要未涉及任何算法公平性、偏倚、差异或亚组保护属性分析；分组为生物学病理型而非社会人口学属性，无法判断算法在不同人群中的公平性表现。

判断：研究为无监督聚类定义疾病病理型的精准医学分层，摘要中没有算法公平性/差异/编码/缓解问题，也未定义受保护群体或亚组发现方案；虽有经验性评估，但非公平性测量，故不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.06.26367442v2)；模型：qoder-cn/dfmodel。

### [Android-Based Explainable AI for Coexisting Anemia and Platelet Disorder Diagnosis Using CBC Data](https://www.medrxiv.org/content/10.64898/2026.12.05.26369631v1)

- 标识：`p-8f1efcb6c5f1e8ca8aff`；发表：2026-12-06；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于4000例血常规（CBC）数据构建三任务多输出机器学习框架，同时预测贫血类型、贫血严重程度和血小板异常，比较KNN、SVM、逻辑回归与随机森林，并用SHAP解释特征，最终部署为离线安卓应用（推理141ms）。

限制：摘要仅在特征中提及年龄与性别，并泛称服务农村与医疗资源不足地区，未报告任何按性别、年龄或其他子群的公平性指标、差异分析或缓解措施；属摘要级筛选，未核验全文。

判断：该文为检验类可解释AI应用开发，仅将性别作为输入特征并泛泛提及资源匮乏地区可及性，未提出或评估算法公平性问题（无子群性能比较、无公平性度量、无偏倚机制或缓解设计），不满足公平性、分组与公平性评测门槛，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.05.26369631v1)；模型：qoder-cn/dfmodel。

### [Therapeutic uncertainty across EMA indications for elexacaftor-tezacaftor-ivacaftor and vanzacaftor-tezacaftor-deutivacaftor: an Italian Cystic Fibrosis Registry cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/43140991/)

- 标识：`p-9504d3c520c416f95778`；发表：2026-11-25；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

基于意大利囊性纤维化登记库2023年数据，用自动化R流程整合EMA/FDA标签、真实世界证据和体外功能数据，对ETI与VTD的基因型层面治疗反应性进行分层，发现少数基因型仍存在治疗不确定性，并提出可逐步补充证据的策略。

限制：仅摘要；属临床登记库与基因型分层研究，未评估任何AI/ML算法的公平性、亚组差异或缓解方法，“equity of access”仅为结尾一句泛泛表述，敏感属性与公平性评测均未涉及。

判断：该研究为解决囊性纤维化中CFTR调节剂基因型适应证的临床治疗不确定性，属于登记库分层与证据整合流程，未提出算法公平性问题、未定义敏感群体或公平性指标，公平性仅为附带提及的准入公平性修辞，故不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43140991/)；模型：qoder-cn/dfmodel。

### [Epilepsy Mutations Database: A Clinically Phenotyped, Mechanistically Annotated, and Precision-Therapeutic Resource for Monogenic Epilepsies](https://www.medrxiv.org/content/10.64898/2026.12.07.26369874v1)

- 标识：`p-bade700e483127fb7538`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文介绍一个开放获取的单基因癫痫突变数据库，整合了300个致病变异、213个基因、362篇文献和2398例临床病例，并进行了机制分类、表型富集、药物安全警示及精准治疗可及性分析。

限制：摘要未涉及任何算法公平性、健康差异、群体比较、偏差机制或缓解措施；其统计建模针对机制预测和表型富集，而非公平性评估。

判断：这是一项临床遗传学数据库与精准癫痫治疗资源，虽包含统计建模和表型分析，但完全没有算法公平性、差异、编码或缓解问题，故不属于医学算法公平性综述范围。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.07.26369874v1)；模型：qoder-cn/dfmodel。

### [Quantifying bias in exposure–outcome association estimates induced by percentile-binning anonymization: a simulation and cross- database study using the INSPIRE perioperative dataset](https://europepmc.org/article/PPR/PPR1387361)

- 标识：`p-bcd70b3818c986dac79b`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究在MIMIC-IV围术期ICU数据上复现INSPIRE的百分位分箱匿名化方案，用logistic回归与Cox模型评估六个暴露—结局关联，量化截断与量化对效应估计的偏倚，并以INSPIRE外部数据核对。

限制：摘要仅报告模拟与关联分析结果，未涉任何敏感属性分组；属匿名化测量偏倚研究，非算法公平性研究。

判断：文章量化的是百分位分箱匿名化造成的暴露—结局关联估计测量偏倚，未涉及特定人群（种族、性别等）的公平性、差异或缓解问题，也无分组定义或公平性评估，故不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1387361)；模型：qoder-cn/dfmodel。

### [Repair before you measure: deep-learning inpainting removes metallic fixation hardware and eliminates hardware-induced bias in quantitative callus assessment on plain radiographs](https://europepmc.org/article/PPR/PPR1392877)

- 标识：`p-ce61d08c8d5d24f7385d`；发表：2026-12-15；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该研究将骨折X线片上的金属内固定影像视为测量误差来源：金属像素落入骨痂感兴趣区会抬高骨痂-皮质比（CCR）。作者在37张X线片上人工叠加三档金属遮挡，量化CCR偏移，并比较LaMa、AOT-GAN、Stable Diffusion等修补模型对偏移的校正效果（LaMa的PSNR达32.5 dB，CCR MAE下降17.5至49倍，ICC恢复至0.995-1.000），同时给出可复现的CCR分割与阈值流程。

限制：仅有摘要，样本小（37张影像/19例，50对比较），验证基于外固定架，内固定仅为描述性概念验证；所讨论的“偏倚”是金属遮挡导致的测量误差，未涉及任何人群敏感属性、亚组差异或公平性指标。

判断：全文核心是金属遮挡引起的测量误差传播与图像修补，属于生物标志物测量稳健性/前处理问题，而非算法公平性：摘要中未出现敏感属性、亚组、差异公平性度量或缓解公平性差距的实验，因此五项标准中的fairness与groups均无证据，应排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1392877)；模型：qoder-cn/dfmodel。

### [Perspectives on designing and evaluating trustworthy AI for consumer health: insights from interactive workshops.](https://europepmc.org/article/MED/43148504)

- 标识：`p-d90181dcfb89cb3c4731`；发表：2026-12-07；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文基于互动工作坊，以假设的直接面向消费者的心理健康聊天机器人为例，结合FUTURE-AI等治理框架讨论超个性化与算法公平、隐私、透明度及人类监督之间的张力，认为现有临床AI框架需大幅调整方能适用于消费级健康AI。

限制：仅为观点/工作坊总结，未评估任何具体算法或模型，未定义受保护群体或亚组指标，亦无实证测量；公平性只作为治理张力被提及，缺乏具体的评估框架、量化指标或缓解方法比较。

判断：属观点/评论类文章：虽提到公平性与个性化的张力，但仅为普遍的治理与伦理建议，未评估具体AI/ML算法，无受保护群体定义、无亚组或反事实公平性指标，也无实证测量，五项证据标准均不满足；且未提供针对特定医疗任务的实质性公平性分析。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43148504)；模型：qoder-cn/dfmodel。

### [From mentoring to co-creation: research visions for trustworthy data \&amp; AI pipelines from the ADBIS 2025 doctoral consortium school](https://arxiv.org/abs/2612.24091)

- 标识：`p-1c33cfcefa0b476c4d43`；发表：2026-12-15；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

本文报告ADBIS 2025博士生联合会学校（DCS）的协作式研究方法，介绍参与者共同构建的研究愿景，包括TEMPUS多源语义处理、偏差感知的临床数据错误检测智能体，以及联邦学习的策略感知治理层。文章强调可信数据与AI系统应作为可审计的社会技术流程，整合数据质量、公平性、隐私与治理。

限制：摘要未提供任何具体医学任务、算法公平性度量、分组定义或实证评估结果；提及的临床数据错误检测与偏差感知仅为贡献列举，缺少方法细节与实验证据。全文为会议/教育形式报告，非原创公平性研究。

判断：该文是博士生联合会学校的活动与愿景报告，属于教育/观点类文献，未针对具体医学疾病或任务给出实质性算法公平性分析；公平性、偏差仅作为泛泛的可信AI要素被列举，无分组指标、机制分析或评估框架，不符合纳入标准。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.24091)；模型：qoder-cn/dfmodel。

### [Ethical governance of AI in medical imaging and diagnostics: A comprehensive framework for regulatory compliance in Australia.](https://europepmc.org/article/MED/43171407)

- 标识：`p-3f263df6fec951b0e1b6`；发表：2026-12-11；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

提出澳大利亚医学影像与诊断AI伦理治理框架，将伦理原则、监管义务（APP、My Health Record、TGA SaMD）与国际规范（WHO、EU AI Act、OECD）整合为三层治理结构，含生命周期关卡、RACI责任与合规对照表。

限制：仅为概念性治理框架，作者明确未做实证验证；未针对具体疾病或临床任务，未定义受保护群体，也未提供任何算法公平性子组指标或偏差测量结果。

判断：属于通用型伦理治理/合规框架，公平性与偏差审计仅作原则性罗列，缺少具体医学任务、群体定义与实证或细致公平性分析，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43171407)；模型：qoder-cn/dfmodel。

### [Big data in healthcare and medicine revisited design and managerial challenges in the age of artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/41659839/)

- 标识：`p-958deb45af790eca8d77`；发表：2026-02-06；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为观点/评述性文章，回顾医疗大数据十年演变：从Hadoop架构转向云计算与GPU加速AI（含大语言模型与智能体AI），列举生物样本库、AlphaFold及FDA批准的AI医疗器械增长，并将原“4Vs”框架扩展为加入可解释性、公平性与可持续性。全文仅在挑战清单中提及算法偏倚。

限制：仅有摘要，未见针对具体临床任务或疾病组的公平性指标、亚组分析、偏倚机制剖析或缓解方法比较；无定义敏感属性、子群发现或实证测量内容。

判断：摘要仅在“新挑战”列表中一带而过地提到算法偏倚加剧健康差异，属附带的伦理/治理提及，未针对任何具体医学任务给出亚组度量、偏倚机制或缓解对比，也无评价实施；按规则此类综述/评论性附带提及应排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41659839/)；模型：qoder-cn/dfmodel。

### [Beyond Bias: The Ethical Fault Lines AI Is Opening in Healthcare.](https://europepmc.org/article/MED/43153602)

- 标识：`p-b4e0dff22e73ee9da2e8`；发表：2026-12-01；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

这是一篇关于医疗AI治理的评论文章，主张除算法偏见与患者隐私外，还应关注临床判断被侵蚀、责任分散和替代焦虑三条伦理断层，并提出治理义务与部署前的六个问题。

限制：摘要仅为评论性论述，未针对具体疾病或临床任务，也未提供任何公平性指标、亚组分析或缓解方法。

判断：文章属观点评论，仅在开篇顺带提及算法偏见，随即转向临床判断侵蚀、责任归属与劳动力焦虑等治理议题，缺乏具体医疗任务和实质性算法公平性分析。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43153602)；模型：qoder-cn/dfmodel。

### [QCG: Calibrated Directed Geometry for Planning with Visual World Models](https://arxiv.org/abs/2612.09709)

- 标识：`p-12a7634989eb0f8d3dc2`；发表：2026-12-06；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

提出QCG（准度量代价-to-go），从记录的轨迹与预测状态学习有向的剩余步数估计，用于视觉世界模型中的目标图像规划；在五个像素控制任务上取得93.20%平均成功率，并在长目标TwoRoom任务上取得公平比较下的增益。

限制：仅为摘要级信息；工作属于机器人视觉控制与规划，未涉及任何医学或临床任务，也无算法公平性、亚组差异或偏倚分析；文中的“fair gain”指公平比较基准，非公平性指标。

判断：非医学影像/临床任务，属通用视觉世界模型规划方法；摘要中的“fair gain”指基线比较的公平增益，并非算法公平性或健康差异问题，缺乏明确的敏感属性与亚组评估，故不符合纳入范围。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.09709)；模型：qoder-cn/dfmodel。

### [Deep unsupervised anomaly detection in structural brain MRI: large-scale benchmarking and bias analysis.](https://europepmc.org/article/MED/43180389)

- 标识：`p-15a334f18c388567da43`；发表：2026-12-12；发现：2026-12-19
- 主题：待分类
- 状态：待核验

对结构性脑MRI深度无监督异常检测开展大规模多中心基准，比较重建法、特征法、监督UNet及微调基础模型，评估对未见病灶类型的泛化，并提出亚组评估等临床转化优先事项。

限制：仅摘要可见；未定义受保护群体或亚组指标，未报告任何差异或偏差测量，公平性仅作为未来优先方向提及。

判断：标题提示偏差分析，但摘要未提供群体定义、亚组指标或公平性评估，仅将亚组评估列为未来事项，无法判断全文是否含实质性公平性分析。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43180389)；模型：qoder-cn/dfmodel。

### [Causal effect of injury mechanism on clinical features and hospitalization costs: A double/debiased machine learning study of road traffic injuries versus falls.](https://europepmc.org/article/MED/43211211)

- 标识：`p-162dd03fb98c83e40172`；发表：2026-12-11；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究使用双重/去偏机器学习（DML）在徐州13家医院23,040例交通伤与跌倒患者中估计损伤机制对住院费用的因果效应，发现交通伤总体费用略低，但重度损伤（ISS≥25）时费用更高。

限制：仅依据摘要；研究目的是因果费用估计，未涉及任何算法公平性、亚组公平性指标或偏倚缓解分析；异质性分析针对损伤严重度而非公平性属性。

判断：该文为DML因果效应费用研究，摘要中无算法公平性/偏倚问题、无受保护属性分组或公平性度量，属于因果推断与卫生经济学范畴，不符合医学算法公平性纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43211211)；模型：qoder-cn/dfmodel。

### [ELLME: Small language models for Portuguese medical reasoning with expanded benchmarks and alignment optimization.](https://europepmc.org/article/MED/43211447)

- 标识：`p-166c065da3ef3c7b57fc`；发表：2026-12-14；发现：2026-12-19
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

提出面向巴西葡萄牙语医疗问答与临床推理的小型语言模型ELLME及DrBode-V2，构建扩展监督微调与偏好数据，并发布多个选与开放推理基准，评估准确率、运行一致性与校准等。

限制：摘要仅报告模型构建与聚合性能，未涉及算法公平性、亚组差异、群体属性或公平性评测设计；“Equity”仅为模型名称，不能作为公平性证据。

判断：医学任务与模型评估明确，但通篇未提出算法公平、群体差异、偏倚机制或缓解问题；性能提升与一致性结果不等同于公平性研究，故不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43211447)；模型：qoder-cn/dfmodel。

### [From Field Experience to Causal Machine Learning: Modeling Neurorehabilitation Outcomes in Patients with Brain and Spinal Cord Injury.](https://europepmc.org/article/MED/43173773)

- 标识：`p-24efc858047523c81a93`；发表：2026-12-07；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该单中心回顾性研究利用775例脑与脊髓损伤住院患者的电子病历，构建概率因果图模型（EM估计参数，do算子模拟干预），探讨运动康复强度、言语/心理治疗及抗抑郁抗癫痫药物与功能结局的关联。

限制：仅摘要级证据；未涉及任何算法公平性、亚组差异或缓解措施评估；观察性设计存在适应证混杂与残余混杂，作者亦声明不能确立疗效。

判断：摘要聚焦神经康复因果图建模与治疗强度效应估计，全文未提出算法公平性、差异、编码或缓解问题，也无亚组/敏感属性定义或公平性测量，故不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43173773)；模型：qoder-cn/dfmodel。

### [Functional outcomes in STXBP1-related disorder correlate with EEG spectral features](https://www.medrxiv.org/content/10.64898/2026.12.02.26369426v1)

- 标识：`p-2687320643d382fd6e16`；发表：2026-12-05；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

研究利用随机森林模型从定量脑电谱特征（尤其是alpha:theta功率比）区分STXBP1相关疾病与对照及广泛儿童癫痫队列，并分析与发育结局的相关性及纵向稳定性，提出其作为疾病严重度生物标志物。

限制：摘要仅报告区分性能与相关性分析，未涉及任何算法公平性、亚组差异或偏见评估；样本亚组构成（如性别、种族、社会经济地位）未报告。

判断：该文为STXBP1相关疾病的EEG生物标志物开发与验证研究，虽使用机器学习模型并报告性能与相关性，但完全没有算法公平性、群体差异、偏见机制或缓解措施的问题，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.02.26369426v1)；模型：qoder-cn/dfmodel。

### [Evaluating Screening and DoxyPEP Interventions for Syphilis-HIV Co-infection in Men Who Have Sex with Men in Los Angeles County](https://www.medrxiv.org/content/10.64898/2026.12.08.26369935v1)

- 标识：`p-2a0022f7545d1d9ab605`；发表：2026-12-09；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking
- 状态：机器建议排除，待抽查

该研究使用个体级动态传播仿真模型，评估洛杉矶县MSM人群中扩大梅毒筛查、多西环素暴露后预防（DoxyPEP）及组合策略在2027—2035年的健康与经济效果，并比较按就医参与度靶向策略的成本效益。

限制：摘要只涉及流行病学与经济成本效益建模，未涉及任何AI或机器学习算法，也未提出算法公平性、偏倚机制或亚组绩效差异的测量与缓解问题。

判断：属于传染病筛查与药物预防策略的成本效益仿真评估，不涉及被评估的AI或算法，也不存在算法公平性、偏倚或公平性测量问题，超出医学算法公平性范围。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.08.26369935v1)；模型：qoder-cn/dfmodel。

### [Implementing AI in Psychiatric Clinical Services: A Risk-Stratified Path from Efficiency to Clinical Benefit](https://europepmc.org/article/PPR/PPR1393797)

- 标识：`p-3e675685c1b829a4d21a`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

提出精神科AI四类实施层级（文档、评估分诊、治疗决策、自主交互），主张按风险递增验证、监督与前瞻监测，并呼吁测量亚组表现、治疗关系与公平性；属实施治理评论。

限制：摘要仅提出实施分类与治理原则，未给出具体精神疾病、定义群体、公平指标或实验/综合证据。

判断：本文为精神科AI实施的观点/评论，仅泛泛呼吁测量亚组表现与公平性，未针对具体精神疾病或任务提供实质性算法公平分析，也无实证评估，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1393797)；模型：qoder-cn/dfmodel。

### [Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping](https://arxiv.org/abs/2612.26318)

- 标识：`p-4a4e5a5470bd06d7ee20`；发表：2026-12-16；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement、In-processing Mitigation、Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

提出概念不变微调（CIFT），在放射基础模型内部定位并惩罚模型对具名混淆概念（如把胸管当作气胸证据）的依赖；在222个自然混淆的胸片分类任务及两个临床报告生成模型中提升平衡诊断判别、保持总体性能并跨医院迁移。

限制：摘要未涉及任何人群分组、受保护属性或亚组公平性指标；所处理的混淆概念为胸管等器械性虚假相关，而非受保护属性，也未见受试者层面的差异评估。

判断：该工作针对的是模型对虚假相关（捷径特征）的依赖这一稳健性问题：摘要未提及公平性、差异或受保护人群，也无分组定义或亚组指标。缺少明确的算法公平性问题与分组/敏感属性证据，按规则属通用虚假相关缓解而非医学算法公平性研究。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.26318)；模型：qoder-cn/dfmodel。

### [Implementing AI in Psychiatric Clinical Services: A Risk-Stratified Path from Efficiency to Clinical Benefit](https://europepmc.org/article/PPR/PPR1393798)

- 标识：`p-66f592ea93ed41cc3357`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

本文提出在精神科临床服务中落地AI的风险分层实施框架，将应用分为文档支持、评估与分诊支持、临床决策与治疗支持、自主患者交互四类，主张按风险递增提高验证、知情同意、监测与人工监督要求，并强调时间节省不等于临床获益，应在真实人群中前瞻评估亚组表现、不良事件与治疗关系影响。

限制：摘要仅为观点性实施框架，未报告任何具体算法、数据集或实证结果；公平性仅以泛化建议出现（测量亚组表现与公平性），未界定具体受保护属性或人群，也未给出针对特定精神疾病任务的公平性分析或评估设计细节。

判断：属观点/评论类文章，讨论精神科AI实施的风险分级与治理，未针对具体疾病或任务给出实质性算法公平性分析：公平性仅作为一句泛化建议出现，无明确受保护属性分组、无亚组发现协议，也无实施的实证或测量评估，按规则对附带提及公平性的评论应排除。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1393798)；模型：qoder-cn/dfmodel。

### [Efficacy and Safety of Low-Dose Oral Modafinil (100 mg Daily) for Cancer-Related Fatigue in Patients Undergoing Curative Radiotherapy: A Stratified, Single-Blind, Randomized Placebo-Controlled Trial](https://www.medrxiv.org/content/10.64898/2026.12.06.26369142v1)

- 标识：`p-73d7b669e46cf30bf2c3`；发表：2026-12-06；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

一项单盲随机安慰剂对照试验，评估低剂量莫达非尼（100 mg/日）在根治性放疗期间改善癌症相关疲劳的疗效与安全性，主要结局为BFI/FSI疲劳评分、生活质量与体能状态。

限制：仅为摘要，无任何算法或公平性分析内容；效应量、亚组（基线疲劳程度）结果无法从摘要核实。

判断：该文为药物随机对照临床试验，研究莫达非尼对放疗相关疲劳的疗效与安全性，未涉及AI/ML算法、亚组公平性评价或偏倚机制，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.06.26369142v1)；模型：qoder-cn/dfmodel。

### [Authored skills improve accuracy in agentic pharmacogenomics but do not establish end-to-end clinical validation.](https://pubmed.ncbi.nlm.nih.gov/43166489/)

- 标识：`p-764ca9537c9d10a32d16`；发表：2026-12-10；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

本文以药物基因组学为场景，比较五种配置在8个语言模型、110个文本基准案例上的表现（13,200次评估），发现作者编写的技能可将推荐一致率从63.0%提升至97.1%，以代码形式实现时达97.2%且具确定性和可审计性，但未完成端到端临床验证。

限制：摘要未涉及任何公平性、亚组差异或敏感属性分析，也未报告按人群分层的性能指标或偏差机制，仅报告与作者自有参考的一致率，且作者明确说明未做临床验证。

判断：该工作评估LLM智能体在药物基因组学推荐中的准确性与可审计性，属于可靠性与验证研究，摘要中没有任何算法公平性、群体差异、敏感属性或缓解措施的问题与测量，不符合公平性筛查标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43166489/)；模型：qoder-cn/dfmodel。

### [Endovascular Thrombectomy vs Medical Management for Acute Vertebrobasilar Tandem Artery Lesions.](https://europepmc.org/article/MED/43204811)

- 标识：`p-817d76d257ea41babdce`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该前瞻性多中心注册研究纳入639例急性椎基底动脉串联病变患者，比较血管内取栓与单纯药物治疗的90天功能预后，采用多变量logistic回归、IPTW及倾向评分匹配分析，结果显示取栓组mRS 0-3比例更高但症状性颅内出血更多。

限制：摘要仅为观察性注册研究，未涉及任何算法或AI模型，也未提出公平性、亚组差异或偏倚测量问题；亚组分析仅按卒中严重程度分层，未按种族、性别等敏感属性评估差异。

判断：本文为脑血管病治疗方式的比较效果研究，属临床疗效评价，未评估任何AI/ML算法，亦无算法公平性、偏倚机制或缓解方法的研究问题，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43204811)；模型：qoder-cn/dfmodel。

### [Beyond Output Quality: Introducing Transactional Evaluation of eHealth Literate AI (TEHL-AI) as a Bidirectional Framework for Generative AI in Health.](https://pubmed.ncbi.nlm.nih.gov/43186227/)

- 标识：`p-8668dc2746c05011379d`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

提出TEHL-AI双向评价框架，用于评估生成式AI与用户在电子健康素养交易中的互动行为，强调目标一致性、素养对齐及互动层面的风险识别，属于观点性概念框架而非针对具体临床任务的算法公平性实证研究。

限制：摘要仅为概念性观点介绍，未给出具体疾病或临床任务、明确受保护群体、公平性指标或实证测量结果；公平性仅以“公平提供信息”等泛化表述出现，无法确认存在算法公平性评估。

判断：该文是健康生成式AI的人机交易评价观点文章，虽提及公平与人群风险，但缺乏具体医疗任务、明确的算法公平性/差异问题、受保护群体定义及实证评估，不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43186227/)；模型：qoder-cn/dfmodel。

### [Real-world genetic prevalence estimates of Factor V deficiency using large-scale genomic data](https://www.medrxiv.org/content/10.64898/2026.12.16.26370124v1)

- 标识：`p-89d044815ef24416b161`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

利用gnomAD v4.1.0与RGC百万外显子组数据，构建F5变异筛选流程（文献整理出血相关变异、排除促血栓等位基因、外显子13定制过滤、错义集基准比对），估计FV缺乏症遗传患病率约19/百万，并按血统分层揭示p.Pro1816Ser驱动的阿什肯纳兹人群差异。

限制：仅为摘要，未涉及任何算法公平性评估指标、亚组性能比较或缓解方法；血统分层属流行病学患病率差异，而非模型偏差测量。

判断：该文为罕见病遗传流行病学患病率估计研究，含生物信息学过滤流程与血统分层患病率分析，但不存在被评估的AI/ML算法、明确的算法公平性/偏差问题或公平性测量设计，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.16.26370124v1)；模型：qoder-cn/dfmodel。

### [The Personalized Patient Large Language Model (PLLM): A framework for patient-level inference-layer adaptation in clinical AI.](https://europepmc.org/article/MED/43126393)

- 标识：`p-90eb035877868262e3ff`；发表：2026-12-02；发现：2026-12-05
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

提出个性化患者大语言模型（PLLM）四层架构框架：患者知识图谱、分层记忆、联邦学习加差分隐私的每患者低秩适配器，以及含溯源追踪、临床护栏、公平性审计与医生监督的安全治理层；基于文献综述给出研究规范与评估框架，未开展实证实验。

限制：仅有摘要，属研究规范性质架构框架，无实验、数据集或量化结果；公平性仅在治理层以“equity auditing”一词列举，未定义受保护属性、亚组或公平性度量。

判断：该文为架构性研究规范，公平性仅在治理层功能中被列举一次，未提出明确的算法公平性问题、亚组属性或公平性指标，也无实证性公平评估，属偶然提及，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43126393)；模型：qoder-cn/dfmodel。

### [Agentic AI for Real-World Evidence-Driven Eligibility Optimization in Clinical Trials](https://arxiv.org/abs/2612.23428)

- 标识：`p-99327eb521fc60054ae5`；发表：2026-12-14；发现：2026-12-19
- 主题：EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

提出一个agentic AI框架，将试验方案知识、真实世界可行性与治疗效应异质性（HTE）整合用于优化阿尔茨海默病临床试验入排标准；基于Mayo Clinic纵向用药数据定义多奈哌齐与卡巴拉汀换药队列，用倾向评分匹配和Cox模型评估25周不良事件，并由HTE优化智能体识别预测获益/预测风险的可解释亚组，亚组内风险比呈显著差异。

限制：仅为摘要，未涉及任何公平性/偏倚维度；所识别的亚组由预测获益与风险定义，不含种族、性别、年龄等敏感属性或受保护群体比较；无代码或数据链接；结论为假设生成性质，需独立前瞻验证。

判断：该文为临床试验入排标准优化的agentic AI方法学工作，评估的是治疗效应异质性亚组与不良事件风险，未提出任何算法公平性、健康差异、敏感属性编码或缓解/公平性度量问题；亚组并非按人口学属性定义，也不含子群体基线比较或公平性基准，属明确的课题外工作。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.23428)；模型：qoder-cn/dfmodel。

### [Equivalence Testing of Regional Conditional Average Treatment Effects in Multi-Regional Clinical Trials](https://arxiv.org/abs/2612.14323)

- 标识：`p-9b2f9005db747249f2a9`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

针对多区域临床试验，提出比较两地区条件平均处理效应（CATE）曲线的等价性检验：以均方根差度量曲线距离，用去偏机器学习构造伪结局、对基函数回归得到经验距离估计，并给出渐近正态性与小样本自助法。模拟显示在等价边界处拒绝率接近名义水平，并可将最小显著边界作为区域可交换性敏感性分析。

限制：仅有摘要，无全文；未涉及算法公平性/偏倚机制、组间性能差异或缓解措施，也无具体疾病或临床任务细节。方法与结果均来自模拟与一个示例，缺少代码、数据与外部验证信息。

判断：该文是监管统计方法学工作，属区域间治疗效应一致性/可交换性检验，使用去偏机器学习仅为估计工具。摘要中没有任何针对AI/ML算法的公平性、偏倚、差异或缓解问题，也未定义受保护属性下的公平性度量；区域差异属泛化性/亚组异质性，按规则不足以构成医学算法公平性研究，故排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.14323)；模型：qoder-cn/dfmodel。

### [Automated assessment of outcome reporting bias and safety signals across clinical trials using a domain-adapted language model](https://arxiv.org/abs/2612.08747)

- 标识：`p-acd53c4d805934b92cd7`；发表：2026-12-05；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究开发了领域适配的推理语言模型CTLlama，基于ClinicalTrials.gov注册信息与关联文献进行持续预训练、监督微调和强化学习，用于检测临床试验结局报告偏倚与安全性信号（结局变更、严重不良事件差异预测），并与GPT-4o、Llama-3.1-8B-Instruct及XGBoost对比，报告微F1及置信区间。

限制：仅提供摘要，未涉及任何算法公平性、亚组差异、敏感属性或缓解措施的评估；人群/群体层面信息缺失，无法判断是否存在健康不平等或偏倚分析。

判断：摘要聚焦于临床试验结局报告偏倚与安全信号检测的领域适配语言模型性能对比，全文未出现算法公平性、差异、编码或缓解问题，也无定义群体或亚组分析，属于非公平性主题的临床NLP工作，故排除。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.08747)；模型：qoder-cn/dfmodel。

### [Variant-dependent fecal shedding improves wastewater informed estimation of infectious disease prevalence](https://www.medrxiv.org/content/10.64898/2026.12.04.26369711v1)

- 标识：`p-b568c0cf92a5eea93a10`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用苏格兰公开数据，将废水推算的COVID-19患病率与大规模家庭社区感染调查数据对比，基于准稳态近似实现零样本、无参数的一致性，并用不同病毒变异株排毒率差异解释两类信号的偏差，提出废水、家庭调查与基因组监测整合的流行病学估计思路。

限制：仅有摘要，未涉及任何算法公平性、亚组差异或缓解措施评估；文中“bias”指临床病例的病例发现/确认偏差，而非算法公平性意义上的群体偏差。

判断：该文属于废水流行病学患病率估计方法，摘要中不存在算法公平性问题：无受保护属性分组、无公平性指标或缓解方法评估，仅讨论临床病例因检测可及性和症状选择导致的确认偏差。与医学算法公平性范围无关，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.04.26369711v1)；模型：qoder-cn/dfmodel。

### [Using fragmented data to characterize community healthcare utilization](https://www.medrxiv.org/content/10.64898/2026.07.13.26357976v2)

- 标识：`p-bedc8ab034bac92e5fcd`；发表：2026-12-10；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文提出一个描述性分析框架，将多源碎片化数据视为目标人群理想观测的不完美实现，系统处理选择偏倚、缺失与测量误差，并以布鲁克林45-75岁成人结直肠癌筛查未依从率（加权后43.7%，未加权41.1%）为例说明。

限制：仅有摘要；属统计学推断框架，未涉及AI/ML模型评估，也未定义公平性指标或进行亚组公平性测量，年龄/性别/保险分层仅用于事后加权校正。

判断：摘要虽提及识别不公平现象为动机，但全文核心是多源碎片化数据的人群利用率估计方法与加权校正，无算法被评估、无明确的公平性/偏倚机制或亚组公平性实证测量，不符合五项证据标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.07.13.26357976v2)；模型：qoder-cn/dfmodel。

### [Biological foundation model variant-effect predictions add to genetic support for drug targets](https://www.medrxiv.org/content/10.64898/2026.12.17.26370801v1)

- 标识：`p-c0a65b4db1906dcf90a1`；发表：2026-12-18；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究扩展基因基础检验和孟德尔随机化框架，整合生物基础模型对基因组变异的效应预测，用于识别药物靶点；在UK Biobank的19个多基因性状中分析组织特异性关联、MR关联及药物靶点富集，并评估临床试验成功率。

限制：仅基于摘要；未涉及算法公平性、健康差异、亚组表现或公平性缓解评估，也未报告任何人群分组分析。

判断：研究主题为生物基础模型辅助药物靶点发现和遗传学因果推断，虽涉及算法与临床相关性状评估，但没有算法公平性、偏差、亚组差异或缓解措施问题，不符合本综述范围。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.17.26370801v1)；模型：qoder-cn/dfmodel。

### [Large language models in healthcare: a systematic evaluation on medical Q/A datasets.](https://pubmed.ncbi.nlm.nih.gov/41281608/)

- 标识：`p-d114297b9a30e75e514d`；发表：2025-11-21；发现：2026-12-05
- 主题：Clinical NLP and Foundation Models
- 状态：机器建议排除，待抽查

该研究在PubMedQA、MedQA、MedMCQA等医学问答数据集上系统评测GPT-4、Med-PaLM-2、OpenBioLLM、BioMistral等大语言模型的答题准确率，分析模型规模与领域微调的影响，并讨论可解释性、数据安全、偏见缓解与幻觉等挑战。

限制：摘要仅报告准确率与通用性挑战，未给出任何按人群/属性分组的公平性指标、亚组发现方案或公平性干预实证；偏倚仅在结尾作为泛化挑战被提及。

判断：医学问答准确率基准评测，未提出或测量算法公平性问题；仅以“bias mitigation”作一般性列举，属偶然提及，缺少分组、公平性指标或缓解评估。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41281608/)；模型：qoder-cn/dfmodel。

### [Designing Against Disparities: Equity Considerations for Pediatric Hospital at Home.](https://pubmed.ncbi.nlm.nih.gov/43181373/)

- 标识：`p-dc7b1afc70ba86491395`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为儿科居家医院（Pediatric Hospital at Home）的健康公平圆桌评论，以肺炎合并哮喘急性发作患儿为例，指出照护者工作限制、语言与数字可及性、住房与家庭状况、信任与隐私等因素会影响家庭参与。文章提出以公平为导向的实施框架与共创原则，并列举标准化准入流程、照护者支持、无障碍技术与语言服务、公平导向评价等设计机会。

限制：仅为观点/评论性文章，无AI/ML算法、无子群绩效测量或实证评估；所讨论的公平性针对医疗服务模式设计，而非医学算法，摘要亦未涉及任何模型、数据集或代码。

判断：属于医疗照护模式设计视角的公平评论，非算法公平研究：未涉及任何AI/ML或算法评估（无模型、无指标、无缓解方法比较），亦无实证测量评价，仅泛泛提出公平设计原则，故不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43181373/)；模型：qoder-cn/dfmodel。

### [Agentic artificial intelligence in clinical and translational research: A human-governed framework for workflow orchestration, validation and traceability.](https://europepmc.org/article/MED/43179543)

- 标识：`p-f7226da30bfcf6c21a00`；发表：2026-12-12；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

文章提出一个概念性框架，用于在骨科等临床与转化研究工作流中为AI智能体划定有限权限：区分固定操作任务与自适应选择已批准工具，规定协议级许可与个案例外的分离，要求保留审计记录与人工修订，并提出回顾性对比、前瞻性静默评估和小规模试点等评价路径。

限制：仅为概念框架（Level V），未实施任何实证或测量评估；全文摘要中公平性仅作为评价结局之一的“equity”被一笔带过，无亚组定义、无偏倚测量或缓解方法。

判断：该文是研究工作流编排与治理的概念框架，仅在结局指标列表中顺带提到“equity”，没有明确的算法公平性/差异性/编码问题、没有定义受保护群体或亚组发现协议，也没有已实施的实证评估，属于附带提及公平性的治理类文章，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43179543)；模型：qoder-cn/dfmodel。

### [seropredictor: an open-source tool for the joint estimation of antibody kinetics and time-since-infection from serological data](https://www.medrxiv.org/content/10.64898/2026.12.07.26369621v1)

- 标识：`p-0edad1f5169129f35893`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文发布开源R包seropredictor，基于Stan实现分层贝叶斯框架与机制性双相衰减模型，联合估计抗体动力学与感染后时间（TSI），并在恶性疟原虫与伤寒沙门菌血清样本及模拟数据上验证了TSI恢复的可靠性，同时讨论采样时序、采样间隔与先验选择等估计偏差来源。

限制：仅为摘要级信息；文中所称“偏差”指统计估计偏差（采样时间、先验等），并非算法公平性或群体差异；未报告任何受保护属性、亚组分析或公平性度量。

判断：该工作为抗体动力学与感染时间的贝叶斯统计工具开发与方法验证，属于临床免疫学建模；其“bias”指估计偏差来源，不构成算法公平性问题，也无亚组/敏感属性或差异评估，故不属于医学算法公平性范畴。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.07.26369621v1)；模型：qoder-cn/dfmodel。

### [Genetic diversity of Multiple Sclerosis patients in the French national OFSEP-HD cohort](https://www.medrxiv.org/content/10.1101/2025.04.28.25326562v5)

- 标识：`p-0facbe9c21ef7b8aebfd`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

分析法国OFSEP-HD多发性硬化队列的遗传多样性，描述七个遗传祖先簇、祖源混合、HLA单倍型、多基因风险评分的纬度梯度，并生成符合GDPR的合成数据集。

限制：仅摘要；未见AI/算法公平性评估、亚组性能差异或缓解方法；遗传祖源与自我报告不一致不构成算法公平性证据。

判断：该研究为多发性硬化遗传队列描述，虽涉及祖源聚类、自我报告差异及校正中心和祖源偏倚，但未提出或评估算法公平性问题、亚组性能差异或公平性缓解方法，故不属于医学算法公平性研究。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.1101/2025.04.28.25326562v5)；模型：qoder-cn/dfmodel。

### [Association of an AI-Assisted Previsit Platform with Outpatient Workflow Efficiency and Patient Experience in a Retrospective Cohort Study.](https://europepmc.org/article/MED/43173735)

- 标识：`p-16890eb2aab853c92cfe`；发表：2026-12-04；发现：2026-12-12
- 主题：EHR, Physiological Signals and Healthcare
- 状态：机器建议排除，待抽查

该回顾性队列研究评估AI辅助预就诊平台与泌尿外科初诊时长及患者满意度的关联：平台使用者初诊时间较历史对照更短（校正均值比0.745），满意度更高，但作者强调不能确立AI特异性因果效应。

限制：仅摘要；研究未涉及任何算法公平性、亚组差异或偏倚分析，仅有总体时长与满意度的观察性关联。

判断：研究聚焦工作流效率与患者体验，摘要未提及公平性、健康差异、亚组或敏感属性分析，也未评估AI算法的公平性，不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43173735)；模型：qoder-cn/dfmodel。

### [The Diagnostic Accuracy of a Deep Learning Lung Auscultation Model for Tuberculosis Screening](https://www.medrxiv.org/content/10.64898/2026.12.02.26369522v1)

- 标识：`p-1a106959bf00f1472fba`；发表：2026-12-05；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking
- 状态：待核验

在菲律宾、越南、乌干达和南非四个高负担国家招募疑似结核成年人，用数字听诊器采集20个胸部位置肺音，训练半监督自编码器及基于HeAR嵌入的深度学习分类模型，并在留出测试集评估结核筛查诊断准确性，同时按HIV感染与糖尿病亚组报告敏感度与特异度。

限制：摘要仅报告内部留出测试集结果与极小的HIV/糖尿病亚组准确度，未描述性别、年龄、种族或地区等公平性属性分析，也未给出置信区间外的差异检验或偏见机制讨论；亚组样本量小导致估计不稳定。

判断：属结核肺音深度学习筛查的原创诊断准确性评估，并报告了HIV与糖尿病亚组敏感度/特异度，具备分组比较的雏形；但摘要未明确提出算法公平性、偏见或差异测量问题，亚组为临床合并症而非典型敏感属性，是否构成公平性审计需全文确认。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.02.26369522v1)；模型：qoder-cn/dfmodel。

### [Cultural engagement and hospital-treated cardiovascular diseases: A 20-year prospective cohort analysis of the English Longitudinal Study of Ageing](https://www.medrxiv.org/content/10.64898/2026.12.10.26370058v1)

- 标识：`p-1f1dec3e343983417026`；发表：2026-12-11；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

基于ELSA的前瞻性队列研究，分析文化参与与心血管疾病发病及心血管死亡风险的关系，采用Cox回归并做阴性对照及多种敏感性分析；未涉及算法或算法公平性。

限制：仅提供摘要；无AI/ML模型评估、无算法公平性定义或亚组公平性测量，也未报告相关算法干预。

判断：研究为文化参与与心血管结局的流行病学队列分析，虽涉及临床疾病结局，但不评估任何算法，也未提出或检验算法公平性、偏倚或缓解措施，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.10.26370058v1)；模型：qoder-cn/dfmodel。

### [Toward a national framework for AI literacy in healthcare: multi-stakeholder insights, maturity-model gaps, and a proposed readiness survey.](https://europepmc.org/article/MED/43138643)

- 标识：`p-22bcd847649bcc7af3a7`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

一篇关于美国医疗AI素养国家路线图的观点文章，基于多阶段共识研讨与文献回顾，提出角色化能力框架与配套基线调查，并提到现有成熟度模型在能力定义与实施指导上的不足。

限制：仅为观点/共识性文章，未涉及具体疾病或临床任务，未提出算法公平性评估指标、亚组分析或实证测量；公平与健康公平仅作为一般性关切被提及。

判断：该文属AI素养与治理路线图类观点文章，未针对特定医学疾病或临床任务，也无实质性的算法公平性分析（无亚组指标、偏倚机制或缓解方法比较），仅是泛泛提及健康公平，按规则不纳入。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43138643)；模型：qoder-cn/dfmodel。

### [&lt;span data-teams="true"&gt;Sequencing Depth Flips Apparent Genetic and Therapy Interactions, and Analytic Inversion Rescues Legacy Single-Cell Data](https://europepmc.org/article/PPR/PPR1391563)

- 标识：`p-2f25a2f1f2e67dd5d503`；发表：2026-12-11；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该文分析单细胞CRISPR筛选与纵向肿瘤活检中，log1p标准化计数会因测序深度和UMI噪声导致表观遗传交互作用符号发生非单调翻转；提出计数尺度负二项回归(ULP-ID)与解析反演算子(F-1)，可从已发表的log1p均值和测序深度恢复计数速率，纠正嵌套偏倚并降低扰动预测误差。

限制：摘要仅涉及测序深度和统计建模造成的偏倚，未涉及任何敏感属性分组、公平性测量、差异评估或缓解方法，缺乏算法公平性问题的证据。

判断：该文研究的是单细胞CRISPR筛选与肿瘤组学中的测序深度统计偏倚及计数尺度建模，属于生物信息学测量方法学，未提出、评估或测量任何算法公平性、群体差异或敏感属性相关的公平性问题，与医疗算法公平性主题不相关。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1391563)；模型：qoder-cn/dfmodel。

### [Value Proposition of AI for Social Care Integration in Health Care and Human Services: Qualitative Insights From Social Care Providers in the Safety Net in Michigan, USA.](https://europepmc.org/article/MED/43202361)

- 标识：`p-325792b2787372d3f418`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究通过半结构化访谈19名密歇根州安全网医疗与人类服务机构的社工与社区卫生工作者，并借助基于ChatGPT-4o的模拟社会风险筛查聊天机器人收集反馈，探讨AI聊天机器人用于社会风险筛查的价值主张；结果显示提供者认为其价值有限，更看重减少文书负担与提升转诊准确性的AI应用。

限制：摘要为纯定性访谈研究，仅19名提供者、单一地区样本，缺乏患者或服务对象视角；未涉及任何算法公平性、亚组差异或偏差测量，仅结尾笼统提及公平导向的照护。

判断：这是关于社会照护整合中AI聊天机器人可接受性与价值主张的定性访谈研究，不包含明确的算法公平性、差异、编码、缓解或公平性测量问题，也无群体定义、亚组比较或偏差实证评估；结尾的公平导向照护仅为泛化建议，属偶发提及，故排除。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43202361)；模型：qoder-cn/dfmodel。

### [Growing Old in Latent Space: Auditing Condition-Specific Reliance on Age in Emergency Triage with VAE-LLM Counterfactuals](https://arxiv.org/abs/2612.16769)

- 标识：`p-356d0a6231fa59601765`；发表：2026-12-10；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement
- 状态：建议纳入，待审核

该研究将配对反事实审计方法适配到年龄维度，用Transformer-VAE为MIMIC-IV中急诊分诊患者生成年龄+40岁的反事实对照，并保持病历文本仅年龄字段变化；微调的分诊 acuity 模型在自杀意念与精神病性激越两类条件下对年长对照者出现分诊不足，消融显示年龄标签提高紧急度，而年龄典型生命体征（主要是心率）降低紧急度。

限制：仅有摘要：未说明各条件亚组样本量、VAE生成反事实的保真度或效度验证、MIMIC-IV具体队列构建细节，也未报告置信区间或统计检验；结论限于急诊分诊场景与所构建的合成对照。

判断：摘要明确给出急诊分诊这一临床任务、被审计的微调acuity模型、基于年龄的反事实公平性审计问题、按条件分组的18-40岁与+40岁配对组，以及实际完成的实测评估（四条件中两条件出现分诊不足并做消融），五项标准均有直接文本证据，属原创方法学/审计贡献。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.16769)；模型：qoder-cn/dfmodel。

### [Concurrent agreement between a smartphone-based and a wearable sensor system for postural sway analysis in the assessment of individuals with acute vertigo](https://www.medrxiv.org/content/10.64898/2026.12.15.26370394v1)

- 标识：`p-42575ae9ec642316a935`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Beyond Visual Assessment: Cone Beam Computed Tomography Radiomics Reveals Condylar Alterations in Type 2 Diabetes Mellitus.](https://europepmc.org/article/MED/43161583)

- 标识：`p-47203595a1fb2eec2b7d`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该回顾性横断面研究从99名受试者（50例2型糖尿病，49例对照）的181个下颌髁突CBCT图像中提取107个放射组学特征，采用嵌套交叉验证、Elastic Net特征选择与GEE模型，发现10个稳定纹理特征与T2DM相关，但区分度与仅用年龄和性别的模型相当（AUC约0.77）。

限制：仅摘要层面信息；样本量小、单中心回顾性设计；未涉及任何算法公平性、亚组差异或偏倚机制分析，年龄与性别仅作为混杂因素校正而非公平性属性。

判断：论文为放射组学诊断建模研究，仅将年龄、性别、侧别作为混杂因素进行统计调整（GEE、重叠加权），未提出算法公平性、差异、编码或缓解问题，也无亚组性能比较或发现协议，不符合公平性纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43161583)；模型：qoder-cn/dfmodel。

### [Estrogen receptor as an accessible prognostic marker for endometrial carcinoma in resource-limited settings: a Chinese multicenter study within the ESGO/ESTRO/ESP risk stratification.](https://europepmc.org/article/MED/43208969)

- 标识：`p-4fc746b664c063db0f57`；发表：2026-12-07；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Artificial intelligence-assisted pharmacoepidemiology in pregnancy: a privacy-preserving workflow for bias control in a national primary-care database](https://europepmc.org/article/PPR/PPR1385030)

- 标识：`p-5cad673395593a7e65c7`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

ADVANCE项目在意大利THIN初级保健妊娠队列中，由研究者提出问题与分析计划，AI编码代理在本地编写并修订代码，以Python与Stata双实现一致性校验，经五版共同设计修正选择偏倚、永生时间偏倚等11处缺陷，完成14条研究问题。

限制：摘要仅呈现工作流与偏倚控制结果，未涉及算法公平性、亚组差异或敏感属性分层指标；'bias'指流行病学偏倚而非算法公平性，且无全文数据可核实。

判断：摘要中的“bias control”明确指永生时间偏倚、适应证混杂等流行病学偏倚，目标是隐私保护与可复现代码工作流，全文未提出算法公平性/差异/编码或缓解问题，也未定义任何敏感属性或亚组，缺少公平性判据。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1385030)；模型：qoder-cn/dfmodel。

### [Chest X-Ray Counterfactual Generation via Linear Editing and Inversion of Foundation Model Embeddings](https://arxiv.org/abs/2612.20607)

- 标识：`p-5d5a321520799497f1ba`；发表：2026-12-13；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Bridging the Gap Between Evidence-Informed and Practice-Informed Knowledge: A Qualitative Study of Information Sources for Navigating Clinical Uncertainty in Trauma Care](https://www.medrxiv.org/content/10.64898/2026.12.03.26369577v1)

- 标识：`p-6741bb81a0ae79bc6b14`；发表：2026-12-05；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

一项质性焦点小组研究，探讨创伤与急诊外科医生如何结合证据知情知识与实践知情知识应对临床不确定性，并提及人工智能可用于检索和总结信息，但参与者对准确性、偏倚、信任及临床责任存在顾虑。

限制：摘要仅报告质性访谈结果，未针对任何医疗人工智能或算法开展公平性评估、分组比较、偏倚测量或缓解措施；“偏倚”只是参与者对人工智能可接受性的泛泛担忧。

判断：研究聚焦创伤临床决策中的信息来源整合，未评估具体算法，也未提出或实施算法公平性、差异、缓解或测量分析，属于偶然提及偏倚，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.03.26369577v1)；模型：qoder-cn/dfmodel。

### [Genome Sequencing and Functional Validation Resolve Detection and Interpretation Gaps in Undiagnosed Ectodermal Dysplasia](https://www.medrxiv.org/content/10.64898/2026.12.10.26370074v1)

- 标识：`p-6977c1d8b858f0d3c60e`；发表：2026-12-11；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究对48个未确诊外胚层发育不良家系进行外显子组、短/长读长基因组测序并结合功能验证，诊断率提升至67%，并指出标准检测易漏检的变异类型。

限制：摘要仅报告诊断产出与变异类型，未涉及任何算法公平性、亚组差异或偏差评估；为非算法类遗传诊断研究。

判断：全文主题为基因组测序与功能验证提高外胚层发育不良诊断率，无AI/ML算法评估，也无公平性/差异/缓解或分组评估问题，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.10.26370074v1)；模型：qoder-cn/dfmodel。

### [Relationship of Colchicine Treatment, C-Reactive Protein, and Recurrence After Stroke: A Secondary Analysis of the CONVINCE Randomized Trial.](https://pubmed.ncbi.nlm.nih.gov/43138537/)

- 标识：`p-6d3fa36044a9958f375c`；发表：2026-12-04；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为CONVINCE随机试验的预设观察性二次分析，评估卒中/TIA患者使用秋水仙碱后28天CRP水平与主要不良心脑血管事件复发的关系，按CRP高低分组比较事件率并行多因素Cox回归。

限制：仅摘要提供信息；未涉及任何AI/ML算法或算法公平性评估，分组依据为炎症标志物CRP而非受保护人群属性；存在残余混杂，需进一步试验验证。

判断：研究主题为秋水仙碱抗炎治疗与卒中复发的关系，属临床试验二次分析，摘要中未出现任何算法、模型或公平性/偏倚/差异分析内容，与医学算法公平性研究范围无关。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43138537/)；模型：qoder-cn/dfmodel。

### [Design and validation of a responsible artificial intelligence-based system for the referral of diabetic retinopathy patients.](https://pubmed.ncbi.nlm.nih.gov/41399713/)

- 标识：`p-763e596269be25e1780a`；发表：2025-12-14；发现：2026-12-05
- 主题：Fairness Evaluation and Benchmarking
- 状态：待核验

提出 RAIS-DR 负责任糖网筛查系统，含预处理、质量评估与三类 DR 分类卷积模型，并在 1046 例本地数据上与 EyeArt 比较；报告可转诊 DR 与全因可转诊的 F1、准确率、特异度提升，并按人口学子组用 DI、EOD 衡量公平性，发现激光治疗史相关的假阳性。

限制：仅为摘要级证据；未说明人口学子组的具体敏感属性或分组定义，公平性指标缺乏置信区间与样本量信息；多模块系统的各组件贡献及公平性机制未区分，代码与外部验证数据可得性未报告。

判断：摘要明确为 DR 筛查 AI 系统，报告了与 EyeArt 的实证比较及 DI/EOD 子组公平性评估，但仅称“demographic subgroups”，未界定具体敏感属性或分组，按标准暂缓而非直接纳入。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/41399713/)；模型：qoder-cn/dfmodel。

### [Testing Human Oversight of Clinical AI Through Empirical Oversight Verification.](https://pubmed.ncbi.nlm.nih.gov/43159713/)

- 标识：`p-80ac7d7f23115f1b6867`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该文为观点文章，提出经验性监督验证（EOV）框架，主张只有监督安排满足针对特定临床任务及下游行动的预设证据要求时，才可在部署授权中给予风险缓解信用，并给出六项功能、控制包络与证据层级建议，属尚未验证的治理提案。

限制：仅为摘要级观点文章，未开展实证或测量评估，无具体疾病或临床任务；公平与不公平仅在结尾一句被顺带提及。

判断：该文聚焦临床AI的人类监督与部署授权治理，未针对特定医疗任务提出算法公平性问题，缺少明确群体或属性定义以及公平性测量或缓解评估；公平仅作为附带表述出现，属于偶然提及。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43159713/)；模型：qoder-cn/dfmodel。

### [The prevalence and determinants of silicosis among current and ex-gemstone miners in Mererani, northern Tanzania: a cross-sectional study](https://www.medrxiv.org/content/10.64898/2026.12.08.26369506v1)

- 标识：`p-818558c291f278687499`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该横断面研究调查坦桑尼亚Mererani地区1121名现任矿工、93名前矿工及127名社区居民（含77名尾矿淘洗者）的矽肺患病率与暴露反应关系，采用逆概率加权校正选择偏倚，发现现任矿工患病率13.4%、前矿工36.0%、尾矿淘洗者8.0%。

限制：仅为摘要，未提供全文方法、样本代表性与因果推断细节；属观察性流行病学调查，无算法或模型评估。

判断：该文为矽肺流行病学患病率与暴露反应研究，使用逆概率加权和logistic回归，未涉及任何AI/ML算法、算法公平性、亚组性能差异或偏见缓解问题，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.08.26369506v1)；模型：qoder-cn/dfmodel。

### [Causal relationships between weather variables can hinder model-based inference of their effects on disease transmission.](https://www.medrxiv.org/content/10.64898/2026.12.14.26370434v1)

- 标识：`p-942d574600538733bf8d`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Cardiac Medication Exposure and Long-Term Outcomes in Patients with Fontan Circulation: Insights from the Pediatric Heart Network Fontan Cohort](https://www.medrxiv.org/content/10.64898/2026.12.10.26370187v1)

- 标识：`p-99b53383b9a926fecaba`；发表：2026-12-13；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Can an LLM Write a Medical Classifier's Weights? A Controlled Test of Weight-Space Programming on Pediatric Chest X-rays](https://arxiv.org/abs/2612.08165)

- 标识：`p-9e6db72bc8450e5568cd`；发表：2026-12-03；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

在儿童胸片肺炎检测中，测试LLM直接写出小型CNN全部权重（五种信息条件、多次重复），与随机搜索、梯度训练及固定边缘滤波器库比较；LLM权重法AUROC约0.85，优于同数据梯度训练但不及全量训练和边缘滤波器库，属可行性与可复现性评估。

限制：仅摘要；无算法公平性或亚组分析证据，文中"fair baselines"为泛称对比基线；未报告代码或数据链接。

判断：论文评估LLM直接生成CNN权重用于儿童胸片肺炎检测，并与基线比较AUROC；未提出算法公平性、亚组差异或缓解措施问题，"fair baselines"仅指常规对比基线，不符合医学算法公平性范围。

证据层级：abstract；[来源](https://arxiv.org/abs/2612.08165)；模型：qoder-cn/dfmodel。

### [Artificial Intelligence in the Operating Room: The Potential of Artificial Intelligence in Redefining Surgical Training and Boosting Intraoperative Performance: Proceedings of a Multidisciplinary Expert Panel at the 2026 Academic Surgical Congress.](https://europepmc.org/article/MED/43166448)

- 标识：`p-9fecfa93db01261e6175`；发表：2026-12-10；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

2026年学术外科大会多学科专家小组综述手术AI在治理、术中计算机视觉、可穿戴传感培训、模拟数据、围术期数据及手术室安全六个领域的现状，强调多样化数据集、治理与公平数据共享，但无具体算法公平性评估。

限制：仅有摘要，属会议专家小组评论；未提供具体算法、亚组分析、公平性指标或实证结果，公平性讨论为一般性治理建议。

判断：专家小组会议纪要/评论，泛泛讨论手术AI治理、数据共享与公平标准，未针对具体疾病或任务给出算法公平性评估、亚组指标或缓解方法，公平仅为附带提及。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43166448)；模型：qoder-cn/dfmodel。

### [Baseline Prognosis and Treatment Benefit From First-Line Immunotherapy Strategies: Target Trial Emulations Across Advanced Solid Tumors](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1)

- 标识：`p-aa1497b8fb9028ca713e`；发表：2026-11-23；发现：2026-11-28
- 主题：待分类
- 状态：机器建议排除，待抽查

利用Flatiron电子病历数据对12,656例晚期实体瘤一线免疫治疗进行目标试验模拟，用机器学习模型预测6个月生存以刻画基线预后，并用重叠加权伪观测回归检验2年RMST获益是否随预测生存变化；发现HNSCC和尿路上皮癌中低预后患者化疗联合方案获益更大。

限制：仅摘要可用，未提供亚组公平性指标、敏感属性分层或任何算法公平性评估；分析聚焦预后风险分层的疗效异质性，而非人群间差异。

判断：文章评估的是按预测生存分层的一线免疫治疗获益异质性，未涉及种族、性别等敏感属性的算法公平性、偏倚或缓解问题；预后亚组不等同于公平性分组，属算法公平性审稿范围外。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1)；模型：qoder-cn/dfmodel。

### [AI scribes in primary care: a multi-country, mixed-methods deliberative workshop study.](https://europepmc.org/article/MED/43181144)

- 标识：`p-b46cf7fcafdba1284a9c`；发表：2026-12-13；发现：2026-12-19
- 主题：EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Brain Cell-Type-Specific X-Chromosome Gene Regulation Reveals Sex-Biased Candidate Genes in Neurodegeneration](https://www.medrxiv.org/content/10.64898/2026.11.18.26368437v1)

- 标识：`p-b9928ec714c8efb1b9d2`；发表：2026-11-20；发现：2026-11-28
- 主题：Bias Mechanisms and Measurement
- 状态：机器建议排除，待抽查

该研究在423名老年人七种脑细胞类型中绘制X染色体表达数量性状位点，识别性别差异调控基因及女性偏倚表达基因，并整合X染色体全基因组关联分析，优先锁定阿尔茨海默病、帕金森病和多系统萎缩的候选基因。

限制：仅提供摘要；未涉及任何AI/算法模型或算法公平性评估，无组别公平性指标、偏见机制或缓解方法。

判断：属于X染色体基因调控与神经退行性疾病的遗传学研究，对性别的讨论是生物学性别差异而非算法公平性；摘要未提及AI/ML模型、公平性度量或缓解方法，不符合纳入标准。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.11.18.26368437v1)；模型：qoder-cn/dfmodel。

### [Where Does the Alignment Lie? What Language Models and Reading Brains Actually Share](https://arxiv.org/abs/2612.28320)

- 标识：`p-c645c9f793e55fea188f`；发表：2026-12-17；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement、Clinical NLP and Foundation Models、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Association Between Early In-Patient Laxative Use and Poststroke Mortality: A Real-World Nationwide Cohort Study From Taiwan.](https://europepmc.org/article/MED/43131460)

- 标识：`p-d23c407f6e517d3d6e3f`；发表：2026-12-03；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究利用台湾全民健保数据库回顾性分析急性缺血性卒中患者入院2天内启动泻药与短期死亡率的关联，采用IPW-ATT和双稳健Cox模型，并按性别、年龄、城乡等亚组分析异质性。

限制：仅提供摘要；研究为观察性队列，未涉及AI/ML算法或算法公平性评估；亚组差异仅为治疗效应异质性，并非公平性/偏倚测量。

判断：属于临床流行病学因果关联研究，无AI/ML或算法被评估，也无算法公平性、偏倚机制、公平指标或缓解方法；不满足算法公平性纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/MED/43131460)；模型：qoder-cn/dfmodel。

### [Reported gastrointestinal medication use and incident depressive symptoms among middle-aged and older adults: a multicohort prospective study](https://www.medrxiv.org/content/10.64898/2026.10.26.26366451v2)

- 标识：`p-d948afd406d238ce9d60`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究基于CHARLS、HRS与SHARE三个前瞻性老龄队列，分析50岁以上人群基线与两波次胃肠道药物使用模式与新发抑郁症状的关联，采用Cox模型与随机效应元分析，并设置阴阳性对照药物及竞争风险模型。

限制：摘要仅涉及药物流行病学观察性关联分析，未涉及任何AI/ML算法、算法公平性、亚组公平性度量或偏倚缓解方法，亦无影像或临床预测模型评估。

判断：主题为胃肠道用药与新发抑郁症状的队列关联研究，不包含算法被评估、算法公平性/差异/编码/缓解或公平性测量问题，五项准入标准均无证据，属明显离题。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.10.26.26366451v2)；模型：qoder-cn/dfmodel。

### [Humanistic assessment in the age of artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/43146814/)

- 标识：`p-d9a0b7287af8e3728f6d`；发表：2026-12-07；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

本文为评论文章，主张将AI纳入医学教育评估时应以人本主义教育哲学为指导，采用项目式评估，并强调有意义的教师监督、机构审查、分阶段实施与持续监测，关注受训者自主性与患者福祉。

限制：摘要未涉及任何算法公平性、群体差异、偏差测量或缓解方案；无具体临床任务、无敏感属性分组，也无实证评估数据。

判断：该文属医学教育评估领域的评论/观点文章，讨论AI辅助评估中的监督、透明度与人文价值，未提出针对特定医学任务的算法公平性或差异分析，缺乏分组定义与实证测量，故不符合纳入标准。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/43146814/)；模型：qoder-cn/dfmodel。

### [Prioritizing Implementation Strategies to Improve TB Demand, Access, and Care-seeking in High-Burden Settings: A Multi-Phase Approach Combining AI-Simulated Consultation with Global Stakeholder Engagement](https://europepmc.org/article/PPR/PPR1389090)

- 标识：`p-dccff7aff155e42e6de7`；发表：2026-12-08；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究采用四阶段利益相关方参与流程（含AI模拟的10个结核病利益相关方角色、社区咨询委员会、印度与肯尼亚区域研讨会及全球政策利益相关方），从84项候选策略中筛选并 refined 出12项结核病实施策略（含DASH-4-TB），以改善高负担地区的结核病服务需求、可及性与就医行为。

限制：摘要未涉及任何算法公平性评估：APEASE中的“Equity”仅是策略筛选标准之一，未给出按人群分组的绩效或差异测量、偏差机制或缓解方法；AI模拟角色本身也未被作为受评估算法进行公平性检验。

判断：该文属于实施科学中的利益相关方优先级排序研究，主题为结核病服务需求与就医行为的策略选择。虽提及APEASE标准中的“Equity”及使用AI模拟角色，但无算法公平性/差异/缓解研究问题，也无分组指标、亚组发现协议或实证公平性测量，因此不符合纳入标准。

证据层级：abstract；[来源](https://europepmc.org/article/PPR/PPR1389090)；模型：qoder-cn/dfmodel。

### [Endpoint hierarchy in cell- and gene-based regenerative therapies for knee osteoarthritis: a translational analysis of the DMOAD portfolio](https://europepmc.org/article/PPR/PPR1392188)

- 标识：`p-dea44fc65aa16bf7f301`；发表：2026-12-14；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Epicardial Adipose Tissue and Long-Term Outcomes in CMR-Confirmed MINOCA.](https://pubmed.ncbi.nlm.nih.gov/42663365/)

- 标识：`p-eb2c7ed3686c56eea33b`；发表：2026-08-28；发现：2026-12-05
- 主题：待分类
- 状态：机器建议排除，待抽查

单中心回顾性研究，纳入117例CMR确诊MINOCA患者，评估心外膜脂肪组织体积指数（EATVi）对长期MACE的预测价值，多变量Firth回归显示EATVi升高与MACE风险增加相关，C指数由0.728升至0.751。

限制：仅为摘要，单中心小样本回顾性设计，缺乏外部验证；摘要未涉及任何算法公平性、亚组差异或偏倚分析内容。

判断：研究为影像衍生指标（EATVi）的预后预测评估，属临床预测建模，未涉及算法公平性、群体差异、偏倚机制或缓解措施等任何公平性问题，五个标准均无证据支持，故排除。

证据层级：abstract；[来源](https://pubmed.ncbi.nlm.nih.gov/42663365/)；模型：qoder-cn/dfmodel。

### [Primary and community care service use and hospitalisation among people with dementia in England and Wales in the last three months of life: a mixed-methods secondary analysis](https://www.medrxiv.org/content/10.64898/2026.12.15.26370438v1)

- 标识：`p-f09c171832102cbf3f26`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Disparities in Oropharyngeal Squamous Cell Carcinoma Incidence and Mortality Trends by Sex and Appalachian Status](https://www.medrxiv.org/content/10.64898/2026.12.16.26370682v1)

- 标识：`p-f67e8fa3404ab00165cc`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [X chromosome-wide association studies of autoimmune diseases highlight immune pathways and a potential role for X inactivation escape](https://www.medrxiv.org/content/10.64898/2026.12.09.26370040v1)

- 标识：`p-fbdc04449053a2ad7de6`；发表：2026-12-10；发现：2026-12-12
- 主题：待分类
- 状态：机器建议排除，待抽查

该研究对13种自身免疫病在FinnGen与UK Biobank共919,562人中开展X染色体全关联分析，识别12个位点及多变量分析新增位点，发现10个位于X失活逃逸基因附近，并提出PRKX位点可能与女性偏向的自身免疫风险相关。

限制：仅为摘要；为遗传关联研究，未涉及任何AI/算法模型、算法公平性定义、亚组公平性评估或缓解方法，性别差异属遗传机制而非算法偏差。

判断：文献为自身免疫病X染色体GWAS，研究遗传关联与X失活逃逸机制，未评估任何AI/ML算法，也未提出算法公平性、偏差测量或缓解问题，属非算法公平性主题，故排除。

证据层级：abstract；[来源](https://www.medrxiv.org/content/10.64898/2026.12.09.26370040v1)；模型：qoder-cn/dfmodel。

### [TACO: Leveraging Trans-Ancestry Gene Co-Regulation for Transcriptome-Wide Association Studies](https://www.medrxiv.org/content/10.64898/2026.12.14.26370481v1)

- 标识：`p-0fc1469952654bb46523`；发表：2026-12-16；发现：2026-12-19
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Early Antibiotic Exposure in Necrotizing Pancreatitis Is Associated With Higher Mortality and Complication Rates.](https://europepmc.org/article/MED/43163999)

- 标识：`p-16d431d00ad64f002c34`；发表：2026-12-08；发现：2026-12-12
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [MRI-based dental maturity in newborns reflects prenatal exposures and predicts timing of primary tooth eruption.](https://pubmed.ncbi.nlm.nih.gov/43153520/)

- 标识：`p-1bc548328902f33c5221`；发表：2026-12-08；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [AI governance for West African health systems in transition.](https://pubmed.ncbi.nlm.nih.gov/43187652/)

- 标识：`p-256825a9868fe520e82a`；发表：2026-12-14；发现：2026-12-19
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Subthalamic Deep Brain Stimulation Modulates Disparity-Driven but not Blur-Driven Vergence in Parkinsons Disease](https://www.medrxiv.org/content/10.64898/2026.12.10.26370184v1)

- 标识：`p-3fabd793c0818b4df6fd`；发表：2026-12-13；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Renal function adjusted pTau217 improves diagnostic performance and cost-efficiency for detection of amyloid pathology](https://www.medrxiv.org/content/10.64898/2026.12.15.26370568v1)

- 标识：`p-72cfb9f450fa269dd043`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Endovascular Thrombectomy vs Standard Medical Management for Acute Posterior Cerebral Artery Occlusion Stroke: A Multicenter Registry.](https://europepmc.org/article/MED/43191935)

- 标识：`p-d6f1b2f9fb7174237bc3`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Analytical And Workflow Performance Of The Beckman Coulter Dxi 9000 With Lumi-Phos Pro: A 36-Assay Paired Comparison With The Dxi 800](https://www.medrxiv.org/content/10.64898/2026.12.17.26370721v1)

- 标识：`p-f5f27bb014539dd71a16`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Artificial Intelligence in Cancer and Infectious Diseases Therapeutics: Current State-of-the-Art, Challenges, and Perspectives.](https://europepmc.org/article/MED/43208129)

- 标识：`p-056cb592f7d4542ff473`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Machine Learning to Assess Stimulant Therapy Risk for Stimulant Use Disorder.](https://europepmc.org/article/MED/43186166)

- 标识：`p-a604b406485c915ee207`；发表：2026-12-14；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Trustworthy multilevel information fusion for glioma prognosis: A systematic survey and meta-analysis of data, architectures, evaluation, and clinical translation.](https://europepmc.org/article/MED/43204984)

- 标识：`p-f29510fa2cdf66c12a4f`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Comparative Effects of Pilates, Cognitive Behavioral Therapy, and Their Combination on Serum Cortisol Levels among University Undergraduate Students: A Randomized Controlled Trial Protocol](https://www.medrxiv.org/content/10.64898/2026.12.07.26369890v1)

- 标识：`p-29a5781ba845434bf785`；发表：2026-12-08；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [A healthy food prescription incentive program did not improve glycemia in adults with diabetes and food insecurity: A pragmatic randomized controlled trial](https://www.medrxiv.org/content/10.64898/2026.12.16.26370574v1)

- 标识：`p-37da09d1af98ebc68e36`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Plasma Metabolomic Profiling of Canine Mammary Tumours: Diagnostic Biomarkers and Metabolic Signatures.](https://europepmc.org/article/MED/43187062)

- 标识：`p-47abb35e10c503254302`；发表：2026-12-14；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [LATENT-RCT: Foundation-Model Representations of the Electronic Health Record and Electrocardiogram in Target Trial Emulation](https://europepmc.org/article/PPR/PPR1392506)

- 标识：`p-4a985118060bb2af120f`；发表：2026-12-13；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Characterization and Fast Simulation of Geometric Distortions in Low-Field MRI for Machine Learning Applications](https://arxiv.org/abs/2612.24881)

- 标识：`p-555c62ac47a1f715c985`；发表：2026-12-15；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation、In-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [An Ontology Extension for Reproducible Workflow Energy and Carbon Accounting](https://arxiv.org/abs/2612.20123)

- 标识：`p-7c93264159a8db732f22`；发表：2026-12-12；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Effectiveness of typhoid conjugate vaccine among children after national introduction in Malawi: a test-negative design study](https://www.medrxiv.org/content/10.64898/2026.12.09.26370017v1)

- 标识：`p-7dae8ee0d88fe364ba94`；发表：2026-12-10；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Sleep staging from smartphone audio: the Sleep Cycle algorithm against at-home polysomnography in a community and clinical sample](https://www.medrxiv.org/content/10.64898/2026.12.17.26370749v1)

- 标识：`p-93a4107722dfc3ba4aaa`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Untargeted plasma metabolomic profiling of cognitive impairment in an elderly Latino community-based cohort](https://www.medrxiv.org/content/10.64898/2026.12.17.26370803v1)

- 标识：`p-c3632b532826981f9941`；发表：2026-12-18；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Peer Navigation to Prevent Engagement Failure for Youth with HIV: A Randomized Clinical Trial](https://www.medrxiv.org/content/10.64898/2026.12.08.26369936v1)

- 标识：`p-e8aa0c987ccbff4fb5be`；发表：2026-12-09；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Brazilian clinicians' perspectives on bacteriophage therapy for bacterial infections: awareness, acceptance, and implementation requirements](https://www.medrxiv.org/content/10.64898/2026.12.14.26370421v1)

- 标识：`p-fe7ba077c4a7e0672126`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Continual learning in oncology AI: A framework for safe clinical translation.](https://pubmed.ncbi.nlm.nih.gov/43063946/)

- 标识：`p-28adaf06b29241ce8db3`；发表：2026-11-20；发现：2026-11-21
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Post-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Simple linear models match automated machine learning and a tabular foundation model for detecting cognitive impairment from routine clinical data](https://www.medrxiv.org/content/10.64898/2026.12.09.26370043v1)

- 标识：`p-373d2deb926fa8c56efa`；发表：2026-12-10；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Disability-related inequalities in oral healthcare affordability among working-age Australians: a longitudinal cohort study](https://www.medrxiv.org/content/10.64898/2026.07.21.26358621v2)

- 标识：`p-407abd4a127f54b49d52`；发表：2026-12-14；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Hospital Sanitation and Hand Hygiene in Accra: Functionality, Management, and User Experience](https://www.medrxiv.org/content/10.64898/2026.12.10.26370197v1)

- 标识：`p-58e03f0af971ba68118a`；发表：2026-12-13；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Predictive Models for Early Detection of Adverse Health Outcomes in Primary Care Nursing: Scoping Review.](https://europepmc.org/article/MED/43165711)

- 标识：`p-78ec267ba659675e83fd`；发表：2026-12-10；发现：2026-12-12
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [BioJudge-Stress: Gold-Anchored Stress Tests of Small LLM Verifiers for Biomedical Question Answering](https://www.medrxiv.org/content/10.64898/2026.12.08.26369979v1)

- 标识：`p-7b2816f19508f673728c`；发表：2026-12-10；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Disability, Chronic Pain, and Opioid Use Disorder Treatment Disparities: A National Cohort Analysis from the All of Us Research Program](https://www.medrxiv.org/content/10.64898/2026.08.09.26359632v2)

- 标识：`p-7f53403610a18e6008ff`；发表：2026-12-14；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Prioritized or Uniform? Strengthening Health Equity Considerations for Public Health Emergency Preparedness - An environmental scan](https://www.medrxiv.org/content/10.64898/2026.12.15.26370277v1)

- 标识：`p-81f89ee9086bb86ad940`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Self-rated health perception bias reveals biological and disease risk heterogeneity](https://www.medrxiv.org/content/10.64898/2026.12.16.26369929v1)

- 标识：`p-90a2cb190412486e4667`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Global Liver Cancer Incidence and Mortality in 2024: National Rankings and Age-Specific Patterns](https://www.medrxiv.org/content/10.64898/2026.12.12.26370310v1)

- 标识：`p-a300e0c80ded9c268f04`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Examining the 'last mile of non-institutional deliveries in India: An analysis of state-level trends across three rounds of the National Family Health Survey (NFHS-4 to NFHS-6)](https://www.medrxiv.org/content/10.64898/2026.12.14.26370402v1)

- 标识：`p-bc41e0d880ef0a2bbd92`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Aperiodic neural activity predicts the effect of dopaminergic medication on Parkinson's disease symptom laterality](https://www.medrxiv.org/content/10.64898/2026.12.14.26370410v1)

- 标识：`p-c6a1a1fe63381f5258b7`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Repeat instability in the male germline shapes human variation](https://www.medrxiv.org/content/10.64898/2026.12.13.26369955v1)

- 标识：`p-cb22817274b80ff7f95d`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Practice heterogeneity accompanying the rising use of proton therapy for paediatric patients: a nationwide study in France, 2006-2021](https://www.medrxiv.org/content/10.64898/2026.12.15.26370119v1)

- 标识：`p-e6830a5547dabee69360`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Geometric Signatures in Electronic Health Records Reveal Undiagnosed Hypermobile Ehlers-Danlos Syndrome](https://www.medrxiv.org/content/10.64898/2026.12.14.26370425v1)

- 标识：`p-e978927e666775314b47`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Artificial intelligence knowledge, readiness, and clinical use among lung transplant clinicians: A pre–post educational intervention study](https://europepmc.org/article/PPR/PPR1392502)

- 标识：`p-f04f2688003c65d57486`；发表：2026-12-13；发现：2026-12-19
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Clinical Genetic Testing in Parkinson's Disease: Update from 34,575 PD GENEration Participants](https://www.medrxiv.org/content/10.64898/2026.12.14.26370271v1)

- 标识：`p-f4bf1672bf5aa232ac8b`；发表：2026-12-15；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Artificial Intelligence for Predicting and Mitigating Adolescent Risky Behaviors: A Scoping Review.](https://europepmc.org/article/MED/43151451)

- 标识：`p-24c2d691539ee58fb485`；发表：2026-12-07；发现：2026-12-12
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Developing confidence and competence using self-directed clinical skills reiterative practice in undergraduate medical education.](https://www.medrxiv.org/content/10.64898/2026.12.09.26369956v1)

- 标识：`p-5cce6356d213e31812a1`；发表：2026-12-10；发现：2026-12-19
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Reply to "Beyond Procurement: Equity Considerations in Radiology Artificial Intelligence Adoption".](https://europepmc.org/article/MED/42201719)

- 标识：`p-6587c502d5947f8ae918`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [Trustworthy AI in High-Risk Sectors: A Systematic Review of Methods, Regulatory Alignment and Barriers to Compliance](https://europepmc.org/article/PPR/PPR1392892)

- 标识：`p-70f24042ec4d4b530730`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Beyond Procurement: Equity Considerations in Radiology Artificial Intelligence Adoption.](https://europepmc.org/article/MED/42201718)

- 标识：`p-983857d4e63c144b8545`；发表：2026-12-09；发现：2026-12-12
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

### [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/)

- 标识：`p-c3ec381e2e5076241081`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/)

- 标识：`p-d90b6dde1219d51f66ea`；发表：2026-12-17；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Bias Mechanisms and Measurement、Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [AI governance frameworks for prediction models in healthcare: A scoping review.](https://europepmc.org/article/MED/43207646)

- 标识：`p-3819c7e547349a80a5bb`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、EHR, Physiological Signals and Healthcare（规则建议）
- 状态：待模型分析／人工核验

### [Women's Attitudes, Associated Factors, and Preferences Toward the Application of Artificial Intelligence in Mammography-Based Breast Cancer Screening: Scoping Review.](https://europepmc.org/article/MED/43197701)

- 标识：`p-ba74d224cd4e96d8f523`；发表：2026-12-16；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [AI and large language models for radiology reports in non-English and multilingual settings: a scoping review of patient-facing applications, enabling technologies, and the CLEAR-equity framework.](https://europepmc.org/article/MED/43190894)

- 标识：`p-fa19214d54f27a5d6bf3`；发表：2026-12-15；发现：2026-12-19
- 主题：Clinical NLP and Foundation Models（规则建议）
- 状态：待模型分析／人工核验

### [Interventions to improve retention in HIV care: a systematic review and network meta-analysis of randomised controlled trials](https://www.medrxiv.org/content/10.64898/2026.04.18.26351146v2)

- 标识：`p-8ab6d8af1fb9affed5c6`；发表：2026-12-15；发现：2026-12-19
- 主题：Fairness Evaluation and Benchmarking（规则建议）
- 状态：待模型分析／人工核验

### [Diabetic Retinopathy Screening in Primary Care: A Narrative Review of Current Evidence, Teleophthalmology, and Artificial Intelligence.](https://europepmc.org/article/MED/43180690)

- 标识：`p-95069967279e5a57536c`；发表：2026-12-11；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement、Pre-processing Mitigation（规则建议）
- 状态：待模型分析／人工核验

### [Oxidative stress, nutrition, nutrigenomics and neuroprotection in glaucoma: a critical narrative review centered on mitochondrial dysfunction.](https://pubmed.ncbi.nlm.nih.gov/43192657/)

- 标识：`p-77988a32189c3e5091e8`；发表：2026-12-15；发现：2026-12-19
- 主题：Bias Mechanisms and Measurement（规则建议）
- 状态：待模型分析／人工核验

### [Neuroimaging within an Evolving Stroke Care Paradigm: A Year in Review-State of Practice Updates from the March 2026 Brain Attack Coalition Meeting.](https://europepmc.org/article/MED/42288334)

- 标识：`p-ee4663997fe27a6b4ebc`；发表：2026-12-17；发现：2026-12-19
- 主题：待分类（规则建议）
- 状态：待模型分析／人工核验

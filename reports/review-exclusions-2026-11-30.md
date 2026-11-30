# 人工排除决定 · 2026-11-30

依据审核表 fde24a3。已通过项之外的 13 篇由用户决定排除。编号：02, 11, 17, 18, 21, 24, 25, 26, 27, 28, 31, 32, 34。

## p-802f852b1e8f331fe15d

文章：[Governed Auditing of Hidden Failure Slice Discovery in Emergency Department Admission Models Agnostic to Sensitive Attributes](https://europepmc.org/article/PPR/PPR1363950)

审核决定：排除
审核备注：原审核表 02，用户排除。
证据版本：e5ef69529f433d3333a314732a319797e194cc0ffb312574356c61e097f7dc65

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

提出BASiC与ASAP可审计流程，在急诊入院预测模型中不依赖敏感人口学属性，利用临床规则与折外误差信号发现失败切片，并进行候选筛选和样本加权；在Kaggle、RIPAS与NHAMCS数据上评估多种模型并做外部验证。

判断：摘要明确涉及急诊入院预测、多种机器学习模型、无敏感属性的失败切片审计与样本加权，并含嵌套及外部实证评估，五项标准均有直接证据。

[初筛证据](https://europepmc.org/article/PPR/PPR1363950)

## p-3295b40be2839e3ffd5b

文章：[BMR-Restormer: A transformer-based blind inpainting network for ultrasound marker removal.](https://pubmed.ncbi.nlm.nih.gov/42551183/)

审核决定：排除
审核备注：原审核表 11，用户排除。
证据版本：9d803cf521974ec7034e281294408e9f5b5d938c58109657761c26fb0d813c9a

渠道：CAS 2 区 · 类型：methodology · 证据：abstract

提出BMR-Restormer用于超声图像人工标记去除，结合MGTA/MWSA与渐进学习；并评估标记造成的模型偏倚，显示含标记训练模型在无标记图像上分类、分割和检测性能显著下降。

判断：摘要明确报告超声标记伪影导致模型关注伪特征并在下游任务出现性能差异，同时提出预处理式标记去除方法并给出实证评估；但未涉及人口学公平属性，需全文确认。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42551183/)

## p-8d909e34930f49d314e1

文章：[Machine Learning Classification of Psychosis Using Acoustic Speech Features: Illustrating the Assessment Methodology in a Correctional Setting.](https://europepmc.org/article/MED/43079883)

审核决定：排除
审核备注：原审核表 17，用户排除。
证据版本：f4165ef76baf320f0904de0e5bb3d193b66ffa54bfdd33d04298e98cad50010e

渠道：CAS 2 区 · 类型：methodology · 证据：abstract

利用监狱常规健康筛查的自然语音录音训练语音机器学习模型，区分是否被处方抗精神病药物，以筛查精神病性症状。比较多种算法与集成模型的整体性能，并对每个全样本模型在人口学子组内单独重评，作为跨组一致性公平性评估；集成模型总体准确率76.1%、AUC 0.826，各组75.2%–78.3%。SHAP显示MFCC为主要预测特征，且子组间特征排序高度一致。

判断：摘要明确给出临床任务（语音识别精神病性症状/抗精神病药处方）、被评估的ML模型、以子组一致性为目标的公平性评估、按人口学子组划分的分析单元，以及准确率/AUC与子组SHAP的经验性测量，五项标准均有直接证据，故建议纳入并交由人工核验全文。

[初筛证据](https://europepmc.org/article/MED/43079883)

## p-199ff41b32e4c0c6796a

文章：[Leakage-Free Is Not Confounder-Free: What a Patient-Level Split Cannot Certify About a Medical Imaging Benchmark](https://arxiv.org/abs/2611.27585)

审核决定：排除
审核备注：原审核表 18，用户排除。
证据版本：2dbd9f11cffc37087e62fb01d922d7709f41ee1ce53e2e9ecf1c04c53fbbd430

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：methodology · 证据：abstract

针对DMR-IR乳腺热成像公开基准提出“五问混杂审计”框架：采集日期单独预测恶性的AUROC达0.980，高于所有影像模型；采集年份可从像素中解码，并进入部分模型的诊断分数；控制该混杂后判别力大幅下降。独立第二队列以年龄为主导通道复现上述结论，说明患者级划分无法保证无混杂，基准残留判别力难以归因于病理。

判断：摘要同时给出乳腺热成像诊断任务、被评估的影像模型、对混杂变量可解码性与诊断分数依赖的偏倚测量问题、按采集日期定义的组别，以及236例患者级实证审计，五项证据均有明确摘录，属原创的基准偏倚审计，阴性结论亦可。

[初筛证据](https://arxiv.org/abs/2611.27585)

## p-cc9092de484d4c94f075

文章：[Routine to Emergency: A Machine Learning Approach for Predicting ED Visits Among Patients with T2D](https://europepmc.org/article/PPR/PPR1358206)

审核决定：排除
审核备注：原审核表 21，用户排除。
证据版本：3bdff0a2de36931feb6bc147c9c9db6f3ba2d960b55393fb637c30bbdd087f9a

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

基于电子健康记录的多类特征构建六种机器学习模型，预测2型糖尿病患者30/60/90天急诊就诊，比较AUC等性能并开展性别、种族和族裔亚组公平性评估，发现Hispanic/Latino及部分种族群体的召回率差异。

判断：摘要明确报告T2D患者急诊就诊预测模型，并对性别、种族和族裔亚组进行公平性评估，显示Hispanic/Latino及不同种族召回率差异，属于原始任务特定公平性评估，五项标准均有摘要证据。

[初筛证据](https://europepmc.org/article/PPR/PPR1358206)

## p-489c864cec1997116ea0

文章：[Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness](https://europepmc.org/article/PPR/PPR1378235)

审核决定：排除
审核备注：原审核表 24，用户排除。
证据版本：c6594285a52152ded11aacb3b537e99b9c0bcb55cd3956acd6a9ae1200b4446f

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究构建WHO对齐的多维医疗表格预测基准，在10个疾病数据集上比较四种表格基础模型与逻辑回归/XGBoost，评估预测性能、性别公平性、概率校准和稳健性，并公开数据与代码。

判断：摘要明确报告医疗分类任务、AI模型比较、性别公平性指标及交叉验证实证评估，符合五项纳入标准；属基准评测而非新方法。

[初筛证据](https://europepmc.org/article/PPR/PPR1378235)

## p-5ca48dbd0d18fdc259a9

文章：[Population-based multi-horizon machine-learning prognostication for prostate adenocarcinoma: 10-year competing-risk and race-stratified validation](https://europepmc.org/article/PPR/PPR1379256)

审核决定：排除
审核备注：原审核表 25，用户排除。
证据版本：374c5563dbe641b6200e3017563873f948ae24dacdde6e37e2d3e45fa3ba6be2

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

基于SEER 130,634例前列腺腺癌患者，构建离散时间竞争风险机器学习模型（四种算法及样条回归），联合预测1–10年前列腺癌特异、其他原因和全因死亡，并在交叉验证与时间划分下评估判别、校准与净获益；重点检验纳入/排除种族和族裔变量对模型公平性及各族裔亚组校准的影响。

判断：摘要明确报道前列腺腺癌预后预测任务、机器学习算法、种族/族裔公平性问题（是否排除种族及亚组校准）、亚组定义以及交叉验证和时间划分的实证评估，五项标准均有直接证据。

[初筛证据](https://europepmc.org/article/PPR/PPR1379256)

## p-b450c1e3be8d7e77257b

文章：[When multi-institutional dataset aggregation masks shortcut-like behavior in Foundation Models for medical imaging.](https://pubmed.ncbi.nlm.nih.gov/42641372/)

审核决定：排除
审核备注：原审核表 26，用户排除。
证据版本：bf9f2e01145857b608f0f00af2b566c3a03c9f7222ab10040889c0b4449c33f8

渠道：CAS 1 区 · 类型：evaluation · 证据：abstract

研究乳腺X线摄影分类中基础模型特征在十个异质数据集聚合训练下的捷径样行为：数据集身份可从嵌入中恢复，临床标签可分性较低，并出现数据集依赖的错误率、置信度与校准差异；进一步比较对抗训练、最差组优化和平衡微调的缓解效果。

判断：摘要明确以乳腺X线摄影分类为临床任务，评估基础模型嵌入和下游分类器的数据集/年龄相关差异，报告捷径样机制并实证比较多种缓解方法，满足五项证据标准。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42641372/)

## p-dbb8ad0d041291c72225

文章：[Anatomical and spectral foundation of skin pigmentation bias in optical oximetry](https://europepmc.org/article/PPR/PPR1376789)

审核决定：排除
审核备注：原审核表 27，用户排除。
证据版本：317f9251c7e448847ac19df90587596903b453600fba45e077072bd769dfb401

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

该研究用深度分辨光声成像，在46名覆盖6种Fitzpatrick皮肤类型的健康志愿者中，评估41个波长下血氧测定的皮肤色素相关偏差；发现表皮信号与黑色素吸收及皮肤类型强相关，短波长偏差最大，而肌肉氧合受皮肤类型影响较小。

判断：摘要明确以脉搏血氧为临床任务，按Fitzpatrick皮肤类型评估色素相关测量偏差，并用3016次光声扫描在41个波长上做实证机制分析，符合偏见机制与公平性评估的纳入条件。

[初筛证据](https://europepmc.org/article/PPR/PPR1376789)

## p-f601c24e9402da55151a

文章：[Transforming Pixels to Phenomics-based Representations for Generalizable Medical AI: Findings from the International AID-MRI Study](https://europepmc.org/article/PPR/PPR1377424)

审核决定：排除
审核备注：原审核表 28，用户排除。
证据版本：327a6c3f3408b02bd5535856c9451181246b053ed22529f30cad5440e7e34eff

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

研究利用国际AID-MRI队列的cine CMR，比较原始像素与4D心脏形态/形变表型表征训练的HCM分类器，在扫描仪厂商、型号及参与者性别和种族等压力测试下评估泛化，报告表型表征保持较高AUC。

判断：摘要给出HCM分类、AI分类器、按性别/种族及扫描仪域的压力测试与AUC结果，并用4D表型表征缓解捷径学习；五项证据均可定位，建议纳入全文复核。

[初筛证据](https://europepmc.org/article/PPR/PPR1377424)

## p-c3083ca58bc9a9905bcc

文章：[Evidence of limited biases in probed language-based assessments.](https://europepmc.org/article/MED/43002526)

审核决定：排除
审核备注：原审核表 31，用户排除。
证据版本：5d849557f46038278514a23898e5534e3571de8bb5631feaaa1814e2164e44fc

渠道：CAS 1 区 · 类型：evaluation · 证据：abstract

该研究用大语言模型嵌入和岭回归，对1,260名参与者的开放式心理健康描述进行抑郁/焦虑评估，并检验性别、年龄、教育、就业、收入及语言特征相关偏差；发现总体偏差有限，但症状严重度与更大评估误差相关，降采样训练数据可消除该偏差。

判断：摘要明确包含临床心理病理评估任务、LLM嵌入+岭回归算法、偏差检验问题、既定社会人口学分组及实证误差分析，并报告降采样缓解结果，五项标准均有直接证据。

[初筛证据](https://europepmc.org/article/MED/43002526)

## p-ee8b2a7189a3d8b4887f

文章：[Large Language Models' Simulation of Patient Comprehension of Discharge Summaries: Multimodel Evaluation Study.](https://pubmed.ncbi.nlm.nih.gov/42912964/)

审核决定：排除
审核备注：原审核表 32，用户排除。
证据版本：21d37622152aa9daea0671d3a0debe6dd0fd2587124678fab34cdfe44a6b48e4

渠道：CAS 2 区 · 类型：evaluation · 证据：abstract

该研究用4个大语言模型（GPT-4.1、GPT-5.2、Claude Sonnet 4.5、Opus 4.6）通过人格提示模拟不同教育程度、性别与就医经历患者对出院小结的理解，并与99名真实受试者的回答进行对照；以众数平均绝对误差和期望序数距离衡量模型与人类的一致性，并按亚组比较公平性。结果显示教育是最稳定的分层轴，所有模型对高教育亚组的信息类题目拟合更好；基于感知的题目与不确定性表达拟合较差，模型普遍少选“不知道”。

判断：摘要明确给出临床任务（出院小结患者理解）、被评估算法（4个LLM）、公平性问题（模拟性能是否在人口亚组间公平）、定义的分组属性（教育、性别、就医使用）以及实际实施的量化评估（MAE与序数距离的亚组比较），五项标准均有直接证据，且属原创的亚组公平性评测设计。

[初筛证据](https://pubmed.ncbi.nlm.nih.gov/42912964/)

## p-3f85173155408b67cbb3

文章：[Leveraging HCUP Data to Predict Preventable Admissions in Patients with Chronic Kidney Diseases](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

审核决定：排除
审核备注：原审核表 34，用户排除。
证据版本：671d98236488f48b4927f55c573af210704587954464b837081cc01c152e2d88

渠道：预印本不继承 CAS/CCF 等级，仅作为人工审核候选；未提供正式版本关联。 · 类型：evaluation · 证据：abstract

基于HCUP马里兰州2016-2023年CKD患者数据，构建LR、随机森林、XGBoost与KNN模型预测90天可预防住院，并按黑人与白人亚组比较AuROC、AuPRC与假阴性率。结果显示模型在黑人群体略优，白人患者FNR更高，作者将其与整体利用率较低相联系，属任务特异的种族公平性审计。

判断：摘要明确给出CKD可预防住院预测任务、四种ML模型、种族公平性评估问题、黑人/白人分组及分亚组AuROC与FNR实测结果，五项证据均具备，属原始任务特异公平性审计（含负向/差异发现）。

[初筛证据](https://www.medrxiv.org/content/10.64898/2026.11.23.26368662v1)

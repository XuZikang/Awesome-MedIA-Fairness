# 文献候选七日汇总 · 2026-12-13—2026-12-19

主题为规则建议或机器分析结果；候选不等同于正式收录。

## Bias Mechanisms and Measurement

- [Trade-Offs in Cardiovascular Risk Prediction Using Race and Social Determinants of Health in US Adults: Findings From CARDIA.](https://europepmc.org/article/MED/43146467) · 建议纳入，待审核 · `p-07d1e5c977ea240d982a`
  基于CARDIA黑人/白人队列，比较含种族、以社会决定因素替代种族、二者均排除的三类心血管风险模型，评估区分度、校准、组间分类与错误率、7.5%阈值再分类及净获益；结果显示无种族模型总体公平性指标改善，但Black人群假阳性上升或漏诊增加。
- [Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1) · 建议纳入，待审核 · `p-0abdc4d1cad06ce3734f`
  该研究对养老护理机构（SNF）临床风险预测模型开展公平性审计，基于Cherian & Candes统计公平框架在实时部署数据与留出测试集上检验性别、种族和区域剥夺指数（ADI）分组的平等机会（召回率），并主张按住院类型分层审计。结果显示无亚组被判定为不公平，召回差异接近零，并提供源代码。
- [CLARA-CF: Clinically Localised, Attention-Guided, and Representation Anchored Counterfactuals for Medical Imaging](https://arxiv.org/abs/2612.08418) · 建议纳入，待审核 · `p-2fe9f4db0fccfbd27809`
  提出 CLARA-CF 反事实生成框架，结合 patch 级预测、空间引导与真实目标类样例的表征锚定，在胸片（CheXpert/Rad-DINO）与皮肤镜（ISIC2019/PanDerm）生成临床局部化的反事实；并通过性别、年龄等受保护属性干预与子群差异配对反事实响应，暴露单看子群指标难以发现的模型敏感性。
- [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2) · 建议纳入，待审核 · `p-69b61ef485d01d15abf2`
  在UK Biobank（N=327,923）与All of Us（N=177,104）中评估将多基因风险评分（PRS）纳入心血管风险预测（QRISK3、PCE）的算法公平性，按年龄、性别、族裔与地区剥夺程度，用准确率平等、机会平等、条件使用准确率平等与治疗平等四项指标衡量单用与风险增强两种用法。结果显示极端阈值下族裔间存在一定差异，但PRS作为风险增强因子提升敏感性且对公平性指标影响极小。
- [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1391583) · 建议纳入，待审核 · `p-7bd9e5d41f066de515c9`
  在MIMIC-IV与eICU-CRD上评估ICU死亡预测模型的校准、事后重校准、选择性预测及亚组可靠性，发现亚裔/西班牙裔与老年患者存在校准误差与转诊偏差，并提出分组感知温度缩放以缓解差异扩大。
- [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1389303) · 建议纳入，待审核 · `p-85950b995e18cbdbcd47`
  该研究在MIMIC-IV ICU死亡率预测中系统评估逻辑回归、XGBoost和多层感知机的校准、事后重校准、选择性预测及亚组可靠性，发现族裔间校准误差显著不等，重校准未均匀缩小差距，且高不确定性转诊存在年龄与族裔偏差。
- [Fairness of Deep Learning Models Across Breast Density Groups in Mammography](https://arxiv.org/abs/2612.26175) · 建议纳入，待审核 · `p-8ca378e6fa127d9b5077`
  在CBIS-DDSM和TOMPEI-CMMD两个乳腺钼靶数据集上，系统评估五种主干网络（ResNet18/50、DenseNet121、EfficientNet-B0、Swin Transformer）在四种BI-RADS乳腺密度分组及二元（脂肪型vs致密型）分组下的表现，并用max-min差异度量量化亚组公平性。结果显示随密度升高性能持续下降，致密型退化最大；密度相关差异是架构无关的，但幅度随主干而异，DenseNet121在特异度差异上最窄。
- [Analyzing fairness of an X-ray image classification model.](https://europepmc.org/article/MED/43171961) · 建议纳入，待审核 · `p-bf0e7d6f36fa6ca62f72`
  对MIDRC的5999张胸部X光片（5095例患者）训练COVID-19与非COVID-19分类器进行公平性审计：未缓解模型按性别无差异，但族裔人口统计学均差达48.0个百分点（黑人敏感度83.6%，白人38.9%），模型放大患病率差异1.57倍；移除族裔输入使差异减半，图像特征仍可分族裔（探针AUC 0.69–0.74）；比较Fairlearn与AIF360的19种缓解配置及四种输入消融，多数缓解以“向下拉平”为代价，无一提升最差组敏感度，序贯缓解均不优于单一组件的组合，两库配置相同时预测一致。
- [Explainable and Fair Deep Learning for TrustworthyIntelligent Systems: A Comprehensive Survey of Methods, Evaluation,and Responsible AI](https://europepmc.org/article/PPR/PPR1397420) · 机器建议排除，待抽查 · `p-f90bb742a5867749de8e`
  该系统综述以PRISMA式筛选纳入50篇研究，围绕可解释性、公平性与责任治理三方面梳理可信深度学习，涵盖事后归因、内在可解释架构、Transformer机制可解释性，以及前/中/后处理阶段的偏见缓解与审计协议，并提出四层可信框架与六维评估矩阵。
- [Fair Multi-Dimensional Classification](https://arxiv.org/abs/2612.06947) · 机器建议排除，待抽查 · `p-6d89652e27e08c40b404`
  提出FARM，面向多维分类的类别级与维度级最坏情况公平性，利用结构语义知识原型和跨维度依赖，为代表性不足类别提供更稳定表示。
- [Participant-aware nested benchmarking of the Istanbul Parkinson's speech-feature dataset: leakage, sex confounding and group weighting schemes.](https://pubmed.ncbi.nlm.nih.gov/43202418/) · 建议纳入，待审核 · `p-464815a7ac251042ddf3`
  对Istanbul帕金森语音特征数据集进行参与者级嵌套交叉验证基准评测，量化记录级划分导致的泄漏与性别混杂，并比较组加权、PCA与筛选流程。结果显示严格参与者级下ROC-AUC约0.870，记录级划分虚高约0.103；性别单独AUC为0.582，男性特异性更低。
- [Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1) · 建议纳入，待审核 · `p-8489ba4f4ef26b228c2a`
  在肺癌筛查资格评估中比较自报与电子健康记录(EHR)吸烟包年史的一致性，并按年龄、性别、种族亚组分析。997名成人中27.2%的资格分类不一致；黑人参与者一致性更低(kappa 0.28 vs 0.63)，不一致资格的调整OR为2.34。作者认为这是有别于资格标准差异的数据来源不一致性问题。
- [FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening.](https://europepmc.org/article/MED/43165304) · 建议纳入，待审核 · `p-5d12e7cc8199cad0dd54`
  提出FairVision研究：系统评估2D与3D眼科影像模型在种族、性别、族裔等受保护属性上的公平性，发现显著偏差；提出公平身份缩放（FIS）方法以同时提升总体性能与公平性，并发布含3万受试者、2D/3D影像与六类人口属性的Harvard-FairVision数据集。
- [Repair before you measure: deep-learning inpainting removes metallic fixation hardware and eliminates hardware-induced bias in quantitative callus assessment on plain radiographs](https://europepmc.org/article/PPR/PPR1392877) · 机器建议排除，待抽查 · `p-ce61d08c8d5d24f7385d`
  该研究将骨折X线片上的金属内固定影像视为测量误差来源：金属像素落入骨痂感兴趣区会抬高骨痂-皮质比（CCR）。作者在37张X线片上人工叠加三档金属遮挡，量化CCR偏移，并比较LaMa、AOT-GAN、Stable Diffusion等修补模型对偏移的校正效果（LaMa的PSNR达32.5 dB，CCR MAE下降17.5至49倍，ICC恢复至0.995-1.000），同时给出可复现的CCR分割与阈值流程。
- [Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping](https://arxiv.org/abs/2612.26318) · 机器建议排除，待抽查 · `p-4a4e5a5470bd06d7ee20`
  提出概念不变微调（CIFT），在放射基础模型内部定位并惩罚模型对具名混淆概念（如把胸管当作气胸证据）的依赖；在222个自然混淆的胸片分类任务及两个临床报告生成模型中提升平衡诊断判别、保持总体性能并跨医院迁移。
- [Growing Old in Latent Space: Auditing Condition-Specific Reliance on Age in Emergency Triage with VAE-LLM Counterfactuals](https://arxiv.org/abs/2612.16769) · 建议纳入，待审核 · `p-356d0a6231fa59601765`
  该研究将配对反事实审计方法适配到年龄维度，用Transformer-VAE为MIMIC-IV中急诊分诊患者生成年龄+40岁的反事实对照，并保持病历文本仅年龄字段变化；微调的分诊 acuity 模型在自杀意念与精神病性激越两类条件下对年长对照者出现分诊不足，消融显示年龄标签提高紧急度，而年龄典型生命体征（主要是心率）降低紧急度。
- [Estrogen receptor as an accessible prognostic marker for endometrial carcinoma in resource-limited settings: a Chinese multicenter study within the ESGO/ESTRO/ESP risk stratification.](https://europepmc.org/article/MED/43208969) · 待分析／证据不足 · `p-4fc746b664c063db0f57`
- [Chest X-Ray Counterfactual Generation via Linear Editing and Inversion of Foundation Model Embeddings](https://arxiv.org/abs/2612.20607) · 待分析／证据不足 · `p-5d5a321520799497f1ba`
- [Causal relationships between weather variables can hinder model-based inference of their effects on disease transmission.](https://www.medrxiv.org/content/10.64898/2026.12.14.26370434v1) · 待分析／证据不足 · `p-942d574600538733bf8d`
- [Brain Cell-Type-Specific X-Chromosome Gene Regulation Reveals Sex-Biased Candidate Genes in Neurodegeneration](https://www.medrxiv.org/content/10.64898/2026.11.18.26368437v1) · 机器建议排除，待抽查 · `p-b9928ec714c8efb1b9d2`
  该研究在423名老年人七种脑细胞类型中绘制X染色体表达数量性状位点，识别性别差异调控基因及女性偏倚表达基因，并整合X染色体全基因组关联分析，优先锁定阿尔茨海默病、帕金森病和多系统萎缩的候选基因。
- [Where Does the Alignment Lie? What Language Models and Reading Brains Actually Share](https://arxiv.org/abs/2612.28320) · 待分析／证据不足 · `p-c645c9f793e55fea188f`
- [Endpoint hierarchy in cell- and gene-based regenerative therapies for knee osteoarthritis: a translational analysis of the DMOAD portfolio](https://europepmc.org/article/PPR/PPR1392188) · 待分析／证据不足 · `p-dea44fc65aa16bf7f301`
- [Early Antibiotic Exposure in Necrotizing Pancreatitis Is Associated With Higher Mortality and Complication Rates.](https://europepmc.org/article/MED/43163999) · 待分析／证据不足 · `p-16d431d00ad64f002c34`
- [MRI-based dental maturity in newborns reflects prenatal exposures and predicts timing of primary tooth eruption.](https://pubmed.ncbi.nlm.nih.gov/43153520/) · 待分析／证据不足 · `p-1bc548328902f33c5221`
- [Subthalamic Deep Brain Stimulation Modulates Disparity-Driven but not Blur-Driven Vergence in Parkinsons Disease](https://www.medrxiv.org/content/10.64898/2026.12.10.26370184v1) · 待分析／证据不足 · `p-3fabd793c0818b4df6fd`
- [Endovascular Thrombectomy vs Standard Medical Management for Acute Posterior Cerebral Artery Occlusion Stroke: A Multicenter Registry.](https://europepmc.org/article/MED/43191935) · 待分析／证据不足 · `p-d6f1b2f9fb7174237bc3`
- [Analytical And Workflow Performance Of The Beckman Coulter Dxi 9000 With Lumi-Phos Pro: A 36-Assay Paired Comparison With The Dxi 800](https://www.medrxiv.org/content/10.64898/2026.12.17.26370721v1) · 待分析／证据不足 · `p-f5f27bb014539dd71a16`
- [Artificial Intelligence in Cancer and Infectious Diseases Therapeutics: Current State-of-the-Art, Challenges, and Perspectives.](https://europepmc.org/article/MED/43208129) · 待分析／证据不足 · `p-056cb592f7d4542ff473`
- [Trustworthy multilevel information fusion for glioma prognosis: A systematic survey and meta-analysis of data, architectures, evaluation, and clinical translation.](https://europepmc.org/article/MED/43204984) · 待分析／证据不足 · `p-f29510fa2cdf66c12a4f`
- [Comparative Effects of Pilates, Cognitive Behavioral Therapy, and Their Combination on Serum Cortisol Levels among University Undergraduate Students: A Randomized Controlled Trial Protocol](https://www.medrxiv.org/content/10.64898/2026.12.07.26369890v1) · 待分析／证据不足 · `p-29a5781ba845434bf785`
- [A healthy food prescription incentive program did not improve glycemia in adults with diabetes and food insecurity: A pragmatic randomized controlled trial](https://www.medrxiv.org/content/10.64898/2026.12.16.26370574v1) · 待分析／证据不足 · `p-37da09d1af98ebc68e36`
- [Plasma Metabolomic Profiling of Canine Mammary Tumours: Diagnostic Biomarkers and Metabolic Signatures.](https://europepmc.org/article/MED/43187062) · 待分析／证据不足 · `p-47abb35e10c503254302`
- [LATENT-RCT: Foundation-Model Representations of the Electronic Health Record and Electrocardiogram in Target Trial Emulation](https://europepmc.org/article/PPR/PPR1392506) · 待分析／证据不足 · `p-4a985118060bb2af120f`
- [Characterization and Fast Simulation of Geometric Distortions in Low-Field MRI for Machine Learning Applications](https://arxiv.org/abs/2612.24881) · 待分析／证据不足 · `p-555c62ac47a1f715c985`
- [An Ontology Extension for Reproducible Workflow Energy and Carbon Accounting](https://arxiv.org/abs/2612.20123) · 待分析／证据不足 · `p-7c93264159a8db732f22`
- [Effectiveness of typhoid conjugate vaccine among children after national introduction in Malawi: a test-negative design study](https://www.medrxiv.org/content/10.64898/2026.12.09.26370017v1) · 待分析／证据不足 · `p-7dae8ee0d88fe364ba94`
- [Sleep staging from smartphone audio: the Sleep Cycle algorithm against at-home polysomnography in a community and clinical sample](https://www.medrxiv.org/content/10.64898/2026.12.17.26370749v1) · 待分析／证据不足 · `p-93a4107722dfc3ba4aaa`
- [Continual learning in oncology AI: A framework for safe clinical translation.](https://pubmed.ncbi.nlm.nih.gov/43063946/) · 待分析／证据不足 · `p-28adaf06b29241ce8db3`
- [Disability-related inequalities in oral healthcare affordability among working-age Australians: a longitudinal cohort study](https://www.medrxiv.org/content/10.64898/2026.07.21.26358621v2) · 待分析／证据不足 · `p-407abd4a127f54b49d52`
- [Predictive Models for Early Detection of Adverse Health Outcomes in Primary Care Nursing: Scoping Review.](https://europepmc.org/article/MED/43165711) · 待分析／证据不足 · `p-78ec267ba659675e83fd`
- [Self-rated health perception bias reveals biological and disease risk heterogeneity](https://www.medrxiv.org/content/10.64898/2026.12.16.26369929v1) · 待分析／证据不足 · `p-90a2cb190412486e4667`
- [Global Liver Cancer Incidence and Mortality in 2024: National Rankings and Age-Specific Patterns](https://www.medrxiv.org/content/10.64898/2026.12.12.26370310v1) · 待分析／证据不足 · `p-a300e0c80ded9c268f04`
- [Aperiodic neural activity predicts the effect of dopaminergic medication on Parkinson's disease symptom laterality](https://www.medrxiv.org/content/10.64898/2026.12.14.26370410v1) · 待分析／证据不足 · `p-c6a1a1fe63381f5258b7`
- [Repeat instability in the male germline shapes human variation](https://www.medrxiv.org/content/10.64898/2026.12.13.26369955v1) · 待分析／证据不足 · `p-cb22817274b80ff7f95d`
- [Practice heterogeneity accompanying the rising use of proton therapy for paediatric patients: a nationwide study in France, 2006-2021](https://www.medrxiv.org/content/10.64898/2026.12.15.26370119v1) · 待分析／证据不足 · `p-e6830a5547dabee69360`
- [Clinical Genetic Testing in Parkinson's Disease: Update from 34,575 PD GENEration Participants](https://www.medrxiv.org/content/10.64898/2026.12.14.26370271v1) · 待分析／证据不足 · `p-f4bf1672bf5aa232ac8b`
- [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/) · 待分析／证据不足 · `p-c3ec381e2e5076241081`
- [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/) · 待分析／证据不足 · `p-d90b6dde1219d51f66ea`
- [Diabetic Retinopathy Screening in Primary Care: A Narrative Review of Current Evidence, Teleophthalmology, and Artificial Intelligence.](https://europepmc.org/article/MED/43180690) · 待分析／证据不足 · `p-95069967279e5a57536c`
- [Oxidative stress, nutrition, nutrigenomics and neuroprotection in glaucoma: a critical narrative review centered on mitochondrial dysfunction.](https://pubmed.ncbi.nlm.nih.gov/43192657/) · 待分析／证据不足 · `p-77988a32189c3e5091e8`

## Clinical NLP and Foundation Models

- [Evaluating Fairness and Generalizability of Large Language Models for Social Isolation Extraction From Electronic Health Records: Multisite Evaluation.](https://europepmc.org/article/MED/43186213) · 建议纳入，待审核 · `p-64689504d59ba916cd15`
  在多中心电子健康记录临床文本中微调FLAN-T5-Large模型抽取“社会隔离”指标，并采用SPD、EOD及IPW审计样本评估跨人口学、社会脆弱性分层和笔记类型的公平性与泛化性，另以Gemma-2-2B作敏感性分析。
- [Underreporting Bias in Medical Vision-Language Models When Reporting Intracranial Hemorrhage on Head CT](https://arxiv.org/abs/2612.26134) · 机器建议排除，待抽查 · `p-e9d802fe56ff8e827b8b`
  评估头CT视觉语言模型（NeuroVFM-LLM、MedGemma 2 26B/E4B）在自由文本报告中漏报颅内出血的程度，并检验是/否回答概率评分能否在限定假阳性下找回漏报，同时考察概率校准与阈值设定。
- [Preserving a decade of machine-learning validity across a ground-up: a five-tier automated validation of RCT-Reviewer, an independent modernization of RobotReviewer](https://www.medrxiv.org/content/10.64898/2026.09.08.26362546v2) · 机器建议排除，待抽查 · `p-f233c426953cc3b54158`
  提出五层自动化验证框架，对现代化改造后的RobotReviewer（RCT-Reviewer v4.0）进行验证，覆盖风险偏倚评估组件的位级一致性、预测有效性、解析器稳健性及外部人评一致性，并与已发表结果对比。
- [ELLME: Small language models for Portuguese medical reasoning with expanded benchmarks and alignment optimization.](https://europepmc.org/article/MED/43211447) · 机器建议排除，待抽查 · `p-166c065da3ef3c7b57fc`
  提出面向巴西葡萄牙语医疗问答与临床推理的小型语言模型ELLME及DrBode-V2，构建扩展监督微调与偏好数据，并发布多个选与开放推理基准，评估准确率、运行一致性与校准等。
- [Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping](https://arxiv.org/abs/2612.26318) · 机器建议排除，待抽查 · `p-4a4e5a5470bd06d7ee20`
  提出概念不变微调（CIFT），在放射基础模型内部定位并惩罚模型对具名混淆概念（如把胸管当作气胸证据）的依赖；在222个自然混淆的胸片分类任务及两个临床报告生成模型中提升平衡诊断判别、保持总体性能并跨医院迁移。
- [The Personalized Patient Large Language Model (PLLM): A framework for patient-level inference-layer adaptation in clinical AI.](https://europepmc.org/article/MED/43126393) · 机器建议排除，待抽查 · `p-90eb035877868262e3ff`
  提出个性化患者大语言模型（PLLM）四层架构框架：患者知识图谱、分层记忆、联邦学习加差分隐私的每患者低秩适配器，以及含溯源追踪、临床护栏、公平性审计与医生监督的安全治理层；基于文献综述给出研究规范与评估框架，未开展实证实验。
- [Large language models in healthcare: a systematic evaluation on medical Q/A datasets.](https://pubmed.ncbi.nlm.nih.gov/41281608/) · 机器建议排除，待抽查 · `p-d114297b9a30e75e514d`
  该研究在PubMedQA、MedQA、MedMCQA等医学问答数据集上系统评测GPT-4、Med-PaLM-2、OpenBioLLM、BioMistral等大语言模型的答题准确率，分析模型规模与领域微调的影响，并讨论可解释性、数据安全、偏见缓解与幻觉等挑战。
- [Where Does the Alignment Lie? What Language Models and Reading Brains Actually Share](https://arxiv.org/abs/2612.28320) · 待分析／证据不足 · `p-c645c9f793e55fea188f`
- [Artificial Intelligence in Cancer and Infectious Diseases Therapeutics: Current State-of-the-Art, Challenges, and Perspectives.](https://europepmc.org/article/MED/43208129) · 待分析／证据不足 · `p-056cb592f7d4542ff473`
- [BioJudge-Stress: Gold-Anchored Stress Tests of Small LLM Verifiers for Biomedical Question Answering](https://www.medrxiv.org/content/10.64898/2026.12.08.26369979v1) · 待分析／证据不足 · `p-7b2816f19508f673728c`
- [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/) · 待分析／证据不足 · `p-c3ec381e2e5076241081`
- [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/) · 待分析／证据不足 · `p-d90b6dde1219d51f66ea`
- [AI and large language models for radiology reports in non-English and multilingual settings: a scoping review of patient-facing applications, enabling technologies, and the CLEAR-equity framework.](https://europepmc.org/article/MED/43190894) · 待分析／证据不足 · `p-fa19214d54f27a5d6bf3`

## EHR, Physiological Signals and Healthcare

- [Evaluating Fairness and Generalizability of Large Language Models for Social Isolation Extraction From Electronic Health Records: Multisite Evaluation.](https://europepmc.org/article/MED/43186213) · 建议纳入，待审核 · `p-64689504d59ba916cd15`
  在多中心电子健康记录临床文本中微调FLAN-T5-Large模型抽取“社会隔离”指标，并采用SPD、EOD及IPW审计样本评估跨人口学、社会脆弱性分层和笔记类型的公平性与泛化性，另以Gemma-2-2B作敏感性分析。
- [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2) · 建议纳入，待审核 · `p-69b61ef485d01d15abf2`
  在UK Biobank（N=327,923）与All of Us（N=177,104）中评估将多基因风险评分（PRS）纳入心血管风险预测（QRISK3、PCE）的算法公平性，按年龄、性别、族裔与地区剥夺程度，用准确率平等、机会平等、条件使用准确率平等与治疗平等四项指标衡量单用与风险增强两种用法。结果显示极端阈值下族裔间存在一定差异，但PRS作为风险增强因子提升敏感性且对公平性指标影响极小。
- [Concordance Between Self-Reported and Electronic Health Record-Documented Smoking History for Lung Cancer Screening Eligibility](https://www.medrxiv.org/content/10.64898/2026.12.15.26370578v1) · 建议纳入，待审核 · `p-8489ba4f4ef26b228c2a`
  在肺癌筛查资格评估中比较自报与电子健康记录(EHR)吸烟包年史的一致性，并按年龄、性别、种族亚组分析。997名成人中27.2%的资格分类不一致；黑人参与者一致性更低(kappa 0.28 vs 0.63)，不一致资格的调整OR为2.34。作者认为这是有别于资格标准差异的数据来源不一致性问题。
- [Beyond Leaderboard Utility: Auditing Copy Risk, Fairness and Validity in Synthetic Clinical Tabular Data with EHRGen](https://europepmc.org/article/PPR/PPR1388540) · 建议纳入，待审核 · `p-15aec226f97e19f1c64d`
  提出EHRGen及差分隐私变体EHRGen-DP，用于混合型临床表格数据合成，并在MIMIC-IV/MIMIC-CXR数据上以统一审计协议评估保真度、效用、复制风险、公平性与有效性；报告亚组AUC和均衡赔率差距等公平性指标。
- [Agentic AI for Real-World Evidence-Driven Eligibility Optimization in Clinical Trials](https://arxiv.org/abs/2612.23428) · 机器建议排除，待抽查 · `p-99327eb521fc60054ae5`
  提出一个agentic AI框架，将试验方案知识、真实世界可行性与治疗效应异质性（HTE）整合用于优化阿尔茨海默病临床试验入排标准；基于Mayo Clinic纵向用药数据定义多奈哌齐与卡巴拉汀换药队列，用倾向评分匹配和Cox模型评估25周不良事件，并由HTE优化智能体识别预测获益/预测风险的可解释亚组，亚组内风险比呈显著差异。
- [Association of an AI-Assisted Previsit Platform with Outpatient Workflow Efficiency and Patient Experience in a Retrospective Cohort Study.](https://europepmc.org/article/MED/43173735) · 机器建议排除，待抽查 · `p-16890eb2aab853c92cfe`
  该回顾性队列研究评估AI辅助预就诊平台与泌尿外科初诊时长及患者满意度的关联：平台使用者初诊时间较历史对照更短（校正均值比0.745），满意度更高，但作者强调不能确立AI特异性因果效应。
- [AI scribes in primary care: a multi-country, mixed-methods deliberative workshop study.](https://europepmc.org/article/MED/43181144) · 待分析／证据不足 · `p-b46cf7fcafdba1284a9c`
- [Where Does the Alignment Lie? What Language Models and Reading Brains Actually Share](https://arxiv.org/abs/2612.28320) · 待分析／证据不足 · `p-c645c9f793e55fea188f`
- [Machine Learning to Assess Stimulant Therapy Risk for Stimulant Use Disorder.](https://europepmc.org/article/MED/43186166) · 待分析／证据不足 · `p-a604b406485c915ee207`
- [LATENT-RCT: Foundation-Model Representations of the Electronic Health Record and Electrocardiogram in Target Trial Emulation](https://europepmc.org/article/PPR/PPR1392506) · 待分析／证据不足 · `p-4a985118060bb2af120f`
- [Peer Navigation to Prevent Engagement Failure for Youth with HIV: A Randomized Clinical Trial](https://www.medrxiv.org/content/10.64898/2026.12.08.26369936v1) · 待分析／证据不足 · `p-e8aa0c987ccbff4fb5be`
- [Simple linear models match automated machine learning and a tabular foundation model for detecting cognitive impairment from routine clinical data](https://www.medrxiv.org/content/10.64898/2026.12.09.26370043v1) · 待分析／证据不足 · `p-373d2deb926fa8c56efa`
- [Predictive Models for Early Detection of Adverse Health Outcomes in Primary Care Nursing: Scoping Review.](https://europepmc.org/article/MED/43165711) · 待分析／证据不足 · `p-78ec267ba659675e83fd`
- [Disability, Chronic Pain, and Opioid Use Disorder Treatment Disparities: A National Cohort Analysis from the All of Us Research Program](https://www.medrxiv.org/content/10.64898/2026.08.09.26359632v2) · 待分析／证据不足 · `p-7f53403610a18e6008ff`
- [Geometric Signatures in Electronic Health Records Reveal Undiagnosed Hypermobile Ehlers-Danlos Syndrome](https://www.medrxiv.org/content/10.64898/2026.12.14.26370425v1) · 待分析／证据不足 · `p-e978927e666775314b47`
- [AI governance frameworks for prediction models in healthcare: A scoping review.](https://europepmc.org/article/MED/43207646) · 待分析／证据不足 · `p-3819c7e547349a80a5bb`

## Fairness Evaluation and Benchmarking

- [Trade-Offs in Cardiovascular Risk Prediction Using Race and Social Determinants of Health in US Adults: Findings From CARDIA.](https://europepmc.org/article/MED/43146467) · 建议纳入，待审核 · `p-07d1e5c977ea240d982a`
  基于CARDIA黑人/白人队列，比较含种族、以社会决定因素替代种族、二者均排除的三类心血管风险模型，评估区分度、校准、组间分类与错误率、7.5%阈值再分类及净获益；结果显示无种族模型总体公平性指标改善，但Black人群假阳性上升或漏诊增加。
- [Stratified Fairness in Skilled Nursing Facility Risk Prediction](https://www.medrxiv.org/content/10.64898/2026.12.11.26369455v1) · 建议纳入，待审核 · `p-0abdc4d1cad06ce3734f`
  该研究对养老护理机构（SNF）临床风险预测模型开展公平性审计，基于Cherian & Candes统计公平框架在实时部署数据与留出测试集上检验性别、种族和区域剥夺指数（ADI）分组的平等机会（召回率），并主张按住院类型分层审计。结果显示无亚组被判定为不公平，召回差异接近零，并提供源代码。
- [CLARA-CF: Clinically Localised, Attention-Guided, and Representation Anchored Counterfactuals for Medical Imaging](https://arxiv.org/abs/2612.08418) · 建议纳入，待审核 · `p-2fe9f4db0fccfbd27809`
  提出 CLARA-CF 反事实生成框架，结合 patch 级预测、空间引导与真实目标类样例的表征锚定，在胸片（CheXpert/Rad-DINO）与皮肤镜（ISIC2019/PanDerm）生成临床局部化的反事实；并通过性别、年龄等受保护属性干预与子群差异配对反事实响应，暴露单看子群指标难以发现的模型敏感性。
- [Evaluating Fairness and Generalizability of Large Language Models for Social Isolation Extraction From Electronic Health Records: Multisite Evaluation.](https://europepmc.org/article/MED/43186213) · 建议纳入，待审核 · `p-64689504d59ba916cd15`
  在多中心电子健康记录临床文本中微调FLAN-T5-Large模型抽取“社会隔离”指标，并采用SPD、EOD及IPW审计样本评估跨人口学、社会脆弱性分层和笔记类型的公平性与泛化性，另以Gemma-2-2B作敏感性分析。
- [Quantifying fairness of polygenic risk scores: modelling and analysis for cardiovascular risk prediction](https://www.medrxiv.org/content/10.1101/2025.09.18.25336069v2) · 建议纳入，待审核 · `p-69b61ef485d01d15abf2`
  在UK Biobank（N=327,923）与All of Us（N=177,104）中评估将多基因风险评分（PRS）纳入心血管风险预测（QRISK3、PCE）的算法公平性，按年龄、性别、族裔与地区剥夺程度，用准确率平等、机会平等、条件使用准确率平等与治疗平等四项指标衡量单用与风险增强两种用法。结果显示极端阈值下族裔间存在一定差异，但PRS作为风险增强因子提升敏感性且对公平性指标影响极小。
- [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1391583) · 建议纳入，待审核 · `p-7bd9e5d41f066de515c9`
  在MIMIC-IV与eICU-CRD上评估ICU死亡预测模型的校准、事后重校准、选择性预测及亚组可靠性，发现亚裔/西班牙裔与老年患者存在校准误差与转诊偏差，并提出分组感知温度缩放以缓解差异扩大。
- [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1389303) · 建议纳入，待审核 · `p-85950b995e18cbdbcd47`
  该研究在MIMIC-IV ICU死亡率预测中系统评估逻辑回归、XGBoost和多层感知机的校准、事后重校准、选择性预测及亚组可靠性，发现族裔间校准误差显著不等，重校准未均匀缩小差距，且高不确定性转诊存在年龄与族裔偏差。
- [Fairness of Deep Learning Models Across Breast Density Groups in Mammography](https://arxiv.org/abs/2612.26175) · 建议纳入，待审核 · `p-8ca378e6fa127d9b5077`
  在CBIS-DDSM和TOMPEI-CMMD两个乳腺钼靶数据集上，系统评估五种主干网络（ResNet18/50、DenseNet121、EfficientNet-B0、Swin Transformer）在四种BI-RADS乳腺密度分组及二元（脂肪型vs致密型）分组下的表现，并用max-min差异度量量化亚组公平性。结果显示随密度升高性能持续下降，致密型退化最大；密度相关差异是架构无关的，但幅度随主干而异，DenseNet121在特异度差异上最窄。
- [Analyzing fairness of an X-ray image classification model.](https://europepmc.org/article/MED/43171961) · 建议纳入，待审核 · `p-bf0e7d6f36fa6ca62f72`
  对MIDRC的5999张胸部X光片（5095例患者）训练COVID-19与非COVID-19分类器进行公平性审计：未缓解模型按性别无差异，但族裔人口统计学均差达48.0个百分点（黑人敏感度83.6%，白人38.9%），模型放大患病率差异1.57倍；移除族裔输入使差异减半，图像特征仍可分族裔（探针AUC 0.69–0.74）；比较Fairlearn与AIF360的19种缓解配置及四种输入消融，多数缓解以“向下拉平”为代价，无一提升最差组敏感度，序贯缓解均不优于单一组件的组合，两库配置相同时预测一致。
- [Explainable and Fair Deep Learning for TrustworthyIntelligent Systems: A Comprehensive Survey of Methods, Evaluation,and Responsible AI](https://europepmc.org/article/PPR/PPR1397420) · 机器建议排除，待抽查 · `p-f90bb742a5867749de8e`
  该系统综述以PRISMA式筛选纳入50篇研究，围绕可解释性、公平性与责任治理三方面梳理可信深度学习，涵盖事后归因、内在可解释架构、Transformer机制可解释性，以及前/中/后处理阶段的偏见缓解与审计协议，并提出四层可信框架与六维评估矩阵。
- [Fair Multi-Dimensional Classification](https://arxiv.org/abs/2612.06947) · 机器建议排除，待抽查 · `p-6d89652e27e08c40b404`
  提出FARM，面向多维分类的类别级与维度级最坏情况公平性，利用结构语义知识原型和跨维度依赖，为代表性不足类别提供更稳定表示。
- [Demographic-aware self-supervised anomaly detection pretraining for equitable rare cardiac diagnosis.](https://europepmc.org/article/MED/43165999) · 建议纳入，待审核 · `p-27e32afe52bc77a2a2f3`
  提出两阶段心电（ECG）AI框架：先以掩码重建与患者属性预测进行人口学感知的自监督异常检测预训练，再用非对称损失微调多标签分类，并输出异常定位图；在超百万例ECG队列上报告罕见异常AUROC 94.7%、常见-罕见性能差距缩小73%，在年龄与性别组间保持一致的诊断准确度。
- [Participant-aware nested benchmarking of the Istanbul Parkinson's speech-feature dataset: leakage, sex confounding and group weighting schemes.](https://pubmed.ncbi.nlm.nih.gov/43202418/) · 建议纳入，待审核 · `p-464815a7ac251042ddf3`
  对Istanbul帕金森语音特征数据集进行参与者级嵌套交叉验证基准评测，量化记录级划分导致的泄漏与性别混杂，并比较组加权、PCA与筛选流程。结果显示严格参与者级下ROC-AUC约0.870，记录级划分虚高约0.103；性别单独AUC为0.582，男性特异性更低。
- [Beyond Leaderboard Utility: Auditing Copy Risk, Fairness and Validity in Synthetic Clinical Tabular Data with EHRGen](https://europepmc.org/article/PPR/PPR1388540) · 建议纳入，待审核 · `p-15aec226f97e19f1c64d`
  提出EHRGen及差分隐私变体EHRGen-DP，用于混合型临床表格数据合成，并在MIMIC-IV/MIMIC-CXR数据上以统一审计协议评估保真度、效用、复制风险、公平性与有效性；报告亚组AUC和均衡赔率差距等公平性指标。
- [FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening.](https://europepmc.org/article/MED/43165304) · 建议纳入，待审核 · `p-5d12e7cc8199cad0dd54`
  提出FairVision研究：系统评估2D与3D眼科影像模型在种族、性别、族裔等受保护属性上的公平性，发现显著偏差；提出公平身份缩放（FIS）方法以同时提升总体性能与公平性，并发布含3万受试者、2D/3D影像与六类人口属性的Harvard-FairVision数据集。
- [Evaluating Screening and DoxyPEP Interventions for Syphilis-HIV Co-infection in Men Who Have Sex with Men in Los Angeles County](https://www.medrxiv.org/content/10.64898/2026.12.08.26369935v1) · 机器建议排除，待抽查 · `p-2a0022f7545d1d9ab605`
  该研究使用个体级动态传播仿真模型，评估洛杉矶县MSM人群中扩大梅毒筛查、多西环素暴露后预防（DoxyPEP）及组合策略在2027—2035年的健康与经济效果，并比较按就医参与度靶向策略的成本效益。
- [The Diagnostic Accuracy of a Deep Learning Lung Auscultation Model for Tuberculosis Screening](https://www.medrxiv.org/content/10.64898/2026.12.02.26369522v1) · 待核验 · `p-1a106959bf00f1472fba`
  在菲律宾、越南、乌干达和南非四个高负担国家招募疑似结核成年人，用数字听诊器采集20个胸部位置肺音，训练半监督自编码器及基于HeAR嵌入的深度学习分类模型，并在留出测试集评估结核筛查诊断准确性，同时按HIV感染与糖尿病亚组报告敏感度与特异度。
- [Growing Old in Latent Space: Auditing Condition-Specific Reliance on Age in Emergency Triage with VAE-LLM Counterfactuals](https://arxiv.org/abs/2612.16769) · 建议纳入，待审核 · `p-356d0a6231fa59601765`
  该研究将配对反事实审计方法适配到年龄维度，用Transformer-VAE为MIMIC-IV中急诊分诊患者生成年龄+40岁的反事实对照，并保持病历文本仅年龄字段变化；微调的分诊 acuity 模型在自杀意念与精神病性激越两类条件下对年长对照者出现分诊不足，消融显示年龄标签提高紧急度，而年龄典型生命体征（主要是心率）降低紧急度。
- [Concurrent agreement between a smartphone-based and a wearable sensor system for postural sway analysis in the assessment of individuals with acute vertigo](https://www.medrxiv.org/content/10.64898/2026.12.15.26370394v1) · 待分析／证据不足 · `p-42575ae9ec642316a935`
- [Estrogen receptor as an accessible prognostic marker for endometrial carcinoma in resource-limited settings: a Chinese multicenter study within the ESGO/ESTRO/ESP risk stratification.](https://europepmc.org/article/MED/43208969) · 待分析／证据不足 · `p-4fc746b664c063db0f57`
- [Chest X-Ray Counterfactual Generation via Linear Editing and Inversion of Foundation Model Embeddings](https://arxiv.org/abs/2612.20607) · 待分析／证据不足 · `p-5d5a321520799497f1ba`
- [Design and validation of a responsible artificial intelligence-based system for the referral of diabetic retinopathy patients.](https://pubmed.ncbi.nlm.nih.gov/41399713/) · 待核验 · `p-763e596269be25e1780a`
  提出 RAIS-DR 负责任糖网筛查系统，含预处理、质量评估与三类 DR 分类卷积模型，并在 1046 例本地数据上与 EyeArt 比较；报告可转诊 DR 与全因可转诊的 F1、准确率、特异度提升，并按人口学子组用 DI、EOD 衡量公平性，发现激光治疗史相关的假阳性。
- [Causal relationships between weather variables can hinder model-based inference of their effects on disease transmission.](https://www.medrxiv.org/content/10.64898/2026.12.14.26370434v1) · 待分析／证据不足 · `p-942d574600538733bf8d`
- [Cardiac Medication Exposure and Long-Term Outcomes in Patients with Fontan Circulation: Insights from the Pediatric Heart Network Fontan Cohort](https://www.medrxiv.org/content/10.64898/2026.12.10.26370187v1) · 待分析／证据不足 · `p-99b53383b9a926fecaba`
- [Primary and community care service use and hospitalisation among people with dementia in England and Wales in the last three months of life: a mixed-methods secondary analysis](https://www.medrxiv.org/content/10.64898/2026.12.15.26370438v1) · 待分析／证据不足 · `p-f09c171832102cbf3f26`
- [Disparities in Oropharyngeal Squamous Cell Carcinoma Incidence and Mortality Trends by Sex and Appalachian Status](https://www.medrxiv.org/content/10.64898/2026.12.16.26370682v1) · 待分析／证据不足 · `p-f67e8fa3404ab00165cc`
- [MRI-based dental maturity in newborns reflects prenatal exposures and predicts timing of primary tooth eruption.](https://pubmed.ncbi.nlm.nih.gov/43153520/) · 待分析／证据不足 · `p-1bc548328902f33c5221`
- [Subthalamic Deep Brain Stimulation Modulates Disparity-Driven but not Blur-Driven Vergence in Parkinsons Disease](https://www.medrxiv.org/content/10.64898/2026.12.10.26370184v1) · 待分析／证据不足 · `p-3fabd793c0818b4df6fd`
- [Renal function adjusted pTau217 improves diagnostic performance and cost-efficiency for detection of amyloid pathology](https://www.medrxiv.org/content/10.64898/2026.12.15.26370568v1) · 待分析／证据不足 · `p-72cfb9f450fa269dd043`
- [Endovascular Thrombectomy vs Standard Medical Management for Acute Posterior Cerebral Artery Occlusion Stroke: A Multicenter Registry.](https://europepmc.org/article/MED/43191935) · 待分析／证据不足 · `p-d6f1b2f9fb7174237bc3`
- [Analytical And Workflow Performance Of The Beckman Coulter Dxi 9000 With Lumi-Phos Pro: A 36-Assay Paired Comparison With The Dxi 800](https://www.medrxiv.org/content/10.64898/2026.12.17.26370721v1) · 待分析／证据不足 · `p-f5f27bb014539dd71a16`
- [Artificial Intelligence in Cancer and Infectious Diseases Therapeutics: Current State-of-the-Art, Challenges, and Perspectives.](https://europepmc.org/article/MED/43208129) · 待分析／证据不足 · `p-056cb592f7d4542ff473`
- [Machine Learning to Assess Stimulant Therapy Risk for Stimulant Use Disorder.](https://europepmc.org/article/MED/43186166) · 待分析／证据不足 · `p-a604b406485c915ee207`
- [Trustworthy multilevel information fusion for glioma prognosis: A systematic survey and meta-analysis of data, architectures, evaluation, and clinical translation.](https://europepmc.org/article/MED/43204984) · 待分析／证据不足 · `p-f29510fa2cdf66c12a4f`
- [Comparative Effects of Pilates, Cognitive Behavioral Therapy, and Their Combination on Serum Cortisol Levels among University Undergraduate Students: A Randomized Controlled Trial Protocol](https://www.medrxiv.org/content/10.64898/2026.12.07.26369890v1) · 待分析／证据不足 · `p-29a5781ba845434bf785`
- [A healthy food prescription incentive program did not improve glycemia in adults with diabetes and food insecurity: A pragmatic randomized controlled trial](https://www.medrxiv.org/content/10.64898/2026.12.16.26370574v1) · 待分析／证据不足 · `p-37da09d1af98ebc68e36`
- [An Ontology Extension for Reproducible Workflow Energy and Carbon Accounting](https://arxiv.org/abs/2612.20123) · 待分析／证据不足 · `p-7c93264159a8db732f22`
- [Effectiveness of typhoid conjugate vaccine among children after national introduction in Malawi: a test-negative design study](https://www.medrxiv.org/content/10.64898/2026.12.09.26370017v1) · 待分析／证据不足 · `p-7dae8ee0d88fe364ba94`
- [Sleep staging from smartphone audio: the Sleep Cycle algorithm against at-home polysomnography in a community and clinical sample](https://www.medrxiv.org/content/10.64898/2026.12.17.26370749v1) · 待分析／证据不足 · `p-93a4107722dfc3ba4aaa`
- [Untargeted plasma metabolomic profiling of cognitive impairment in an elderly Latino community-based cohort](https://www.medrxiv.org/content/10.64898/2026.12.17.26370803v1) · 待分析／证据不足 · `p-c3632b532826981f9941`
- [Peer Navigation to Prevent Engagement Failure for Youth with HIV: A Randomized Clinical Trial](https://www.medrxiv.org/content/10.64898/2026.12.08.26369936v1) · 待分析／证据不足 · `p-e8aa0c987ccbff4fb5be`
- [Brazilian clinicians' perspectives on bacteriophage therapy for bacterial infections: awareness, acceptance, and implementation requirements](https://www.medrxiv.org/content/10.64898/2026.12.14.26370421v1) · 待分析／证据不足 · `p-fe7ba077c4a7e0672126`
- [Continual learning in oncology AI: A framework for safe clinical translation.](https://pubmed.ncbi.nlm.nih.gov/43063946/) · 待分析／证据不足 · `p-28adaf06b29241ce8db3`
- [Simple linear models match automated machine learning and a tabular foundation model for detecting cognitive impairment from routine clinical data](https://www.medrxiv.org/content/10.64898/2026.12.09.26370043v1) · 待分析／证据不足 · `p-373d2deb926fa8c56efa`
- [Hospital Sanitation and Hand Hygiene in Accra: Functionality, Management, and User Experience](https://www.medrxiv.org/content/10.64898/2026.12.10.26370197v1) · 待分析／证据不足 · `p-58e03f0af971ba68118a`
- [BioJudge-Stress: Gold-Anchored Stress Tests of Small LLM Verifiers for Biomedical Question Answering](https://www.medrxiv.org/content/10.64898/2026.12.08.26369979v1) · 待分析／证据不足 · `p-7b2816f19508f673728c`
- [Disability, Chronic Pain, and Opioid Use Disorder Treatment Disparities: A National Cohort Analysis from the All of Us Research Program](https://www.medrxiv.org/content/10.64898/2026.08.09.26359632v2) · 待分析／证据不足 · `p-7f53403610a18e6008ff`
- [Prioritized or Uniform? Strengthening Health Equity Considerations for Public Health Emergency Preparedness - An environmental scan](https://www.medrxiv.org/content/10.64898/2026.12.15.26370277v1) · 待分析／证据不足 · `p-81f89ee9086bb86ad940`
- [Self-rated health perception bias reveals biological and disease risk heterogeneity](https://www.medrxiv.org/content/10.64898/2026.12.16.26369929v1) · 待分析／证据不足 · `p-90a2cb190412486e4667`
- [Global Liver Cancer Incidence and Mortality in 2024: National Rankings and Age-Specific Patterns](https://www.medrxiv.org/content/10.64898/2026.12.12.26370310v1) · 待分析／证据不足 · `p-a300e0c80ded9c268f04`
- [Examining the 'last mile of non-institutional deliveries in India: An analysis of state-level trends across three rounds of the National Family Health Survey (NFHS-4 to NFHS-6)](https://www.medrxiv.org/content/10.64898/2026.12.14.26370402v1) · 待分析／证据不足 · `p-bc41e0d880ef0a2bbd92`
- [Aperiodic neural activity predicts the effect of dopaminergic medication on Parkinson's disease symptom laterality](https://www.medrxiv.org/content/10.64898/2026.12.14.26370410v1) · 待分析／证据不足 · `p-c6a1a1fe63381f5258b7`
- [Repeat instability in the male germline shapes human variation](https://www.medrxiv.org/content/10.64898/2026.12.13.26369955v1) · 待分析／证据不足 · `p-cb22817274b80ff7f95d`
- [Practice heterogeneity accompanying the rising use of proton therapy for paediatric patients: a nationwide study in France, 2006-2021](https://www.medrxiv.org/content/10.64898/2026.12.15.26370119v1) · 待分析／证据不足 · `p-e6830a5547dabee69360`
- [Geometric Signatures in Electronic Health Records Reveal Undiagnosed Hypermobile Ehlers-Danlos Syndrome](https://www.medrxiv.org/content/10.64898/2026.12.14.26370425v1) · 待分析／证据不足 · `p-e978927e666775314b47`
- [Artificial Intelligence for Predicting and Mitigating Adolescent Risky Behaviors: A Scoping Review.](https://europepmc.org/article/MED/43151451) · 待分析／证据不足 · `p-24c2d691539ee58fb485`
- [Trustworthy AI in High-Risk Sectors: A Systematic Review of Methods, Regulatory Alignment and Barriers to Compliance](https://europepmc.org/article/PPR/PPR1392892) · 待分析／证据不足 · `p-70f24042ec4d4b530730`
- [LLM-as-a-judge in healthcare: a scoping review and the MedJUDGE framework.](https://pubmed.ncbi.nlm.nih.gov/43192687/) · 待分析／证据不足 · `p-c3ec381e2e5076241081`
- [Screening hospital discharge letters with scalable natural language processing flags potentially inappropriate discharge antibiotic prescriptions for review.](https://pubmed.ncbi.nlm.nih.gov/43206404/) · 待分析／证据不足 · `p-d90b6dde1219d51f66ea`
- [AI governance frameworks for prediction models in healthcare: A scoping review.](https://europepmc.org/article/MED/43207646) · 待分析／证据不足 · `p-3819c7e547349a80a5bb`
- [Women's Attitudes, Associated Factors, and Preferences Toward the Application of Artificial Intelligence in Mammography-Based Breast Cancer Screening: Scoping Review.](https://europepmc.org/article/MED/43197701) · 待分析／证据不足 · `p-ba74d224cd4e96d8f523`
- [Interventions to improve retention in HIV care: a systematic review and network meta-analysis of randomised controlled trials](https://www.medrxiv.org/content/10.64898/2026.04.18.26351146v2) · 待分析／证据不足 · `p-8ab6d8af1fb9affed5c6`

## In-processing Mitigation

- [Fair Multi-Dimensional Classification](https://arxiv.org/abs/2612.06947) · 机器建议排除，待抽查 · `p-6d89652e27e08c40b404`
  提出FARM，面向多维分类的类别级与维度级最坏情况公平性，利用结构语义知识原型和跨维度依赖，为代表性不足类别提供更稳定表示。
- [Demographic-aware self-supervised anomaly detection pretraining for equitable rare cardiac diagnosis.](https://europepmc.org/article/MED/43165999) · 建议纳入，待审核 · `p-27e32afe52bc77a2a2f3`
  提出两阶段心电（ECG）AI框架：先以掩码重建与患者属性预测进行人口学感知的自监督异常检测预训练，再用非对称损失微调多标签分类，并输出异常定位图；在超百万例ECG队列上报告罕见异常AUROC 94.7%、常见-罕见性能差距缩小73%，在年龄与性别组间保持一致的诊断准确度。
- [Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping](https://arxiv.org/abs/2612.26318) · 机器建议排除，待抽查 · `p-4a4e5a5470bd06d7ee20`
  提出概念不变微调（CIFT），在放射基础模型内部定位并惩罚模型对具名混淆概念（如把胸管当作气胸证据）的依赖；在222个自然混淆的胸片分类任务及两个临床报告生成模型中提升平衡诊断判别、保持总体性能并跨医院迁移。
- [Characterization and Fast Simulation of Geometric Distortions in Low-Field MRI for Machine Learning Applications](https://arxiv.org/abs/2612.24881) · 待分析／证据不足 · `p-555c62ac47a1f715c985`

## Mitigation with Unverified Stage

- [Analyzing fairness of an X-ray image classification model.](https://europepmc.org/article/MED/43171961) · 建议纳入，待审核 · `p-bf0e7d6f36fa6ca62f72`
  对MIDRC的5999张胸部X光片（5095例患者）训练COVID-19与非COVID-19分类器进行公平性审计：未缓解模型按性别无差异，但族裔人口统计学均差达48.0个百分点（黑人敏感度83.6%，白人38.9%），模型放大患病率差异1.57倍；移除族裔输入使差异减半，图像特征仍可分族裔（探针AUC 0.69–0.74）；比较Fairlearn与AIF360的19种缓解配置及四种输入消融，多数缓解以“向下拉平”为代价，无一提升最差组敏感度，序贯缓解均不优于单一组件的组合，两库配置相同时预测一致。
- [Explainable and Fair Deep Learning for TrustworthyIntelligent Systems: A Comprehensive Survey of Methods, Evaluation,and Responsible AI](https://europepmc.org/article/PPR/PPR1397420) · 机器建议排除，待抽查 · `p-f90bb742a5867749de8e`
  该系统综述以PRISMA式筛选纳入50篇研究，围绕可解释性、公平性与责任治理三方面梳理可信深度学习，涵盖事后归因、内在可解释架构、Transformer机制可解释性，以及前/中/后处理阶段的偏见缓解与审计协议，并提出四层可信框架与六维评估矩阵。
- [FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening.](https://europepmc.org/article/MED/43165304) · 建议纳入，待审核 · `p-5d12e7cc8199cad0dd54`
  提出FairVision研究：系统评估2D与3D眼科影像模型在种族、性别、族裔等受保护属性上的公平性，发现显著偏差；提出公平身份缩放（FIS）方法以同时提升总体性能与公平性，并发布含3万受试者、2D/3D影像与六类人口属性的Harvard-FairVision数据集。

## Post-processing Mitigation

- [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1391583) · 建议纳入，待审核 · `p-7bd9e5d41f066de515c9`
  在MIMIC-IV与eICU-CRD上评估ICU死亡预测模型的校准、事后重校准、选择性预测及亚组可靠性，发现亚裔/西班牙裔与老年患者存在校准误差与转诊偏差，并提出分组感知温度缩放以缓解差异扩大。
- [Do Clinical Prediction Models Know What They Don’t Know? Calibration, Selective Prediction, and Subgroup Reliability for ICU Mortality](https://europepmc.org/article/PPR/PPR1389303) · 建议纳入，待审核 · `p-85950b995e18cbdbcd47`
  该研究在MIMIC-IV ICU死亡率预测中系统评估逻辑回归、XGBoost和多层感知机的校准、事后重校准、选择性预测及亚组可靠性，发现族裔间校准误差显著不等，重校准未均匀缩小差距，且高不确定性转诊存在年龄与族裔偏差。
- [Analyzing fairness of an X-ray image classification model.](https://europepmc.org/article/MED/43171961) · 建议纳入，待审核 · `p-bf0e7d6f36fa6ca62f72`
  对MIDRC的5999张胸部X光片（5095例患者）训练COVID-19与非COVID-19分类器进行公平性审计：未缓解模型按性别无差异，但族裔人口统计学均差达48.0个百分点（黑人敏感度83.6%，白人38.9%），模型放大患病率差异1.57倍；移除族裔输入使差异减半，图像特征仍可分族裔（探针AUC 0.69–0.74）；比较Fairlearn与AIF360的19种缓解配置及四种输入消融，多数缓解以“向下拉平”为代价，无一提升最差组敏感度，序贯缓解均不优于单一组件的组合，两库配置相同时预测一致。
- [Continual learning in oncology AI: A framework for safe clinical translation.](https://pubmed.ncbi.nlm.nih.gov/43063946/) · 待分析／证据不足 · `p-28adaf06b29241ce8db3`

## Pre-processing Mitigation

- [Analyzing fairness of an X-ray image classification model.](https://europepmc.org/article/MED/43171961) · 建议纳入，待审核 · `p-bf0e7d6f36fa6ca62f72`
  对MIDRC的5999张胸部X光片（5095例患者）训练COVID-19与非COVID-19分类器进行公平性审计：未缓解模型按性别无差异，但族裔人口统计学均差达48.0个百分点（黑人敏感度83.6%，白人38.9%），模型放大患病率差异1.57倍；移除族裔输入使差异减半，图像特征仍可分族裔（探针AUC 0.69–0.74）；比较Fairlearn与AIF360的19种缓解配置及四种输入消融，多数缓解以“向下拉平”为代价，无一提升最差组敏感度，序贯缓解均不优于单一组件的组合，两库配置相同时预测一致。
- [Chest X-Ray Counterfactual Generation via Linear Editing and Inversion of Foundation Model Embeddings](https://arxiv.org/abs/2612.20607) · 待分析／证据不足 · `p-5d5a321520799497f1ba`
- [Trustworthy multilevel information fusion for glioma prognosis: A systematic survey and meta-analysis of data, architectures, evaluation, and clinical translation.](https://europepmc.org/article/MED/43204984) · 待分析／证据不足 · `p-f29510fa2cdf66c12a4f`
- [Characterization and Fast Simulation of Geometric Distortions in Low-Field MRI for Machine Learning Applications](https://arxiv.org/abs/2612.24881) · 待分析／证据不足 · `p-555c62ac47a1f715c985`
- [Simple linear models match automated machine learning and a tabular foundation model for detecting cognitive impairment from routine clinical data](https://www.medrxiv.org/content/10.64898/2026.12.09.26370043v1) · 待分析／证据不足 · `p-373d2deb926fa8c56efa`
- [Predictive Models for Early Detection of Adverse Health Outcomes in Primary Care Nursing: Scoping Review.](https://europepmc.org/article/MED/43165711) · 待分析／证据不足 · `p-78ec267ba659675e83fd`
- [Trustworthy AI in High-Risk Sectors: A Systematic Review of Methods, Regulatory Alignment and Barriers to Compliance](https://europepmc.org/article/PPR/PPR1392892) · 待分析／证据不足 · `p-70f24042ec4d4b530730`
- [Women's Attitudes, Associated Factors, and Preferences Toward the Application of Artificial Intelligence in Mammography-Based Breast Cancer Screening: Scoping Review.](https://europepmc.org/article/MED/43197701) · 待分析／证据不足 · `p-ba74d224cd4e96d8f523`
- [Diabetic Retinopathy Screening in Primary Care: A Narrative Review of Current Evidence, Teleophthalmology, and Artificial Intelligence.](https://europepmc.org/article/MED/43180690) · 待分析／证据不足 · `p-95069967279e5a57536c`

## 待分类

- [From Local Predictors to a Hybrid EuroSCORE II: Development and Validation of an Adapted Risk Model for Isolated Coronary Artery Bypass Grafting in Algeria](https://www.medrxiv.org/content/10.64898/2026.12.15.26370524v1) · 机器建议排除，待抽查 · `p-018b66f38c6dfddff35c`
  在阿尔及利亚单中心252例孤立CABG患者中评估EuroSCORE II等国际风险模型的校准，并用Firth惩罚回归整合本地预测因子构建混合EuroSCORE II，改善院内死亡预测的区分度与校准。
- [Causal Machine Learning for Radiation Risk Estimation: A Proof-of-Principle Application to Mortality in Japanese Atomic-Bomb Survivors](https://www.medrxiv.org/content/10.1101/2025.09.03.25335009v2) · 机器建议排除，待抽查 · `p-25ad9cf7b443cb3a19b3`
  该文将因果森林双重/去偏机器学习（CF-DML）应用于日本原子弹幸存者寿命研究数据，估计全因与实体癌死亡率的辐射剂量因果效应，并与泊松广义线性模型比较，辅以混杂敏感性分析。全文聚焦因果剂量-反应估计，未涉及算法公平性或亚组差异问题。
- [Substantive-Model-Compatible Multiple Imputation for Cox Regression with a Diverging Number of Covariates.](https://europepmc.org/article/MED/43163942) · 机器建议排除，待抽查 · `p-2896c628617cf81aab44`
  提出面向协变量维数随样本量发散的Cox回归缺失协变量半参数多重插补框架，结合SMC-FCS、拒绝采样与岭正则化后验抽样，并建立合并估计量的渐近性质；模拟与波士顿肺癌生存队列应用显示有限样本性能。
- [Prediction of Early Thrombosis After Adult Liver Transplantation: Development and Internal Evaluation of Regression and Machine Learning Models](https://europepmc.org/article/PPR/PPR1389512) · 机器建议排除，待抽查 · `p-295c61ad61d9eb154ec3`
  该研究针对成人肝移植术后7天内超声检出的早期血栓，基于143例回顾性队列开发并内部评估了5个回归与机器学习预测模型，使用SHAP解释，并探索血栓与术后住院时长等恢复指标的关联。
- [Deep learning-based discovery of chronic and acute inflammation as histomorphological biomarkers of pathologic complete response to neoadjuvant chemoradiotherapy in locally advanced rectal cancer.](https://europepmc.org/article/MED/43211774) · 机器建议排除，待抽查 · `p-3a5b515d9b121066a163`
  该研究利用Phikon-v2基础模型分析213例局部进展期直肠癌治疗前活检全切片图像，预测新辅助放化疗后病理完全缓解；模型平均AUC 0.84、平衡准确率0.85，优于临床变量基线（AUC 0.65），并经病理医师复核识别出慢性炎症与粒细胞浸润为主要组织形态学标志物。
- [Evaluation of Outpatient Antibiotic Prescribing Patterns Using the 2023 WHO AWaRe Classification in a Tertiary Care Teaching Hospital in Sana'a, Yemen: A Cross-Sectional Study](https://www.medrxiv.org/content/10.64898/2026.12.02.26369545v1) · 机器建议排除，待抽查 · `p-4a53eb04831bd4d79ada`
  该横断面研究评估也门萨那某三级教学医院门诊抗生素处方模式，使用WHO/INRUD核心处方指标与2023 WHO AWaRe分类，比较儿科（&lt;18岁）与非儿科患者的Access/Watch/Reserve处方差异，发现儿童接受Watch类广谱抗生素的比值比为2.80。
- [OnEdge-Net: A Pre-Deployment Quantization-Triage Safety Audit and Feasibility Study for Edge Pneumonia Screening in Low-Resource Clinical Settings](https://europepmc.org/article/PPR/PPR1389117) · 机器建议排除，待抽查 · `p-4af4fd1786ed9af95fec`
  提出 OnEdge-Net 轻量 CNN（54,213 参数）用于低资源环境离线胸片肺炎筛查，报告 AUC 0.957，并审计两种边缘部署失效：int8 量化使近边界病例向低级别下移；在尼日利亚本地数据集零样本特异性降至 0.203，Grad-CAM 溯源为边框/标记捷径学习；提出零重训升级人工复核带。
- [Cross-site major depressive disorder identification from resting-state fMRI via Invariant Hypergraph Neural Diffusion.](https://pubmed.ncbi.nlm.nih.gov/43160565/) · 机器建议排除，待抽查 · `p-6983bbca348a061883df`
  提出不变超图神经扩散（IHND）框架，用于静息态fMRI跨站点重性抑郁障碍识别：以时间导数乘积构建含二阶与三区域交互的超图，通过超边分解与跨站点捷径干预分离站点相关模式。在3001名被试上，跨站点与受控偏移比较优于对比方法，探针显示站点可预测性降低、诊断可预测性提高，并给出可解释的脑区与超边基元。
- [Deep Learning of SEEG High-Frequency Oscillations Predicts Postsurgical Seizure Outcomes Best in Lesional Epilepsy](https://www.medrxiv.org/content/10.64898/2026.12.16.26370483v1) · 机器建议排除，待抽查 · `p-6c86e749f2dc7b1a0f85`
  该研究基于121例药物难治性局灶性癫痫患者的立体定向脑电图（SEEG）高频振荡/棘波特征，构建双分支卷积神经网络预测术后癫痫持续发作，并在中美两个中心外部验证，同时按MRI可见病灶及病理病因进行亚组性能比较。
- [UPFinder-beta, a large language model to automatically classify food processing levels and identify ultra-processed foods in NHANES according to the Nova framework: a cross-sectional validation study](https://www.medrxiv.org/content/10.64898/2026.12.07.26369905v1) · 机器建议排除，待抽查 · `p-73c577b3ed088e600b3e`
  该研究开发并评估了UPFinder-beta（基于Llama-3.2-1B微调）大语言模型，用于按Nova框架自动判定NHANES 24小时膳食回顾中食物的加工等级并识别超加工食品及其18个亚组，报告了94.4%至97.9%的分类准确率，并分析超加工食品能量占比与五种心血管代谢疾病的关联。
- [Confound-Aware Phishing-Domain Detection on Certificate-Transparency Streams](https://arxiv.org/abs/2612.17509) · 机器建议排除，待抽查 · `p-79fe2dc2ee30714bd35a`
  本文针对证书透明度（CT）流中的钓鱼域名检测，提出“测量-去除”的混杂感知评估协议，用信息论指标量化语料构建造成的伪信号（如字符串长度、熵、TLD 混合），并评估字符级词法模型与五信号多模态融合；结果显示约三分之二的朴素准确率来自语料构造，注册年龄匹配后基础设施特征的增益大幅缩小。
- [Pre-Infection Brain Structure Carries Little Information About Post-COVID Condition Whereas Depression and Anxiety Predict It: A Population-Based Cohort Study in the German National Cohort (NAKO)](https://www.medrxiv.org/content/10.64898/2026.09.09.26362611v3) · 机器建议排除，待抽查 · `p-8ebea4e5ce0d4c6d28bd`
  在德国国家队列（NAKO）8462名感染者中，用感染前十种模态（九个脑MRI结构区块、基线精神健康、人口学及生物医学与社会经济域）构建堆叠集成模型预测新冠后状态（PCC）。基线精神健康是最强预测因子（特征重要性37.0%，单独ROC-AUC 0.640），脑MRI各区块接近随机（ROC-AUC 0.497-0.524），多模态模型ROC-AUC 0.664，非影像四模态版本可迁移。
- [CHARMS and PROBAST+AI: an updated template for Data Extraction and Risk of Bias Assessment in systematic reviews of prediction models](https://www.medrxiv.org/content/10.64898/2026.08.26.26361189v2) · 机器建议排除，待抽查 · `p-924cebecd0e2a9924572`
  该文介绍更新版CHARMS与PROBAST+AI Excel模板，用于系统评价中临床预测模型（含AI/ML方法）的数据提取与偏倚风险评估，新增模型开发质量与评价偏倚分离、预处理、类别不平衡与校准、数据泄漏等评估项，并自动生成汇总表和汇总图。
- [Developing accurate risk prediction models using biased electronic health record data](https://arxiv.org/abs/2612.08273) · 机器建议排除，待抽查 · `p-959267aaebedc60e3728`
  提出一种半参数风险预测方法：利用基模型风险估计约束似然最大化以保证校准，并通过匹配外部源数据子集使其更接近目标人群，从而在存在 EHR 数据偏倚时更准确评估外部预测因子；以模拟和 Penn Mammography Cohort 乳腺癌研究验证。
- [Large-scale evaluation of \[&lt;sup&gt;18&lt;/sup&gt;F\]FET PET radiomics for the characterization of IDH mutation status in newly diagnosed gliomas.](https://europepmc.org/article/MED/43199688) · 机器建议排除，待抽查 · `p-a4cef9899f67de4921db`
  该研究在702例新诊断胶质瘤患者中构建\[18F\]FET PET放射组学流程预测IDH突变状态，评估ComBat特征级与GAN图像级数据协调、纳入无摄取病灶及患者年龄对跨扫描仪鲁棒性的影响，AUC可达0.80-0.83。
- [Fast α-synuclein seeding kinetics and amyloid-β co-pathology predict accelerated cognitive decline in Parkinson's Disease: A Cross-Sectional and Longitudinal Analysis](https://www.medrxiv.org/content/10.64898/2026.12.07.26369817v1) · 机器建议排除，待抽查 · `p-e056b2f58879ef642111`
  该研究基于PPMI队列，分析帕金森病患者脑脊液α-突触核蛋白种子扩增试验动力学（TTT）与AD生物标志物的横断面及纵向关联，发现快速TTT与Aβ阳性并存亚型认知下降更快，用于生物标志物分型。
- [Age estimation using thoracic bone attenuation on multidetector computed tomography: A multivariable regression study in an Egyptian sample.](https://pubmed.ncbi.nlm.nih.gov/43205081/) · 机器建议排除，待抽查 · `p-e0f2a02a6316c48fa3a8`
  该研究基于240例胸部MDCT测量7个骨性部位的CT衰减值，建立性别合并及性别特异性多变量年龄估计模型，并采用留一交叉验证评估预测误差与年龄相关偏差。
- [Early dynamic arterial blood gas trajectories to identify clinical phenotypes and predict outcomes in acute hypoxemic respiratory failure: A retrospective cohort study.](https://pubmed.ncbi.nlm.nih.gov/42636614/) · 机器建议排除，待抽查 · `p-e8d8cb125334865da863`
  该单中心回顾性队列纳入2793例急性低氧性呼吸衰竭患者，基于入ICU 24小时内动脉血气动态轨迹用K-means聚类识别三种临床表型，并以Kaplan-Meier、Cox回归和C-index评估其与28天死亡率的关联及增量预测价值。
- [Multimodal integration reveals complementary imaging and genetic predictors of coronary artery disease risk](https://www.medrxiv.org/content/10.1101/2025.10.09.25337677v2) · 机器建议排除，待抽查 · `p-0db6894e83f72116ce4f`
  该研究开发多模态AI框架，整合多器官MRI、遗传风险评分、代谢生物标志物、心电图及人口学数据，用于预测UK Biobank队列5年新发冠心病风险；发现心脏MRI与遗传信息具有互补预测价值，但未开展算法公平性分析。
- [Defining data-driven synovial pathotypes in psoriatic arthritis through multi-modal histology and machine learning (The PSYNOVIUM Study)](https://www.medrxiv.org/content/10.64898/2026.11.06.26367442v2) · 机器建议排除，待抽查 · `p-6bbdf44a4aebb2ffa33c`
  该研究对61例关节炎患者（含PsA）的超声引导滑膜活检进行多模态染色与数字病理定量，用无监督层次聚类定义出PsA特异的三种滑膜病理型（致密髓系、纤维基质、血管淋巴），并关联临床活动度与治疗反应。
- [Android-Based Explainable AI for Coexisting Anemia and Platelet Disorder Diagnosis Using CBC Data](https://www.medrxiv.org/content/10.64898/2026.12.05.26369631v1) · 机器建议排除，待抽查 · `p-8f1efcb6c5f1e8ca8aff`
  该研究基于4000例血常规（CBC）数据构建三任务多输出机器学习框架，同时预测贫血类型、贫血严重程度和血小板异常，比较KNN、SVM、逻辑回归与随机森林，并用SHAP解释特征，最终部署为离线安卓应用（推理141ms）。
- [Therapeutic uncertainty across EMA indications for elexacaftor-tezacaftor-ivacaftor and vanzacaftor-tezacaftor-deutivacaftor: an Italian Cystic Fibrosis Registry cross-sectional study.](https://pubmed.ncbi.nlm.nih.gov/43140991/) · 机器建议排除，待抽查 · `p-9504d3c520c416f95778`
  基于意大利囊性纤维化登记库2023年数据，用自动化R流程整合EMA/FDA标签、真实世界证据和体外功能数据，对ETI与VTD的基因型层面治疗反应性进行分层，发现少数基因型仍存在治疗不确定性，并提出可逐步补充证据的策略。
- [Epilepsy Mutations Database: A Clinically Phenotyped, Mechanistically Annotated, and Precision-Therapeutic Resource for Monogenic Epilepsies](https://www.medrxiv.org/content/10.64898/2026.12.07.26369874v1) · 机器建议排除，待抽查 · `p-bade700e483127fb7538`
  该文介绍一个开放获取的单基因癫痫突变数据库，整合了300个致病变异、213个基因、362篇文献和2398例临床病例，并进行了机制分类、表型富集、药物安全警示及精准治疗可及性分析。
- [Quantifying bias in exposure–outcome association estimates induced by percentile-binning anonymization: a simulation and cross- database study using the INSPIRE perioperative dataset](https://europepmc.org/article/PPR/PPR1387361) · 机器建议排除，待抽查 · `p-bcd70b3818c986dac79b`
  该研究在MIMIC-IV围术期ICU数据上复现INSPIRE的百分位分箱匿名化方案，用logistic回归与Cox模型评估六个暴露—结局关联，量化截断与量化对效应估计的偏倚，并以INSPIRE外部数据核对。
- [Perspectives on designing and evaluating trustworthy AI for consumer health: insights from interactive workshops.](https://europepmc.org/article/MED/43148504) · 机器建议排除，待抽查 · `p-d90181dcfb89cb3c4731`
  该文基于互动工作坊，以假设的直接面向消费者的心理健康聊天机器人为例，结合FUTURE-AI等治理框架讨论超个性化与算法公平、隐私、透明度及人类监督之间的张力，认为现有临床AI框架需大幅调整方能适用于消费级健康AI。
- [From mentoring to co-creation: research visions for trustworthy data \&amp; AI pipelines from the ADBIS 2025 doctoral consortium school](https://arxiv.org/abs/2612.24091) · 机器建议排除，待抽查 · `p-1c33cfcefa0b476c4d43`
  本文报告ADBIS 2025博士生联合会学校（DCS）的协作式研究方法，介绍参与者共同构建的研究愿景，包括TEMPUS多源语义处理、偏差感知的临床数据错误检测智能体，以及联邦学习的策略感知治理层。文章强调可信数据与AI系统应作为可审计的社会技术流程，整合数据质量、公平性、隐私与治理。
- [Ethical governance of AI in medical imaging and diagnostics: A comprehensive framework for regulatory compliance in Australia.](https://europepmc.org/article/MED/43171407) · 机器建议排除，待抽查 · `p-3f263df6fec951b0e1b6`
  提出澳大利亚医学影像与诊断AI伦理治理框架，将伦理原则、监管义务（APP、My Health Record、TGA SaMD）与国际规范（WHO、EU AI Act、OECD）整合为三层治理结构，含生命周期关卡、RACI责任与合规对照表。
- [Big data in healthcare and medicine revisited design and managerial challenges in the age of artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/41659839/) · 机器建议排除，待抽查 · `p-958deb45af790eca8d77`
  该文为观点/评述性文章，回顾医疗大数据十年演变：从Hadoop架构转向云计算与GPU加速AI（含大语言模型与智能体AI），列举生物样本库、AlphaFold及FDA批准的AI医疗器械增长，并将原“4Vs”框架扩展为加入可解释性、公平性与可持续性。全文仅在挑战清单中提及算法偏倚。
- [Beyond Bias: The Ethical Fault Lines AI Is Opening in Healthcare.](https://europepmc.org/article/MED/43153602) · 机器建议排除，待抽查 · `p-b4e0dff22e73ee9da2e8`
  这是一篇关于医疗AI治理的评论文章，主张除算法偏见与患者隐私外，还应关注临床判断被侵蚀、责任分散和替代焦虑三条伦理断层，并提出治理义务与部署前的六个问题。
- [QCG: Calibrated Directed Geometry for Planning with Visual World Models](https://arxiv.org/abs/2612.09709) · 机器建议排除，待抽查 · `p-12a7634989eb0f8d3dc2`
  提出QCG（准度量代价-to-go），从记录的轨迹与预测状态学习有向的剩余步数估计，用于视觉世界模型中的目标图像规划；在五个像素控制任务上取得93.20%平均成功率，并在长目标TwoRoom任务上取得公平比较下的增益。
- [Deep unsupervised anomaly detection in structural brain MRI: large-scale benchmarking and bias analysis.](https://europepmc.org/article/MED/43180389) · 待核验 · `p-15a334f18c388567da43`
  对结构性脑MRI深度无监督异常检测开展大规模多中心基准，比较重建法、特征法、监督UNet及微调基础模型，评估对未见病灶类型的泛化，并提出亚组评估等临床转化优先事项。
- [Causal effect of injury mechanism on clinical features and hospitalization costs: A double/debiased machine learning study of road traffic injuries versus falls.](https://europepmc.org/article/MED/43211211) · 机器建议排除，待抽查 · `p-162dd03fb98c83e40172`
  该研究使用双重/去偏机器学习（DML）在徐州13家医院23,040例交通伤与跌倒患者中估计损伤机制对住院费用的因果效应，发现交通伤总体费用略低，但重度损伤（ISS≥25）时费用更高。
- [From Field Experience to Causal Machine Learning: Modeling Neurorehabilitation Outcomes in Patients with Brain and Spinal Cord Injury.](https://europepmc.org/article/MED/43173773) · 机器建议排除，待抽查 · `p-24efc858047523c81a93`
  该单中心回顾性研究利用775例脑与脊髓损伤住院患者的电子病历，构建概率因果图模型（EM估计参数，do算子模拟干预），探讨运动康复强度、言语/心理治疗及抗抑郁抗癫痫药物与功能结局的关联。
- [Functional outcomes in STXBP1-related disorder correlate with EEG spectral features](https://www.medrxiv.org/content/10.64898/2026.12.02.26369426v1) · 机器建议排除，待抽查 · `p-2687320643d382fd6e16`
  研究利用随机森林模型从定量脑电谱特征（尤其是alpha:theta功率比）区分STXBP1相关疾病与对照及广泛儿童癫痫队列，并分析与发育结局的相关性及纵向稳定性，提出其作为疾病严重度生物标志物。
- [Implementing AI in Psychiatric Clinical Services: A Risk-Stratified Path from Efficiency to Clinical Benefit](https://europepmc.org/article/PPR/PPR1393797) · 机器建议排除，待抽查 · `p-3e675685c1b829a4d21a`
  提出精神科AI四类实施层级（文档、评估分诊、治疗决策、自主交互），主张按风险递增验证、监督与前瞻监测，并呼吁测量亚组表现、治疗关系与公平性；属实施治理评论。
- [Implementing AI in Psychiatric Clinical Services: A Risk-Stratified Path from Efficiency to Clinical Benefit](https://europepmc.org/article/PPR/PPR1393798) · 机器建议排除，待抽查 · `p-66f592ea93ed41cc3357`
  本文提出在精神科临床服务中落地AI的风险分层实施框架，将应用分为文档支持、评估与分诊支持、临床决策与治疗支持、自主患者交互四类，主张按风险递增提高验证、知情同意、监测与人工监督要求，并强调时间节省不等于临床获益，应在真实人群中前瞻评估亚组表现、不良事件与治疗关系影响。
- [Efficacy and Safety of Low-Dose Oral Modafinil (100 mg Daily) for Cancer-Related Fatigue in Patients Undergoing Curative Radiotherapy: A Stratified, Single-Blind, Randomized Placebo-Controlled Trial](https://www.medrxiv.org/content/10.64898/2026.12.06.26369142v1) · 机器建议排除，待抽查 · `p-73d7b669e46cf30bf2c3`
  一项单盲随机安慰剂对照试验，评估低剂量莫达非尼（100 mg/日）在根治性放疗期间改善癌症相关疲劳的疗效与安全性，主要结局为BFI/FSI疲劳评分、生活质量与体能状态。
- [Authored skills improve accuracy in agentic pharmacogenomics but do not establish end-to-end clinical validation.](https://pubmed.ncbi.nlm.nih.gov/43166489/) · 机器建议排除，待抽查 · `p-764ca9537c9d10a32d16`
  本文以药物基因组学为场景，比较五种配置在8个语言模型、110个文本基准案例上的表现（13,200次评估），发现作者编写的技能可将推荐一致率从63.0%提升至97.1%，以代码形式实现时达97.2%且具确定性和可审计性，但未完成端到端临床验证。
- [Endovascular Thrombectomy vs Medical Management for Acute Vertebrobasilar Tandem Artery Lesions.](https://europepmc.org/article/MED/43204811) · 机器建议排除，待抽查 · `p-817d76d257ea41babdce`
  该前瞻性多中心注册研究纳入639例急性椎基底动脉串联病变患者，比较血管内取栓与单纯药物治疗的90天功能预后，采用多变量logistic回归、IPTW及倾向评分匹配分析，结果显示取栓组mRS 0-3比例更高但症状性颅内出血更多。
- [Beyond Output Quality: Introducing Transactional Evaluation of eHealth Literate AI (TEHL-AI) as a Bidirectional Framework for Generative AI in Health.](https://pubmed.ncbi.nlm.nih.gov/43186227/) · 机器建议排除，待抽查 · `p-8668dc2746c05011379d`
  提出TEHL-AI双向评价框架，用于评估生成式AI与用户在电子健康素养交易中的互动行为，强调目标一致性、素养对齐及互动层面的风险识别，属于观点性概念框架而非针对具体临床任务的算法公平性实证研究。
- [Real-world genetic prevalence estimates of Factor V deficiency using large-scale genomic data](https://www.medrxiv.org/content/10.64898/2026.12.16.26370124v1) · 机器建议排除，待抽查 · `p-89d044815ef24416b161`
  利用gnomAD v4.1.0与RGC百万外显子组数据，构建F5变异筛选流程（文献整理出血相关变异、排除促血栓等位基因、外显子13定制过滤、错义集基准比对），估计FV缺乏症遗传患病率约19/百万，并按血统分层揭示p.Pro1816Ser驱动的阿什肯纳兹人群差异。
- [Equivalence Testing of Regional Conditional Average Treatment Effects in Multi-Regional Clinical Trials](https://arxiv.org/abs/2612.14323) · 机器建议排除，待抽查 · `p-9b2f9005db747249f2a9`
  针对多区域临床试验，提出比较两地区条件平均处理效应（CATE）曲线的等价性检验：以均方根差度量曲线距离，用去偏机器学习构造伪结局、对基函数回归得到经验距离估计，并给出渐近正态性与小样本自助法。模拟显示在等价边界处拒绝率接近名义水平，并可将最小显著边界作为区域可交换性敏感性分析。
- [Automated assessment of outcome reporting bias and safety signals across clinical trials using a domain-adapted language model](https://arxiv.org/abs/2612.08747) · 机器建议排除，待抽查 · `p-acd53c4d805934b92cd7`
  该研究开发了领域适配的推理语言模型CTLlama，基于ClinicalTrials.gov注册信息与关联文献进行持续预训练、监督微调和强化学习，用于检测临床试验结局报告偏倚与安全性信号（结局变更、严重不良事件差异预测），并与GPT-4o、Llama-3.1-8B-Instruct及XGBoost对比，报告微F1及置信区间。
- [Variant-dependent fecal shedding improves wastewater informed estimation of infectious disease prevalence](https://www.medrxiv.org/content/10.64898/2026.12.04.26369711v1) · 机器建议排除，待抽查 · `p-b568c0cf92a5eea93a10`
  该研究利用苏格兰公开数据，将废水推算的COVID-19患病率与大规模家庭社区感染调查数据对比，基于准稳态近似实现零样本、无参数的一致性，并用不同病毒变异株排毒率差异解释两类信号的偏差，提出废水、家庭调查与基因组监测整合的流行病学估计思路。
- [Using fragmented data to characterize community healthcare utilization](https://www.medrxiv.org/content/10.64898/2026.07.13.26357976v2) · 机器建议排除，待抽查 · `p-bedc8ab034bac92e5fcd`
  该文提出一个描述性分析框架，将多源碎片化数据视为目标人群理想观测的不完美实现，系统处理选择偏倚、缺失与测量误差，并以布鲁克林45-75岁成人结直肠癌筛查未依从率（加权后43.7%，未加权41.1%）为例说明。
- [Biological foundation model variant-effect predictions add to genetic support for drug targets](https://www.medrxiv.org/content/10.64898/2026.12.17.26370801v1) · 机器建议排除，待抽查 · `p-c0a65b4db1906dcf90a1`
  该研究扩展基因基础检验和孟德尔随机化框架，整合生物基础模型对基因组变异的效应预测，用于识别药物靶点；在UK Biobank的19个多基因性状中分析组织特异性关联、MR关联及药物靶点富集，并评估临床试验成功率。
- [Designing Against Disparities: Equity Considerations for Pediatric Hospital at Home.](https://pubmed.ncbi.nlm.nih.gov/43181373/) · 机器建议排除，待抽查 · `p-dc7b1afc70ba86491395`
  该文为儿科居家医院（Pediatric Hospital at Home）的健康公平圆桌评论，以肺炎合并哮喘急性发作患儿为例，指出照护者工作限制、语言与数字可及性、住房与家庭状况、信任与隐私等因素会影响家庭参与。文章提出以公平为导向的实施框架与共创原则，并列举标准化准入流程、照护者支持、无障碍技术与语言服务、公平导向评价等设计机会。
- [Agentic artificial intelligence in clinical and translational research: A human-governed framework for workflow orchestration, validation and traceability.](https://europepmc.org/article/MED/43179543) · 机器建议排除，待抽查 · `p-f7226da30bfcf6c21a00`
  文章提出一个概念性框架，用于在骨科等临床与转化研究工作流中为AI智能体划定有限权限：区分固定操作任务与自适应选择已批准工具，规定协议级许可与个案例外的分离，要求保留审计记录与人工修订，并提出回顾性对比、前瞻性静默评估和小规模试点等评价路径。
- [seropredictor: an open-source tool for the joint estimation of antibody kinetics and time-since-infection from serological data](https://www.medrxiv.org/content/10.64898/2026.12.07.26369621v1) · 机器建议排除，待抽查 · `p-0edad1f5169129f35893`
  该文发布开源R包seropredictor，基于Stan实现分层贝叶斯框架与机制性双相衰减模型，联合估计抗体动力学与感染后时间（TSI），并在恶性疟原虫与伤寒沙门菌血清样本及模拟数据上验证了TSI恢复的可靠性，同时讨论采样时序、采样间隔与先验选择等估计偏差来源。
- [Genetic diversity of Multiple Sclerosis patients in the French national OFSEP-HD cohort](https://www.medrxiv.org/content/10.1101/2025.04.28.25326562v5) · 机器建议排除，待抽查 · `p-0facbe9c21ef7b8aebfd`
  分析法国OFSEP-HD多发性硬化队列的遗传多样性，描述七个遗传祖先簇、祖源混合、HLA单倍型、多基因风险评分的纬度梯度，并生成符合GDPR的合成数据集。
- [Cultural engagement and hospital-treated cardiovascular diseases: A 20-year prospective cohort analysis of the English Longitudinal Study of Ageing](https://www.medrxiv.org/content/10.64898/2026.12.10.26370058v1) · 机器建议排除，待抽查 · `p-1f1dec3e343983417026`
  基于ELSA的前瞻性队列研究，分析文化参与与心血管疾病发病及心血管死亡风险的关系，采用Cox回归并做阴性对照及多种敏感性分析；未涉及算法或算法公平性。
- [Toward a national framework for AI literacy in healthcare: multi-stakeholder insights, maturity-model gaps, and a proposed readiness survey.](https://europepmc.org/article/MED/43138643) · 机器建议排除，待抽查 · `p-22bcd847649bcc7af3a7`
  一篇关于美国医疗AI素养国家路线图的观点文章，基于多阶段共识研讨与文献回顾，提出角色化能力框架与配套基线调查，并提到现有成熟度模型在能力定义与实施指导上的不足。
- [&lt;span data-teams="true"&gt;Sequencing Depth Flips Apparent Genetic and Therapy Interactions, and Analytic Inversion Rescues Legacy Single-Cell Data](https://europepmc.org/article/PPR/PPR1391563) · 机器建议排除，待抽查 · `p-2f25a2f1f2e67dd5d503`
  该文分析单细胞CRISPR筛选与纵向肿瘤活检中，log1p标准化计数会因测序深度和UMI噪声导致表观遗传交互作用符号发生非单调翻转；提出计数尺度负二项回归(ULP-ID)与解析反演算子(F-1)，可从已发表的log1p均值和测序深度恢复计数速率，纠正嵌套偏倚并降低扰动预测误差。
- [Value Proposition of AI for Social Care Integration in Health Care and Human Services: Qualitative Insights From Social Care Providers in the Safety Net in Michigan, USA.](https://europepmc.org/article/MED/43202361) · 机器建议排除，待抽查 · `p-325792b2787372d3f418`
  该研究通过半结构化访谈19名密歇根州安全网医疗与人类服务机构的社工与社区卫生工作者，并借助基于ChatGPT-4o的模拟社会风险筛查聊天机器人收集反馈，探讨AI聊天机器人用于社会风险筛查的价值主张；结果显示提供者认为其价值有限，更看重减少文书负担与提升转诊准确性的AI应用。
- [Beyond Visual Assessment: Cone Beam Computed Tomography Radiomics Reveals Condylar Alterations in Type 2 Diabetes Mellitus.](https://europepmc.org/article/MED/43161583) · 机器建议排除，待抽查 · `p-47203595a1fb2eec2b7d`
  该回顾性横断面研究从99名受试者（50例2型糖尿病，49例对照）的181个下颌髁突CBCT图像中提取107个放射组学特征，采用嵌套交叉验证、Elastic Net特征选择与GEE模型，发现10个稳定纹理特征与T2DM相关，但区分度与仅用年龄和性别的模型相当（AUC约0.77）。
- [Artificial intelligence-assisted pharmacoepidemiology in pregnancy: a privacy-preserving workflow for bias control in a national primary-care database](https://europepmc.org/article/PPR/PPR1385030) · 机器建议排除，待抽查 · `p-5cad673395593a7e65c7`
  ADVANCE项目在意大利THIN初级保健妊娠队列中，由研究者提出问题与分析计划，AI编码代理在本地编写并修订代码，以Python与Stata双实现一致性校验，经五版共同设计修正选择偏倚、永生时间偏倚等11处缺陷，完成14条研究问题。
- [Bridging the Gap Between Evidence-Informed and Practice-Informed Knowledge: A Qualitative Study of Information Sources for Navigating Clinical Uncertainty in Trauma Care](https://www.medrxiv.org/content/10.64898/2026.12.03.26369577v1) · 机器建议排除，待抽查 · `p-6741bb81a0ae79bc6b14`
  一项质性焦点小组研究，探讨创伤与急诊外科医生如何结合证据知情知识与实践知情知识应对临床不确定性，并提及人工智能可用于检索和总结信息，但参与者对准确性、偏倚、信任及临床责任存在顾虑。
- [Genome Sequencing and Functional Validation Resolve Detection and Interpretation Gaps in Undiagnosed Ectodermal Dysplasia](https://www.medrxiv.org/content/10.64898/2026.12.10.26370074v1) · 机器建议排除，待抽查 · `p-6977c1d8b858f0d3c60e`
  该研究对48个未确诊外胚层发育不良家系进行外显子组、短/长读长基因组测序并结合功能验证，诊断率提升至67%，并指出标准检测易漏检的变异类型。
- [Relationship of Colchicine Treatment, C-Reactive Protein, and Recurrence After Stroke: A Secondary Analysis of the CONVINCE Randomized Trial.](https://pubmed.ncbi.nlm.nih.gov/43138537/) · 机器建议排除，待抽查 · `p-6d3fa36044a9958f375c`
  该文为CONVINCE随机试验的预设观察性二次分析，评估卒中/TIA患者使用秋水仙碱后28天CRP水平与主要不良心脑血管事件复发的关系，按CRP高低分组比较事件率并行多因素Cox回归。
- [Testing Human Oversight of Clinical AI Through Empirical Oversight Verification.](https://pubmed.ncbi.nlm.nih.gov/43159713/) · 机器建议排除，待抽查 · `p-80ac7d7f23115f1b6867`
  该文为观点文章，提出经验性监督验证（EOV）框架，主张只有监督安排满足针对特定临床任务及下游行动的预设证据要求时，才可在部署授权中给予风险缓解信用，并给出六项功能、控制包络与证据层级建议，属尚未验证的治理提案。
- [The prevalence and determinants of silicosis among current and ex-gemstone miners in Mererani, northern Tanzania: a cross-sectional study](https://www.medrxiv.org/content/10.64898/2026.12.08.26369506v1) · 机器建议排除，待抽查 · `p-818558c291f278687499`
  该横断面研究调查坦桑尼亚Mererani地区1121名现任矿工、93名前矿工及127名社区居民（含77名尾矿淘洗者）的矽肺患病率与暴露反应关系，采用逆概率加权校正选择偏倚，发现现任矿工患病率13.4%、前矿工36.0%、尾矿淘洗者8.0%。
- [Can an LLM Write a Medical Classifier's Weights? A Controlled Test of Weight-Space Programming on Pediatric Chest X-rays](https://arxiv.org/abs/2612.08165) · 机器建议排除，待抽查 · `p-9e6db72bc8450e5568cd`
  在儿童胸片肺炎检测中，测试LLM直接写出小型CNN全部权重（五种信息条件、多次重复），与随机搜索、梯度训练及固定边缘滤波器库比较；LLM权重法AUROC约0.85，优于同数据梯度训练但不及全量训练和边缘滤波器库，属可行性与可复现性评估。
- [Artificial Intelligence in the Operating Room: The Potential of Artificial Intelligence in Redefining Surgical Training and Boosting Intraoperative Performance: Proceedings of a Multidisciplinary Expert Panel at the 2026 Academic Surgical Congress.](https://europepmc.org/article/MED/43166448) · 机器建议排除，待抽查 · `p-9fecfa93db01261e6175`
  2026年学术外科大会多学科专家小组综述手术AI在治理、术中计算机视觉、可穿戴传感培训、模拟数据、围术期数据及手术室安全六个领域的现状，强调多样化数据集、治理与公平数据共享，但无具体算法公平性评估。
- [Baseline Prognosis and Treatment Benefit From First-Line Immunotherapy Strategies: Target Trial Emulations Across Advanced Solid Tumors](https://www.medrxiv.org/content/10.64898/2026.11.20.26368610v1) · 机器建议排除，待抽查 · `p-aa1497b8fb9028ca713e`
  利用Flatiron电子病历数据对12,656例晚期实体瘤一线免疫治疗进行目标试验模拟，用机器学习模型预测6个月生存以刻画基线预后，并用重叠加权伪观测回归检验2年RMST获益是否随预测生存变化；发现HNSCC和尿路上皮癌中低预后患者化疗联合方案获益更大。
- [Association Between Early In-Patient Laxative Use and Poststroke Mortality: A Real-World Nationwide Cohort Study From Taiwan.](https://europepmc.org/article/MED/43131460) · 机器建议排除，待抽查 · `p-d23c407f6e517d3d6e3f`
  该研究利用台湾全民健保数据库回顾性分析急性缺血性卒中患者入院2天内启动泻药与短期死亡率的关联，采用IPW-ATT和双稳健Cox模型，并按性别、年龄、城乡等亚组分析异质性。
- [Reported gastrointestinal medication use and incident depressive symptoms among middle-aged and older adults: a multicohort prospective study](https://www.medrxiv.org/content/10.64898/2026.10.26.26366451v2) · 机器建议排除，待抽查 · `p-d948afd406d238ce9d60`
  该研究基于CHARLS、HRS与SHARE三个前瞻性老龄队列，分析50岁以上人群基线与两波次胃肠道药物使用模式与新发抑郁症状的关联，采用Cox模型与随机效应元分析，并设置阴阳性对照药物及竞争风险模型。
- [Humanistic assessment in the age of artificial intelligence.](https://pubmed.ncbi.nlm.nih.gov/43146814/) · 机器建议排除，待抽查 · `p-d9a0b7287af8e3728f6d`
  本文为评论文章，主张将AI纳入医学教育评估时应以人本主义教育哲学为指导，采用项目式评估，并强调有意义的教师监督、机构审查、分阶段实施与持续监测，关注受训者自主性与患者福祉。
- [Prioritizing Implementation Strategies to Improve TB Demand, Access, and Care-seeking in High-Burden Settings: A Multi-Phase Approach Combining AI-Simulated Consultation with Global Stakeholder Engagement](https://europepmc.org/article/PPR/PPR1389090) · 机器建议排除，待抽查 · `p-dccff7aff155e42e6de7`
  该研究采用四阶段利益相关方参与流程（含AI模拟的10个结核病利益相关方角色、社区咨询委员会、印度与肯尼亚区域研讨会及全球政策利益相关方），从84项候选策略中筛选并 refined 出12项结核病实施策略（含DASH-4-TB），以改善高负担地区的结核病服务需求、可及性与就医行为。
- [Epicardial Adipose Tissue and Long-Term Outcomes in CMR-Confirmed MINOCA.](https://pubmed.ncbi.nlm.nih.gov/42663365/) · 机器建议排除，待抽查 · `p-eb2c7ed3686c56eea33b`
  单中心回顾性研究，纳入117例CMR确诊MINOCA患者，评估心外膜脂肪组织体积指数（EATVi）对长期MACE的预测价值，多变量Firth回归显示EATVi升高与MACE风险增加相关，C指数由0.728升至0.751。
- [X chromosome-wide association studies of autoimmune diseases highlight immune pathways and a potential role for X inactivation escape](https://www.medrxiv.org/content/10.64898/2026.12.09.26370040v1) · 机器建议排除，待抽查 · `p-fbdc04449053a2ad7de6`
  该研究对13种自身免疫病在FinnGen与UK Biobank共919,562人中开展X染色体全关联分析，识别12个位点及多变量分析新增位点，发现10个位于X失活逃逸基因附近，并提出PRKX位点可能与女性偏向的自身免疫风险相关。
- [TACO: Leveraging Trans-Ancestry Gene Co-Regulation for Transcriptome-Wide Association Studies](https://www.medrxiv.org/content/10.64898/2026.12.14.26370481v1) · 待分析／证据不足 · `p-0fc1469952654bb46523`
- [AI governance for West African health systems in transition.](https://pubmed.ncbi.nlm.nih.gov/43187652/) · 待分析／证据不足 · `p-256825a9868fe520e82a`
- [Artificial intelligence knowledge, readiness, and clinical use among lung transplant clinicians: A pre–post educational intervention study](https://europepmc.org/article/PPR/PPR1392502) · 待分析／证据不足 · `p-f04f2688003c65d57486`
- [Developing confidence and competence using self-directed clinical skills reiterative practice in undergraduate medical education.](https://www.medrxiv.org/content/10.64898/2026.12.09.26369956v1) · 待分析／证据不足 · `p-5cce6356d213e31812a1`
- [Reply to "Beyond Procurement: Equity Considerations in Radiology Artificial Intelligence Adoption".](https://europepmc.org/article/MED/42201719) · 待分析／证据不足 · `p-6587c502d5947f8ae918`
- [Beyond Procurement: Equity Considerations in Radiology Artificial Intelligence Adoption.](https://europepmc.org/article/MED/42201718) · 待分析／证据不足 · `p-983857d4e63c144b8545`
- [Neuroimaging within an Evolving Stroke Care Paradigm: A Year in Review-State of Practice Updates from the March 2026 Brain Attack Coalition Meeting.](https://europepmc.org/article/MED/42288334) · 待分析／证据不足 · `p-ee4663997fe27a6b4ebc`

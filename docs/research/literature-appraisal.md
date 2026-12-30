# CWA-8: Pose estimation and canine behaviour literature appraisal

## Scope and selection

Review sources on animal pose estimation, observable behaviour and evaluation. The project article collection supplied sources 1–11. Sources 12–16 cover methods cited in the project or in the supplied literature. Sources on human monitoring and construction provide context only.

The selection used the supplied article collection and its references, followed by searches for the named pose and classification methods. Search terms included animal pose estimation, dog behaviour recognition, AP-10K and ViTPose++. This was a focused review. Search dates and database hit counts were not recorded.

## Critical appraisal

### [1] Observational behaviors and emotions to assess welfare of dogs: A systematic review,

**Reference** T. de Winkel et al., “Observational behaviors and emotions to assess welfare of dogs: A systematic review,” Journal of Veterinary Behavior, vol. 72, pp. 1–17, 2024. https://doi.org/10.1016/j.jveb.2023.12.007

**Method.** Systematic review of observable welfare indicators.

**Data.** 39 peer reviewed studies of dogs.

**Metrics.** Nine themes; five studies mentioned validity assessment and 23 mentioned inter-rater reliability.

**Limitations.** Indicators vary by context and validation is limited.

**Project relevance.** Supports explicit observation rules and human review.

BibTeX key: cwa8source01.

### [2] THANet: Transferring Human Pose Estimation to Animal Pose Estimation,

**Reference** J. Liao, J. Xu, Y. Shen and S. Lin, “THANet: Transferring Human Pose Estimation to Animal Pose Estimation,” Electronics, vol. 12, art. 4210, 2023. https://doi.org/10.3390/electronics12204210

**Method.** Cross-domain transfer from human to animal pose with a transformer.

**Data.** Animal pose benchmarks including AP-10K and Animal-Pose.

**Metrics.** Keypoint benchmark scores compare predictions with annotations.

**Limitations.** Benchmark images differ from home video and do not establish behaviour accuracy.

**Project relevance.** Provides an alternative transfer approach for animal keypoints.

BibTeX key: cwa8source02.

### [3] From Single to Deep Learning and Hybrid Ensemble Models for Recognition of Dog Motion States,

**Reference** G. Davoulos, I. Lalakou and I. Hatzilygeroudis, “From Single to Deep Learning and Hybrid Ensemble Models for Recognition of Dog Motion States,” Electronics, vol. 14, art. 1924, 2025. https://doi.org/10.3390/electronics14101924

**Method.** Compares single, deep and hybrid ensemble classifiers.

**Data.** Dog motion measurements from inertial sensors.

**Metrics.** Reported recognition accuracy includes 92.64% for the best recurrent model and 96.82% for the hybrid cascade.

**Limitations.** Sensors measure motion directly and differ from video keypoints.

**Project relevance.** Motivates comparison of temporal classifiers on the same project data.

BibTeX key: cwa8source03.

### [4] Cat and Dog Behavior Recognition Method Using Deep Learning Approach Based on Inertial Measurement Unit Sensor Data,

**Reference** G. Chen, Y. Takegawa, K. Matsumura, H. Watanabe and K. Hirata, “Cat and Dog Behavior Recognition Method Using Deep Learning Approach Based on Inertial Measurement Unit Sensor Data,” Sensors and Materials, vol. 37, no. 3, pp. 1073–1098, 2025. https://doi.org/10.18494/SAM5359

**Method.** A 1D CNN and LSTM process inertial measurements.

**Data.** Wearable data from cats and dogs.

**Metrics.** Reported recognition accuracy was 89% for cats and 94% for dogs.

**Limitations.** Results depend on wearable signals and the study dataset.

**Project relevance.** Shows a temporal modelling option for later comparison.

BibTeX key: cwa8source04.

### [5] Deep-learning-based Multi-behavior Classification of Animals for Efficient Health and Welfare Monitoring,

**Reference** R. Wang, W. Noguchi, K. Osada and M. Yamamoto, “Deep-learning-based Multi-behavior Classification of Animals for Efficient Health and Welfare Monitoring,” Sensors and Materials, vol. 35, no. 11, pp. 3947–3968, 2023. https://doi.org/10.18494/SAM4521

**Method.** Video analysis combines detection and movement information for behaviour classification.

**Data.** Zoo video of a polar bear.

**Metrics.** Behaviour classification is evaluated against labelled observations.

**Limitations.** One species and zoo conditions limit transfer to domestic dogs.

**Project relevance.** Supports a staged video analysis workflow.

BibTeX key: cwa8source05.

### [6] SuperAnimal pretrained pose estimation models for behavioral analysis,

**Reference** S. Ye et al., “SuperAnimal pretrained pose estimation models for behavioral analysis,” Nature Communications, vol. 15, art. 5165, 2024. https://doi.org/10.1038/s41467-024-48792-2

**Method.** Unifies pose annotations across datasets and trains shared pose models.

**Data.** Animal pose datasets with differing landmark definitions.

**Metrics.** Uses keypoint benchmark metrics and downstream behaviour experiments.

**Limitations.** Landmark definitions and deployment conditions may differ from ours.

**Project relevance.** An alternative pose approach if transfer or custom landmarks become important.

BibTeX key: cwa8source06.

### [7] Leveraging Big Data for Dog Health Analysis: An Exploratory Study Using Tanba in Kazakhstan,

**Reference** A. Shoman, A. Smaiyl, A. Kalykulova, A. Nugumanova and A. Mukhametkaliyev, “Leveraging Big Data for Dog Health Analysis: An Exploratory Study Using Tanba in Kazakhstan,” Scientific Journal of Astana IT University, vol. 21, pp. 137–156, 2025. https://doi.org/10.37943/21SUAS7119

**Method.** Exploratory analysis of dog records using descriptive statistics and group comparisons.

**Data.** 93,922 Tanba records from Kazakhstan.

**Metrics.** Descriptive distributions and ANOVA address record characteristics.

**Limitations.** Records lack frame-level behaviour labels.

**Project relevance.** Provides local context for data collection planning.

BibTeX key: cwa8source07.

### [8] Application of Artificial Intelligence in Monitoring of Animal Health and Welfare,

**Reference** A. A. AlZubi and M. Al-Zu’bi, “Application of Artificial Intelligence in Monitoring of Animal Health and Welfare,” Indian Journal of Animal Research, vol. 57, no. 11, pp. 1550–1555, 2023. https://doi.org/10.18805/IJAR.BF-1698

**Method.** Review of AI applications in animal health and welfare.

**Data.** Published work on monitoring and animal health.

**Metrics.** Summarises reported applications without a shared project benchmark.

**Limitations.** Broad clinical scope does not validate video behaviour labels.

**Project relevance.** Highlights data quality and interpretation concerns.

BibTeX key: cwa8source08.

### [9] Subject Behavior Detection and Analysis Based on Computer Vision Technology,

**Reference** D. Muratuly, N. F. Denissova and I. V. Krak, “Subject Behavior Detection and Analysis Based on Computer Vision Technology,” Scientific Journal of Astana IT University, vol. 11, pp. 36–47, 2022. https://doi.org/10.37943/UIXY4934

**Method.** Computer vision approach to subject behaviour detection in examinations.

**Data.** Human proctoring images and video.

**Metrics.** Reports evaluation of visual behaviour detection in its own setting.

**Limitations.** Human examination behaviour differs from canine movement.

**Project relevance.** Provides limited context for detection and review workflows.

BibTeX key: cwa8source09.

### [10] Comparison of YOLOv8n and YOLOv12n Models for Scalable Real Time Video Monitoring of Construction Sites,

**Reference** G. Bektemyssova et al., “Comparison of YOLOv8n and YOLOv12n Models for Scalable Real Time Video Monitoring of Construction Sites,” Scientific Journal of Astana IT University, 2026. https://doi.org/10.37943/TSYT4497

**Method.** Compares compact YOLO models for video monitoring.

**Data.** Construction site video and protective equipment classes.

**Metrics.** Examines detection performance and runtime.

**Limitations.** Object detection on construction sites differs from animal pose.

**Project relevance.** Motivates measuring speed on the target hardware.

BibTeX key: cwa8source10.

### [11] Artificial Intelligence Applications in Small Animal Medicine: The Current Status, Key Challenges, and Future Prospects with Special Emphasis on Blockchain Innovation,

**Reference** F. Shiri et al., “Artificial Intelligence Applications in Small Animal Medicine: The Current Status, Key Challenges, and Future Prospects with Special Emphasis on Blockchain Innovation,” World’s Veterinary Journal, vol. 16, no. 2, pp. 750–764, 2026. https://doi.org/10.54203/scil.2026.wvj70

**Method.** Review of AI applications in small animal medicine.

**Data.** Published clinical and monitoring applications.

**Metrics.** Summarises findings and challenges across studies.

**Limitations.** Clinical tasks and datasets differ from our non diagnostic scope.

**Project relevance.** Supports careful handling of limitations and data quality.

BibTeX key: cwa8source11.

### [12] ViTPose++: Vision Transformer for Generic Body Pose Estimation,

**Reference** Y. Xu, J. Zhang, Q. Zhang and D. Tao, “ViTPose++: Vision Transformer for Generic Body Pose Estimation,” arXiv:2212.04246, 2022, revised 2023. https://arxiv.org/abs/2212.04246

**Method.** Vision transformer with shared and task specific components for pose estimation.

**Data.** Human and animal pose benchmarks including AP-10K.

**Metrics.** Keypoint predictions are evaluated against annotated landmarks using benchmark metrics.

**Limitations.** Results depend on input crops and benchmark distribution.

**Project relevance.** Supports the selected ViTPose++ animal expert; project runtime is measured separately.

BibTeX key: cwa8source12.

### [13] AP-10K: A Benchmark for Animal Pose Estimation in the Wild,

**Reference** H. Yu, Y. Xu, J. Zhang, W. Zhao, Z. Guan and D. Tao, “AP-10K: A Benchmark for Animal Pose Estimation in the Wild,” NeurIPS Datasets and Benchmarks, 2021. https://arxiv.org/abs/2108.12617

**Method.** Introduces an animal pose benchmark and evaluates supervised and transfer learning.

**Data.** 10,015 images spanning 54 animal species.

**Metrics.** Compares predicted keypoints with annotated landmarks using pose metrics.

**Limitations.** Still images do not provide continuous behaviour labels.

**Project relevance.** Provides animal pose training and evaluation context.

BibTeX key: cwa8source13.

### [14] DeepLabCut: markerless pose estimation of user-defined body parts with deep learning,

**Reference** A. Mathis et al., “DeepLabCut: markerless pose estimation of user-defined body parts with deep learning,” Nature Neuroscience, vol. 21, pp. 1281–1289, 2018. https://doi.org/10.1038/s41593-018-0209-y

**Method.** Transfer learning for user defined body landmarks.

**Data.** Manually labelled animal frames.

**Metrics.** Compares predicted coordinates with held out annotations.

**Limitations.** Custom landmarks require annotation and model setup.

**Project relevance.** An alternative for future dog specific landmark work.

BibTeX key: cwa8source14.

### [15] Random Forests,

**Reference** L. Breiman, “Random Forests,” Machine Learning, vol. 45, pp. 5–32, 2001. https://doi.org/10.1023/A:1010933404324

**Method.** Combines randomized decision trees for classification.

**Data.** Multiple classification datasets in the study.

**Metrics.** Evaluates classification error and generalisation using out of bag estimates.

**Limitations.** The original study does not test dog video behaviour.

**Project relevance.** A candidate for classification of windowed movement features.

BibTeX key: cwa8source15.

### [16] Machine learning based canine posture estimation using inertial data,

**Reference** M. Marcato, S. Tedesco, C. O’Mahony, B. O’Flynn and P. Galvin, “Machine learning based canine posture estimation using inertial data,” PLOS ONE, vol. 18, e0286311, 2023. https://doi.org/10.1371/journal.pone.0286311

**Method.** Uses supervised learning with features extracted from inertial measurements.

**Data.** Working dogs wearing sensors on the body.

**Metrics.** Reports class specific and macro F1 and evaluates on dogs outside training.

**Limitations.** Sensor placement and working dog population differ from our video setting.

**Project relevance.** Motivates dog separated evaluation and a tree based baseline.

BibTeX key: cwa8source16.

## Synthesis

ViTPose++ Base with the AP-10K expert is the prototype pose choice. The local pilot compares runtime on 20 frames and does not establish accuracy. Evaluate on independently annotated dog videos, with dogs separated between training and testing. Compare rules and a learned classifier on the same labelled intervals. Record uncertainty and failure cases.

The consolidated bibliography is in [references.bib](references.bib). The project runtime comparison is in [model-comparison.md](../ml/model-comparison.md).

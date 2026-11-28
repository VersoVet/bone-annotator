# Evaluating Iterative Deep Learning as a Labeling-Efficient Strategy for Tubular Segmentation in Digital Nephropathology



## Resume


Evaluating Iterative Deep Learning as a Labeling-Efficient Strategy for Tubular Segmentation in Digital Nephropathology

Deep learning medical image segmentation

Deep learning and its application to medical image segmentation

Reliable Label-Efficient Learning for Biomedical Image Recognition.

The use of deep neural networks for biomedical image analysis requires a sufficient number of labeled datasets. To acquire accurate labels as the gold standard, multiple observers with specific expertise are required for both annotation and proofreading. This process can be time-consuming and labor-intensive, making high-quality, and large-annotated biomedical datasets difficult. To address this problem, we propose a deep active learning framework that enables the active selection of both informative queries and reliable experts. To measure the uncertainty of the unlabeled data, a dropout-based strategy is integrated with a similarity criterion for both data selection and random error elimination. To select the reliable labelers, we adopt an expertise estimator to learn the expertise levels of labelers via offline-testing and online consistency evaluation. The proposed method is applied to classification tasks on two types of medical images including confocal endomicroscopy images and

Deep Neural Architectures for Medical Image Semantic Segmentation: Review

Deep Learning and Data Labeling for Medical Applications

A Localisation-Segmentation Approach for Multi-label Annotation of Lumbar Vertebrae using Deep Nets

Multi-class segmentation of vertebrae is a non-trivial task mainly due to the high correlation in the appearance of adjacent vertebrae. Hence, such a task calls for the consideration of both global and local context. Based on this motivation, we propose a two-staged approach that, given a computed tomography dataset of the spine, segments the five lumbar vertebrae and simultaneously labels them. The first stage employs a multi-layered perceptron performing non-linear regression for locating the lumbar region using the global context. The second stage, comprised of a fully-convolutional deep network, exploits the local context in the localised lumbar region to segment and label the lumbar vertebrae in one go. Aided with practical data augmentation for training, our approach is highly generalisable, capable of successfully segmenting both healthy and abnormal vertebrae (fractured and scoliotic spines). We consistently achieve an average Dice coefficient of over 90 percent on a publicly a

A Deep Learning-Based Fully Automated Vertebra Segmentation and Labeling Workflow.

Aims/Background Spinal disorders, such as herniated discs and scoliosis, are highly prevalent conditions with rising incidence in the aging global population. Accurate analysis of spinal anatomical structures is a critical prerequisite for achieving high-precision positioning with surgical navigation robots. However, traditional manual segmentation methods are limited by issues such as low efficiency and poor consistency. This work aims to develop a fully automated deep learning-based vertebral segmentation and labeling workflow to provide efficient and accurate preoperative analysis support for spine surgery navigation robots.
                  Methods In the localization stage, the You Only Look Once version 7 (YOLOv7) network was utilized to predict the bounding boxes of individual vertebrae on computed tomography (CT) sagittal slices, transforming the 3D localization problem into a 2D one. Subsequently, the Density-Based Spatial Clustering of Applications with Noise (DBSCAN) clustering algorithm was employed to aggregate the 2D detection results into 3D vertebral centers. This approach significantly reduces inference time and enhances localization accuracy. In the segmentation stage, a 3D U-Net model integrated with an attention mechanism was trained using the region of interest (ROI) based on the vertebral center as input, effectively extracting the 3D structural features of vertebrae to achieve precise segmentation. In the labeling stage, a vertebra labeling network was trained by combining deep learning architectures—ResNet and Transformer, which are capable of extracting rich intervertebral features, to obtain the final labeling results through post-processing based on positional logic analysis. To verify the effectiveness of this workflow, experiments were conducted on a dataset comprising 106 spinal CT datasets sourced from various devices, covering a wide range of clinical scenarios.
                  Results The results demonstrate that the method performed excellently in the three key tasks of localization, segmentation, and labeling, with a Mean Localization Error (MLE) of 1.42 mm. The segmentation accuracy metrics included a Dice Similarity Coefficient (DSC) of 0.968 ± 0.014, Intersection over Union (IoU) of 0.879 ± 0.018, Pixel Accuracy (PA) of 0.988 ± 0.005, mean symmetric distance (MSD) of 1.09 ± 0.19 mm, and Hausdorff Distance (HD) of 5.42 ± 2.05 mm. The degree of classification accuracy reached up to 94.36%.
                  Conclusion These quantitative assessments and visualizations confirm the effectiveness of our method (vertebra localization, vertebra segmentation and vertebra labeling), indicating its potential for deployment in spinal surgery navigation robots to provide accurate and efficient preoperative analysis and navigation support for spinal surgeries.

Understanding the Tricks of Deep Learning in Medical Image Segmentation: Challenges and Future Directions

Medical image segmentation using deep learning: A survey

Abstract
                  Deep learning has been widely used for medical image segmentation and a large number of papers has been presented recording the success of deep learning in the field. A comprehensive thematic survey on medical image segmentation using deep learning techniques is presented. This paper makes two original contributions. Firstly, compared to traditional surveys that directly divide literatures of deep learning on medical image segmentation into many groups and introduce literatures in detail for each group, we classify currently popular literatures according to a multi‐level structure from coarse to fine. Secondly, this paper focuses on supervised and weakly supervised learning approaches, without including unsupervised approaches since they have been introduced in many old surveys and they are not popular currently. For supervised learning approaches, we analyse literatures in three aspects: the selection of backbone networks, the design of network blocks, and the improvement of loss functions. For weakly supervised learning approaches, we investigate literature according to data augmentation, transfer learning, and interactive segmentation, separately. Compared to existing surveys, this survey classifies the literatures very differently from before and is more convenient for readers to understand the relevant rationale and will guide them to think of appropriate improvements in medical image segmentation based on deep learning approaches.

Label-Efficient Breast Cancer Histopathological Image Classification.

The automatic classification of breast cancer histopathological images has great significance in computer-aided diagnosis. Recently, deep learning via neural networks has enabled pattern detection and prediction using large, labeled datasets; whereas, collecting and annotating sufficient histological data using professional pathologists is time consuming, tedious, and extremely expensive. In the proposed paper, a deep active learning framework is designed and implemented for classification of breast cancer histopathological images, with the goal of maximizing the learning accuracy from very limited labeling. This method involves manual annotation of the most valuable unlabeled samples, which are then integrated into the training set. The model is then iteratively updated with an increasing training set. Here, two selection strategies are discussed for the proposed deep active learning framework: An entropy-based strategy and a confidence-boosting strategy. The proposed method has been

A Self-Configuring Deep Learning Network for Segmentation of Temporal Bone Anatomy in Cone-Beam CT Imaging.

Preoperative planning for otologic or neurotologic procedures often requires manual segmentation of relevant structures, which can be tedious and time-consuming. Automated methods for segmenting multiple geometrically complex structures can not only streamline preoperative planning but also augment minimally invasive and/or robot-assisted procedures in this space. This study evaluates a state-of-the-art deep learning pipeline for semantic segmentation of temporal bone anatomy.

An Efficient Deep Learning Approach for Brain Tumor Segmentation using 3D Convolutional Neural Network

Efficient labeling of retinal fundus photographs using deep active learning.

To compare the performance of four deep active learning (DAL) approaches to optimize label efficiency for training diabetic retinopathy (DR) classification deep learning models.

Automated Segmentation of Vertebrae on Lateral Chest Radiography Using Deep Learning

The purpose of this study is to develop an automated algorithm for thoracic vertebral segmentation on chest radiography using deep learning. 124 de-identified lateral chest radiographs on unique patients were obtained. Segmentations of visible vertebrae were manually performed by a medical student and verified by a board-certified radiologist. 74 images were used for training, 10 for validation, and 40 were held out for testing. A U-Net deep convolutional neural network was employed for segmentation, using the sum of dice coefficient and binary cross-entropy as the loss function. On the test set, the algorithm demonstrated an average dice coefficient value of 90.5 and an average intersection-over-union (IoU) of 81.75. Deep learning demonstrates promise in the segmentation of vertebrae on lateral chest radiography.

Getting Started with Deep Learning in Medical Imaging

Current and Emerging Trends in Medical Image Segmentation With Deep Learning

Classification Performance of Deep Learning Models for the Assessment of Vertical Dimension on Lateral Cephalometric Radiographs.

<b>Background/Objectives</b>: Vertical growth pattern significantly influences facial aesthetics and treatment choices. Lateral cephalograms are routinely used for the evaluation of vertical jaw relationships in orthodontic diagnosis. The aim of this study was to evaluate the performance of deep learning algorithms in classifying cephalometric radiographs according to vertical skeletal growth patterns without the need for anatomical landmark identification. <b>Methods</b>: This study was carried out on lateral cephalometric radiographs of 1050 patients. Cephalometric radiographs were divided into 3 subgroups based on FMA, SN-GoGn, and Cant of Occlusal Plane angles. Six deep learning models (ResNet101, DenseNet 201, EfficientNet B0, EfficientNet V2 B0, ConvNetBase, and a hybrid model) were employed for the classification of the dataset. The performances of the well-known deep learning models and the hybrid model were compared for accuracy, precision, F1-Score, mean absolute error, Cohen


## Raw_Introduction


Digital pathology has transformed the field of histopathological analysis by employing advanced computational methods to enhance the diagnosis and prognosis of diseases [1], [2]. Semantic segmentation is a pivotal technique in digital pathology, which involves segmenting images into distinct regions that represent various tissue structures, cell types, or subcellular elements [3]- [5]. The precision and efficiency of semantic segmentation are crucial for a wide range of applications, including the detection, grading, and prediction of outcomes for tumors, as well as for the examination of tissue morphology and cell interactions. Consequently, the development and refinement of robust segmentation algorithms are of paramount importance for the continued progress in the field of digital pathology [6]- [8].

Digital pathology has transformed the field of histopathological analysis by employing advanced computational methods to enhance the diagnosis and prognosis of diseases [1], [2]. Semantic segmentation is a pivotal technique in digital pathology, which involves segmenting images into distinct regions that represent various tissue structures, cell types, or subcellular elements [3]- [5]. The precision and efficiency of semantic segmentation are crucial for a wide range of applications, including the detection, grading, and prediction of outcomes for tumors, as well as for the examination of tissue morphology and cell interactions. Consequently, the development and refinement of robust segmentation algorithms are of paramount importance for the continued progress in the field of digital pathology [6]- [8].

athology, segmentation and classification of tissue slides by neural networks will not only aid clinical diagnosis based on current guidelines and practice, but will likely facilitate the creation of refined and improved future diagnostic guidelines using quantitative computational metrics. Additionally, neural networks can generate searchable data repositories [20], providing practicing clinicians and students access to collections of domain knowledge, such as labeled images and associated clinical outcomes that were not previously available [21][22][23]. While this end goal necessitates a combination of curated pathological datasets, machine learning classifiers [4], automatic anomaly detection [24,25], and efficient searchable data hierarchies [22]; pipelines for creating easily viewable annotations on pathology images are a necessary first step. Towards this aim, we have developed an iterative interface between the successful semantic segmentation network DeepLab v2 [26] and the wi


## Synthese


L'étude vise à développer un algorithme de deep learning end-to-end permettant la détection et la segmentation de cellules individuelles en pathologie numérique à partir de point labels uniquement, sans nécessiter d'annotations pixel par pixel coûteuses.


## Raw_Full_Text


. Zhang L, Jindal B, Alaa A, Weinreb R, Wilson D, Segal E, et al. Generative AI
enables medical image segmentation in ultra low-data regimes. Nat Commun. (2025)
16:6486. doi: 10.1038/s41467-025-61754-6
7. Ashraf M, Robles WRQ, Kim M, Ko YS Yi MY, A. loss-based patch
label
denoising
method
for
improving
whole-slide
image
analysis
using
a
convolutional neural network. Sci Rep. (2022) 12:1392. doi: 10.1038/s41598-022-05
001-8
8. Shi J, Zhang K, Guo C, Yang Y, Xu Y, Wu J, et al. Survey of label-noise
deep learning for medical image analysis. Med Image Anal. (2024) 95:103166.
doi: 10.1016/j.media.2024.103166
9. Song H, Kim M, Park D, Shin Y, Lee JG. Learning from noisy labels with deep
neural networks: a survey. IEEE Trans Neural Netw Learn Syst. (2023) 34:8135–53.
doi: 10.1109/TNNLS.2022.3152527
10. Gulshan V, Peng L, Coram M, Stumpe MC, Wu D, Narayanaswamy A,
et al. Development and validation of a deep learning algorithm for detection
of diabetic retinopathy in retinal fundus photographs.

Serruys, P.W. Advanced deep
learning methodology for accurate, real-time segmentation of high-resolution intravascular ultrasound images. Int. J. Cardiol.
2021, 339, 185–191. [CrossRef]
63.
Nishi, T.; Yamashita, R.; Imura, S.; Tateishi, K.; Kitahara, H.; Kobayashi, Y.; Yock, P.G.; Fitzgerald, P.J.; Honda, Y. Deep learning-
based intravascular ultrasound segmentation for the assessment of coronary artery disease. Int. J. Cardiol. 2021, 333, 55–59.
[CrossRef]
64.
Balaji, A.; Kelsey, L.J.; Majeed, K.; Schultz, C.J.; Doyle, B.J. Coronary artery segmentation from intravascular optical coherence
tomography using deep capsules. Artif. Intell. Med. 2021, 116, 102072.
65.
Meng, L.; Jiang, M.; Zhang, C.; Zhang, J. Deep learning segmentation, classification, and risk prediction of complex vascular
lesions on intravascular ultrasound images. Biomed. Signal Process. Control 2023, 82, 104584. [CrossRef]
66.
Sun, S.; Sonka, M.; Beichel, R.R. Graph-based IVUS segmentation with efficient computer-aided


## Raw_Robust_Training:


tation-Maximization-based (EM) algorithm on top of DeepLabv1 [6] to estimate segmentation labels for the weak set of images (only with box information). In each training step, segmentation labels are estimated based on the network output in an EM fashion. Dai et al. [12] propose an iterative training approach that alternates between generating region proposals (from a pool of fixed proposals) and fine-tuning the network. Similarly, Khoreva et al. [26] use an iterative algorithm but rely on GrabCut [47] and handcrafted rules to extract the segmentation mask in each iteration. Our work differs from these previous methods in two significant aspects: i) We replace hand-crafted rules with an ancillary CNN for extracting probabilistic segmentation labels for an object within a box for the weak set. ii) We use a self-correcting model to correct for the mismatch between the output of the ancillary CNN and the primary segmentation model during training.


## Quote


In this study, we introduce DeepEdit, a method that enables an uncertainty-driven active learning workflow for labelling medical images using a framework that combines deep learning-based automatic segmentation and interactive edits.


## Raw_Conclusion


In this study, we introduce DeepEdit, a method that enables an uncertaintydriven active learning workflow for labelling medical images using a framework that combines deep learning-based automatic segmentation and interactive edits. Compared to previous interactive approaches, DeepEdit can be easily integrated into any 3D medical segmentation pipeline that includes active learning strategies. Using DeepEdit, biologists/clinicians can 1) obtain an automatic segmentation that can later be modified or refined by providing clicks through a user interface (e.g., 3D Slicer, OHIF), or 2) provide clicks to get a segmentation (semi-automatic segmentation). This could significantly reduce the time clinicians/biologists spend on annotating more datasets, which translates in less cost and effort spent on this process.
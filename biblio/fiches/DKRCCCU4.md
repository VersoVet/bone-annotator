# Mask-aware foundational-model embeddings for 18F-FDG-PET/CT prognosis in multiple myeloma.



## Resume


Mask-aware foundational-model embeddings for 18F-FDG-PET/CT prognosis in multiple myeloma.

To test whether internal memory states from a medical foundational segmentation model can serve as compact, mask-aware embeddings for predicting progression-free survival (PFS) in multiple myeloma (MM) from whole-body [

Ultra-low-dose 18F-FDG brain PET/MR denoising using deep learning and multi-contrast information

Multi-modal segment anything model (mmSAM) for tumor segmentation in multi-tracer oncologic PET/CT

Abstract Purpose Lesion segmentation is important in targeted radionuclide therapy dosimetry. In this study, we proposed a novel 2D multi-modal Segment Anything Model (mmSAM) for lesion segmentation in whole-body multi-tracer PET/CT images. Methods The AutoPET 2024 dataset, including 18F-PSMA (369 subjects), 18F-FDG (170 subjects) and 68Ga-PSMA (170 subjects) PET/CT images and their corresponding tumor masks, was used in this study. The 18F-PSMA PET/CT dataset was used as the primary dataset and was divided into 233: 36: 100 for training, validation and testing the mmSAM, using both PET and CT input. The transferability of the primary model was evaluated on 100 patients on other 2 datasets, without and with fine-tuning using 70 cases of 18F-FDG and 68Ga-PSMA respectively. Standard single modal 2D SAM with only PET input, 3D nnUNet with two-channel PET/CT input and the thresholding-based method were also implemented for comparison. Mean Dice, the 95th percentile Hausdorff distance (mean

Foundation Models Meet Medical Image Interpretation.

Facing challenges such as limited annotated data and insufficient model generalization in medical deep learning, foundation models (FMs) are reshaping the paradigm of medical image interpretation through large-scale pretraining and efficient fine-tuning. Unlike traditional models focused on single modality and task, FMs enable multi-modal representation and task-agnostic transfer, adapting to various downstream applications without extensive annotation or retraining. This paper systematically reviews the research progress on medical FMs, focusing on medical tasks, datasets, and evaluation metrics. It covers key interpretation tasks such as classification, segmentation, generation, and prognosis prediction. At the data level, it integrates multi-source data including 2-dimensional (2D)/3D medical imaging, vision-language data, electronic health records (EHRs), physiological signals, and bioinformatics data, and summarizes the evaluation metrics for each task. On this basis, the paper ca

18F-FDG Positron Emission Tomography - An Innovative Technique for the Diagnosis of a Canine Lameness.

<h4>Introduction</h4>Positron emission tomography (PET) imaging with fluorine-18-fluorodeoxyglucose (18F-FDG) is widely known for its use in the diagnosis and tracking of primary and metastatic tumors via uptake and retention of the radiopharmaceutical by hypermetabolic cells. 18F-FDG is also used to study the normal physiology of glucose uptake, metabolism, and muscle activity during and after exercise.<h4>Background</h4>A pilot study adding PET imaging to the diagnostic evaluation of canine patients undergoing computed tomography (CT) for mild or intermittent thoracic and pelvic limb lameness is ongoing. Dogs with an observable (grade 1-2/5) lameness that have undergone routine radiography and complete physical examination by board-certified veterinary surgeons and sports medicine and rehabilitation specialists are enrolled. Each patient undergoes leash walking for 15 min prior to premedication and induction of general anesthesia for the PET-CT examination. 18F-FDG is injected intrav

Large Foundation Model for Cancer Segmentation.

Recently, large language models such as ChatGPT have made huge strides in understanding and generating human-like text and have demonstrated considerable success in natural language processing. These foundation models also perform well in computer vision. However, there is a growing need to use these technologies for specific medical tasks, especially for identifying cancer in images. This paper looks at how these foundation models, such as the segment anything model, could be used for cancer segmentation, discussing the potential benefits and challenges of applying large foundation models to help with cancer diagnoses.

Foundation Models for Volumetric Medical Imaging: Opportunities, Challenges, and Future Directions

Foundation models, known as the large-scale, pretrained models capable of generalizing across diverse tasks, have significantly advanced the field of medical image analysis. While most early applications focused on 2D modalities, the unique challenges and opportunities associated with volumetric medical imaging have recently attracted growing interest. This study provides a comprehensive overview of the current landscape of foundation models tailored for volumetric medical image analysis, with a focus on CT, MRI, and PET imaging. We examine key components of these models, including 3D architectures, training strategies, and supported modalities. In addition, we highlight their contribution to major clinical tasks such as classification and prediction, segmentation, image registration, quality enhancement, and visual question answering. Critical challenges of these models, including high computational cost, limited and less diverse 3D datasets, and domain adaptation, are discussed alongside the promising solutions and future research directions. By synthesizing recent advances in volumetric foundation models and outlining key technical and clinical challenges, this review provides a thorough roadmap toward the development of scalable, generalizable, and clinically applicable AI systems for volumetric medical images.

FM-Adapt: Foundation model adaptation with photoacoustic-supervised learning for interventional ultrasound.

Foundation models (FMs), such as the Segment Anything Model (SAM), have remarkable capabilities for general-purpose segmentation tasks through large-scale pre-training. However, a substantial domain shift limits their effectiveness in complex medical imaging. Here we introduce FM-Adapt, the first parameter-efficient adaptation of a FM (SAM-based vision transformer) into a resolution-agnostic architecture with photoacoustic (PA)-supervised learning for dual-target interventional ultrasound (US) segmentation. We demonstrate FM-Adapt in the context of PA-supervised interventions, specifically for US-guided needle tracking and simultaneous target identification (breast tumor segmentation). We train once with this unified adaptation framework to produce two specialized model weights: USPA-SAM for real-time tracking of needles and BT-SAM for segmenting breast tumors. This framework utilizes frozen pre-trained encoder components and fine-tunes only the mask decoder, allowing the model to proc


## Raw_Full_Text


l
fractures: impact of PET/CT-deﬁned lesion
activity in multiple myeloma
Bedirhan Albayrak1, Yunus Emre Yıldırım2, Ercan
Bayar3, Furkan Erdo˘gan4, Hüseyin Sina Cos¸kun4,
Nevzat Dabak4
1Samsun Training and Research Hospital, Samsun, Turkey
2Sinop Boyabat State Hospital, Sinop, Turkey
3Kastamonu Tosya State Hospital, Kastamonu, Turkey
4Ondokuz Mayıs University, Samsun, Turkey
Introduction: PBK is a widely used intervention in the man-
agement of painful vertebral compression fractures (VCFs) in
MM. While PET/CT imaging plays a central role in disease
monitoring, its potential to predict intraoperative complications
such as bleeding has not been established. We aim to investigate
whether 18F-FDG PET/CT-deﬁned lesion activity predicts in-
traoperative bleeding risk during percutaneous balloon kypho-
plasty (PBK) in patients with multiple myeloma (MM), and to
explore the correlation between radiological restoration and
clinical outcomes. Material and Methods: This study evaluated
Abstracts

Friday 
Abstract-based Programme 
 
 
145  
RPS 1312-11 
Bone involvement in children with lymphoma: results of a PET/MR study 
*L. Pilati*¹, G. Fichera¹, S. Bertin¹, M. Pillon¹, D. Cecchin¹, P. Zucchetta²,  
C. Giraudo¹; ¹Padua/IT, ²Treviso/IT 
(lucia.pilati@studenti.unipd.it) 
 
Purpose: The objective of this study was to assess the diagnostic value of 
18F-FDG-PET/MR for bone involvement in pediatric patients with lymphoma 
Methods or Backround: Children and adolescents (i.e., <21 years-old) with 
lymphoma who underwent a 18F-FDG-PET/MR at diagnosis, from January 
2017 to December 2022 were included. For each PET/MR site (skull, upper 
and lower extremities, and axial skeleton) and number of skeletal lesions (up to 
five) were recorded with a separate evaluation of T1w, TIRM and PET 
datasets. PET/MR was considered positive when a lesion was visible on T1W 
and/or TIRM and had high metabolic activity (higher than the mediastinal blood 
pool). Biopsy or a combined reference standard,

aseline 18F-FDG PET/CT exams in oestrogen 
positive breast cancer patients according to 18F-FDG uptake in the 
primary tumour: a single-centre retrospective analysis 
*M. Lenaerts*¹, L. Van der Voort¹, M. Smidt¹, C. Van De Weijer¹,  
V. Tjan-Heijnen¹, F. A. Gallagher², L. Aloj², T. van Nijnatten¹; ¹Maastricht/NL, 
²Cambridge/UK 
(melissa.lenaerts@maastrichtuniversity.nl) 
 
Purpose: This study aimed to assess the proportion of ER-positive tumours 
with suboptimal 18F-FDG uptake. The extent of breast cancer is an important 
prognostic factor in locally advanced breast cancer (LABC). Therefore, staging 
using 18F-FDG PET/CT is recommended. However, previous studies have 
confirmed a significantly lower degree of 18F-FDG uptake in primary breast 
tumours of the oestrogen receptor (ER)-positive subtype compared to other 
subtypes. Consequently, suboptimal 18F-FDG uptake in ER+ LABC might lead 
to suboptimal staging. 
Methods or Backround: Baseline 18F-FDG PET/CT scans of female patients 
d

isclose 
Rulin Xu: Nothing to disclose 
Jian Guan: Nothing to disclose 
Mengya Sun: Nothing to disclose 
 
RPS 1107-10 
Hybrıd F18-FDG PET/MRI in endometrial cancer: staging accuracy, 
quantitative analysis, and imaging characteristics of histological 
subtypes 
*D. Kuru Öz*, M. Araz, S. N. Yılmazer Zorlu, B. Varlı, C. Soydal, S. Taşkın,  
E. Ozkan, G. A. Erden, O. Kücük; Ankara/TR 
(digdem_k@hotmail.com) 
 
Purpose: The aim of this study is to evaluate the diagnostic performance of 
F18-FDG PET/MRI in endometrial cancer (EC) staging, determine the 
individual contributions of PET and MRI, compare PET/CT and PET/MRI 
findings, quantitatively assess the primary tumor (PT) and metastatic lymph 
nodes (LN), and investigate the differences in quantitative measurements 
among histological subtypes. 
Methods or Backround: Between February 2020 and March 2022, a total of 
44 patients who were diagnosed with EC via biopsy were included in the study. 
Following whole-body PET/CT, pelvic PET/MRI

, respectively.). 
Conclusion: Our findings highlight the potential clinical relevance of [18F]-
PSMA-1007 PET-based radiomics models in the non-invasively prediction of 
intraprostatic lesions in patients with PCa, and show better diagnostic 
performance compared to baseline models. 
Limitations: Not applicable 
Ethics committee approval: Approval was granted by the Ethics Committee 
of the First Affiliated Hospital of Xi’an Jiaotong University. 
Funding for this study: No funding was obtained for this study, 
Author Disclosures: 
Xiaoyi Duan: Nothing to disclose  
Yunxuan Li: Nothing to disclose 
Ruxi Chang: Nothing to disclose 
Zhuonan Wang: Nothing to disclose 
Liang Luo: Nothing to disclose 
Yuting Liao: Nothing to disclose 
 
16:00-17:30 
Research Stage 1 
Research Presentation Session: Artificial 
Intelligence & Machine Learning & Imaging 
Informatics 
 
RPS 2105 
Exploring the latest frontiers in machine 
learning techniques for MDCT 
advancements 
Moderator 
R. Mirón Mombiela;

een limited and advanced axillary disease 
on baseline 18F-FDG PET/CT were not significantly different within each of the 
breast molecular subtypes. Breast molecular subtype is important here since it 
showed to be a significant predictor of axillary response. Therefore, baseline 
axillary disease extent should be given a less important status while breast 
molecular subtype should be considered important to guide axillary treatment 
strategies in cN+ patients treated with NST. 
Limitations: No limitations were identified 
Ethics committee approval: Due to the retrospective design of the study, the 
necessity to obtain written informed consent was waived by the local medical 
ethics committee. 
Funding for this study: Funding was received from the University Fund 
Limburg (SWOL; project 20.048) and Dutch Cancer Society (KWF – REFINE-
trial; project 14055). 
Author Disclosures: 
Marjolein Smidt: Nothing to disclose 
Thiemo van Nijnatten: Nothing to disclose 
Cornelis De Mooij: Nothing

Abstract-based Programme 
 
 
57  
Wednesday 
RPS 602-6 
Incorporating breast cancer molecular subtype rather than axillary 
disease extent on baseline 18F-FDG PET/CT in axillary treatment 
strategies 
F. v. Amstel¹, C. De Mooij¹, J. Simons², C. Mitea¹, C. Van Der Pol³, E. Luiten⁴, 
L. Koppert², M. Smidt¹, *T. van Nijnatten*¹; ¹Maastricht/NL, ²Rotterdam/NL, 
³Leiderdorp/NL, ⁴Al Ain/AE 
(thiemovn@gmail.com) 
 
Purpose: In clinically node-positive (cN+) patients treated with neoadjuvant 
systemic therapy (NST), axillary disease extent on baseline 18F-FDG PET/CT 
combined with pathologic axillary response to NST has been proposed to 
guide axillary treatment de-escalation. This study aimed to assess how breast 
cancer molecular subtype would affect such a treatment strategy. 
Methods or Backround: Patients with cN+ breast cancer treated with NST in 
the RISAS trial (NCT02800317) who underwent 18F-FDG PET/CT at baseline 
were included (period 2017-2019). Baseline 18F-FDG PET/CT exams were


## Raw_A._Fate-Sam_Pipeline


3) Memory Attention and Mask Decoding: In this step, the anatomical knowledge and volumetric consistency contained in ḟ i s are used to guide the test slice image embeddings f i , enabling the generation of segmentation mask predictions.


## Raw_B-0734_11:15


Simultaneous[18F]-FETMR/PETinpatientswithcerebraltumours: comparisonwithconventionalPET/CT M. Souvatzoglou, S. Fuerst, C. Kruschke, S. Nekolla, S. Ziegler, C. Ganter, E. Rummeny, M. Schwaiger, A. Drzezga; Munich/DE (msouvatz@yahoo.de)


## Quote


A study [48] highlighted the use of bone scintigraphy and 18 F-FDG PET/CT as effective imaging modalities capable of detecting metabolic and bone changes before the onset of clinical symptoms.

A study [48] highlighted the use of bone scintigraphy and 18 F-FDG PET/CT as effective imaging modalities capable of detecting metabolic and bone changes before the onset of clinical symptoms.


## Insight


methodology: Le PET-CT au 18F-FDG peut fournir des données physiologiques complémentaires aux techniques d’imagerie morphologique standard (radiographie, échographie, CT), potentiellement utiles pour détecter des anomalies musculaires subtiles non apparentes autrement.

methodology: Le PET/TDM au Na18F corégistré à l’IRM constitue une approche multimodale visant à détecter et quantifier les altérations osseuses pathologiques précoces dans un modèle canin de PTOA du genou induite par ACLT, en complément de l’évaluation morphologique par IRM.


## Raw_Related_Literature


While task-specific architectures is the main stream, a parallel line of research investigates the integration of large foundation models (FMs) into medical analysis. The Segment Anything Model (SAM) [10], trained on over one billion masks, demonstrated zero-shot segmentation capabilities through promptable inference, where users provide points, boxes, or coarse masks to guide segmentation. Its successor, SAM 2 [11], extended these capabilities to video segmentation with temporal consistency mechanisms. Recognizing the potential of these models for medical imaging, specialized adaptations emerged. MedSAM [12] fine-tuned SAM in various medical sets. Medical SAM 2 [13] and MedSAM-2 [14] leveraged SAM 2's video processing capabilities by treating scans as video along the slice axis. These approaches demonstrated promising few-shot performance across various organs and modalities when provided with suitable anatomical prompts [15]. Despite advances, FMs remain under-utilized for brain tumo


## Raw_Conclusion


This study demonstrates that promptable foundation models can be used for semi-automated target volume contouring. Their effectiveness for producing GTV segmentation masks based on sparse geometric prompts in MR images from MRI-linacs was evaluated for four different base foundation models and up to six distinct prompt types that could be provided by a user.


## Raw_Dataset


For the evaluation of the promptable foundation models, a large dataset of planning MRIs from MRIlinacs was assembled, featuring tumors from patients treated at different institutions. No new data was generated for this study. Instead, existing retrospectively collected MRI scans and clinically used GTV segmentation masks were used for the evaluation.


## Synthese


La tomographie par émission de positons au 18F-FDG, largement utilisée pour le diagnostic et le suivi des tumeurs primaires et métastatiques via la captation du radiotraceur par les cellules hypermétaboliques, trouve également des applications dans l’étude de la physiologie de l’uptake du glucose et de l’activité musculaire. Les données physiologiques supplémentaires fournies par le PET présentent un intérêt particulier en médecine du sport et en rééducation vétérinaire, car elles peuvent contribuer au diagnostic d’anomalies subtiles non détectables par radiographie ou échographie. Contrairement à l’échographie ou à l’IRM, le PET-CT permet un balayage corporel global avec localisation morphologique objective des lésions et mesures fonctionnelles quantifiables, utiles pour documenter la réponse thérapeutique dans des groupes musculaires difficiles à évaluer autrement. L’accessibilité croissante des équipements PET-CT intégrés dans les centres universitaires et de référence vétérinaires, associée à une demi-vie courte du fluor-18 (110 min) permettant la libération du patient le jour même, favorise l’emploi du 18F-FDG comme complément diagnostique aux findings CT chez les chiens présentant des pathologies d’épaule, de coude, du rachis lombaire ou des membres pelviens.


## Methodologie


La tomographie par émission de positons au 18F-FDG, largement utilisée pour le diagnostic et le suivi des tumeurs primaires et métastatiques via la captation du radiotraceur par les cellules hypermétaboliques, trouve également des applications dans l’étude de la physiologie de l’uptake du glucose et de l’activité musculaire. Les données physiologiques supplémentaires fournies par le PET présentent un intérêt particulier en médecine du sport et en rééducation vétérinaire, car elles peuvent contribuer au diagnostic d’anomalies subtiles non détectables par radiographie ou échographie. Contrairement à l’échographie ou à l’IRM, le PET-CT permet un balayage corporel global avec localisation morphologique objective des lésions et mesures fonctionnelles quantifiables, utiles pour documenter la réponse thérapeutique dans des groupes musculaires difficiles à évaluer autrement. L’accessibilité croissante des équipements PET-CT intégrés dans les centres universitaires et de référence vétérinaires, associée à une demi-vie courte du fluor-18 (110 min) permettant la libération du patient le jour même, favorise l’emploi du 18F-FDG comme complément diagnostique aux findings CT chez les chiens présentant des pathologies d’épaule, de coude, du rachis lombaire ou des membres pelviens.


## Raw_Discussion


One reason for higher correlation between PET findings and clinical lameness is the ability of PET to identify early metabolic changes prior to the development of structural pathology. Increased 18F-NaF uptake in bone is associated with areas of increased blood flow and osteoblastic or osteoclastic activity resulting in exposed hydroxyapatite matrix. 15 The 18F-NaF gets adsorbed on the exposed bone matrix, similar to the 99 m-Technetium bisphosphonate used in scintigraphy, but with greater affinity. 16 In multiple elbows, increased activity on PET images was seen in locations where there was no or minimal structural change on CT. This was most commonly seen in the lateral humeral epicondyle but was also seen in other locations such as the medial humeral epicondyle, anconeal process, radial head, and even the medial coronoid process.


## Raw_Proposed_Architecture


We are proposing a hybrid interpretable deep learning model that integrates representation learning and interpretable machine learning techniques to address the challenges of skin cancer diagnosis. First, each input image is partitioned into segments; later, these segments are transformed into high-dimensional embeddings by leveraging a pre-trained convolutional neural network (CNN), e.g., VGG-16, ResNet-50, etc. These embeddings (features) represent meaningful features of skin lesions, capturing essential patterns and details.

We are proposing a hybrid interpretable deep learning model that integrates representation learning and interpretable machine learning techniques to address the challenges of skin cancer diagnosis. First, each input image is partitioned into segments; later, these segments are transformed into high-dimensional embeddings by leveraging a pre-trained convolutional neural network (CNN), e.g., VGG-16, ResNet-50, etc. These embeddings (features) represent meaningful features of skin lesions, capturing essential patterns and details.


## Raw_F_Prompt_Specifications


You are a radiology informatics expert building a structured slot schema for whole-body 18F-FDG PET/CT reports.
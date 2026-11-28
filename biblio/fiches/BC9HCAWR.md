# [A design of interactive review for computer aided diagnosis of pulmonary nodules based on active learning].



## Resume


[A design of interactive review for computer aided diagnosis of pulmonary nodules based on active learning].

Automatic detection of pulmonary nodule based on computer tomography (CT) images can significantly improve the diagnosis and treatment of lung cancer. However, there is a lack of effective interactive tools to record the marked results of radiologists in real time and feed them back to the algorithm model for iterative optimization. This paper designed and developed an online interactive review system supporting the assisted diagnosis of lung nodules in CT images. Lung nodules were detected by the preset model and presented to doctors, who marked or corrected the lung nodules detected by the system with their professional knowledge, and then iteratively optimized the AI model with active learning strategy according to the marked results of radiologists to continuously improve the accuracy of the model. The subset 5-9 dataset of the lung nodule analysis 2016(LUNA16) was used for iteration experiments. The precision, F1-score and MioU indexes were steadily improved with the increase of t

Active learning based image annotation

Active learning with noise modeling for medical image annotation

Active learning with applications in biomedical document annotation

Effective image annotation via active learning

Trustworthy learning with (un)sure annotation for lung nodule diagnosis with CT

The Lung Image Database Consortium (LIDC) and Image Database Resource Initiative (IDRI): A Completed Reference Database of Lung Nodules on CT Scans

Purpose:The development of computer‐aided diagnostic (CAD) methods for lung nodule detection, classification, and quantitative assessment can be facilitated through a well‐characterized repository of computed tomography (CT) scans. The Lung Image Database Consortium (LIDC) and Image Database Resource Initiative (IDRI) completed such a database, establishing a publicly available reference for the medical imaging research community. Initiated by the National Cancer Institute (NCI), further advanced by the Foundation for the National Institutes of Health (FNIH), and accompanied by the Food and Drug Administration (FDA) through active participation, this public‐private partnership demonstrates the success of a consortium founded on a consensus‐based process.Methods:Seven academic centers and eight medical imaging companies collaborated to identify, address, and resolve challenging organizational, technical, and clinical issues to provide a solid foundation for a robust database. The LIDC/IDRI Database contains 1018 cases, each of which includes images from a clinical thoracic CT scan and an associated XML file that records the results of a two‐phase image annotation process performed by four experienced thoracic radiologists. In the initial blinded‐read phase, each radiologist independently reviewed each CT scan and marked lesions belonging to one of three categories (“,” “,” and “non‐”). In the subsequent unblinded‐read phase, each radiologist independently reviewed their own marks along with the anonymized marks of the three other radiologists to render a final opinion. The goal of this process was to identify as completely as possible all lung nodules in each CT scan without requiring forced consensus.Results:The Database contains 7371 lesions marked “nodule” by at least one radiologist. 2669 of these lesions were marked “” by at least one radiologist, of which 928 (34.7%) received such marks from all four radiologists. These 2669 lesions include nodule outlines and subjective nodule characteristic ratings.Conclusions:The LIDC/IDRI Database is expected to provide an essential medical imaging research resource to spur CAD development, validation, and dissemination in clinical practice.


## Raw_B._Segmentation_With_Partially_Annotated_Regions


To reduce the annotation effort in the context of interactive segmentation, especially for instance segmentation, researchers have explored methods to suggest annotations [139], [241]- [243] or select informative samples [244]. A promising solution is active learning, the process of selecting the examples or regions that need to get human labels. In this way, we can obtain a model that achieves the desired accuracy faster and with low annotation cost. The flowchart of active learning for interactive segmentation on a conceptual level is shown in Fig. 6 (b). A comparison with selftraining, which explores no human interaction, is also demonstrated. Yang et al. [241] combined the deep network model with active learning to identify the most representative and uncertain areas for annotation. In instance-level segmentation of pulmonary nodules, Wang et al. [139] utilized active learning to overcome the annotation bottleneck by querying the most confusing unannotated instances for manual anno


## Raw_Full_Text


T. Mahmood et al.: Recent Advancements and Future Prospects in Active Deep Learning
[154] C. Shen, J. Zhao, J. Lu, H. Qi, and Z. Xue, ‘‘Pulmonary nodule
classification using knowledge transfer learning on LIDC-IDRI dataset,’’
Comput. Biol. Med., vol. 133, no. 1, 2021, Art. no. 104395.
[155] M. Alkhaleefah, S.-C. Ma, Y.-L. Chang, B. Huang, P. K. Chittem, and
V. P. Achhannagari, ‘‘Double-shot transfer learning for breast cancer
classification from X-ray images,’’ Appl. Sci., vol. 10, no. 11, p. 3999,
Jun. 2020.
[156] I. Hirra, M. Ahmad, A. Hussain, M. U. Ashraf, I. A. Saeed, S. F. Qadri,
A. M. Alghamdi, and A. S. Alfakeeh, ‘‘Breast cancer classification from
histopathological images using patch-based deep learning modeling,’’
IEEE Access, vol. 9, pp. 24273–24287, 2021.
[157] A. Mahbod, G. Schaefer, I. Ellinger, R. Ecker, A. Pitiot, and C. Wang,
‘‘Fusing fine-tuned deep features for skin lesion classification,’’ Comput.
Med. Imag. Graph., vol. 71, no. 1, pp. 19–29, Jan. 2019.
[158] D. Sun

ng cancer screening (LCS) trials. Their prevalence, accounting for 20-30% of 
all nodules, could significantly impact the false positive rate of lung cancer 
screening, potentially leading to an unnecessary number of follow-ups. This 
issue is particularly relevant when AI systems are employed as the primary 
readers, as they currently struggle with accurate classification of PFNs. 
Methods or Backround: We selected 1,253 baseline scans from the UK Lung 
Cancer Screening Trial based on the presence of pulmonary nodules 
exceeding 15 mm³ in volume. We employed the AI-based software AVIEW to 
automatically detect and volumetrically quantify solid pulmonary nodules. 
Subsequently, all AI-detected pulmonary nodules with a volume of ≥30 mm³ 
underwent visual classification by an experienced reader, distinguishing 
between PFNs and non-PFNs. Pulmonary nodules measuring <100 mm³ were 
considered negative, while those ≥100 mm³ were categorized as positive. 
Results or Findings: At the nodule l

rsity School of Medicine, Radiology, Toyoake,
Japan 2Canon Medical Systems Corporation, Otawara, Japan
3Toshiba Corporation, kawasaki, Japan 4Kobe University Graduate
School of Medicine, Radiology, Kobe, Japan 5Kobe University
Graduate School of Mediciine, Division of Functional and Diagnostic
Imaging Research, Department of Radiology, Kobe, Japan
Keywords Computer-aided volumetry, Convolutional neural net-
work, CT, Nodule
Purpose
3D computer-aided volumetry (CADv) has been suggested as one of
the important roles for management of pulmonary nodules detected
on CT examinations in not only some CT Lung Screening, but also
routine clinical practice. On the other hands, some guidelines and
literatures for pulmonary nodule management are suggested as useful
to evaluate nodule components such as ground-glass opacity (GGO)
and solid component. In these situations, there are no major papers
that address to demonstrate the utility of convolutional neural network
(CNN) for measurement of both n

ration process, avoiding any deformations in the lung images, and
completing the re-identiﬁcation process in a time-efﬁcient manner.
References
[1]
Bonavita I, Rafael-Palou X, Ceresa M, Piella G, Ribas V,
Gonza´lez Ballester MA (2019) Integration of convolutional
neural networks for pulmonary nodule malignancy assessment
in a lung cancer classiﬁcation pipeline. Computer Methods and
Programs in Biomedicine 185(105172):1–9
[2]
Koch G (2015) Siamese neural networks for one-shot image
recognition. In: International Conference on Machine Learning.
Workshop on Deep Learning, vol. 2
MRI
based
3-dimensional
visualization
workﬂow
for the preoperative planning of nephron-sparing surgery
in Wilms’ tumor patients
M. Fitski1, J. W. Meulstee2, A. S. Littooij3,4, C. P. van de Ven1,
A. F. W. van der Steeg1, M. H. W. Wijnen1
1Princess Ma´xima Center for pediatric oncology, Pediatric Surgery,
Utrecht, Netherlands 2Radboud University Medical Center, 3DLab,
Nijmegen, Netherlands 3University Medical Center

References
[1]
Yoshino Y, Lu H, Kim H, Murakami S, Aoki T, Kido S (2019)
3D convolutional neural networks for automatic detection of
lung nodules from temporal subtraction images. International
Journal of Computer Assisted Radiology and Surgery S71–S72
[2]
Lu Y, Zhong A, Li Q, Dong B (2017) Beyond ﬁnite layer neural
networks: Bridging deep architectures and numerical differential
equations. arXiv:1710.10121
U-radiomics
combined
with
hyper-curvature
features
for predicting survival of patients with idiopathic pulmonary
ﬁbrosis
T. Uemuraa1, C. Watari1, J. Na¨ppi1, M. Matsuhiro2, N. Niki2,
H. Kim3, H. Yoshida1
1Massachusetts General Hospital/Harvard Medical School, Boston,
United States 2Tokushima University, Tokushima, Japan 3Kyushu
Institute of Technology, Kitakyushu, Japan
Keywords Radiomics, Deep learning, Survival analysis, Idiopathic
pulmonary ﬁbrosis
Purpose
Idiopathic pulmonary ﬁbrosis (IPF) is a chronic interstitial lung dis-
ease (ILD) that is characterized by progressive ﬁbrosi

osures: 
Abishek Gupta: Employee: Carpl.ai 
Charlene Liew: Nothing to disclose 
Vasantha Kumar Venugopal: Employee: Carpl.ai 
Atharva Mangesh Surve: Employee: Carpl.ai 
 
RPS 1205-9 
A deep learning module for automated detection and reporting of 
clinically significant lung nodules on low-dose chest CT scans 
*V. Popov*¹, J. Afnan¹, U. Kalabic², Z. Li³, D. Chen³, D. Hassan², D. Radisic²; 
¹Burlington, MA/US, ²Wenham, MA/US, ³East Lansing, MI/US 
(veljkopopov@gmail.com) 
 
Purpose: Lung cancer remains the leading cause of cancer death worldwide. 
Multicentre trials (NLST, NELSON) have proven the efficacy of lung cancer 
screening in high-risk patients using low-dose, non-contrast chest CT scans. A 
novel Artificial intelligence (AI) module for automated nodule detection and 
output to the structured report is proposed, to assist with increasing screening 
rates while maintaining high levels of diagnostic accuracy. 
Methods or Backround: The nnDetection framework was applied to train a

othing to disclose 
Zhenhui Nie: Nothing to disclose 
 
RPS 2104-5 
External validation of an AI algorithm for pulmonary nodule malignancy 
risk estimation on a dataset of incidentally detected pulmonary nodules 
*R. Dinnessen*¹, K. V. Venkadesh¹, D. Peeters¹, H. A. Piggelen-Gietema²,  
E. Scholten¹, C. M. Schaefer-Prokop³, C. Jacobs¹; ¹Nijmegen/NL, 
²Maastricht/NL, ³Amersfoort/NL 
(renate.dinnessen@radboudumc.nl) 
 
Purpose: An AI algorithm for malignancy risk estimation was developed and 
validated on screen-detected pulmonary nodules. We aimed to test the AI 
algorithm in clinical data and compare the results to the Brock model. 
Methods or Backround: A size-matched dataset of solid incidentally detected 
pulmonary nodules with a diameter range between 5-15 mm was collected, 
consisting of 53 malignant nodules from CT scans performed at least two 
months prior to a lung cancer diagnosis, and 53 benign nodules. Differences in 
patient and nodule characteristics between the malignant

T. Mahmood et al.: Recent Advancements and Future Prospects in Active Deep Learning
FIGURE 1. The figure depicts the step-wise process of medical image analysis. It highlights the sequential tasks to extract valuable information from
medical images, enabling intelligent diagnosis, decision-making, and prognosis.
strategy evolution. It highlights the advancements made in
medical imaging and highlights the challenges needed for
fully automated cancer tumor identification.
The significant objective of the proposed study are as
under:
• The study explores integrating DL-based models in
medical image investigation, covering data acquisition,
preprocessing, detection, segmentation, and classifica-
tion methodologies.
• The primary aim of the review study is to guide
researchers in developing advanced computer-aided
design (CAD) techniques that may aid radiologists in
the timely detection, segmentation, and grading cancers
abnormalities.
• Deep learning models have advanced medical image
anal

Abstract-based Programme 
 
 
25  
Wednesday 
RPS 304-6 
Feasibility of pulmonary MRI for lung nodule detection and quantification 
using AI-accelerated 3D gradient echo imaging 
*A. W. Marka*¹, M. Steinhardt¹, M. Graf¹, A. Sauter¹, K. Weiss², M. Makowski¹, 
D. C. Karampinos¹, J. Gawlitza¹, S. Ziegelmayer¹; ¹Munich/DE, ²Hamburg/DE 
(alexander.marka@gmail.com) 
 
Purpose: Pulmonary MR imaging has made substantial progress in detecting 
lung nodules through optimisation and developing new sequences in recent 
years. Nevertheless, the widespread integration of MRI as an alternative 
method in lung cancer screening is limited either by long scan times or 
insufficient signal-to-noise ratio. 
Methods or Backround: In this prospective trial, patients with benign and 
malignant lung nodules admitted between December 2021 and December 
2022 underwent low-dose chest CT and pulmonary MRI using a 3D gradient 
echo sequence, accelerated with a combination of parallel imaging, 
compressed sensing,


## Raw_Literature_Review


and improved lung nodule segmentation performance with Dice of 0.796, Jaccard of 0.665, and 0.789 sensitivity. He and Li [38] presented an ISHAP (Improved SHapley Additive exPlanations)-based model to classify lung nodules. Medical prior knowledge was used to extract semantic and radiomics features. ISHAP explanation and recursive feature elimination algorithm were applied to guide important features and classifiers with parameters. Then, the ISHAP-based model utilized to classify pulmonary nodules into cancer and non-cancer on the LIDC dataset obtained 0.873 of accuracy, 0.885 of specificity, and 0.862 of sensitivity. Huidrom et al. [39] focused neuro-evolutional approach containing a feed-forward neural network for the detection of pulmonary nodules. This method worked with particle swarm optimization and cuckoo search algorithm and yielded 95.5% of accuracy and 95.8% of sensitivity. Similarly, another research presented by [40] to detect lung cancer detection based on CNN and gen-


## Resultats


Cette étude évalue des architectures d'apprentissage profond 2D, notamment les réseaux de neurones convolutifs (CNN) et les réseaux de croyance profonde (DBN), pour la classification et la détection de nodules pulmonaires à partir du dataset LIDC, comprenant 1 010 patients et 2 545 nodules de diamètre supérieur à 3 mm, avec validation croisée leave-one-out. Ces méthodes permettent de s'affranchir de l'extraction manuelle de features, contrairement aux systèmes CAD traditionnels. Plusieurs approches combinant CNN 2D à divers classificateurs (autoencodeur, ensemble de classificateurs, architecture DetectNet dérivée de YOLO, Faster R-CNN modifié) atteignent des performances élevées, certaines proches du niveau des radiologues, pour la classification de la malignité et la détection des nodules. L'exploitation de multiples plans (axial, coronal, sagittal) permet de conserver partiellement l'information tridimensionnelle tout en limitant les ressources de calcul requises par rapport aux approches 3D complètes.


## Quote


CADe tools for pulmonary nodule detection have been commercially available since the early 2000s, with newer deep learning tools showing fewer false positives; Classical machine learning and deep learning methods are used for pulmonary nodule segmentation, volumetry and characterization
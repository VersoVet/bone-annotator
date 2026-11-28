# Automated Segmentation and Length Measurement of Metacarpal and Phalangeal Bones for Hand Radiograph Evaluation



## Resume


Automated Segmentation and Length Measurement of Metacarpal and Phalangeal Bones for Hand Radiograph Evaluation

Abstract
                Evaluating hand and wrist radiographs is essential in pediatric endocrinology and clinical genetics, particularly for the assessment of suspected skeletal anomalies. In this study, we present  Auto-Bone-Caliper, an automated system for the segmentation and length measurement of metacarpal and phalangeal (M&amp;P) bones, trained and evaluated on public datasets comprising both normal and dysmorphic cases. We first introduce InstanceSAM, a two-stage framework that detects and segments all 19 M&amp;P bones in pediatric hand radiographs, achieving Dice scores of 98.7% for normal bones and 95.0% for dysmorphic bones. We further develop and evaluate three methods for bone-length estimation, identifying a k-means–based approach as the most accurate, with relative errors of 2.2% for normal bones and 4.5% for dysmorphic bones. Our automated pipeline, Auto-Bone-Caliper, integrates InstanceSAM with the k-means–based length estimation method. Additionally, we statistically compare measurements obtained using Auto-Bone-Caliper on an independent dataset with a healthy reference catalog of normal bone morphologies, observing a high level of agreement (Wasserstein-1 distance = 0.012). Finally, we demonstrate a clinical use case of Auto-Bone-Caliper by obtaining M&amp;P profiles for three genetic conditions, namely Turner syndrome, achondroplasia, and pseudohypoparathyroidism. Our results highlight the potential of the Auto-Bone-Caliper to streamline and standardize M&amp;P length measurement, providing an objective and reproducible tool suitable for clinical application.

Carpal Bone Segmentation Using Fully Convolutional Neural Network.

Bone Age Assessment (BAA) refers to a clinical procedure that aims to identify a discrepancy between biological and chronological age of an individual by assessing the bone age growth. Currently, there are two main methods of executing BAA which are known as Greulich-Pyle and Tanner-Whitehouse techniques. Both techniques involve a manual and qualitative assessment of hand and wrist radiographs, resulting in intra and inter-operator variability accuracy and time-consuming. An automatic segmentation can be applied to the radiographs, providing the physician with more accurate delineation of the carpal bone and accurate quantitative analysis.

Deep learning methods allow fully automated segmentation of metacarpal bones to quantify volumetric bone mineral density.

Arthritis patients develop hand bone loss, which leads to destruction and functional impairment of the affected joints. High resolution peripheral quantitative computed tomography (HR-pQCT) allows the quantification of volumetric bone mineral density (vBMD) and bone microstructure in vivo with an isotropic voxel size of 82 micrometres. However, image-processing to obtain bone characteristics is a time-consuming process as it requires semi-automatic segmentation of the bone. In this work, a fully automatic vBMD measurement pipeline for the metacarpal (MC) bone using deep learning methods is introduced. Based on a dataset of HR-pQCT volumes with MC measurements for 541 patients with arthritis, a segmentation network is trained. The best network achieves an intersection over union as high as 0.94 and a Dice similarity coefficient of 0.97 while taking only 33 s to process a whole patient yielding a speedup between 2.5 and 4.0 for the whole workflow. Strong correlation between the vBMD meas

Table 1: Description of measurements on carpal and tarsal bones.

Growth and shaping of metacarpal and carpal cartilage anlagen: application of morphometry to the development of short and long bone. A study of human hand anlagen in the fetal period

A histological and morphometric analysis of human metacarpal and carpal anlagen between the 16th and 22nd embryonic weeks was carried out with the aim of studying the establishment of the respective anlage architecture. No differences in the pattern of growth were documented


## Raw_O_Hands


The recent addition of hand bones as potential sex indicators for skeletal remains is most welcome. Ancient collections such as the one used in this study often include metacarpals and phalanges, which can sometime be one of the only sources of full measurements. As detailed above, specific equations from other studies might not be appropriate, particularly if they require full sets of measurements as hand skeletal remains are often incomplete. The use of carpal bones and correctly side phalanges would also be very limited in such collections. However, all measurements available will be recorded and sexual dimorphism of the metacarpals and proximal first phalanges of these Neolithic populations analysed based on these dimensions (see Appendix 21 for full list).


## Quote


we introduce a new pipeline for automated segmentation and length measurement of the 19 M&P bones and assess its performance on normal and also dysmorphic hand radiographs that are frequently observed in genetic and endocrine bone disorders.

In particular, we accurately localize the hand region, the carpal bones (Region-1), and the metacarpal bones (Region-2).

In this work, we introduce an attention guided method to localize the discriminative local regions with only image-level labels, which is more practical and objective. In particular, we accurately localize the hand region, the carpal bones (Region-1), and the metacarpal bones (Region-2).

This study was designed to assess the accuracy of sex determination from the carpals, metacarpals and hand phalanges of hands using MRI with MLs.


## Methodologie


L'évaluation des radiographies de la main et du poignet constitue un outil diagnostique fondamental en endocrinologie pédiatrique et en génétique clinique, allant au-delà de la seule estimation de l'âge osseux pour révéler des anomalies morphologiques caractéristiques de nombreuses dysplasies squelettiques. L'analyse du profil des os métacarpiens et phalangiens (M&P), en particulier leur longueur et leurs proportions, s'est avérée un outil diagnostique utile pour des pathologies telles que la dysplasie diastrophique, le syndrome de Sotos, la dyschondrostéose, le syndrome de Turner ou encore l'hypochondroplasie, notamment grâce au catalogue de référence établi par Poznanski pour plus de 100 troubles. Toutefois, la mesure manuelle des 19 os M&P demeure un processus long, fastidieux et sujet à l'erreur humaine, ce qui limite son application clinique systématique. Si des méthodes de segmentation automatisée basées sur l'apprentissage profond ont été développées pour les phalanges et les métacarpiens, notamment dans le cadre d'études sur l'âge osseux ou l'arthrite, ces travaux se sont presque exclusivement concentrés sur des cohortes à morphologie squelettique normale, laissant un vide méthodologique pour l'évaluation des os dysmorphiques. Cette étude introduit Auto-Bone-Caliper, un nouveau pipeline automatisé de segmentation et de mesure de longueur des 19 os M&P, validé à la fois sur des radiographies normales et dysmorphiques représentatives des troubles osseux génétiques et endocriniens.


## Synthese


L'évaluation des radiographies de la main et du poignet constitue un outil diagnostique fondamental en endocrinologie pédiatrique et en génétique clinique, allant au-delà de la seule estimation de l'âge osseux pour révéler des anomalies morphologiques caractéristiques de nombreuses dysplasies squelettiques. L'analyse du profil des os métacarpiens et phalangiens (M&P), en particulier leur longueur et leurs proportions, s'est avérée un outil diagnostique utile pour des pathologies telles que la dysplasie diastrophique, le syndrome de Sotos, la dyschondrostéose, le syndrome de Turner ou encore l'hypochondroplasie, notamment grâce au catalogue de référence établi par Poznanski pour plus de 100 troubles. Toutefois, la mesure manuelle des 19 os M&P demeure un processus long, fastidieux et sujet à l'erreur humaine, ce qui limite son application clinique systématique. Si des méthodes de segmentation automatisée basées sur l'apprentissage profond ont été développées pour les phalanges et les métacarpiens, notamment dans le cadre d'études sur l'âge osseux ou l'arthrite, ces travaux se sont presque exclusivement concentrés sur des cohortes à morphologie squelettique normale, laissant un vide méthodologique pour l'évaluation des os dysmorphiques. Cette étude introduit Auto-Bone-Caliper, un nouveau pipeline automatisé de segmentation et de mesure de longueur des 19 os M&P, validé à la fois sur des radiographies normales et dysmorphiques représentatives des troubles osseux génétiques et endocriniens.

L'évaluation des radiographies de la main et du poignet constitue un outil diagnostique fondamental en endocrinologie pédiatrique et en génétique clinique, allant au-delà de la seule estimation de l'âge osseux pour révéler des anomalies morphologiques caractéristiques de nombreuses dysplasies squelettiques. L'analyse du profil des os métacarpiens et phalangiens (M&P), en particulier leur longueur et leurs proportions, s'est avérée un outil diagnostique utile pour des pathologies telles que la dysplasie diastrophique, le syndrome de Sotos, la dyschondrostéose, le syndrome de Turner ou encore l'hypochondroplasie, notamment grâce au catalogue de référence établi par Poznanski pour plus de 100 troubles. Toutefois, la mesure manuelle des 19 os M&P demeure un processus long, fastidieux et sujet à l'erreur humaine, ce qui limite son application clinique systématique. Si des méthodes de segmentation automatisée basées sur l'apprentissage profond ont été développées pour les phalanges et les métacarpiens, notamment dans le cadre d'études sur l'âge osseux ou l'arthrite, ces travaux se sont presque exclusivement concentrés sur des cohortes à morphologie squelettique normale, laissant un vide méthodologique pour l'évaluation des os dysmorphiques. Cette étude introduit Auto-Bone-Caliper, un nouveau pipeline automatisé de segmentation et de mesure de longueur des 19 os M&P, validé à la fois sur des radiographies normales et dysmorphiques représentatives des troubles osseux génétiques et endocriniens. Le système Auto-Bone-Caliper, reposant sur le pipeline de segmentation InstanceSAM (détection YOLO affinée puis segmentation SAM) et sur une méthode d'estimation de longueur par k-means, atteint des scores de Dice supérieurs à ceux rapportés dans des études antérieures dédiées à l'estimation de l'âge osseux, bien que les comparaisons directes restent limitées par des différences de protocoles et de jeux de données. La méthode k-means surpasse les approches par modélisation statistique de forme (SSM) et par boîte englobante pour l'estimation de la longueur osseuse, grâce à une détection plus précise de l'axe osseux, ce qui justifie son intégration comme composante de mesure du système. Bien qu'entraîné exclusivement sur des radiographies de morphologie normale, InstanceSAM généralise avec succès aux os dysmorphiques issus de divers troubles osseux rares, bien qu'avec une performance réduite attribuée à l'absence d'exposition à ces morphologies pendant l'entraînement et à la qualité d'image inférieure des données dysmorphiques disponibles. La validation d'Auto-Bone-Caliper sur le jeu de données indépendant DHA, comparée aux valeurs de référence du catalogue de Poznanski (1984), montre un accord étroit malgré plusieurs décennies d'écart temporel et un changement de modalité de mesure (calibre manuel versus image numérique), ce qui est considéré comme une évaluation conservatrice soutenant la validité de l'outil. Les auteurs concluent que ce type de solution automatisée pourrait réduire la charge des mesures manuelles et faciliter une évaluation objective et standardisée des troubles squelettiques, tout en servant d'outil de dépistage accessible.


## Raw_Methods


We measure hand length from midradiocarpal joint to tip of third digit, and foot length from heel (calcaneus) to tip of third digit on intact segments; maximum lengths of long bones are taken on cleaned specimens.


## Insight


clinical significance: L'analyse du profil de longueur et de proportions des os métacarpiens et phalangiens sur radiographie de la main constitue un outil diagnostique reconnu pour plusieurs dysplasies squelettiques, dont la dysplasie diastrophique, le syndrome de Sotos, la dyschondrostéose, le syndrome de Turner et l'hypochondroplasie.

methodology: L'évaluation manuelle d'une radiographie du calcanéum, incluant l'annotation des repères pour la mesure des angles calcanéens, le jugement de fracture et l'annotation de la région fracturaire, constitue un processus exhaustif et chronophage justifiant le recours à un système d'analyse automatique.


## Raw_Image_And_Annotation


• Bone Structure Annotation: Precise contour delineation was performed for 30 anatomically defined structures spanning the entire hand, including the first to fifth proximal phalanges (PP1-5), middle phalanges (MP2-5), distal phalanges (DP1-5), metacarpals (MC1-5), and sesamoid bones (Ses). Carpal bones were annotated individually, including the trapezium (Tm), trapezoid (Td), scaphoid (Sca), lunate (Lu), capitate (Cap), hamate (Ham), and pisiform and triquetrum (Pis & Tri). In addition, the distal radius (Radius) and distal ulna (Ulna) were included. Surrounding soft tissue regions were also delineated to provide additional anatomical context for structure-aware analysis. A multi-label annotation strategy was implemented to independently mark each structure. • BE Annotation: Pixel-level annotations were performed for BE regions across the hand.


## Raw_Consistency_Across_A_Large_Discovery_Cohort


To further evaluate the accuracy of bone measurement predicted by the automated method, we re-analyzed radiographs from 21,300 mice in a study previously published [1]. The high correlation between manual and automated methods (Figure 3) was consistent across male and female mice of different ages (Figure 4a-f). Interestingly, automated measures of pelvic length were consistently less than manual measures in this cohort (Figure 4c,f). This discrepancy highlights the increased precision of the automated method in consistently detecting bone ends, which can be challenging in manual measurements due to variability in human perception. Accurate measurement of the pelvic length requires precise and reproducible identification of the bone ends. We hypothesized the machine learning approach would more consistently detect bone ends and reduce the overall variability compared to the manual measurement approach. To test this hypothesis, we compared the variances between the manual and automated


## Raw_Results


Morphometric measurements were performed at the measurement points determined on the metacarpal bones using digital calipers. The morphometric measurement results obtained from the metacarpi with a digital caliper are presented in Table 1.


## Raw_Discussion


d on metacarpals and metatarsals in the Mexican population (Torres et al., 2020), the accuracy ratio has been found between 79.5 % to 85.3 %, by measuring the length of the anteroposterior base, anteroposterior head, transverse base, transverse head and maximum length using an electronic digital caliper, and the second metacarpal was the most dimorphic of the sample. Another research (El Morsi & Al Hawary, 2013) conducted on the sex determination in Egyptian population through using the X-ray images of the metacarpals and phalanges has reached the correct classification as an Acc ratio of 88 %-94 % by using both hands while calculating that as 88 % for the right hand and 88 %-90 % for the left hand alone. This research has predicted 47 of 50 males and 44 of 50 females correctly via the multivariate logistic regression. Similarly, among the results of our study, the length parameter of the second metacarpal has been found to be significant between sexes.

TASKIN SENOL, G.; KÜRTÜL, I.; RAY, A. & AHMETOGLU, G. Determinación del sexo mediante algoritmos de aprendizaje automático mediante el uso de mediciones morfométricas de los huesos del carpo, el metacarpo y las falanges. Int. J. Morphol., 41(4):1267Morphol., 41(4): -1272Morphol., 41(4): , 2023. . RESUMEN: En el estudio, el objetivo era predecir el sexo a partir de mediciones manuales utilizando algoritmos de aprendizaje automático (MLA). Las mediciones se realizaron en imáge-nes de RM de 60 hombres y 60 mujeres. Parámetros determinados; longitud de la mano (HL), longitud de la palma (PL), ancho de la mano (HW), ancho de la muñeca (EBG), longitud del metacarpiano I (MIL), ancho del metacarpiano I (MIW), longitud del metacarpiano II (MIIL), ancho del metacarpiano II (MIIW), longitud del metacarpiano III (MIIL), ancho del metacarpiano III (MIIIW), longitud del metacarpiano IV (MIVL), ancho del metacarpiano IV (MIVW), longitud del metacarpiano V (MVL), ancho del metacarpiano V (MVW), longi


## Raw_General_Morphometric_Measurements


The length and width of each distal carpal bone and its articular facets was measured. The bones were placed in anatomical position and outline was marked on graph paper. The measurements were done using vernier callipers. The length and width of facets were measured directly using vernier callipers.


## Raw_Segmentation_Tasks


centers, covering diverse imaging conditions and patient populations. The dataset provides multi-level annotations, including instance-level segmentation masks for hand bone structures, pixel-level BE masks, and joint-level SvdH scores for both BE and JSN. This design enables systematic evaluation of RA radiograph analysis across anatomical, pathological, and clinical levels [58].


## Raw_Manus:


The length of metcarpals I-V are 22.6, 59.1, 68.4, 68.0 and 57.5 respectively; the length of the proximal phalanges of digital I-V are 13.4, 23.6, 27.6, >21.9 and 22.7 respectively; the length of the distal phalanx of digit I is 16.1; the length of the middle phalanx of digit II is 14.1. The manus bone is smaller than the specimens described earlier by Tong et al. (2012).


## Raw_Introduction


This lack of comprehensive data support further compounds the inherent difficulty of RA radiograph analysis across multiple levels [10]. Hand bone segmentation requires distinguishing numerous small and overlapping anatomical structures in high-resolution radiographs. Building upon this, BE segmentation introduces additional complexity, as erosive lesions are often tiny, low-contrast, and easily confounded with normal anatomical variations, imaging noise, or projection artifacts [57,67,54,8]. Furthermore, SvdH scoring requires translating these subtle and heterogeneous image patterns into clinically meaningful ordinal grades, where BE and JSN follow distinct visual cues but share the same anatomical basis [4]. In the absence of datasets that jointly support these interconnected tasks, models are forced to implicitly infer missing structural or pathological context, thereby amplifying error propagation across stages [49]. As a result, reliable RA assessment from hand radiographs remains

Automated RA analysis from hand radiographs involves a hierarchical pipeline ranging from anatomical structure modeling to lesion quantification and clinically standardized scoring. At the anatomical level, accurate identification of individual hand bones provides the spatial foundation for localizing clinically relevant joints and cortical surfaces [11]. At the pathological level, pixel-level BE segmentation enables quantitative characterization of erosive lesions, including their location, extent, and morphology [73,5]. At the clinical level, SvdH-based BE and JSN scoring summarize structural damage into standardized ordinal grades. These levels are closely connected: BE analysis depends on anatomical context because erosions predominantly occur near cortical margins and joint interfaces, while JSN assessment relies on the relative configuration of adjacent bones and joint geometry [54,65,43]. Therefore, comprehensive RA radiograph understanding requires jointly modeling anatomical s


## Raw_Multiple_Methodologies


Numerous studies have also been devoted to the correlation between age and metacarpals or hand phalanges dimensions. Regrettably, it is often impossible to identify exactly which phalanges and metacarpals are present in juvenile archaeological remains, unless they were recorded directly on site.


## Raw_Animals


Procedures. The markers, measuring approximately two cm of diameter, with exception of the metacarpal and metatarsal joints that measured approximately one cm of diameter, were placed in set anatomical marks located by inspection and palpation by the same researcher in the right hemi body of each animal (Hottinger et al. 1996).


## Raw_Fragmentary_Long_Bones


o Metarcarpal length A method of estimating stature from the physiological (inter-articular) length of the metacarpals was based on the radiographs and stature measurements in cm of male and female adult patients who attended the A&E of Bristol Royal Infirmary (Musgrave & Harneja 1978). Twenty female left, 26 female right, 53 male left, and 67 male right hands were included. Their metacarpal interarticular lengths were measured from radiographs and the measurements then corrected for distortion during radiography. According to this study, the results of the regression equations from metacarpal length compared favourably to the measured stature of a study sample of ten male patients. However, there were major discrepancies in males of short stature, and the results indicated an underestimation for the stature of tall people and an overestimation for individuals of short stature. In the ten individuals studied, the difference between measured stature and the average stature estimates fro


## Resultats


Cette étude compare trois configurations de réseaux neuronaux à la segmentation manuelle réalisée par un expert clinique, à l'aide de métriques discriminatives, afin d'évaluer la faisabilité d'une segmentation automatisée des os métacarpiens sur des volumes HR-pQCT. Pour le 3D U-Net, dont l'architecture peu profonde ne permettait pas l'utilisation de poids pré-entraînés compatibles, chaque entraînement a été répété trois fois avec une perturbation de la graine aléatoire afin de limiter le biais lié à une initialisation particulière. L'évaluation a porté sur un total de 541 scans de patients (130 mains gauches et 411 mains droites), répartis en 195 volumes de grade de mouvement 1, 70 de grade 2 et 276 de grade 3, incluant des patients atteints de polyarthrite âgés de 18 à 85 ans (moyenne 53,8 ans, écart-type 12,9), avec une légère prédominance féminine (329 acquisitions contre 212 chez les hommes). Au-delà de la performance de segmentation, l'étude évalue l'impact du pipeline automatisé en comparant les temps de traitement au flux de travail manuel, ainsi que la concordance des mesures de densité minérale osseuse volumétrique (vBMD) obtenues par les cliniciens et par l'approche automatique.
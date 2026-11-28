# Large-scale annotation dataset for fetal head biometry in ultrasound images.



## Resume


Large-scale annotation dataset for fetal head biometry in ultrasound images.

Annotating Medical Image Data

Medical Image Annotation

An annotation tool for dermoscopic image segmentation

Efficient annotation of image data sets for computer vision applications

Data annotation and its evaluation in artificial intelligence-based anatomy recognition for ultrasound-guided regional anesthesia: a clinical perspective.

A Modular Deep-Learning Framework for Automated Fetal Biometry: Proof-of-Concept Evaluation of Head, Abdominal, and Femur Measurements.

Background Accurate fetal biometry is pivotal for assessing fetal growth, well-being, and gestational age estimation. Despite its clinical importance, manual ultrasound measurements remain highly operator-dependent and subject to inter-observer variability. Artificial intelligence (AI)-based automation offers the potential to enhance consistency and efficiency; however, most existing systems are limited to single biometric parameters and lack scalability across multiple measurements. Objective The primary objective was to design and quantitatively evaluate a modular deep-learning framework for automated estimation of fetal head circumference (HC) using the HC18 dataset. Secondary objectives included developing and assessing the feasibility of prototype modules for abdominal circumference (AC) and femur length (FL) using de-identified institutional ultrasound images. Methods A retrospective, proof-of-concept study was conducted to develop an adaptable modular AI framework for fetal biom

An annotated image dataset of urban insects for the development of computer vision and deep learning models with detection tasks.

Every Annotation Counts: Multi-label Deep Supervision for Medical Image Segmentation

Table 3: Image annotation process configuration.


## Synthese


L'objectif principal de cette étude est d'assembler et de valider un jeu de données annoté fiable (Dataset C) pour l'analyse biométrique de la tête fœtale — cerveau, cavum du septum pellucidum et ventricules latéraux — en combinant deux bases de données publiques préexistantes (Dataset A et Dataset B). Ce travail est motivé par le constat d'un manque de ressources annotées spécifiquement dédiées à la tête fœtale en échographie, freinant le développement d'algorithmes de deep learning en diagnostic prénatal. Les auteurs visent également à rendre ce dataset disponible dans 11 formats universellement acceptés afin d'assurer sa compatibilité avec divers outils logiciels et frameworks, et à valider rigoureusement la fiabilité des annotations via un processus impliquant des experts médicaux et des métriques quantitatives (ICC, indice de Jaccard).

Cet article de Data in Brief présente la constitution d'un nouveau jeu de données annoté (Dataset C) destiné à l'analyse biométrique de la tête fœtale sur images échographiques, visant à combler le manque de ressources annotées dédiées à cette tâche spécifique. Le dataset a été assemblé à partir de deux bases de données publiques existantes — Dataset A (BCNatal, Espagne, 12 400 images de plans fœtaux) et Dataset B (Radboud University Medical Center, Pays-Bas, 999 images de circonférence crânienne fœtale) — pour produire une collection finale de 3832 images échographiques haute résolution standardisées à 959×661 pixels via redimensionnement OpenCV (interpolation INTER_AREA pour le downscaling, INTER_CUBIC pour l'upscaling). Les annotations manuelles ont été réalisées par un doctorant à l'aide de l'outil CVAT, utilisant des ellipses pour la région du cerveau (incluant le crâne fœtal) et des rectangles orientés pour le cavum septum pellucidum (CSP) et les ventricules latéraux (LV), avant conversion en masques RLE (run length encoding) et coordonnées de bounding box. Le dataset final comprend 3794 instances de la classe brain, 1865 instances CSP et 1512 instances LV. Un processus de validation en deux itérations a été mené par un médecin senior (Senior Attending Physician) et un technologue radiologue (Radiologic Technologist), avec quantification de l'accord inter-annotateurs via le Coefficient de Corrélation Intraclasse ICC(2,1) et l'indice de similarité de Jaccard (JS). Les résultats montrent un accord global élevé, avec un ICC moyen passant de 0.859 (1ère itération) à 0.889 (2e itération) et un JS moyen de 0.855 puis 0.857, la classe brain atteignant un accord parfait (ICC=JS=1) dans tous les groupes et itérations. En revanche, la classe LV dans le plan trans-cérébelleux présente l'accord le plus faible, avec un ICC=0.218 et JS=0.125 en première itération, s'améliorant à ICC=0.662 et JS=0.5 en seconde itération après correction. Le dataset est mis à disposition dans 11 formats universellement acceptés (Cityscapes, YOLO, CVAT, Datumaro, COCO, TFRecord, PASCAL, LabelMe, Segmentation mask, OpenImage, ICDAR), garantissant une compatibilité étendue avec les frameworks de deep learning et outils d'imagerie médicale. Les auteurs concluent que ce dataset combiné constitue une ressource fiable et réutilisable pour des tâches de classification, segmentation et détection d'objets en imagerie échographique fœtale. Cette ressource est présentée comme potentiellement utile pour la recherche en diagnostic prénatal, le diagnostic clinique et les interventions assistées par ordinateur, contribuant à l'amélioration de la santé maternelle et fœtale, bien que la faible fiabilité initiale de l'annotation LV dans certains plans souligne une limite méthodologique importante à considérer par les futurs utilisateurs du dataset.


## Methodologie


Le design de l'étude repose sur la constitution d'un dataset par agrégation de deux bases publiques existantes : Dataset A (BCNatal, Espagne, 12 400 images de plans fœtaux) et Dataset B (Radboud University Medical Center, Pays-Bas, 999 images de circonférence crânienne fœtale), aboutissant à une population finale de 3832 images échographiques haute résolution de têtes fœtales. Toutes les images ont été redimensionnées à une résolution standardisée de 959×661 pixels via OpenCV, avec interpolation INTER_AREA pour le downscaling et INTER_CUBIC pour l'upscaling. L'annotation a été réalisée manuellement par un doctorant à l'aide de l'outil CVAT (Computer Vision Annotation Tool), employant des ellipses pour délimiter la région cérébrale (incluant le crâne fœtal) et des rectangles orientés pour le cavum du septum pellucidum (CSP) et les ventricules latéraux (LV). Ces annotations géométriques ont ensuite été converties en masques par encodage RLE (run length encoding) et en coordonnées de bounding box. Un processus de validation en deux itérations a été conduit par un médecin senior (Senior Attending Physician) et un technologue radiologue (Radiologic Technologist), avec révision et correction des annotations entre les deux étapes. L'accord inter-annotateurs a été quantifié à l'aide de deux métriques statistiques complémentaires : le Coefficient de Corrélation Intraclasse ICC(2,1), mesurant la cohérence des mesures quantitatives, et l'indice de similarité de Jaccard (JS), évaluant le chevauchement spatial des annotations. Ces analyses ont été menées séparément par classe anatomique (brain, CSP, LV) et par plan échographique, permettant une évaluation fine et différenciée de la fiabilité selon la structure et le contexte d'imagerie.


## Quote


Assembler un nouveau jeu de données (Dataset C) à partir de deux jeux de données publics existants (Dataset A et Dataset B) pour combler le manque de données annotées dédiées à la tête fœtale en échographie

Le dataset final comprend 3832 images échographiques haute résolution (959×661 pixels) de têtes fœtales avec 3794 instances de la classe brain, 1865 instances CSP et 1512 instances LV.

Annotation-Efficient Deep Learning for Medical Imaging

Annotation-Efficient Deep Learning for Medical Imaging

Annotation-free supervision enabled by a scalable preprocessing pipeline that structures radiology reports into anatomy-specific findings and pairs them with detector generated, bone-level image crops, thereby eliminating the need for manual image annotation, a critical bottleneck in pediatric datasets.


## Insight


novelty: L'originalité principale de l'étude réside dans l'agrégation et la réannotation de deux jeux de données publics distincts pour créer une ressource unifiée dédiée spécifiquement à la biométrie de la tête fœtale.
Contrairement aux jeux de données existants qui se concentrent séparément sur les plans fœtaux généraux (Dataset A, BCNatal) ou sur la circonférence crânienne isolée (Dataset B, Radboud), ce travail fusionne 12 400 images de Dataset A et 999 images de Dataset B pour constituer une ressource combinée de 3832 images finales. Cette approche permet de disposer simultanément d'annotations pour trois structures anatomiques complémentaires — le cerveau, le CSP et les ventricules latéraux — qui n'étaient pas conjointement disponibles auparavant dans un seul jeu de données. La standardisation à une résolution unique (959×661 pixels) via des méthodes d'interpolation adaptées (INTER_AREA/INTER_CUBIC) assure en outre une cohérence technique propice à l'entraînement de modèles de deep learning. Cette démarche de curation et de réannotation représente ainsi une contribution méthodologique notable pour la communauté de recherche en imagerie échographique obstétricale.


## Raw_S_Article_In_Press


le of precise annotation of neuronal subtypes.


## Raw_Data-Wise


Contribution #1. We have assembled and annotated a FPMRI segmentation dataset with assistance of medical experts from the Centre Hospitalier Universitaire (CHU) de Clermont-Ferrand (university hospital). To our knowledge, this is the first dataset of its size that contains segmentations of the following anatomical structures: uterus, bladder, uterine cavity, cervix, fundus and anterior wall; as well as the following annotations of pathologies: tumours, endometriosis and adenomyosis. The dataset reflects the complexity of FPMRI segmentation and features annotations, which are multi-class, multi-label, multi-instance, and multi-component. It consists of MRI scans manually annotated by expert radiologists, capturing significant variations in shape, size, and texture among these structures. Our contribution involves the dataset itself and the process of the dataset creation, which includes the data collection process, the annotation guidelines and respective challenges. The dataset was ann

Contribution #1. We have assembled and annotated a FPMRI segmentation dataset with assistance of medical experts from the Centre Hospitalier Universitaire (CHU) de Clermont-Ferrand (university hospital). To our knowledge, this is the first dataset of its size that contains segmentations of the following anatomical structures: uterus, bladder, uterine cavity, cervix, fundus and anterior wall; as well as the following annotations of pathologies: tumours, endometriosis and adenomyosis. The dataset reflects the complexity of FPMRI segmentation and features annotations, which are multi-class, multi-label, multi-instance, and multi-component. It consists of MRI scans manually annotated by expert radiologists, capturing significant variations in shape, size, and texture among these structures. Our contribution involves the dataset itself and the process of the dataset creation, which includes the data collection process, the annotation guidelines and respective challenges. The dataset was ann


## Raw_Related_Work_A._Automatic_Image_Annotation


and large-scale image datasets for training process.


## Raw_Figure_27._Architectures_Of_The_U-Net_Variant_And_The_Ms-D_Cnn._(A)_The_U-Net_Variant_Architecture_Incorporates_Depth-Wise_Separable_Convolution_Blocks_(Light_Yellow)_In_The_Encoders,_Followed_By_Relu_Activation_(Dark_Yellow)_In_Both_The_Encoder_And_Decoder_Pathways._Downsampling_Is_Performed_Through_Pooling_Layers_(Dark_Orange_Blocks_In_The_Encoders)._Transposed_Convolutions_(Light_Blue)_Are_Used_For_Upsampling,_While_Hybrid_Attention_Gates_(Green_Circles_With_A_Plus_Sign)_Refine_Feature_Selection_By_Focusing_On_Relevant_Spatial_And_Channel-Wise_Features._Arrows_Indicate_Connections_And_Flow_Of_Operations_Between_Blocks,_And_The_Network_Maintains_The_Same_Output_Dimensions_As_The_Input.


with large dataset/file sizes.

with large dataset/file sizes.


## Table


Tableau: Overview of various medical image segmentation datasets.

Tableau: Examples of datasets with medical images.

Tableau: Characteristics of the image dataset.


## Raw_Prompt-Based_Semi-Automatic_Segmentation


e annotation process.


## Raw_Introduction


1. Annotation-free supervision enabled by a scalable preprocessing pipeline that structures radiology reports into anatomy-specific findings and pairs them with detector generated, bone-level image crops, thereby eliminating the need for manual image annotation, a critical bottleneck in pediatric datasets.
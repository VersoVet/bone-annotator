# ResNet based backbone integrated YOLO framework for bone fracture detection.



## Resume


ResNet based backbone integrated YOLO framework for bone fracture detection.

The usage of artificial intelligence and machine learning has significantly strengthened computer-aided medical diagnostics, and fine-tuning models and architectures for medical detection purposes has become a common occurrence. Bone fracture detection is one of the applications where accurate localization of fractures is crucial for proper treatment. In this study, we propose a hybrid ResYOLO11 architecture that combines ResNet50's feature extraction capability and YOLO11's detection efficiency in a single model. The proposed architecture uses ResNet layers in the backbone and YOLO11 modules like C3K2, SPPF, and C2PSA to enhance the spatial feature representation, improve the classification precision and detection robustness. The architecture model was trained and evaluated on the public dataset of GRAZPEDWRI-DX, using precision, recall, mAP@50, and mAP@50-95 as performance metrics. The ResYOLO11 architecture achieved precision scores of 0.935, 0.944, 0.945, 0.956, and 0.963, and mAP@

DW-YOLO: improved YOLO for bone fracture detection

A deep learning framework for automated fracture detection and localization in radiographic images using convolutional neural networks.

<h4>Background</h4>Fracture detecting and localizing in radiographic images is essential to enhance the effectiveness of the diagnosis of trauma and allow the image to be interpreted. Despite the potential potential of the deep learning in musculoskeletal imaging, the quality of classification results and the stability of localization are significant issues.<h4>Purpose</h4>The purpose of the work is to design and test a deep learning system that fractures radiographic images and localizes them with the use of convolutional neural networks and object detection on the basis of YOLOv8.<h4>Methods</h4>A retrospective secondary data analysis was done based on publicly available, de-identified radiographic data. In fracture classification, three transfer-learning backbones were analyzed: ResNet18, MobileNetV3-Small, and EfficientNet-B0, which were trained on repeated stratified cross-validation with early stopping. The evaluation of model performance was with area under receiver operating ch

Bone Fracture Detection Using Residual Neural Network


## Insight


methodology: Le modèle YOLO v10 repose sur une architecture composée notamment d'un backbone et d'un neck, dédiée à la classification des anomalies radiographiques permettant la localisation des fractures osseuses.

efficacy: Le modèle YOLO v10 obtient de bonnes performances de détection des fractures osseuses aussi bien sur les données brutes que sur les données augmentées, et surpasse les modèles existants de l'état de l'art pour cette tâche.

efficacy: Le modèle hybride proposé surpasse l'ensemble des architectures comparées (VGG19, ResNet50, InceptionV3, Vision Transformer, EfficientDet et YOLO NAS existant) en termes de précision de détection des fractures osseuses de la main.

methodology: Le système proposé combine Faster R-CNN pour la détection des os et CrackNet pour la classification des fractures, offrant une approche structurée et modulaire.

methodology: U-Net et LAT YOLOv4 sont complémentaires : YOLOv4 détecte bien les fractures luxées du condyle mais manque des fractures angulaires, tandis que U-Net, par segmentation sémantique, détecte mieux les fractures étendues et comble ainsi les zones non diagnostiquées où LAT YOLOv4 est faible.

methodology: Le réseau CrackNet, spécifiquement conçu pour être sensible aux lignes de fracture, permet une identification plus précise des fractures que les architectures de classification conventionnelles, tout en s'intégrant dans un pipeline capable à la fois de détecter et de localiser l'os fracturé sur l'image radiographique.


## Raw_Full_Text


ficientNet or ResNet,
as seen in other detection models, YOLO continues to
develop purpose-built backbones specifically tailored for
detection, with a strong emphasis on tight integration between
the backbone, neck, and head.
Another emerging pattern in recent versions, particularly
YOLOv11, YOLOv12, and YOLOv13 is the increasing use of
lightweight, attention-inspired modules. These are designed
to improve spatial and channel interactions, but are applied
selectively to avoid introducing latency overhead. This
careful balance between expressiveness and speed reflects a
more mature design philosophy, as YOLO backbones evolve
from being mere feature extractors to becoming specialized
enablers of real-time perception.
2) EVOLUTION OF NECK MODULES
The neck component in YOLO architectures, which bridges
the backbone and the detection head, has undergone sig-
nificant evolution, transitioning from absence to becoming
a key focus of architectural innovation. In YOLOv1 and
YOLOv2, there was no

ting in the backbone referred to as ResNet50-vd-dcn.
This change enhances the network’s capacity to capture
geometric variation without significantly increasing the
number of parameters or computational cost.
Beyond the change in backbone, PP-YOLO preserves the
structural layout of YOLOv3. It maintains the original detec-
tion neck based on FPN, as well as the multi-scale detection
heads and the anchor-based output format. The detection
head architecture remains unchanged, consisting of a pair of
convolutional layers at each scale that produce class proba-
bilities, bounding box regressions, and objectness scores.
The core contribution of PP-YOLO lies in its systematic
integration of established techniques to improve detection
accuracy without compromising inference efficiency. The
model incorporates training enhancements such as increased
batch size, EMA for parameter stabilization, and DropBlock
for regularization. It also introduces loss-related improve-
ments, including an auxiliar

, S. Ahmed, and
A. Alhumam, ‘‘Exploring the impact of hyperparameter and data
augmentation in YOLO V10 for accurate bone fracture detection from
X-ray images,’’ Sci. Rep., vol. 15, no. 1, pp. 1–24, Mar. 2025.
[286] J. Zou and M. R. Arshad, ‘‘Detection of whole body bone fractures
based on improved YOLOv7,’’ Biomed. Signal Process. Control, vol. 91,
May 2024, Art. no. 105995.
[287] T. Zhou, H. Wang, K. Chen, Z. Zhang, W. Chai, and H. Lu, ‘‘Mandible-
YOLO: The fracture region is detected only once,’’ Biomed. Signal
Process. Control, vol. 106, Aug. 2025, Art. no. 107724.
[288] S. C. Medaramatla, C. V. Samhitha, S. D. Pande, and S. R. Vinta,
‘‘Detection of hand bone fractures in X-ray images using hybrid YOLO
NAS,’’ IEEE Access, vol. 12, pp. 57661–57673, 2024.
[289] G. Moon, S. Kim, W. Kim, Y. Kim, Y. Jeong, and H.-S. Choi, ‘‘Computer
aided facial bone fracture diagnosis (CA-FBFD) system based on object
detection model,’’ IEEE Access, vol. 10, pp. 79061–79070, 2022.
[290] M. Widiasri, A. Z

L. T. Ramos, A. D. Sappa: Decade of You Only Look Once (YOLO) for Object Detection: A Review
been employed to identify fractures in X-ray images [284],
[285], [286], [287], [288], [289], enabling faster and more
consistent assessment in emergency and trauma care. These
models localize disruptions in bone continuity or structural
anomalies indicative of fractures across various anatomical
regions, helping reduce diagnostic delays. Similarly, in dental
radiography, YOLO has been applied to detect caries, missing
teeth, and implants [290], [291], [292], [293], [294], [295],
supporting dental diagnostics and treatment planning through
automated analysis.
A further area of application is ophthalmology, where
YOLO models have been used to support the detection of
common eye diseases. For glaucoma, detection focuses on
analyzing structural features in the optic disc, such as the cup-
to-disc ratio, from retinal fundus images [296], [297], [298].
These indicators are essential for identifying

ification loss is applied, enabling the model to benefit
FIGURE 6. Skip connections employed in ResNet, also adopted in the
Darknet-53 backbone of YOLOv3.
TABLE 3. Structure of Darknet-53 backbone network used in YOLOv3.
from the semantic richness of large-scale classification data.
This joint optimization allows the model to generalize to
object categories for which only image-level labels are
available during training.
C. YOLOv3
YOLOv3 [60], introduced in 2018, continues the single-stage
detection approach and incorporates architectural changes
to improve performance, especially on small objects.
It addresses limitations of YOLOv2, such as reduced ability
to detect small targets due to the loss of fine-grained features
and weak gradient flow to earlier layers. YOLOv3 adopts a
deeper, more structured architecture that supports multi-scale
feature integration, while preserving fully convolutional
predictions and anchor-based bounding box regression.
At the core of YOLOv3 is Darknet-53,


## Methodologie


Cette étude porte sur l'utilisation du modèle YOLO v10 pour la détection et la localisation de fractures osseuses à partir d'images radiographiques. La préparation des données inclut des techniques d'augmentation telles que le renforcement de la netteté (sharpening) et l'amélioration du contraste sur des images en niveaux de gris, dont les composants sont illustrés en figure 3. Sur le plan architectural, le modèle YOLO v10 mobilise plusieurs composants, notamment un backbone et un neck, dédiés à la classification des anomalies radiographiques en vue de la localisation des fractures. Les résultats indiquent que le modèle atteint de bonnes performances de détection aussi bien sur les données brutes que sur les données augmentées, avec un impact mesurable de l'augmentation de données (CLAHE et transformations affines) selon trois configurations expérimentales distinctes. Globalement, YOLO v10 surpasse les modèles existants de l'état de l'art pour l'identification des fractures osseuses.

L’interprétation conventionnelle des radiographies demeure la référence clinique pour identifier les fractures, mais elle est chronophage et sujette à une variabilité interobservateur, notamment lorsque les lésions sont discrètes ou se superposent aux structures anatomiques. Les réseaux de neurones convolutifs et les détecteurs d’objets, tels que YOLO, offrent la possibilité d’automatiser conjointement la détection et la localisation des fractures en temps réel. Toutefois, leur intégration clinique reste limitée par la calibration insuffisante des probabilités, l’absence de seuils décisionnels adaptés aux priorités cliniques et le manque d’interprétabilité. L’étude propose ainsi un cadre intégré associant classification par transfert d’apprentissage, localisation avec YOLOv8, calibration par temperature scaling, optimisation imbriquée des seuils et analyses d’interprétabilité, sans que l’introduction fournisse de résultats quantitatifs permettant d’en établir l’efficacité [Unknown](zotero://select/library/items/DGDPDX2R).


## Synthese


Cette étude porte sur l'utilisation du modèle YOLO v10 pour la détection et la localisation de fractures osseuses à partir d'images radiographiques. La préparation des données inclut des techniques d'augmentation telles que le renforcement de la netteté (sharpening) et l'amélioration du contraste sur des images en niveaux de gris, dont les composants sont illustrés en figure 3. Sur le plan architectural, le modèle YOLO v10 mobilise plusieurs composants, notamment un backbone et un neck, dédiés à la classification des anomalies radiographiques en vue de la localisation des fractures. Les résultats indiquent que le modèle atteint de bonnes performances de détection aussi bien sur les données brutes que sur les données augmentées, avec un impact mesurable de l'augmentation de données (CLAHE et transformations affines) selon trois configurations expérimentales distinctes. Globalement, YOLO v10 surpasse les modèles existants de l'état de l'art pour l'identification des fractures osseuses.

L’interprétation conventionnelle des radiographies demeure la référence clinique pour identifier les fractures, mais elle est chronophage et sujette à une variabilité interobservateur, notamment lorsque les lésions sont discrètes ou se superposent aux structures anatomiques. Les réseaux de neurones convolutifs et les détecteurs d’objets, tels que YOLO, offrent la possibilité d’automatiser conjointement la détection et la localisation des fractures en temps réel. Toutefois, leur intégration clinique reste limitée par la calibration insuffisante des probabilités, l’absence de seuils décisionnels adaptés aux priorités cliniques et le manque d’interprétabilité. L’étude propose ainsi un cadre intégré associant classification par transfert d’apprentissage, localisation avec YOLOv8, calibration par temperature scaling, optimisation imbriquée des seuils et analyses d’interprétabilité, sans que l’introduction fournisse de résultats quantitatifs permettant d’en établir l’efficacité [Unknown](zotero://select/library/items/DGDPDX2R).


## Table


Tableau: The architecture of YOLO consists of a backbone, neck, and head. Backbone, neck, and head varies in different versions of YOLO. For backbone, normally Darknet, VGG16, or Resnet are used; for neck feature pyramid network (FPN)
| Backbone | Neck | Head |
| --- | --- | --- |
| Features Extractions | Features Aggregation | Final Predictions |
| FIGURE 2: |  |  |


## Resultats


L'article présente une comparaison systématique de plusieurs modèles d'apprentissage profond pour la détection des fractures des os de la main à partir d'images radiographiques. Le modèle hybride proposé, basé sur YOLO NAS, démontre une performance significativement supérieure aux autres algorithmes testés, notamment en termes de précision et de mAP. Les résultats montrent également un problème de surapprentissage chez certains modèles, tels que ResNet50 et EfficientDet, soulignant l'importance d'une validation rigoureuse.

Les auteurs comparent les performances d'un modèle hybride proposé (basé sur YOLO NAS) à celles de plusieurs architectures de référence — VGG19, ResNet50, InceptionV3, Vision Transformer et EfficientDet — pour la détection de fractures osseuses de la main sur un jeu de données hybride d'images radiographiques. L'évaluation repose sur des métriques classiques (accuracy, précision, rappel, F1-score) ainsi que sur la mean average precision (mAP), calculées à partir d'une matrice de confusion. ResNet50 et EfficientDet présentent un surapprentissage marqué, avec un écart notable entre précision d'entraînement et de test, tandis que YOLO NAS obtient les meilleurs résultats parmi les méthodes existantes (95,84 % en entraînement, 95,82 % en test). Le modèle hybride proposé surpasse néanmoins l'ensemble de ces approches, atteignant 99,20 % de précision en entraînement et 98,10 % en test, ainsi qu'une mAP de 97,85 pour l'identification des fractures osseuses de la main. Comparée à des travaux antérieurs, notamment une étude utilisant YOLOv8 pour la détection de fractures du poignet (mAP de 0,631), la méthode proposée démontre une performance et une fiabilité supérieures, avec des valeurs d'erreur significativement plus faibles.


## Quote


Retrospective study analyzing 7,150 plain anteroposterior radiographs; a convolutional neural network (CNN) model known as You Only Look Once (YOLO)v8 was applied to identify fractures within radiographs, using image enhancement, data balancing, preprocessing techniques, and radiograph training via a YOLO-based framework

The current section of the manuscript discusses the YOLO v10 model for classifying the abnormalities in the X-ray images to localize the fractures in the bones. The model has various components, like the backbone and neck.

While YOLO detects condyle dislocation fractures well, it does not detect angle fractures; however, U-Net detects angle fractures well. [...] Because U-Net performs semantic segmentation, it is advantageous for the segmentation of fractures spread over a wide area. Consequently, the undiagnosed case in the middle of the mandible, where LAT YOLOv4 is weak, is somewhat supplemented by the U-Net module.


## Raw_Related_Work


Open-source implementations using ResNet, DenseNet, and EfficientNet backbones have also been evaluated for musculoskeletal fracture detection. These models, often trained on limb and extremity datasets, show varying performance depending on anatomical complexity, image quality, and fracture presentation [11]. For instance, DenseNet-121 and ResNet-50 have been evaluated in MURA and FractAtlas datasets, but their performance typically diminishes when applied to shoulder-specific pathology without fine-tuning [12].


## Raw_Model_Architecture


YOLO Detector. YOLO-World is mainly developed based on YOLOv8 [20], which contains a Darknet backbone [20,43] as the image encoder, a path aggregation network (PAN) for multi-scale feature pyramids, and a head for bounding box regression and object embeddings.


## Discussion


Cette étude conclut que le modèle YOLO V10 permet une identification efficace des fractures osseuses à partir d'images radiographiques, avec des performances qui s'améliorent lorsque le nombre d'epochs augmente, bien que le modèle montre alors des signes de difficulté sur les données de validation. L'augmentation de données, notamment via le sharpening et l'amélioration du contraste, apporte un gain de performance modeste par rapport aux données brutes, ce qui suggère une robustesse intrinsèque du modèle face à la variabilité des données d'entrée. Sur un jeu de données comportant sept classes distinctes, le modèle atteint une précision de 96,4 % en identification multi-classe, avec un score de confiance jugé satisfaisant pour la localisation des anomalies. Les auteurs recommandent des travaux futurs portant sur l'intégration de transformeurs pour une meilleure prise en compte du contexte, l'analyse d'autres versions de YOLO, l'optimisation des hyperparamètres via des plateformes comme Optuna, ainsi qu'une évaluation plus poussée du risque de fuite de données (data leakage).


## Raw_Methods


In this study, we apply YOLOv11 to detect and classify transverse versus non-transverse fractures in dog and cat radiographs. The YOLO family of models has emerged as one of the most widely adopted object detection frameworks in computer vision. Since its introduction, YOLO has been characterized by its unified architecture, which enables real-time inference while maintaining comparatively high detection accuracy among real-time object-detection systems (40). YOLOv11 incorporates architectural improvements that enhance feature extraction and the detection of fine, small-scale, and low-contrast targets (37), capabilities that may be particularly relevant for identifying subtle fracture lines in radiographic images.

In this study, we apply YOLOv11 to detect and classify transverse versus non-transverse fractures in dog and cat radiographs. The YOLO family of models has emerged as one of the most widely adopted object detection frameworks in computer vision. Since its introduction, YOLO has been characterized by its unified architecture, which enables real-time inference while maintaining comparatively high detection accuracy among real-time object-detection systems (40). YOLOv11 incorporates architectural improvements that enhance feature extraction and the detection of fine, small-scale, and low-contrast targets (37), capabilities that may be particularly relevant for identifying subtle fracture lines in radiographic images.
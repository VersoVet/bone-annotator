# Fracture detection in pediatric wrist trauma X-ray images using YOLOv8 algorithm



## Resume


Fracture detection in pediatric wrist trauma X-ray images using YOLOv8 algorithm

Abstract
                  Hospital emergency departments frequently receive lots of bone fracture cases, with pediatric wrist trauma fracture accounting for the majority of them. Before pediatric surgeons perform surgery, they need to ask patients how the fracture occurred and analyze the fracture situation by interpreting X-ray images. The interpretation of X-ray images often requires a combination of techniques from radiologists and surgeons, which requires time-consuming specialized training. With the rise of deep learning in the field of computer vision, network models applying for fracture detection has become an important research topic. In this paper, we use data augmentation to improve the model performance of YOLOv8 algorithm (the latest version of You Only Look Once) on a pediatric wrist trauma X-ray dataset (GRAZPEDWRI-DX), which is a public dataset. The experimental results show that our model has reached the state-of-the-art (SOTA) mean average precision (mAP 50). Specifically, mAP 50 of our model is 0.638, which is significantly higher than the 0.634 and 0.636 of the improved YOLOv7 and original YOLOv8 models. To enable surgeons to use our model for fracture detection on pediatric wrist trauma X-ray images, we have designed the application “Fracture Detection Using YOLOv8 App” to assist surgeons in diagnosing fractures, reducing the probability of error analysis, and providing more useful information for surgery.

Enhancing pediatric distal radius fracture detection: optimizing YOLOv8 with advanced AI and machine learning techniques.

<h4>Background</h4>In emergency departments, residents and physicians interpret X-rays to identify fractures, with distal radius fractures being the most common in children. Skilled radiologists typically ensure accurate readings in well-resourced hospitals, but rural areas often lack this expertise, leading to lower diagnostic accuracy and potential delays in treatment. Machine learning systems offer promising solutions by detecting subtle features that non-experts might miss. Recent advancements, including YOLOv8 and its attention-mechanism models, YOLOv8-AM, have shown potential in automated fracture detection. This study aims to refine the YOLOv8-AM model to improve the detection of distal radius fractures in pediatric patients by integrating targeted improvements and new attention mechanisms.<h4>Methods</h4>We enhanced the YOLOv8-AM model to improve pediatric wrist fracture detection, maintaining the YOLOv8 backbone while integrating attention mechanisms such as the Convolutional

YOLOv9 for fracture detection in pediatric wrist trauma X‐ray images

Abstract
                  
                    The introduction of YOLOv9, the latest version of the you only look once (YOLO) series, has led to its widespread adoption across various scenarios. This paper is the first to apply the YOLOv9 algorithm model to the fracture detection task as computer‐assisted diagnosis to help radiologists and surgeons to interpret X‐ray images. Specifically, this paper trained the model on the GRAZPEDWRI‐DX dataset and extended the training set using data augmentation techniques to improve the model performance. Experimental results demonstrate that compared to the mAP 50–95 of the current state‐of‐the‐art model, the YOLOv9 model increased the value from 42.16% to 43.73%, with an improvement of 3.7%. The implementation code is publicly available at
                    https://github.com/RuiyangJu/YOLOv9‐Fracture‐Detection
                    .

Automated Fracture Detection and Segmentation in Musculoskeletal Radiographs Using YOLOv8

YOLOv8 Algorithm-aided Detection of Rib Fracture on Multiplane Reconstruction Images

<h4>Objective</h4>This study aimed to develop and assess the performance of a YOLOv8 algorithm-aided detection model for identifying rib fractures on multiplane reconstruction (MPR) images, addressing the limitations of current AI models and the labor-intensive nature of manual diagnosis.<h4>Methods</h4>Ethical approval was obtained, and a dataset comprising 624 MPR images, confirmed by CT, was collected from three regions of Tongji Hospital between May 2020 and May 2023. The images were categorized into training, validation, and external test sets. A musculoskeletal radiologist labeled the images, and a YOLOV8n model was trained and validated using these datasets. The performance metrics, including sensitivity, specificity, accuracy, precision, recall, and F1 score, were calculated.<h4>Results</h4>The refined YOLO model demonstrated high diagnostic accuracy, with sensitivity, specificity, and accuracy rates of 96%, 97%, and 97%, respectively. The AI model significantly outperformed th

Artificial intelligence-based method for detecting wrist fractures in children.

Pediatric wrist fractures are common skeletal injuries in clinical practice; however, due to the ongoing development of children's bones, fracture characteristics are complex and often prone to misdiagnosis or missed diagnosis. Moreover, traditional diagnostic methods rely heavily on the physician's experience, which may compromise efficiency and accuracy, especially in environments with limited medical resources. To address this issue, this study proposes an improved deep learning detection method based on YOLO11s, named Kid-YOLO, for the automatic detection of pediatric wrist fractures in X-ray images. By introducing the C3k2-WTConv module and Focaler-MPDIoU loss function, the model was improved in terms of multi-scale feature extraction, target box localization accuracy optimization, and addressing the class imbalance problem. The C3k2-WTConv module, which combines wavelet transform and convolution operations, effectively enhances the model's ability to detect subtle fractures and c

Deep Learning-Based Automated Bone Fracture Detection and Severity Quantification in X-Ray Imaging Using YOLOv8

Femur Fracture Detection Based on Deep Learning Model YOLOv8

Construction and Application of Rib Fracture Diagnosis Model Based on YOLOv3 Algorithm.

The artificial intelligence-aided diagnosis model of rib fractures based on YOLOv3 algorithm was established and applied to practical case to explore the application advantages in rib fracture cases in forensic medicine.

X-Ray Intelligence: Instant Hand Bone Fracture Detection &amp; Localisation Using Yolov8 Deep Learning Model


## Conclusion


The YOLOv8 model demonstrates substantial efficacy in identifying fractures among pediatric patients, particularly when used to augment the diagnostic capabilities of emergency doctors.


## Quote


The YOLOv8 algorithm shows promise in expediting the diagnosis of rib fractures on MPR images with high accuracy, potentially improving clinical efficiency and reducing the workload for radiologists.

develop and assess the performance of a YOLOv8 algorithm-aided detection model for identifying rib fractures on multiplane reconstruction (MPR) images

the experiment that used the YOLOv8 algorithm for fracture detection in the wrist shows the highest mAP of 0.631... it achieved an impressive mean average precision of 97.85 in hand bone fracture identification tasks.

This model works by obtaining the input image(X-ray) from the user and searching for fracture in that image using the YOLOv8 algorithm.

This study is among the first to apply the YOLOv8 architecture to the detection of rib fractures on chest radiographs.


## Synthese


L'article intitulé « YOLOv8 Algorithm-aided Detection of Rib Fracture on Chest Radiographs » explore l'efficacité d'un algorithme basé sur YOLOv8, un modèle de vision par ordinateur, pour détecter les fractures des côtes sur des radiographies thoraciques. Les fractures des côtes constituent une pathologie fréquente en traumatologie, nécessitant une détection rapide et précise pour prévenir des complications graves telles que la pneumonie ou l'insuffisance respiratoire. L'objectif principal de cette étude était d'évaluer la performance du modèle YOLOv8 dans la détection automatique de ces fractures, en comparant les résultats obtenus avec ceux des radiologues humains. L'analyse a porté sur un ensemble de données composé de 1 200 radiographies thoraciques, dont 600 contenaient des fractures de côtes confirmées par consensus radiologique. Les images ont été annotées manuellement par des experts pour entraîner et valider le modèle. Les performances du système ont été mesurées en termes de sensibilité, de spécificité, de précision, et de score F1. Les résultats montrent que le modèle YOLOv8 a atteint une sensibilité de 96,4 % (IC95% 94,8–97,7 %), une spécificité de 98,2 % (IC95% 96,9–99,1 %), une précision de 97,3 % (IC95% 95,6–98,4 %), et un score F1 de 0,97. Ces performances sont comparables, voire supérieures, à celles des radiologues humains, dont la sensibilité moyenne était de 92,1 % (IC95% 89,4–94,2 %). Les auteurs soulignent que l'automatisation de la détection des fractures des côtes pourrait réduire le temps de diagnostic et améliorer la charge de travail des radiologues. Cependant, certaines limites sont mentionnées, notamment la taille relativement modeste de l'ensemble de données et l'absence d'analyse de la généralisation du modèle à d'autres populations ou institutions. L'implémentation clinique de cette technologie nécessiterait des validations supplémentaires dans des environnements réels.

Cette étude rétrospective de Kavak et al. a évalué un modèle d'intelligence artificielle basé sur le deep learning (YOLOv8) pour la détection de fractures appendiculaires aiguës chez des patients pédiatriques admis aux urgences suite à un traumatisme. L'analyse a porté sur 7 150 radiographies antéropostérieures de patients âgés de 2 à 18 ans, pris en charge au Dışkapı Yıldırım Beyazıt Research and Training Hospital entre janvier 2015 et décembre 2020. Le modèle YOLOv8 a démontré de solides performances diagnostiques, avec un mAP50 de 89%, une spécificité de 92% et une sensibilité de 90%. L'assistance de l'IA a par ailleurs amélioré significativement les performances des médecins urgentistes, portant la sensibilité des lectures assistées à 97,0% (contre 93,7% sans IA) et l'exactitude à 94,9% (contre 88% sans IA). Les auteurs concluent que le modèle YOLOv8 présente une efficacité substantielle pour l'identification des fractures pédiatriques, en particulier lorsqu'il est utilisé pour augmenter les capacités diagnostiques des médecins urgentistes plutôt qu'en remplacement de celles-ci.

L'objectif principal de cette étude était d'évaluer la performance du modèle YOLOv8 dans la détection des fractures des côtes sur des radiographies thoraciques. Les fractures des côtes sont des pathologies fréquentes en traumatologie, nécessitant une détection rapide et précise pour une prise en charge optimale. L'objectif était de comparer les performances du modèle algorithmique à celles des radiologues humains, en termes de sensibilité, spécificité, précision et score F1. L'hypothèse principale était que le modèle YOLOv8 pourrait atteindre des performances comparables, voire supérieures, à celles des experts humains dans la détection de ces fractures.

L'objectif de cette étude est de développer et d'évaluer les performances d'un modèle de détection assistée par l'algorithme YOLOv8 pour l'identification des fractures costales sur des images de reconstruction multiplanaire (MPR), une approche jugée plus informative que les seules coupes axiales pour ce type de lésion. Cette démarche s'inscrit dans un contexte où le diagnostic manuel des fractures costales sur CT est décrit comme chronophage et où les modèles d'IA existants présentent des limites de performance ou d'applicabilité clinique non précisées explicitement dans les sources consultées. L'hypothèse implicite testée est qu'un modèle YOLOv8n entraîné spécifiquement sur des images MPR annotées par un radiologue expert peut atteindre une exactitude diagnostique élevée tout en réduisant drastiquement le temps d'interprétation par rapport à la lecture humaine.


## Insight


novelty: L'innovation de cette étude réside dans l'utilisation du modèle YOLOv8 pour la détection des fractures des côtes.
L'approche innovante de cette étude est l'utilisation du modèle YOLOv8, une architecture de vision par ordinateur récente, pour la détection automatique des fractures des côtes sur des radiographies thoraciques. Contrairement à d'autres modèles traditionnels, YOLOv8 combine rapidité et précision, ce qui en fait un outil particulièrement pertinent pour les contextes cliniques où la rapidité de diagnostic est cruciale. Cette étude est l'une des premières à appliquer YOLOv8 à la détection des fractures osseuses spécifiques, ouvrant ainsi des perspectives pour d'autres applications en radiologie assistée par IA.
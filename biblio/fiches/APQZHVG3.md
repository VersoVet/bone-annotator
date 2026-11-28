# eyeNotate: Interactive Annotation of Mobile Eye Tracking Data Based on Few-Shot Image Classification.



## Resume


eyeNotate: Interactive Annotation of Mobile Eye Tracking Data Based on Few-Shot Image Classification.

Mobile eye tracking is an important tool in psychology and human-centered interaction design for understanding how people process visual scenes and user interfaces. However, analyzing recordings from head-mounted eye trackers, which typically include an egocentric video of the scene and a gaze signal, is a time-consuming and largely manual process. To address this challenge, we develop eyeNotate, a web-based annotation tool that enables semi-automatic data annotation and learns to improve from corrective user feedback. Users can manually map fixation events to areas of interest (AOIs) in a video-editing-style interface (baseline version). Further, our tool can generate fixation-to-AOI mapping suggestions based on a few-shot image classification model (IML-support version). We conduct an expert study with trained annotators (n = 3) to compare the baseline and IML-support versions. We measure the perceived usability, annotations' validity and reliability, and efficiency during a data ann

Annotating Medical Image Data

LabelMe: Online Image Annotation and Applications

LabelMe: A Database and Web-Based Tool for Image Annotation

Medical Image Annotation

Diverse Image Annotation

Efficient annotation of image data sets for computer vision applications

DL-AAT: An Automatic Annotation Tool for Efficient Data Labeling in Vision-Based Systems

Image Annotation Based on Graph Learning

An annotation tool for dermoscopic image segmentation

LR-COBRAS: A logic reasoning-driven interactive medical image data annotation algorithm

Computer Vision Annotation Tool

Active learning based image annotation

PyTAGIT: a scalable and interactive human-in-the-loop tool for fast image annotation

DCLNet: Data Closed-Loop Network for Laryngoscopy Image Annotation and Classification

Iterative annotation to ease neural network training: Specialized machine learning in medical image analysis

HAL-IA: A Hybrid Active Learning framework using Interactive Annotation for medical image segmentation

TrackMe:A Simple and Effective Multiple Object Tracking Annotation Tool

Object tracking, especially animal tracking, is one of the key topics that attract a lot of attention due to its benefits of animal behavior understanding and monitoring. Recent state-of-the-art tracking methods are founded on deep learning architectures for object detection, appearance feature extraction and track association. Despite the good tracking performance, these methods are trained and evaluated on common objects such as human and cars. To perform on the animal, there is a need to create large datasets of different types in multiple conditions. The dataset construction comprises of data collection and data annotation. In this work, we put more focus on the latter task. Particularly, we renovate the well-known tool, LabelMe, so as to assist common user with or without in-depth knowledge about computer science to annotate the data with less effort. The new tool named as TrackMe inherits the simplicity, high compatibility with varied systems, minimal hardware requirement and con

Towards Few-Annotation Learning in Computer Vision : Application to Image Classification and Object Detection tasks

<jats:title>Vers un apprentissage avec peu d’annotations en vision par ordinateur : Application à la classification et à la détection d’objets dans les images</jats:title>
                <jats:p xml:lang="fr">Nous développons dans cette thèse des contributions théoriques, algorithmiques et expérimentales pour l’apprentissage automatique avec peu d'annotations, et plus spécifiquement pour les tâches de classification d’images et de détection d’objets en vision par ordinateur. Dans une première contribution, nous nous intéressons à combler le fossé entre la théorie et la pratique concernant les algorithmes de méta-apprentissage les plus répandus, utilisés pour de la classification avec peu d’exemples. Nous établissons des liens avec l’apprentissage de représentation multi-tâches, qui bénéficie de bases théoriques solides, afin de vérifier les meilleures conditions amenant à un méta-apprentissage plus efficace. Ensuite, afin d’exploiter les données non étiquetées pour entraîner des détec


## Raw_Classification_Of_Image_Annotation_Techniques


The proposed image annotation approaches can be categorized in many ways.


## Raw_Related_Works


One approach that has been explored is the utilization of minimal user interaction, specifically through extreme point clicks, to alleviate the burden on human experts [6,19] Other annotation frameworks, such as MONAI Label [22], and AbdomenAtlas [23], leverage the capabilities of pre-trained medical segmentation model to facilitate an efficient human-in-the-loop annotation procedure. The efficacy of these fully-supervised approaches heavily depend on the pre-trained models, which consequently limits their ability for zero-shot segmentation. In cases where annotating an unseen class is required, retraining or fine-tuning the underlying model becomes necessary.


## Quote


L'annotation visuelle par eye tracking peut être utilisée pour la segmentation intestinale et la mesure du diamètre dans les scanners de patients avec occlusion intestinale, avec un accord bon à excellent entre deux répétitions et avec les annotations manuelles.

In this study, we assume that the annotation is based on the image content.

The system is based on (i) extracting key-nouns of the annotations using a chunker, (ii) constrained parametric min-cut segmentation to select a pool of possible figureground segmentations, (iii) classifying segmentations in terms of a set of visual categories, (iv) estimating the distance between key-nouns and visual categories and final assignment of segmentations to a subset of figure-ground segmentations.


## Insight


methodology: L'eye tracking permet d'obtenir des annotations de segmentation intestinale et de diamètre présentant un accord bon à excellent, tant en répétabilité intra-méthode qu'en comparaison avec l'annotation manuelle de référence, sur une cohorte de 50 patients avec occlusion intestinale.


## Raw_B-0375_11:15


Purpose: Manual segmentations of medical data are tedious and time intensivemultiple segmentations quickly become prohibitively expensive (especially on 3D data). Observing this, we developed an interactive, incremental annotation tool for generic medical image data, focusing on simultaneous, weakly supervised classification based, multi-patient segmentations.


## Discussion


Les auteurs concluent que la méthode proposée est efficace et efficiente sur les images Geo-Eye1 et WorldView2. Ils soulignent que l'annotation artificielle peut être réduite substantiellement avec un résultat souhaitable en peu d'itérations. Les informations disponibles ne détaillent pas de limites ni de comparaisons chiffrées au-delà de ces éléments.
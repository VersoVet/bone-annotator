# TrackMe:A Simple and Effective Multiple Object Tracking Annotation Tool



## Resume


TrackMe:A Simple and Effective Multiple Object Tracking Annotation Tool

Object tracking, especially animal tracking, is one of the key topics that attract a lot of attention due to its benefits of animal behavior understanding and monitoring. Recent state-of-the-art tracking methods are founded on deep learning architectures for object detection, appearance feature extraction and track association. Despite the good tracking performance, these methods are trained and evaluated on common objects such as human and cars. To perform on the animal, there is a need to create large datasets of different types in multiple conditions. The dataset construction comprises of data collection and data annotation. In this work, we put more focus on the latter task. Particularly, we renovate the well-known tool, LabelMe, so as to assist common user with or without in-depth knowledge about computer science to annotate the data with less effort. The new tool named as TrackMe inherits the simplicity, high compatibility with varied systems, minimal hardware requirement and con

LabelMe: A Database and Web-Based Tool for Image Annotation

LabelMe: Online Image Annotation and Applications

FreeLabel: A Publicly Available Annotation Tool Based on Freehand Traces

An interactive tool for manual, semi-automatic and automatic video annotation

PyTAGIT: a scalable and interactive human-in-the-loop tool for fast image annotation

Computer Vision Annotation Tool

BDD100K: A Diverse Driving Video Database with Scalable Annotation Tooling.

eyeNotate: Interactive Annotation of Mobile Eye Tracking Data Based on Few-Shot Image Classification.

Mobile eye tracking is an important tool in psychology and human-centered interaction design for understanding how people process visual scenes and user interfaces. However, analyzing recordings from head-mounted eye trackers, which typically include an egocentric video of the scene and a gaze signal, is a time-consuming and largely manual process. To address this challenge, we develop eyeNotate, a web-based annotation tool that enables semi-automatic data annotation and learns to improve from corrective user feedback. Users can manually map fixation events to areas of interest (AOIs) in a video-editing-style interface (baseline version). Further, our tool can generate fixation-to-AOI mapping suggestions based on a few-shot image classification model (IML-support version). We conduct an expert study with trained annotators (n = 3) to compare the baseline and IML-support versions. We measure the perceived usability, annotations' validity and reliability, and efficiency during a data ann

An annotation tool for dermoscopic image segmentation

An interactive tool for semi-automated leaf annotation

Diverse Image Annotation


## Synthese


L'étude vise à développer TrackMe, un outil d'annotation vidéo simple et efficace pour le suivi multi-objets, accessible aux utilisateurs avec ou sans expertise en informatique et particulièrement adapté au suivi animalier.

Cet article présente TrackMe, un outil d'annotation vidéo conçu pour faciliter le suivi multi-objets (MOT), en particulier pour les applications de suivi animalier, et destiné aux utilisateurs avec ou sans expertise en informatique. L'objectif principal est d'étendre l'outil LabelMe en y intégrant des fonctionnalités essentielles de suivi telles que l'identification d'objets, l'interpolation et l'association d'ID, afin de réduire l'effort manuel d'annotation. Sur le plan méthodologique, les auteurs ont ajouté un champ ID, des dialogues dédiés à la navigation et à la gestion des ID de polygones, ainsi qu'un mécanisme d'interpolation reposant sur une régression par processus gaussien (GPR) à noyau Rational Quadratic, combiné à un pipeline de suivi-par-détection utilisant YOLO-v8 pour la détection et SORT pour l'association. Les résultats montrent que TrackMe enrichit LabelMe de fonctionnalités de génération et de modification de pistes (tracklets) auparavant absentes, tout en offrant un entraînement et une prédiction rapides du GPR ne nécessitant pas de GPU. Les auteurs concluent que TrackMe constitue un outil complet, facile d'utilisation et adaptable à tout type de sujet, et annoncent son évolution future ainsi que la publication du code source pour la communauté des développeurs.


## Quote


Article de description d'outil (tool paper) présentant le développement logiciel de TrackMe, une extension de LabelMe intégrant des fonctionnalités de suivi multi-objets

TrackMe adds ID field to LabelMe, adapts the graphical interface for object tracking, and integrated track generation and modification features.

The goal of LabelMe is to provide a large variety of images with many annotated objects.

With only oneclick annotation, our method shows a 3.8 times speedup in annotation time and 2.9 reduction in the number of annotation operations while achieving higher IoU, precision and recall. With only tracking, we show a speed-up of 4.74x while achieving better annotation agreement than the baseline. This is largely due to the fact that tracking saved redundant annotations on sequential frames.

With only oneclick annotation, our method shows a 3.8 times speedup in annotation time and 2.9 reduction in the number of annotation operations while achieving higher IoU, precision and recall. With only tracking, we show a speed-up of 4.74x while achieving better annotation agreement than the baseline. This is largely due to the fact that tracking saved redundant annotations on sequential frames.


## Conclusion


TrackMe est un outil de suivi vidéo complet et facile à utiliser, adapté à tout type de sujet L'outil vise à aider un plus grand nombre de personnes, avec ou sans connaissances en informatique, à installer et utiliser confortablement des fonctionnalités de suivi TrackMe sera mis à jour avec de nouvelles fonctionnalités d'annotation vidéo et le code sera publié pour d'autres développeurs


## Raw_Image_Annotation_Tools


There are many free and commercial image annotation tools available [17]. Most of them support a range of annotation types and annotation formats. Some of these tools also provide advanced features, such as automated object detection and segmentation by means of integrated AI models and temporal propagation of annotations across several video frames. Examples of such tools are given below: LabelMe [22] is an annotation tool for images and videos, supporting line, rectangle, circle, and polygon annotation types and various export formats. This tool also has-as part of its commercialized version-a feature for AI-assisted automated annotation.


## Raw_Web_Annotation_And_Data_Statistics


In order to achieve these goals, we designed an online Javascript drawing interface that works on many platforms, is easy to use, and allows instant sharing of the collected data. Fig. 2 shows a snapshot of the LabelMe online annotation tool. The tool provides a simple drawing interface that allows users to outline the silhouettes of the objects present in each image. When the user opens the application, a new image is displayed. The image is randomly selected from a large collection of images available in LabelMe. The user provides an annotation by clicking along the boundary of an object to form a polygon. The user closes the polygon by clicking on the initial point or with a right click. After the polygon is closed, a popup dialog box appears querying for the object name. Once the name is introduced, the annotation is added to the database and becomes available for immediate download for research.


## Raw_Procedure


FEVA: Fast Event Video Annotation Tool

FEVA: Fast Event Video Annotation Tool


## Raw_Introduction


view 2D bounding boxes, and eventually to one-click annotations. For a target object, a human annotator need only click on one point on it, and we utilize clustering algorithms to expand the pointannotation to the entire object, and automatically estimate a top-view 2D bounding box around the object. From the top-view of a 2D bounding box, we can infer point-wise labels for segmentation problems, simply by treating each point inside the bounding box as part of the target object. 3) Tracking: To reduce repeated annotations on consecutive frames in a sequence, we utilize tracking algorithms to transfer annotations from one frame to subsequent ones. By integrating all these solutions, our annotation tool enables a 6.2x reduction in annotation time while delivering better label quality, as measured by 23.6% and 2.2% higher instancelevel precision and recall, and 2.0% higher bounding box IoU. Furthermore, we open-source our annotation tool and build it in a modular way such that each compon

view 2D bounding boxes, and eventually to one-click annotations. For a target object, a human annotator need only click on one point on it, and we utilize clustering algorithms to expand the pointannotation to the entire object, and automatically estimate a top-view 2D bounding box around the object. From the top-view of a 2D bounding box, we can infer point-wise labels for segmentation problems, simply by treating each point inside the bounding box as part of the target object. 3) Tracking: To reduce repeated annotations on consecutive frames in a sequence, we utilize tracking algorithms to transfer annotations from one frame to subsequent ones. By integrating all these solutions, our annotation tool enables a 6.2x reduction in annotation time while delivering better label quality, as measured by 23.6% and 2.2% higher instancelevel precision and recall, and 2.0% higher bounding box IoU. Furthermore, we open-source our annotation tool and build it in a modular way such that each compon


## Raw_Related_Work_2.1_Data_Labeling_Tools


Due to the importance of labeled data for supervised machine learning, various labeling tools have been proposed for different applications. For example, LabelMe [59] is a labeling tool for image object detection, wherein an annotator can label objects through bounding boxes and polygons. VoTT [49] supports bounding box and polygon annotation in images and video frames. Labelbox [38] enables annotation for classification, segmentation, and object detection in images and videos. VIA [24] allows annotators to label spatial regions and temporal segments in images, audios, and videos. These tools require intensive human labeling efforts.


## Raw_Image_Labeling_Platform


LabelMe [22] is a web-based tool and database designed for image annotation, primarily used to build a large collection of images with labeled objects for computer vision research. It allows users to annotate images by drawing polygonal boundaries around objects, supporting detailed labeling with minimal supervision. LabelMe is a traditional tool for labeling images, and this research will focus on sketch-based labeling and provide feedback to users.

LabelMe [22] is a web-based tool and database designed for image annotation, primarily used to build a large collection of images with labeled objects for computer vision research. It allows users to annotate images by drawing polygonal boundaries around objects, supporting detailed labeling with minimal supervision. LabelMe is a traditional tool for labeling images, and this research will focus on sketch-based labeling and provide feedback to users.


## Raw_Conclusion


In this work, we developed a web-based annotation tool that allows the labeling of objects and their location in images. Through the tool, we have collected a large annotated database of images spanning many different scene and object classes. We have observed constant growth of the database over time and, recently, significant contributions from a variety of online users. The database is intended as a resource for the computer vision and computer graphics communities, with the images and annotations immediately available for download. In addition, search tools have been developed to interact with the database online.
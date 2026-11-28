# Pixel-wise Ground Truth Annotation in Videos - An Semi-automatic Approach for Pixel-wise and Semantic Object Annotation



## Resume


Pixel-wise Ground Truth Annotation in Videos - An Semi-automatic Approach for Pixel-wise and Semantic Object Annotation

Semi-automatic ground truth annotation in videos

PDF - Semi-automatic ground truth annotation in videos...

Knowledge extraction from video data is challenging due to its high complexity in both the spatial and temporal domain. Ground truth is crucial for the evaluation and the adaptation of algorithms to new domains. Unfortunately, ground truth annotation is inconvenient and time consuming. Common annotation tools mostly rely on simple geometric primitives such as rectangles or ellipses. Here we propose a novel, interactive and semi-automatic process, which actively asks for user input if the result of the automatic annotation appears to be incorrect. After a brief review of related tools for video annotation, we explain our proposed semi-automatic method iSeg using a prototype implementation. iSeg has been tested on two visual stimulus datasets for eye tracking experiments and on two surveillance datasets. The experimental results and the usability are compared to existing annotation tools. Finally, we discuss the properties and opportunities of polygon-based video annotation.

Semi-automatic video semantic annotation based on active learning

An interactive tool for manual, semi-automatic and automatic video annotation

Automatic Ground Truths: Projected Image Annotations for Omnidirectional Vision

We present a novel data set made up of omnidirectional video of multiple objects whose centroid positions are annotated automatically. Omnidirectional vision is an active field of research focused on the use of spherical imagery in video analysis and scene understanding, involving tasks such as object detection, tracking and recognition. Our goal is to provide a large and consistently annotated video data set that can be used to train and evaluate new algorithms for these tasks. Here we describe the experimental setup and software environment used to capture and map the 3D ground truth positions of multiple objects into the image. Furthermore, we estimate the expected systematic error on the mapped positions. In addition to final data products, we release publicly the software tools and raw data necessary to re-calibrate the camera and/or redo this mapping. The software also provides a simple framework for comparing the results of standard image annotation tools or visual tracking syst

Learning the What and How of Annotation in Video Object Segmentation

PDF - Semi-automatic video semantic annotation based on ...

In this paper, we propose a novel semi-automatic annotation scheme for home videos based on active learning. It is well-known that there is a large gap between semantics and low-level features. To narrow down this gap, relevance feedback has been introduced in a number of literatures. Furthermore, to accelerate the convergence to the optimal result, several active learning schemes, in which the most informative samples are chosen to be annotated, have been proposed in literature instead of randomly selecting samples. In this paper, a representative active learning method is proposed, which local consistency of video content is effectively taken into consideration. The main idea is to exploit the global and local statistical characteristics of videos, and the temporal relationship between shots. The global model is trained on a smaller pre-labeled video dataset, and the local information is obtained online in the process of active learning, and will be used to adjust the initial global model adaptively. The experiment results show that the proposed active learning scheme has significantly improved the annotation performance compared with random selecting and common active learning method.

Human-machine collaboration on data annotation of images by semi-automatic labeling

Supervised Learning of Semantic Classes for Image Annotation and Retrieval


## Raw_Introduction


In image segmentation and visual tracking, well annotated image and video ground truth are essential for performance evaluation and comparison of methods [11]. Labeled images are also used in supervised learning. Although many ground-truth datasets [32,6,15,17,4,21,23,26] have been published, they are still few compared with the diversity of images and applications of interest in the real world. Fast and accurate image annotation remains an open problem in computer vision and related fields. Image annotation tools seek to maximize labeling accuracy while minimizing human labour and time [31]. Existing annotation tools can be categorized into three main classes: (1) bounding box/quadrilateral based labeling; (2) pixel-wise labeling; (3) boundary based labeling. The annotation tool proposed in this paper belongs to the third class, as shown in Figure 1.

ncepts, indoor, outdoor, cityscape, and landscape, as examples to present our semi-automatic annotation process. The remainder of this paper is organized as follows. In section 2, the semi-automatic video annotation framework based on active learning scheme is presented. Experiments on indoor/outdoor annotation are introduced in section 3. Finally we conclude this paper and discuss the future work.


## Synthese


L'introduction dresse un panorama des outils d'annotation vidéo récents, dont l'objectif commun est de réduire l'effort humain requis pour produire des vérités terrain à grande échelle tout en améliorant la qualité des annotations, via des méthodes de vision par ordinateur et d'apprentissage automatique ou via des plateformes de crowd-sourcing. Les auteurs identifient les fonctionnalités caractérisant ces outils, telles que la forme des boîtes englobantes, la propagation d'annotations entre images clés par interpolation linéaire ou par suivi (tracking), et la navigation dans les images et les plans vidéo. Ils soulignent que l'objectif ultime de ces outils est de minimiser au maximum la charge d'annotation manuelle, notamment par l'intégration d'algorithmes de détection d'objets supervisée, de mise en correspondance de gabarits (template matching) ou de reconnaissance d'actions, tout en reconnaissant les limites de robustesse et de spécificité de domaine de ces approches. Une comparaison structurée (Tableau 1) des outils existants est proposée selon des critères de conception, d'interaction utilisateur et de fonctionnalités d'annotation de base et avancées. Les données d'évaluation rapportées pour l'outil présenté montrent que les modes semi-automatique et automatique réduisent d'au moins un ordre de grandeur le nombre d'interventions humaines nécessaires par rapport au mode manuel complet, avec des gains additionnels de quelques pourcents selon l'optimisation des paramètres.

Cet article aborde le problème de l'annotation de vérité terrain (ground truth) pour le développement de systèmes de reconnaissance d'images, une tâche qui demeure un obstacle majeur malgré la facilité croissante de collecte de données visuelles. Les auteurs rappellent avoir précédemment proposé une interface utilisateur zoomable pour l'annotation de jeux de données personnalisés, validée sur des données relativement simples comme COIL-100, mais insuffisante pour des images complexes et encombrées telles que celles issues de webcams. Le présent travail étend cet outil afin de simplifier l'annotation de données plus complexes et introduit des concepts avancés de navigation au sein de grands jeux de données. L'accent est mis sur l'utilisabilité instantanée de l'outil, c'est-à-dire l'élimination du besoin de formation ou de tutoriel préalable, afin de lever les réticences initiales à son adoption.

Cette section présente un aperçu des outils d'annotation vidéo existants, en mettant l'accent sur leurs fonctionnalités de base et avancées, ainsi que sur les méthodes d'annotation manuelle, semi-automatique et automatique. Les outils varient selon leur support des formes d'annotation, leur capacité à propager les annotations entre les images, et leur intégration de techniques de vision par ordinateur. L'intégration de méthodes d'apprentissage automatique, bien qu'efficace, reste souvent limitée par leur spécificité à un domaine donné.

Cet article aborde le problème de l'annotation de vérité terrain (ground truth) pour le développement de systèmes de reconnaissance d'images, une tâche qui demeure un obstacle majeur malgré la facilité croissante de collecte de données visuelles. Les auteurs rappellent avoir précédemment proposé une interface utilisateur zoomable pour l'annotation de jeux de données personnalisés, validée sur des données relativement simples comme COIL-100, mais insuffisante pour des images complexes et encombrées telles que celles issues de webcams. Le présent travail étend cet outil afin de simplifier l'annotation de données plus complexes et introduit des concepts avancés de navigation au sein de grands jeux de données. L'accent est mis sur l'utilisabilité instantanée de l'outil, c'est-à-dire l'élimination du besoin de formation ou de tutoriel préalable, afin de lever les réticences initiales à son adoption. Les auteurs concluent leur présentation d'un outil d'annotation d'images fondé sur l'organisation par similarité via une carte auto-organisatrice (SOM), qui permet à l'utilisateur de sélectionner et d'annoter simultanément de grands ensembles d'images grâce à une interface de navigation précise adaptée à des jeux de données de plusieurs milliers d'images. Conçu pour des utilisateurs non experts, l'outil signale les nœuds regroupant un grand nombre d'images afin d'orienter l'attention vers les sources probables d'erreurs de clustering, tout en restant utilisable par des experts capables d'y intégrer tout type de caractéristique visuelle usuelle sans modification du système. Les auteurs soulignent que l'outil réduit considérablement le temps et l'effort d'annotation, en particulier pour des données peu variables comme les flux de webcams, mais aussi pour des jeux de données hétérogènes. Ils identifient toutefois deux limites actuelles ouvrant sur des travaux futurs : l'absence de recalcul du clustering en cours d'annotation, écartée pour ne pas désorienter l'utilisateur, et l'extension de l'approche à l'annotation d'événements dynamiques, qui nécessitera de nouveaux concepts de visualisation au-delà du principe de regroupement par similarité déjà établi.

L'introduction dresse un panorama des outils d'annotation vidéo récents, dont l'objectif commun est de réduire l'effort humain requis pour produire des vérités terrain à grande échelle tout en améliorant la qualité des annotations, via des méthodes de vision par ordinateur et d'apprentissage automatique ou via des plateformes de crowd-sourcing. Les auteurs identifient les fonctionnalités caractérisant ces outils, telles que la forme des boîtes englobantes, la propagation d'annotations entre images clés par interpolation linéaire ou par suivi (tracking), et la navigation dans les images et les plans vidéo. Ils soulignent que l'objectif ultime de ces outils est de minimiser au maximum la charge d'annotation manuelle, notamment par l'intégration d'algorithmes de détection d'objets supervisée, de mise en correspondance de gabarits (template matching) ou de reconnaissance d'actions, tout en reconnaissant les limites de robustesse et de spécificité de domaine de ces approches. Une comparaison structurée (Tableau 1) des outils existants est proposée selon des critères de conception, d'interaction utilisateur et de fonctionnalités d'annotation de base et avancées. Les données d'évaluation rapportées pour l'outil présenté montrent que les modes semi-automatique et automatique réduisent d'au moins un ordre de grandeur le nombre d'interventions humaines nécessaires par rapport au mode manuel complet, avec des gains additionnels de quelques pourcents selon l'optimisation des paramètres. Les auteurs concluent avec la présentation d'iVAT, un outil d'annotation vidéo interactif intégrant trois modalités (manuelle, semi-automatique et automatique) reposant sur des algorithmes de vision par ordinateur conçus pour un fonctionnement incrémental. L'évaluation quantitative montre que les modes semi-automatique et automatique réduisent le ratio moyen d'interventions humaines d'au moins un ordre de grandeur par rapport au mode manuel, tandis qu'une comparaison avec l'outil de référence ViPER-GT indique une meilleure utilisabilité et un nombre d'interactions requis plus faible pour iVAT. L'outil, développé en C/C++ avec Qt et OpenCV, est présenté comme modulaire et portable, facilitant l'ajout de nouveaux modules de vision et son déploiement sur plateformes mobiles. Les auteurs annoncent comme perspectives l'extension de l'outil à la détection automatique et semi-automatique d'actions, ainsi que l'évaluation de son efficacité sur d'autres domaines d'application.


## Methodologie


L'introduction dresse un panorama des outils d'annotation vidéo récents, dont l'objectif commun est de réduire l'effort humain requis pour produire des vérités terrain à grande échelle tout en améliorant la qualité des annotations, via des méthodes de vision par ordinateur et d'apprentissage automatique ou via des plateformes de crowd-sourcing. Les auteurs identifient les fonctionnalités caractérisant ces outils, telles que la forme des boîtes englobantes, la propagation d'annotations entre images clés par interpolation linéaire ou par suivi (tracking), et la navigation dans les images et les plans vidéo. Ils soulignent que l'objectif ultime de ces outils est de minimiser au maximum la charge d'annotation manuelle, notamment par l'intégration d'algorithmes de détection d'objets supervisée, de mise en correspondance de gabarits (template matching) ou de reconnaissance d'actions, tout en reconnaissant les limites de robustesse et de spécificité de domaine de ces approches. Une comparaison structurée (Tableau 1) des outils existants est proposée selon des critères de conception, d'interaction utilisateur et de fonctionnalités d'annotation de base et avancées. Les données d'évaluation rapportées pour l'outil présenté montrent que les modes semi-automatique et automatique réduisent d'au moins un ordre de grandeur le nombre d'interventions humaines nécessaires par rapport au mode manuel complet, avec des gains additionnels de quelques pourcents selon l'optimisation des paramètres.

Cet article aborde le problème de l'annotation de vérité terrain (ground truth) pour le développement de systèmes de reconnaissance d'images, une tâche qui demeure un obstacle majeur malgré la facilité croissante de collecte de données visuelles. Les auteurs rappellent avoir précédemment proposé une interface utilisateur zoomable pour l'annotation de jeux de données personnalisés, validée sur des données relativement simples comme COIL-100, mais insuffisante pour des images complexes et encombrées telles que celles issues de webcams. Le présent travail étend cet outil afin de simplifier l'annotation de données plus complexes et introduit des concepts avancés de navigation au sein de grands jeux de données. L'accent est mis sur l'utilisabilité instantanée de l'outil, c'est-à-dire l'élimination du besoin de formation ou de tutoriel préalable, afin de lever les réticences initiales à son adoption.

Cette section présente un aperçu des outils d'annotation vidéo existants, en mettant l'accent sur leurs fonctionnalités de base et avancées, ainsi que sur les méthodes d'annotation manuelle, semi-automatique et automatique. Les outils varient selon leur support des formes d'annotation, leur capacité à propager les annotations entre les images, et leur intégration de techniques de vision par ordinateur. L'intégration de méthodes d'apprentissage automatique, bien qu'efficace, reste souvent limitée par leur spécificité à un domaine donné.


## Raw_Dataset_And_Ground_Truth_Segmentation


For the purpose of this paper we have made additional ground truth segmentations, where the observers have annotated objects in accordance with a particular annotation. An example of this is shown in Figure 4. Notice that in this example there is no segment for 'sky', since this word is not used in the annotation. There are, however, annotations for waterfall, jungle, pool and water in accordance with the annotation. Three words in the annotation, middle, view and background, have no correspondence in the image according to the annotator. The annotation is useful for segmenting the image, but the problem stated here is challenging in that it requires understanding of context and of relations in the visual and semantic processing. As an example, in Figure 3, the ground truth for the key-word man is the man on the right. To solve this correctly the system needs to understand the keyword in its context. The whole annotation is a rock hole in the ground surrounded by sand; one man in a whi


## Raw_Image_Annotation_Tools


In Machine Learning, image annotation is performed to provide the ground truth information that is required for supervised learning. Annotation types include image annotations and tags (for object classification and/or to describe scene properties), bounding boxes (for object detection and localization), segmentation masks as polygons or pixelwise labels (for segmentation), key-point and landmark annotation (e.g., for object pose estimation), and line annotation (e.g., for lane and track recognition).


## Conclusion


La méthode proposée d'annotation semi-automatique basée sur l'apprentissage actif améliore significativement la précision de classification par rapport aux méthodes classiques. L'exploitation des caractéristiques globales et locales des vidéos, ainsi que des relations temporelles entre les plans, permet de mieux gérer la variabilité du contenu vidéo. Le clustering basé sur la similarité visuelle et l'ordre temporel est efficace pour réduire le nombre de corrections nécessaires. La méthode peut être étendue à d'autres concepts sémantiques et à des tâches d'annotation multi-classes.


## Raw_State_Of_The_Art


The Semi-Automatic Ground Truth Annotation tool (SAGTA) [13] is designed for the rectangular annotation of pedestrians. The semi-automatic process relies on the assumption of 3D linear motion and is technically based on ORB feature matching. Thus, it reduces the number of manually annotated frames. Due to the 3D linear motion assumption of SAGTA the camera needs to be stationary.


## Raw_Full_Text


Chapter 2. State of the Art on Image Annotation
Approaches
Pros
Cons
Text-Based Approaches for Image Annotation
Text-Based Ap-
proaches
✓May describe the visual content of
images, and also subjective, spatial,
temporal and social dimensions.
✓Description closer to the human
one.
✗Can only process images with sur-
rounding context,
✗Sensitive to the surrounding con-
text,
✗Sensitive to the subjectivity of hu-
man perception,
✗Do not take into account image
content (may be incoherent w.r.t im-
age content).
Content-Based Approaches for Image Annotation
Automatic
Im-
age
Annotation
Approaches
✓Allow processing raw images with-
out any surrounding information.
✓Retrieval is achieved using seman-
tic concepts.
✓These concepts are extracted au-
tomatically from low-level features.
✓Sometimes description is less sub-
jective than textual approaches.
✓Allow to narrow the semantic gap.
✗Sometimes sensitive to image seg-
mentation.
✗Suﬀer from the scalability prob-
lem.
✗Do not allow semantic in

Chapter 2. State of the Art on Image Annotation
Approaches
Pros
Cons
Text-Based Approaches for Image Annotation
Text-Based Ap-
proaches
✓May describe the visual content of
images, and also subjective, spatial,
temporal and social dimensions.
✓Description closer to the human
one.
✗Can only process images with sur-
rounding context,
✗Sensitive to the surrounding con-
text,
✗Sensitive to the subjectivity of hu-
man perception,
✗Do not take into account image
content (may be incoherent w.r.t im-
age content).
Content-Based Approaches for Image Annotation
Automatic
Im-
age
Annotation
Approaches
✓Allow processing raw images with-
out any surrounding information.
✓Retrieval is achieved using seman-
tic concepts.
✓These concepts are extracted au-
tomatically from low-level features.
✓Sometimes description is less sub-
jective than textual approaches.
✓Allow to narrow the semantic gap.
✗Sometimes sensitive to image seg-
mentation.
✗Suﬀer from the scalability prob-
lem.
✗Do not allow semantic in

Chapter 2. State of the Art on Image Annotation
Content-Based approaches 
Image Indexing and Retrieval 
Text-Based approaches 
Content-Based Visual 
information Retrieval 
Content-Based Image 
Annotation 
Traditional Text Based 
Approaches 
Semantic Based 
Approaches 
Knowledge 
Based 
NLP 
Supervised 
Learning 
Unsupervised 
Learning 
Web 
Based 
Relevance 
Feedback 
Iconography 
Semantic Image Annotation 
Automatic Image 
Annotation 
Ontology 
driven 
approaches 
Information 
fusion 
Semi-
Supervised 
Learning 
Figure 2.1: Proposed taxonomy of image indexing and retrieval approaches. The
scope of our work is in blue boxes.
2.2
The Image Annotation Problem
Automatic image annotation can be deﬁned as the process of automatically assigning
a text description (often reduced to a set of semantic keywords) to a digital image
through a computational model (or a computer system). Automatic image annota-
tion is usually used in image retrieval systems in order to index and retrieve images
of


## Quote


the segment-based methods generally produces similar results as the video-based methods with less annotated data, meaning that partially annotating videos seems to be a valid strategy

We presented an alternative and efficient way to annotate objects in videos with segmentation masks.


## Raw_Ivat_Overview


As it can be seen in Fig. 1, the tool supports different annotation modalities: manual, semi-automatic and automatic. The user can perform a fully manual annotation by providing, frame by frame, the annotations of the items of interest. To minimize user's interaction, the tool provides a semi-automatic annotation modality. With this modality, an initial annotation of the desired item is required at a given frame. Automatic algorithms will then provide the remaining annotations. Currently the tool includes a linear interpolation and a template matching algorithm. Finally, a fully automatic annotation can be obtained by activating annotation algorithms that provide, frame by frame, the annotations of selected items. Semi-automatic annotation can be virtually applied to any elementary item independently of the application domain. On the contrary, fully automatic annotation with supervised object detectors can be used to annotate only those elementary items for which a learned model have b
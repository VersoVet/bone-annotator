# The VIA Annotation Software for Images, Audio and Video



## Resume


The VIA Annotation Software for Images, Audio and Video

In this paper, we introduce a simple and standalone manual annotation tool for images, audio and video: the VGG Image Annotator (VIA). This is a light weight, standalone and offline software package that does not require any installation or setup and runs solely in a web browser. The VIA software allows human annotators to define and describe spatial regions in images or video frames, and temporal segments in audio or video. These manual annotations can be exported to plain text data formats such as JSON and CSV and therefore are amenable to further processing by other software tools. VIA also supports collaborative annotation of a large dataset by a group of human annotators. The BSD open source license of this software allows it to be used in any academic project or commercial application.

PDF - The VIA Annotation Software for Images, Audio and ...

In this paper, we introduce a simple and standalone manual annotation tool for images, audio and video: the VGG Image Annotator (VIA). This is a light weight, standalone and offline software package that does not require any installation or setup and runs solely in a web browser. The VIA software allows human annotators to define and describe spatial regions in images or video frames, and temporal segments in audio or video. These manual annotations can be exported to plain text data formats such as JSON and CSV and therefore are amenable to further processing by other software tools. VIA also supports collaborative annotation of a large dataset by a group of human annotators.

An interactive tool for manual, semi-automatic and automatic video annotation

Computer Vision Annotation Tool

Efficient annotation of image data sets for computer vision applications


## Raw_Introduction


In this paper, we present a simple and standalone manual annotation tool, the VGG Image Annotator (VIA), that supports both spatial annotation of images and temporal annotation of audio and videos. It is written using solely HTML, Javascript and CSS, and runs as an offline application in most modern web browsers, without requiring any installation or setup. The complete VIA software fits in a single self-contained HTML page of size less than 400 kilobyte. This light footprint of the VIA software allows it to be easily shared (e.g. using email) and distributed amongst manual annotators. VIA can be downloaded from http://www.robots.ox.ac.uk/ ~vgg/software/via.

Since VIA requires no installation or setup, and is up and running in a few seconds, non-technical users can begin annotating their images, audio and video very quickly; and consequently, we have seen widespread adoption of this software in a large number of academic disciplines and industrial sectors. A minimalistic approach to user interface design and rigorous testing (both internally and by our vibrant open source community) has allowed the VIA software to become an easily configurable, simple and easy to use manual annotation tool.

The development of VIA software began in August 2016 and the first public release of Version 1 was made in April 2017. Many new advanced features for image annotation were introduced in Version 2 which was released in June 2018. The recently released Version 3 supports temporal annotation of audio and video. As of July 2019, the VIA software has been used more than 1, 000, 000 times (+220, 000 unique pageviews). This paper is organised as follows. We describe different use cases of the VIA software in Sections 2-4, and the software design principles in Section 5. A brief overview of the open source ecosystem built around the VIA software is included in Section 6. The impact of VIA software on several academic and industrial projects is discussed in Section 7. Finally, we describe our planned directions for extensions in Section 8.


## Synthese


L'article vise à présenter VIA (VGG Image Annotator), un outil logiciel d'annotation manuelle conçu pour les images, les fichiers audio et les vidéos. L'objectif principal est de fournir une solution simple, autonome, sans installation, fonctionnant directement dans un navigateur web, et accessible à un large éventail d'utilisateurs, qu'ils soient académiques ou professionnels. Les auteurs souhaitent illustrer l'utilisation de VIA dans divers domaines académiques et industriels, et discuter de son impact sur la recherche et l'industrie. Les hypothèses testées incluent l'efficacité de VIA pour la création de jeux de données annotés, sa simplicité d'utilisation, et sa capacité à être largement adopté.

L'article publié en 2019 présente VIA (VGG Image Annotator), un outil logiciel d'annotation manuelle conçu pour les images, les fichiers audio et les vidéos. L'objectif principal est de fournir une solution simple, autonome, sans installation, fonctionnant directement dans un navigateur web, et accessible à un large éventail d'utilisateurs, qu'ils soient académiques ou professionnels. VIA est présenté comme un outil léger, avec une interface minimaliste, basé sur 9 000 lignes de code JavaScript, et conçu pour être facile à utiliser sans nécessiter de compétences techniques avancées. D'ici juillet 2019, VIA a été utilisé plus de 1 000 000 fois, ce qui en fait un outil largement adopté dans des domaines variés tels que l'informatique, la médecine, l'histoire de l'art et les sciences physiques. L'article souligne que VIA est soutenu par une communauté open source active, ce qui facilite son développement continu et son adaptation aux besoins spécifiques des utilisateurs. Les principes de conception logicielle de VIA mettent l'accent sur la simplicité, la modularité et la compatibilité avec les navigateurs modernes. Les auteurs décrivent en détail les fonctionnalités de VIA, notamment la possibilité de créer des annotations géométriques, de gérer des métadonnées, et de sauvegarder les projets dans différents formats de fichiers. L'outil est présenté comme un outil de référence pour la création de jeux de données annotés, essentiels pour l'entraînement d'algorithmes d'intelligence artificielle, en particulier dans les domaines de la vision par ordinateur et du traitement du langage naturel. Les auteurs concluent que VIA est un outil simple, léger et efficace, largement adopté dans la communauté scientifique et industrielle, et qui contribue activement à la recherche dans de nombreux domaines.

Cet article présente le VGG Image Annotator (VIA), un outil logiciel léger et autonome conçu pour l'annotation manuelle d'images, de fichiers audio et de vidéos. Développé par Dutta et Zisserman, VIA fonctionne entièrement hors ligne dans un navigateur web, sans nécessiter d'installation ni de dépendance serveur. L'outil prend en charge plusieurs formes d'annotation spatiale (rectangle, cercle, ellipse, polygone, point, polyligne) ainsi que l'annotation temporelle de contenus audio et vidéo, avec export des données au format JSON ou CSV. VIA permet également un travail collaboratif sur de grands jeux de données et propose une vue en grille d'images facilitant un flux de travail semi-automatisé combinant annotation automatique et validation manuelle. Les auteurs concluent que la simplicité d'usage, l'absence d'installation et la légèreté de l'outil expliquent son adoption rapide et large, faisant de VIA un outil de support essentiel pour de nombreux projets de recherche académiques et industriels.

L'article vise à présenter le VGG Image Annotator (VIA), un outil d'annotation manuelle autonome pour images, audio et vidéo, en décrivant ses cas d'usage, ses principes de conception et son écosystème open source, ainsi que son impact sur des projets académiques et industriels.


## Table


Tableau: • NVivo • Oudjat is dedicated to the manual annotation facial expressions of emotion(FEE) • Redesigning video analysis: an interactive ink annotation tool • Rethinking Engagement with Online News through Social and Visual Co-Annotation • Sirio, orione and pan: an integrated web system for ontology-based video search and annotation • Stabilized Annotations for Mobile Remote Assistance • SVAT • The MESH mobile video annotation tool • Timelinely • Tool Eval: Rapid Model-Driven Annotation and Evaluation for Object Detection in Videos • ToolScape: Enhancing the Learning Experience of How-to Videos • VACA: a tool for qualitative video analysis • VAnnotator: Annotations as multiple perspectives of video content • VATIC • VCode and VData: Illustrating a new Framework for Supporting the Video Annotation Workflow • VIA: The VIA Annotation Software for Images, Audio and Video • ViBAT • VideoAnt • VideoJot: A Multifunctional Video Annotation Tool • VidOR: Annotating Objects and Relations in User-Generated Videos • ViTBAT: Video Tracking and Behavior Annotation Tool • VoTT

Tableau: • NVivo • Oudjat is dedicated to the manual annotation facial expressions of emotion(FEE) • Redesigning video analysis: an interactive ink annotation tool • Rethinking Engagement with Online News through Social and Visual Co-Annotation • Sirio, orione and pan: an integrated web system for ontology-based video search and annotation • Stabilized Annotations for Mobile Remote Assistance • SVAT • The MESH mobile video annotation tool • Timelinely • Tool Eval: Rapid Model-Driven Annotation and Evaluation for Object Detection in Videos • ToolScape: Enhancing the Learning Experience of How-to Videos • VACA: a tool for qualitative video analysis • VAnnotator: Annotations as multiple perspectives of video content • VATIC • VCode and VData: Illustrating a new Framework for Supporting the Video Annotation Workflow • VIA: The VIA Annotation Software for Images, Audio and Video • ViBAT • VideoAnt • VideoJot: A Multifunctional Video Annotation Tool • VidOR: Annotating Objects and Relations in User-Generated Videos • ViTBAT: Video Tracking and Behavior Annotation Tool • VoTT


## Conclusion


VIA est un outil d'annotation manuelle simple, léger et efficace pour les images, audio et vidéo. VIA est largement adopté dans de nombreux domaines académiques et industriels. VIA est conçu pour être facile à utiliser, sans installation, et compatible avec les navigateurs modernes. VIA est soutenu par une communauté open source active et contribue à la recherche et au développement dans plusieurs domaines.


## Resultats


VIA se présente comme un outil léger, autonome et hors ligne, prenant en charge diverses formes d'annotation spatiale d'images ainsi que l'annotation temporelle de contenus audio et vidéo. Il permet l'export des annotations en JSON et CSV, le travail collaboratif sur de grands jeux de données, et propose une vue en grille facilitant un flux de travail hybride combinant annotation automatique et correction manuelle.


## Quote


VIA is a lightweight, standalone annotation tool that runs in a web browser.

VIA is a lightweight, standalone annotation tool that runs in a web browser.

VIA is a lightweight, standalone annotation tool that runs in a web browser.

VIA prend en charge l'annotation spatiale d'images (rectangle, cercle, ellipse, polygone, point, polyligne) et l'annotation temporelle d'audio/vidéo

VIA est un outil d'annotation léger, autonome et hors ligne fonctionnant entièrement dans un navigateur web sans installation


## Raw_Vgg_Image_Annotator_(Via)


VIA is a lightweight data annotation tool; it is web-based and runs in the browser which eliminates the need for software installation or setup. It was developed by VGG (Visual Geometry Group), a research group from the University of Oxford that has contributed significantly to computer vision research. While not a specific software tool, VGG is renowned for its deep convolutional neural network architectures, such as VGG16 and VGG19, which have been widely used for image classification tasks. Though VGG models are not designed explicitly for annotation, they can be integrated into larger annotation pipelines for automated object detection and classification.


## Raw_Procedure


FEVA: Fast Event Video Annotation Tool

FEVA: Fast Event Video Annotation Tool


## Raw_State_Of_The_Art


Dasiopoulou et al. [3] reviewed and compared several image and video annotation tools, using several criteria like in-and output formats, metadata types, granularity, localization, and expressivity of the annotations. According to their review, four of seven image annotation tools provide polygon-based annotations, but in contrast only one of seven video annotation tools provides polygon-based annotations, namely the Video Image Annotation (VIA) tool [10]. However, in our own test of VIA it turned out that we were not able to activate polygon-based annotation. Therefor only rectangular annotation markers were available in the user interface. In addition, we noticed VIA only displays a clipped region of the input video if the resolution is FullHD.


## Methodologie


L'article présente VIA comme un outil logiciel d'annotation manuelle conçu pour être autonome, sans nécessiter d'installation, et fonctionnant directement dans un navigateur web. VIA est basé sur 9 000 lignes de code JavaScript, ce qui en fait un outil léger et facile à déployer. L'interface utilisateur est minimaliste, ce qui facilite l'apprentissage et l'utilisation de l'outil. VIA permet de créer des annotations géométriques, de gérer des métadonnées, et de sauvegarder les projets dans différents formats de fichiers. L'article ne présente pas de population humaine étudiée, mais se concentre sur l'outil lui-même et son utilisation dans des domaines variés tels que l'informatique, la médecine, l'histoire de l'art et les sciences physiques. Les auteurs décrivent les principes de conception logicielle de VIA, notamment la simplicité, la modularité et la compatibilité avec les navigateurs modernes. L'outil est soutenu par une communauté open source active, ce qui facilite son développement continu et son adaptation aux besoins spécifiques des utilisateurs.


## Raw_Related_Work


Annotation tools: Many efforts focus on improving annotation tools to generate more data for deep learning training, but most of the annotation tools are focusing on images. VIA [12] provides a simple yet powerful webpage-based tool for drawing bounding boxes and polygons on images. Later works such as PolygonRNN [13], [14] seek to utilize more advanced algorithms to facilitate and accelerate human annotations. For video annotation, VATIC [15] integrates tracking (mainly linear interpolation) to reduce annotating repeated entities in consecutive frames. For autonomous driving applications, Yu et al. propose Scalabel [16], a package of tools that support annotating bounding boxes and semantic masks on images. Few works have focused on building LiDAR annotation tools. The Apolloscape [6] dataset's annotation pipeline uses sensor fusion and image-based detection to generate labels through images. But their 3D annotations are for static backgrounds instead of moving objects. [17] adopts a

Annotation tools: Many efforts focus on improving annotation tools to generate more data for deep learning training, but most of the annotation tools are focusing on images. VIA [12] provides a simple yet powerful webpage-based tool for drawing bounding boxes and polygons on images. Later works such as PolygonRNN [13], [14] seek to utilize more advanced algorithms to facilitate and accelerate human annotations. For video annotation, VATIC [15] integrates tracking (mainly linear interpolation) to reduce annotating repeated entities in consecutive frames. For autonomous driving applications, Yu et al. propose Scalabel [16], a package of tools that support annotating bounding boxes and semantic masks on images. Few works have focused on building LiDAR annotation tools. The Apolloscape [6] dataset's annotation pipeline uses sensor fusion and image-based detection to generate labels through images. But their 3D annotations are for static backgrounds instead of moving objects. [17] adopts a


## Raw_Impact_On_Academia_And_Industry


In Computer Science, large numbers of image and video datasets have been manually annotated by groups of human annotators using the VIA software [11]. In the History of Art, VIA was used to manually annotate a multilayered 14th-century cosmological diagram containing many different elements [12]. In Physical Sciences, VIA is being used to annotate particles in electron microscopy images [1,3]. In Medicine, the VIA software has allowed researchers to create manually annotated medical imaging datasets [13,14,15].


## Insight


efficacy: VIA est un outil d'annotation manuellement efficace, largement adopté et utilisé dans des domaines académiques et industriels variés.
VIA a été utilisé plus de 1 000 000 fois d'ici juillet 2019, ce qui en fait un outil largement adopté dans des domaines tels que l'informatique, la médecine, l'histoire de l'art et les sciences physiques. L'outil est conçu pour être simple, léger et fonctionnel sans nécessiter d'installation, ce qui facilite son utilisation par un large éventail d'utilisateurs. VIA permet de créer des annotations géométriques, de gérer des métadonnées, et de sauvegarder les projets dans différents formats, ce qui en fait un outil polyvalent pour la création de jeux de données annotés. Ces fonctionnalités ont permis à VIA de devenir un outil de référence dans la communauté scientifique, notamment pour l'entraînement d'algorithmes d'intelligence artificielle.
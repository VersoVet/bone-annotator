# GTCreator: a flexible annotation tool for image-based datasets.



## Resume


GTCreator: a flexible annotation tool for image-based datasets.

Methodology evaluation for decision support systems for health is a time-consuming task. To assess performance of polyp detection methods in colonoscopy videos, clinicians have to deal with the annotation of thousands of images. Current existing tools could be improved in terms of flexibility and ease of use.

LabelMe: A Database and Web-Based Tool for Image Annotation

An interactive tool for manual, semi-automatic and automatic video annotation

Speeding up scientific imaging workflows: Design of automated image annotation tool

An annotation tool for dermoscopic image segmentation

PyTAGIT: a scalable and interactive human-in-the-loop tool for fast image annotation

LabelMe: Online Image Annotation and Applications

BDD100K: A Diverse Driving Video Database with Scalable Annotation Tooling.

Efficient annotation of image data sets for computer vision applications

Diverse Image Annotation

IAT - Image Annotation Tool: Manual

The annotation of image and video data of large datasets is a fundamental task in multimedia information retrieval and computer vision applications. In order to support the users during the image and video annotation process, several software tools have been developed to provide them with a graphical environment which helps drawing object contours, handling tracking information and specifying object metadata. Here we introduce a preliminary version of the image annotation tools developed at the Imaging and Vision Laboratory.

Annotating Medical Image Data

ByLabel: A Boundary Based Semi-Automatic Image Annotation Tool


## Raw_Related_Work


architectures. It also supports MS COCO [8] JSON format, and includes Python scripts to embed the data as an MS COCO single annotation file format. Labelme by Wada [5] has drawn inspiration from LabelMe by Russell [4]. Ilastik is a stand-alone "easy-to-use interactive tool that brings machine-learning-based (bio) image analysis to end users without substantial computational expertise" developed and proposed by Sommer et al. [12] and Berg et al. [13]. Ciocca et al. [1] developed IAT as a stand-alone annotation tool. Qin et al. [14] propose ByLabel as a new semi-automatic boundary-based image annotation tool, which is also presented as an improved alternative to LabelMe by Russell et al. [4]. Bernal et al. [3] presented GTCreator -a stand-alone "flexible annotation tool for providing image and text annotations to image-based datasets." Finally, for more complete and comprehensive surveys of the major tools and techniques for image annotation, we refer interested readers to Hanbury [15] a


## Conclusion


Un outil d'annotation a été proposé pour faciliter l'annotation par les cliniciens tout en conservant les fonctionnalités d'autres outils existants La flexibilité, la gestion efficace des données et les capacités de navigation permettent à l'outil d'être utilisé lors des principales étapes d'évaluation de méthodes pour tout domaine d'image Une étude comparative a été réalisée et conclut que GTCreator est l'outil offrant le meilleur compromis entre temps d'annotation et précision La navigation facile dans les images et l'inclusion de capacités d'édition d'images jouent un rôle clé dans la génération d'annotations rapides et précises


## Discussion


Face à la difficulté d'évaluer les systèmes d'aide à la décision en santé en raison du manque de jeux de données annotés publics et du coût temporel élevé de l'annotation vidéo par les cliniciens, les auteurs ont développé GTCreator, un outil visant à faciliter l'annotation tout en conservant les fonctionnalités des outils existants. Une étude comparative portant sur six outils d'annotation d'images (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator), appliqués à l'annotation de séquences vidéo et d'images fixes HD de coloscopie, place GTCreator comme offrant le meilleur compromis entre temps d'annotation et précision. La navigation aisée dans les images ainsi que l'intégration de capacités d'édition d'image sont identifiées comme des facteurs clés permettant de générer des annotations à la fois rapides et précises. Les travaux futurs prévoient d'étendre GTCreator avec des outils de traitement d'image et des capacités d'annotation vidéo, ainsi que son application à de nouveaux benchmarks en analyse d'images de coloscopie, tels que la segmentation de polypes en images haute définition ou l'extension du benchmark existant sur la prédiction automatique en histologie.


## Synthese


L'article présente GTCreator, un outil flexible d'annotation d'images conçu pour faciliter la génération de vérité terrain (ground truth) dans le domaine de l'analyse d'images médicales, en particulier pour la coloscopie. Face au constat que les outils existants se divisent en solutions généralistes (LabelMe, VIA) et outils spécifiques au domaine médical (Ratsnake, Arthemis) souvent trop complexes pour une utilisation pratique par les cliniciens, les auteurs proposent une comparaison qualitative et quantitative de six outils d'annotation (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator) appliqués à l'annotation de séquences vidéo et d'images fixes HD de coloscopie. Les résultats montrent que GTCreator présente le temps d'annotation moyen le plus faible parmi les outils testés, notamment grâce à ses capacités de transfert d'annotations entre images consécutives, ainsi que la précision d'annotation la plus élevée selon les métriques DICE et Jaccard, en particulier pour les séquences vidéo. Les auteurs soulignent également une variabilité importante des capacités de traitement d'image entre les outils, certains proposant des fonctionnalités à valeur ajoutée (ontologie sémantique dans RatSnake, descripteurs MPEG-7 dans VIAT), mais dont la complexité peut constituer une barrière pour les utilisateurs moins expérimentés.

L'article présente GTCreator, un outil flexible d'annotation d'images conçu pour faciliter la génération de vérité terrain (ground truth) dans le domaine de l'analyse d'images médicales, en particulier pour la coloscopie. Face au constat que les outils existants se divisent en solutions généralistes (LabelMe, VIA) et outils spécifiques au domaine médical (Ratsnake, Arthemis) souvent trop complexes pour une utilisation pratique par les cliniciens, les auteurs proposent une comparaison qualitative et quantitative de six outils d'annotation (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator) appliqués à l'annotation de séquences vidéo et d'images fixes HD de coloscopie. Les résultats montrent que GTCreator présente le temps d'annotation moyen le plus faible parmi les outils testés, notamment grâce à ses capacités de transfert d'annotations entre images consécutives, ainsi que la précision d'annotation la plus élevée selon les métriques DICE et Jaccard, en particulier pour les séquences vidéo. Les auteurs soulignent également une variabilité importante des capacités de traitement d'image entre les outils, certains proposant des fonctionnalités à valeur ajoutée (ontologie sémantique dans RatSnake, descripteurs MPEG-7 dans VIAT), mais dont la complexité peut constituer une barrière pour les utilisateurs moins expérimentés. L'évaluation comparative de six outils d'annotation d'images (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator) appliqués à des séquences vidéo et images fixes HD de coloscopie révèle une hétérogénéité marquée dans les fonctionnalités additionnelles proposées. Certains outils intègrent une valeur ajoutée spécifique, telle que la création d'une ontologie sémantique pour les annotations dans RatSnake ou la génération directe de descripteurs MPEG-7 dans VIAT. Sur le plan du traitement d'image, les capacités varient fortement, depuis la segmentation semi-automatique proposée par LabelMe jusqu'à la suite complète de traitement d'ImageJ. Les auteurs soulignent toutefois que l'exploitation de certaines de ces fonctionnalités avancées requiert une formation utilisateur importante, ce qui peut constituer un frein pour les utilisateurs les moins expérimentés. GTCreator se positionne comme un compromis intégrant des capacités de traitement d'image basiques, telles que l'ajustement de contours dessinés à main levée aux contours réels de l'image via une segmentation par ligne de partage des eaux (watershed) avec marqueurs, ainsi que la possibilité de modifier localement le contraste de l'image. Face à la difficulté d'évaluer les systèmes d'aide à la décision en santé en raison du manque de jeux de données annotés publics et du coût temporel élevé de l'annotation vidéo par les cliniciens, les auteurs ont développé GTCreator, un outil visant à faciliter l'annotation tout en conservant les fonctionnalités des outils existants. Une étude comparative portant sur six outils d'annotation d'images (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator), appliqués à l'annotation de séquences vidéo et d'images fixes HD de coloscopie, place GTCreator comme offrant le meilleur compromis entre temps d'annotation et précision. La navigation aisée dans les images ainsi que l'intégration de capacités d'édition d'image sont identifiées comme des facteurs clés permettant de générer des annotations à la fois rapides et précises. Les travaux futurs prévoient d'étendre GTCreator avec des outils de traitement d'image et des capacités d'annotation vidéo, ainsi que son application à de nouveaux benchmarks en analyse d'images de coloscopie, tels que la segmentation de polypes en images haute définition ou l'extension du benchmark existant sur la prédiction automatique en histologie.


## Methodologie


L'article présente GTCreator, un outil flexible d'annotation d'images conçu pour faciliter la génération de vérité terrain (ground truth) dans le domaine de l'analyse d'images médicales, en particulier pour la coloscopie. Face au constat que les outils existants se divisent en solutions généralistes (LabelMe, VIA) et outils spécifiques au domaine médical (Ratsnake, Arthemis) souvent trop complexes pour une utilisation pratique par les cliniciens, les auteurs proposent une comparaison qualitative et quantitative de six outils d'annotation (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator) appliqués à l'annotation de séquences vidéo et d'images fixes HD de coloscopie. Les résultats montrent que GTCreator présente le temps d'annotation moyen le plus faible parmi les outils testés, notamment grâce à ses capacités de transfert d'annotations entre images consécutives, ainsi que la précision d'annotation la plus élevée selon les métriques DICE et Jaccard, en particulier pour les séquences vidéo. Les auteurs soulignent également une variabilité importante des capacités de traitement d'image entre les outils, certains proposant des fonctionnalités à valeur ajoutée (ontologie sémantique dans RatSnake, descripteurs MPEG-7 dans VIAT), mais dont la complexité peut constituer une barrière pour les utilisateurs moins expérimentés.


## Insight


methodology: Une comparaison qualitative et quantitative de six outils d'annotation d'images (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator) a été menée sur des séquences vidéo et des images fixes HD de coloscopie, révélant que GTCreator offre le meilleur compromis entre temps d'annotation et précision.

efficacy: Dans une comparaison portant sur six outils d'annotation appliqués à des séquences vidéo et images fixes HD de coloscopie, GTCreator obtient le temps d'annotation moyen le plus faible, un avantage attribué en partie à ses capacités de transfert d'annotations entre images consécutives.


## Resultats


L'évaluation comparative de six outils d'annotation d'images (LabelMe, VIA, RatSnake, VIAT, ImageJ et GTCreator) appliqués à des séquences vidéo et images fixes HD de coloscopie révèle une hétérogénéité marquée dans les fonctionnalités additionnelles proposées. Certains outils intègrent une valeur ajoutée spécifique, telle que la création d'une ontologie sémantique pour les annotations dans RatSnake ou la génération directe de descripteurs MPEG-7 dans VIAT. Sur le plan du traitement d'image, les capacités varient fortement, depuis la segmentation semi-automatique proposée par LabelMe jusqu'à la suite complète de traitement d'ImageJ. Les auteurs soulignent toutefois que l'exploitation de certaines de ces fonctionnalités avancées requiert une formation utilisateur importante, ce qui peut constituer un frein pour les utilisateurs les moins expérimentés. GTCreator se positionne comme un compromis intégrant des capacités de traitement d'image basiques, telles que l'ajustement de contours dessinés à main levée aux contours réels de l'image via une segmentation par ligne de partage des eaux (watershed) avec marqueurs, ainsi que la possibilité de modifier localement le contraste de l'image.


## Raw_Labelme


Image Annotation Software for Artificial Intelligence Applications High Yield Medical Reviews 8. RATSNAKE Ratsnake is a web-based annotation platform designed to simplify the annotation process. It offers various annotation tools like bounding boxes, polygons, and semantic segmentation. Ratsnake supports real-time collaboration, making it useful for distributed teams working on largescale projects.


## Raw_Conclusion


In this work, we developed a web-based annotation tool that allows the labeling of objects and their location in images. Through the tool, we have collected a large annotated database of images spanning many different scene and object classes. We have observed constant growth of the database over time and, recently, significant contributions from a variety of online users. The database is intended as a resource for the computer vision and computer graphics communities, with the images and annotations immediately available for download. In addition, search tools have been developed to interact with the database online.

We presented an annotation tool for the creation of custom ground truth data sets. The annotation tool arranges images by similarity, as calculated by a self-organizing map (SOM). The user interface allows users to simply select and annotate large numbers of images at once. The user interface was extended to allow for an easy and precise navigation even inside data sets with several thousand images. Since the annotation tool was especially developed for non-expert users, nodes with a large number of images were highlighted to direct the user's attention to likely sources of errors. The user interface is able to dramatically reduce the time and effort needed for annotating large image data sets. It is extremely well suited for data sets taken from sources like webcams, where consecutive images vary only little, but also on arbitrary data sets showing different scenes. Although the interface is intended for non-expert users, it is also well suited for experts. All types of features commo


## Quote


We have performed a comparison study to rank our tool among similar ones with the conclusion of GTCreator being the tool which offers the best compromise between annotation time and precision.

GTCreator appears as the tool with a lowest mean total annotation time, followed by VIA.

This work presents the first browser-only image annotation tool which aids researchers to fast and easy create high-quality image-based datasets for their custom needs.

Certains outils d'annotation offrent des fonctionnalités additionnelles à valeur ajoutée (ontologie sémantique dans RatSnake, descripteurs MPEG-7 dans VIAT); Il existe une variabilité importante des capacités de traitement d'image entre les outils


## Raw_Introduction


Research efforts in the fields of Computer Vision, image processing, image annotation, and object detection/recognition often require large datasets of annotated images. In some cases, existing datasets are not suitable or not available, therefore the data must be created fast and from the scratch as part of the research. For image dataset creation purpose, multiple annotation tools have been developed and published during the last decade [1,2,3,4,5,6,7]. In order to create such an object detection model, it requires a large and high-quality dataset of annotated images. Therefore, there is stringent need for fast, easy and scalable image annotation tools with lowest overheads in terms of bootstrapping and usage. This work presents the first browser-only image annotation tool which aids researchers to fast and easy create high-quality image-based datasets for their custom needs. Our browser extension offers a new way to annotate images, where annotation is done directly in the browser (
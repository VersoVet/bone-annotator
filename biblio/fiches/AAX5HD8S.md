# An annotated image dataset for small apple fruitlet detection in complex orchard environments.



## Resume


An annotated image dataset for small apple fruitlet detection in complex orchard environments.

This study introduces a small apple pre-thinning dataset designed to support the development of intelligent thinning systems by providing reliable data for small apple detection. The dataset comprises 2,517 RGB images (original size 3024×3024 pixels, uniformly resized to 500×500 pixels for standardization) systematically captured under real-world orchard conditions. The dataset encompasses natural variations in weather conditions (sunny/cloudy), lighting scenarios (direct sunlight/backlight), and fruit sizes (3-25mm diameter range) to ensure broad applicability. Each image was meticulously annotated using LabelImg software, with all small apple targets precisely labeled using both PASCAL VOC (XML) and YOLO (TXT) format bounding boxes, facilitating compatibility with various detection frameworks. Validation experiments conducted across multiple detection architectures (including Faster R-CNN, Cascade R-CNN, YOLO series, RT-DETR, DEIMv2, etc.) demonstrate the dataset's effectiveness. Thi

Annotated image dataset of fire blight symptoms for object detection in orchards.

An annotated image dataset of urban insects for the development of computer vision and deep learning models with detection tasks.

FruitNet: Indian fruits image dataset with quality for machine learning applications

Diverse Image Annotation

An Image Labeling Tool and Agricultural Dataset for Deep Learning

We introduce a labeling tool and dataset aimed to facilitate computer vision research in agriculture. The annotation tool introduces novel methods for labeling with a variety of manual, semi-automatic, and fully-automatic tools. The dataset includes original images collected from commercial greenhouses, images from PlantVillage, and images from Google Images. Images were annotated with segmentations for foreground leaf, fruit, and stem instances, and diseased leaf area. Labels were in an extended COCO format. In total the dataset contained 10k tomatoes, 7k leaves, 2k stems, and 2k diseased leaf annotations.

Efficient annotation of image data sets for computer vision applications

Annotated image dataset with different stages of European pear rust for UAV-based automated symptom detection in orchardsMendeley Data

LabelMe: Online Image Annotation and Applications

VegNet: Dataset of vegetable quality images for machine learning applications

Annotating Medical Image Data

LabelMe: A Database and Web-Based Tool for Image Annotation

An annotation tool for dermoscopic image segmentation

CocoaMoniliaDataSet: A cocoa pod dataset to detect and classify


## Synthese


Cet article présente un jeu de données annoté à grande échelle destiné à la détection de petites pommes (fruitlets) de la variété Fuji en environnement de verger complexe, dans le but de soutenir le développement de systèmes d'éclaircissage intelligents. Les auteurs ont collecté 2517 images RGB dans un verger expérimental du College of Horticulture de la Northwest A&F University (Yangling, Shaanxi, Chine), puis les ont annotées manuellement avec LabelImg selon les formats PASCAL VOC XML et YOLO TXT, produisant 22415 fruitlets annotés. Un protocole de contrôle qualité en trois phases (auto-validation itérative, vérification automatique de cohérence, adjudication finale par un expert) a été appliqué afin de garantir la fiabilité des annotations. Dix architectures de détection d'objets ont été évaluées selon les métriques standard COCO, RT-DETR-L obtenant la meilleure précision globale (AP = 0.669) tandis que DEIMv2-N s'est distingué par le meilleur rappel, un critère pertinent pour les applications d'éclaircissage. Les résultats confirment que la détection de petites cibles demeure nettement plus difficile que celle de cibles moyennes ou grandes, validant ainsi la pertinence et l'utilité du jeu de données proposé pour combler une lacune jusqu'ici peu explorée dans ce domaine.

L'étude vise à fournir un jeu de données annoté fiable et de grande échelle pour la détection de petites pommes en environnement verger complexe, ainsi que des évaluations de référence sur plusieurs architectures de détection, afin de soutenir le développement de systèmes d'éclaircissage intelligents.


## Quote


Fournir un dataset utile à l'entraînement, au test et à la validation de modèles de classification/reconnaissance de fruits

an initial dataset with annotations for plant parts, disease, and plant development

Le dataset proposé est jugé très utile pour l'entraînement, le test et la validation de modèles de classification de fruits

Le dataset introduit comble une lacune de données pour la détection de petites pommes avant éclaircissage, un domaine jusqu'ici peu exploré

Our experiments were conducted on the ImageNet dataset, which includes 1.28 million annotated images across 1000 classes.

The datasets in this article use the Piglet dataset and the AAPM dataset.

Fournir un dataset annoté au format COCO adapté aux tâches de détection d'objets (compatible YOLO).

Le dataset constitue une ressource novatrice et exhaustive pour la détection et le comptage des FFB de palmier à huile directement en plantation (état non récolté), comblant un manque dans la littérature existante qui se concentre majoritairement sur des fruits déjà récoltés ou un nombre limité de classes/images.

Le dataset est utile pour développer des applications de classification de fruits avec qualité, bénéfiques pour les agriculteurs, les industries agricoles, les grossistes, les vendeurs ambulants, les clients et les entreprises d'exportation de fruits


## Raw_A_B_S_T_R_A_C_T


of 1611 annotated images and 87 background images. This dataset can be used as a resource for researchers and developers working on digital systems for plant disease monitoring.


## Conclusion


Le dataset introduit comble une lacune de données pour la détection de petites pommes avant éclaircissage, un domaine jusqu'ici peu exploré Les évaluations menées sur dix architectures de détection d'objets valident l'efficacité et l'utilité du dataset proposé Le dataset constitue une ressource précieuse pour le développement de systèmes d'éclaircissage intelligents, avec des applications potentielles pour l'automatisation de l'industrie pomicole, l'amélioration de l'efficacité de l'éclaircissage et de la qualité des fruits


## Methodologie


Les auteurs ont conçu un dataset paper en trois étapes: collecte de 2517 images RGB de fruitlets Fuji dans un verger expérimental chinois, annotation manuelle via LabelImg selon les formats PASCAL VOC XML et YOLO TXT, puis contrôle qualité en trois phases combinant auto-validation, vérification de cohérence automatique et adjudication experte. La validation du dataset a ensuite été réalisée par des expériences de benchmarking sur dix architectures de détection d'objets selon les métriques standard COCO.


## Table


Tableau: Characteristics of the image dataset.


## Insight


primary_outcomes: Le résultat principal de ce travail est la constitution effective d'un dataset FruitNet comportant plus de 19 500 images traitées, structuré selon une arborescence hiérarchique qualité/espèce.
L'output central de l'étude est un corpus d'images finalisé et prêt à l'emploi, comptabilisant plus de 19 500 images traitées réparties entre les six espèces de fruits indiens retenues. L'organisation structurelle du dataset repose sur une architecture à deux niveaux hiérarchiques : un premier niveau correspondant aux trois catégories de qualité (bonne, mauvaise, mixte), et un second niveau, imbriqué dans chacune de ces catégories, comportant six sous-dossiers correspondant respectivement à chacun des six fruits étudiés. Cette organisation en arborescence facilite directement l'utilisation du dataset dans des pipelines standards de deep learning, notamment pour des tâches de classification supervisée multi-classes où le label de qualité et le label d'espèce peuvent être extraits directement de la structure des répertoires. Le nombre substantiel d'images disponibles (plus de 19 500) est présenté par les auteurs comme suffisant pour permettre l'entraînement, le test et la validation de modèles de classification, bien qu'aucune répartition détaillée par fruit ni par classe de qualité, ni aucun résultat de performance de modèle entraîné sur ce corpus, ne soit rapporté dans l'extraction disponible.
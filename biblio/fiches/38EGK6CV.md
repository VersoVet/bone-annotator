# Visual Genome: Connecting Language and Vision Using Crowdsourced Dense Image Annotations



## Resume


Visual Genome: Connecting Language and Vision Using Crowdsourced Dense Image Annotations

Crowdsourcing of Real-world Image Annotation via Visual Properties

Recent advances in data-centric artificial intelligence highlight inherent limitations in object recognition datasets. One of the primary issues stems from the semantic gap problem, which results in complex many-to-many mappings between visual data and linguistic descriptions. This bias adversely affects performance in computer vision tasks. This paper proposes an image annotation methodology that integrates knowledge representation, natural language processing, and computer vision techniques, aiming to reduce annotator subjectivity by applying visual property constraints. We introduce an interactive crowdsourcing framework that dynamically asks questions based on a predefined object category hierarchy and annotator feedback, guiding image annotation by visual properties. Experiments demonstrate the effectiveness of this methodology, and annotator feedback is discussed to optimize the crowdsourcing setup.

Wisdom for the Crowd: Discoursive Power in Annotation Instructions for Computer Vision

PDF - Visual Genome: Connecting Language and Vision Usin...

Despite progress in perceptual tasks such as image classification, computers still perform poorly on cognitive tasks such as image description and question answering. Cognition is core to tasks that involve not just recognizing, but reasoning about our visual world. However, models used to tackle the rich content in images for cognitive tasks are still being trained using the same datasets designed for perceptual tasks. To achieve success at cognitive tasks, models need to understand the interactions and relationships between objects in an image. When asked "What vehicle is the person riding?", computers will need to identify the objects in an image as well as the relationships riding(man, carriage) and pulling(horse, carriage) to answer correctly that "the person is riding a horse-drawn carriage." In this paper, we present the Visual Genome dataset to enable the modeling of such relationships. We collect dense annotations of objects, attributes, and relationships within each image to learn these models. Specifically, our dataset contains over 108K images where each image has an average of 35 objects, 26 attributes, and 21 pairwise relationships between objects. We canonicalize the objects, attributes, relationships, and noun phrases in region descriptions and questions answer pairs to Word-Net synsets. Together, these annotations represent the densest

3D Image Annotation using Deep Learning and View-based Image Features


## Insight


methodology: Le dataset Visual Genome repose sur une collecte crowdsourcée d'annotations denses portant sur 108 077 images, incluant descriptions de régions, objets, attributs, relations et paires question-réponse, avec canonicalisation des concepts vers des synsets WordNet.

méthodologie: Visual Genome intègre des annotations multi-niveaux, comprenant des descriptions régionales, des attributs, des relations et des paires question-réponse, issues d'une collecte collaborative par la foule.

comparaison avec d'autres ensembles de données: Contrairement à MS-COCO et VQA, Visual Genome offre une annotation plus riche, en couvrant des interactions entre objets, des descriptions régionales et des paires question-réponse détaillées.

methodology: Visual Genome constitue une base de connaissances formalisée pour la compréhension visuelle, associant descriptions de régions, objets, attributs, relations et questions-réponses à un ancrage linguistique via des synsets WordNet, sur un corpus de 108 077 images.


## Raw_Region_Descriptions


Visual Genome's main goal is to enable the study of cognitive computer vision tasks. The next step towards understanding images requires studying relationships between objects in scene graph representations of images. However, we observed that collecting scene graphs directly from an image leads to workers annotating easy, frequently-occurring relationships like wearing(man, shirt) instead of focusing on salient parts of the image. This is evident from previous datasets (Johnson et al. 2015;Lu et al. 2016) that contain a large number of such relationships. After experimentation, we observed that when asked to describe an image using natural language, crowd workers naturally start with the most salient part of the image and then move to describing other When a new image is added to the crowdsourcing pipeline with no annotations, it is sent to a worker who is asked to draw three bounding boxes and write three descriptions for the region enclosed by each box. Next, the image is sent to an


## Raw_Visual_Genome_Data_Set


We use the Visual Genome dataset (Krishna et al. 2017) as our source of annotated images. The Visual Genome consists of ∼108K images containing ∼1.5M human-annotated (Subject, Relationship, Object) instances with bounding boxes for Subject and Object (Fig. 2). We filter out all the instances containing explicit spatial prepositions, preserving instances with implicit spatial relationships. We keep only combinations for which we have word embeddings available for the whole triplet (S, R, O). After this filtering, ∼378K instances are preserved, yielding 2,183 unique implicit Relationships and 5,614 unique objects (i.e., Subjects and Objects). The left out instances of explicit language yield ∼852K instances, 36 unique explicit spatial prepositions and 6,749 unique objects.


## Synthese


L'introduction de cet article positionne le dataset Visual Genome comme une réponse aux limites des jeux de données existants (MS-COCO, VQA), qui permettent la détection d'objets et la génération de légendes globales mais échouent à capturer les relations entre objets et les attributs nécessaires à une compréhension cognitive des scènes visuelles. Les auteurs soutiennent que trois éléments manquent aux approches actuelles : l'ancrage des concepts visuels dans le langage, un ensemble plus complet de descriptions et de questions-réponses portant sur des régions multiples d'une même image, et une représentation formalisée des composantes d'une image. Visual Genome, construit à partir de 108 077 images issues de l'intersection de YFCC100M et MS-COCO, traite les relations et les attributs comme des citoyens de première classe de l'espace d'annotation, au même titre que les objets, via une collecte crowdsourcée d'annotations denses (descriptions de régions, objets, attributs, relations, questions-réponses) canonicalisées vers des synsets WordNet. Les données rapportées montrent un écart substantiel entre la performance humaine (96,6 % de précision globale) et les méthodes de référence automatiques fondées sur la fréquence des réponses, en particulier pour les questions nécessitant un raisonnement spatial ou de sens commun (de type « where » ou « why »), ce qui illustre concrètement la difficulté du passage d'une compréhension perceptive à une compréhension cognitive des images.

L'article souligne l'importance de passer d'une simple détection d'objets à une compréhension cognitive des scènes visuelles, en intégrant des relations et des attributs. Le Visual Genome Dataset est présenté comme une avancée majeure grâce à ses annotations détaillées, couvrant des descriptions régionales, des attributs, des relations et des paires question-réponse. Contrairement aux ensembles de données existants comme MS-COCO et VQA, Visual Genome met l'accent sur les interactions entre objets, permettant un meilleur contexte sémantique pour les tâches de compréhension visuelle.


## Methodologie


L'introduction de cet article positionne le dataset Visual Genome comme une réponse aux limites des jeux de données existants (MS-COCO, VQA), qui permettent la détection d'objets et la génération de légendes globales mais échouent à capturer les relations entre objets et les attributs nécessaires à une compréhension cognitive des scènes visuelles. Les auteurs soutiennent que trois éléments manquent aux approches actuelles : l'ancrage des concepts visuels dans le langage, un ensemble plus complet de descriptions et de questions-réponses portant sur des régions multiples d'une même image, et une représentation formalisée des composantes d'une image. Visual Genome, construit à partir de 108 077 images issues de l'intersection de YFCC100M et MS-COCO, traite les relations et les attributs comme des citoyens de première classe de l'espace d'annotation, au même titre que les objets, via une collecte crowdsourcée d'annotations denses (descriptions de régions, objets, attributs, relations, questions-réponses) canonicalisées vers des synsets WordNet. Les données rapportées montrent un écart substantiel entre la performance humaine (96,6 % de précision globale) et les méthodes de référence automatiques fondées sur la fréquence des réponses, en particulier pour les questions nécessitant un raisonnement spatial ou de sens commun (de type « where » ou « why »), ce qui illustre concrètement la difficulté du passage d'une compréhension perceptive à une compréhension cognitive des images.

L'article souligne l'importance de passer d'une simple détection d'objets à une compréhension cognitive des scènes visuelles, en intégrant des relations et des attributs. Le Visual Genome Dataset est présenté comme une avancée majeure grâce à ses annotations détaillées, couvrant des descriptions régionales, des attributs, des relations et des paires question-réponse. Contrairement aux ensembles de données existants comme MS-COCO et VQA, Visual Genome met l'accent sur les interactions entre objets, permettant un meilleur contexte sémantique pour les tâches de compréhension visuelle.


## Raw_Conclusion


In this study, we developed and validated an innovative image annotation methodology within a crowdsourcing framework, significantly enhancing annotation consistency and accuracy. Our approach, grounded in knowledge representation, natural language processing, and computer vision, focuses on hierarchical categorization and detailed visual property analysis, offering a novel solution to challenges in dataset quality and semantic interpretation. Finally, our dataset will encompass multi-level labels, and can be used in multiple downstream tasks across vision and language domains, including fine-grained and zero-shot image recognition, image captioning, and image generation. Future research directions include developing automated and adaptive systems, exploring cross-domain applications, and enhancing training protocols.

In this study, we developed and validated an innovative image annotation methodology within a crowdsourcing framework, significantly enhancing annotation consistency and accuracy. Our approach, grounded in knowledge representation, natural language processing, and computer vision, focuses on hierarchical categorization and detailed visual property analysis, offering a novel solution to challenges in dataset quality and semantic interpretation. Finally, our dataset will encompass multi-level labels, and can be used in multiple downstream tasks across vision and language domains, including fine-grained and zero-shot image recognition, image captioning, and image generation. Future research directions include developing automated and adaptive systems, exploring cross-domain applications, and enhancing training protocols.

Visual Genome provides a multi-layered understanding of pictures. It allows for a multi-perspective study of an image, from pixel-level information like objects, to relationships that require further inference, and to even deeper cognitive tasks like question answering. It is a comprehensive dataset for training and benchmarking the next generation of computer vision models. With Visual Genome, we expect these els to develop a broader understanding of our visual world, complementing computers' capacities to detect objects with abilities to describe those objects and explain their interactions and relationships. Visual Genome is a large formalized knowledge representation for visual understanding and a more complete set of descriptions and question answers that grounds visual concepts to language.


## Quote


The Visual Genome dataset is among the first to provide a detailed labeling of object interactions and attributes, grounding visual concepts to language.

Visual Genome provides a multi-layered understanding of pictures.


## Discussion


La conclusion de l'article positionne Visual Genome comme une ressource multi-niveaux permettant d'étudier une image selon plusieurs perspectives, depuis la détection d'objets au niveau pixel jusqu'à des tâches cognitives plus profondes comme la réponse à des questions, en passant par les relations nécessitant une inférence. Construit à partir d'une collecte crowdsourcée portant sur 108 077 images et canonicalisé vers des synsets WordNet, le jeu de données constitue une base de connaissances formalisée destinée à l'entraînement et à l'évaluation d'une nouvelle génération de modèles de vision par ordinateur. Les auteurs soulignent toutefois un écart substantiel entre la performance humaine (96,6 % de précision globale sur les questions-réponses) et celle des méthodes de référence automatiques fondées sur la fréquence des réponses, en particulier pour les questions impliquant un raisonnement spatial ou de sens commun (« where », « why »). Ils notent également que la distribution des réponses dans Visual Genome présente une longue traîne plus marquée que dans VQA, ce qui limite la couverture des approches reposant sur les réponses les plus fréquentes. L'objectif affiché est que ces modèles développent une compréhension plus large du monde visuel, articulant détection d'objets, description et explication des interactions entre eux.


## Raw_Datasets


Visual Genome aims to bridge the gap between all these datasets, collecting not just annotations for a large number of objects but also scene graphs, region descriptions, and question answer pairs for image regions. Unlike previous datasets, which were collected for a single task like image classification, the Visual Genome dataset was collected to be a general-purpose representation of the visual world, without bias toward a particular task. Our images contain an average of 35 objects, which is almost an order of magnitude more dense than any existing vision dataset. Similarly, we contain an average of 26 attributes and 21 relationships per image. We also have an order of magnitude more unique objects, attributes, and relationships than any other dataset. Finally, we have 1.7 million question answer pairs, also larger than any other dataset for visual question answering.


## Raw_Introduction


To address these issues, we propose a new methodology for dataset construction that combines the strengths of knowledge representation, natural language processing, and computer vision technologies within a crowdsourcing framework, aiming to significantly improve the quality of image datasets. The integration of multiple technologies is intended to create a more systematic and objective method of image annotation. Specifically, we utilize knowledge representation technology [31] to construct a hierarchy of object categories[5], which helps establish and define the relationships between different visual elements and their semantic labels. For each category within the hierarchy, we define visual features that can determine its parent categories and distinguish it from sibling categories, presented through structured natural language. This will assist anno-tators in better understanding and standardizing the annotation process.

To address these issues, we propose a new methodology for dataset construction that combines the strengths of knowledge representation, natural language processing, and computer vision technologies within a crowdsourcing framework, aiming to significantly improve the quality of image datasets. The integration of multiple technologies is intended to create a more systematic and objective method of image annotation. Specifically, we utilize knowledge representation technology [31] to construct a hierarchy of object categories[5], which helps establish and define the relationships between different visual elements and their semantic labels. For each category within the hierarchy, we define visual features that can determine its parent categories and distinguish it from sibling categories, presented through structured natural language. This will assist anno-tators in better understanding and standardizing the annotation process.


## Raw_Crowdsourcing_Annotation_Process


Building upon the image dataset annotation methodology introduced in Section 2, this section details its implementation within a crowdsourcing framework. Our method utilizes hierarchical classification [35] and detailed analysis of visual properties of objects [10], engaging annotators in answering a series of questions related to the visual properties, i.e., visual genera and visual differentia. These questions are linked to a predefined object hierarchy encompassing all inheriting superordinate categories of the objects to be annotated.

Building upon the image dataset annotation methodology introduced in Section 2, this section details its implementation within a crowdsourcing framework. Our method utilizes hierarchical classification [35] and detailed analysis of visual properties of objects [10], engaging annotators in answering a series of questions related to the visual properties, i.e., visual genera and visual differentia. These questions are linked to a predefined object hierarchy encompassing all inheriting superordinate categories of the objects to be annotated.


## Raw_Full_Text


visual models. The ex-
perimental results have been examined using the classiﬁcation accuracy
and are very promising showing the ability of the visual models to clas-
sify the images into the corresponding classes with the highest average
classiﬁcation accuracy of 74.38% in the purpose of SMO data classiﬁer.
Keywords: Crowdsourcing Annotation, Keyword Modelling, Image
Classiﬁcation.
1
Introduction
Image tagging helps search engines to better retrieve desired images in response
to text queries. Automatic image annotation has concentrated on the diﬃculty
of relating high-level human interpretations with low-level visual features. The
interpretation inconsistency between image descriptors and high-level semantics
is known as the semantic gap [1] or the perceptual gap [2]. This is due to the fact
that the visual image features extracted from an image cannot be automatically
translated reliably into high-level semantics [3]. A manually annotated set of
multimedia data is used to train a sy


## Conclusion


Visual Genome provides a multi-layered understanding of pictures, allowing multi-perspective study of an image from pixel-level information like objects, to relationships requiring further inference, to deeper cognitive tasks like question answering. It is a comprehensive dataset for training and benchmarking the next generation of computer vision models. The authors expect that models trained with Visual Genome will develop a broader understanding of the visual world, complementing the ability to detect objects with the ability to describe those objects and explain their interactions and relationships. Visual Genome is a large formalized knowledge representation for visual understanding and a more complete set of descriptions and question answers that grounds visual concepts to language.

Visual Genome provides a multi-layered understanding of pictures, allowing for a multi-perspective study of an image, from pixel-level information like objects, to relationships that require further inference, and to even deeper cognitive tasks like question answering. It is a comprehensive dataset for training and benchmarking the next generation of computer vision models. Visual Genome is a large formalized knowledge representation for visual understanding and a more complete set of descriptions and question answers that grounds visual concepts to language. With Visual Genome, these models are expected to develop a broader understanding of our visual world, complementing computers' capacities to detect objects with abilities to describe those objects and explain their interactions and relationships.


## Raw_Image_Selection


The Visual Genome dataset consists of all 108,077 creative commons images from the intersection of MS-COCO's (Lin et al. 2014) 328, 000 images and YFCC100M's (Thomee et al. 2016) 100 million images. This allows Visual Genome annotations to be utilized together with the YFCC tags and MS-COCO's segmentations and full image captions. These images are real-world, non-iconic images that were uploaded onto Flickr by users. The images range from as small as 72 pixels wide to as large as 1280 pixels wide, with an average width of 500 pixels. We collected the WordNet synsets into which our 108,077 images can be categorized using the same method as ImageNet (Deng et al. 2009). Visual Genome images can be categorized into 972 ImageNet synsets. Note that objects, attributes and relationships are categorized separately into more than 18K WordNet synsets (Sect. 5.8).
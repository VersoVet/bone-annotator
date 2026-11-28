# A survey of image labelling for computer vision applications



## Resume


PDF - A survey of image labelling for computer vision ap...

Supervised machine learning methods for image analysis require large amounts of labelled training data to solve computer vision problems. The recent rise of deep learning algorithms for recognising image content has led to the emergence of many ad-hoc labelling tools. With this survey, we capture and systematise the commonalities as well as the distinctions between existing image labelling software. We perform a structured literature review to compile the underlying concepts and features of image labelling software such as annotation expressiveness and degree of automation. We structure the manual labelling task by its organisation of work, user interface design options, and user support techniques to derive a systematisation schema for this survey. Applying it to available software and the body of literature, enabled us to uncover several application archetypes and key domains such as image retrieval or instance identification in healthcare or television.

A survey of image labelling for computer vision applications

PDF - LabelMe: Online Image Annotation and Applications...

Central to the development of computer vision systems is the collection and use of annotated images spanning our visual world. Annotations may include information about the identity, spatial extent, and viewpoint of the objects present in a depicted scene. Such a database is useful for the training and evaluation of computer vision systems. Motivated by the availability of images on the Internet, we introduced a webbased annotation tool that allows online users to label objects and their spatial extent in images. To date, we have collected over 400 000 annotations that span a variety of different scene and object classes. In this paper, we show the contents of the database, its growth over time, and statistics of its usage. In addition, we explore and survey applications of the database in the areas of computer vision and computer graphics. Particularly, we show how to extract the real-world 3-D coordinates of images in a variety of scenes using only the user-provided object annotations. The output 3-D information is comparable to the quality produced by a laser range scanner. We also characterize the space of the images in the database by analyzing 1) statistics of the co-occurrence of large objects in the images and 2) the spatial layout of the labeled images.

Deep Active Learning for Computer Vision Tasks: Methodologies, Applications, and Challenges

Active learning is a label-efficient machine learning method that actively selects the most valuable unlabeled samples to annotate. Active learning focuses on achieving the best possible performance while using as few, high-quality sample annotations as possible. Recently, active learning achieved promotion combined with deep learning-based methods, which are named deep active learning methods in this paper. Deep active learning plays a crucial role in computer vision tasks, especially in label-insensitive scenarios, such as hard-to-label tasks (medical images analysis) and time-consuming tasks (autonomous driving). However, deep active learning still has some challenges, such as unstable performance and dirty data, which are future research trends. Compared with other reviews on deep active learning, our work introduced the deep active learning from computer vision-related methodologies and corresponding applications. The expected audience of this vision-friendly survey are researchers who are working in computer vision but willing to utilize deep active learning methods to solve vision problems. Specifically, this review systematically focuses on the details of methods, applications, and challenges in vision tasks, and we also introduce the classic theories, strategies, and scenarios of active learning in brief.

Machine learning for aerial image labeling

Efficient annotation of image data sets for computer vision applications

Tools, techniques, datasets and application areas for object detection in an image: a review

Labeling instructions matter in biomedical image analysis

LabelMe: Online Image Annotation and Applications

Njobvu-AI: An open-source tool for collaborative image labeling and implementation of computer vision models

Practitioners interested in using computer vision models lack user-friendly and open-source software that combines features to label training data, allow multiple users, train new algorithms, review output, and implement new models. Labeling training data, such as images, is a key step to developing accurate object detection algorithms using computer vision. This step is often not compatible with many cloud-based services for marking or labeling image and video data due to limited internet bandwidth in many regions of the world. Desktop tools are useful for groups working in remote locations, but users often do not have the capability to combine projects developed locally by multiple collaborators. Furthermore, many tools offer features for labeling data or using pre-trained models for classification, but few allow researchers to combine these steps to create and apply custom models. Free, open-source, and user-friendly software that offers a full suite of features (e.g., ability to wo

Image Analysis and Computer Vision Applications in Animal Sciences: An Overview


## Table


Tableau: Comparison of selected image labelling software.


## Raw_Human_Feedback_In_Inductive_Logic_Learning


The overview of our image labeling approach.

The overview of our image labeling approach.


## Raw_Domain_Context


The image labeling domain is integral to computer vision applications, enabling supervised machine learning models to recognize and interpret visual data by mapping spatial information in images with semantic labels. This process provides essential training data for computer vision systems used in areas like autonomous driving [8], healthcare diagnostics [6], and even micropalaeontology [11]. While traditional labeling methods are accurate, they are highly labor-intensive, requiring considerable human expertise and time [9]. Current efforts focus on developing interactive labeling tools that support both manual and semi-automated labeling, with enhancements in user interfaces, collaborative features, and gamification elements. Despite advancements, labeling remains a challenging and resource-intensive task, prompting continued research into efficient, scalable methods that can provide high-quality, large-scale annotations [23]. LabelMe [22] is an iconic example. It is a platform where

The image labeling domain is integral to computer vision applications, enabling supervised machine learning models to recognize and interpret visual data by mapping spatial information in images with semantic labels. This process provides essential training data for computer vision systems used in areas like autonomous driving [8], healthcare diagnostics [6], and even micropalaeontology [11]. While traditional labeling methods are accurate, they are highly labor-intensive, requiring considerable human expertise and time [9]. Current efforts focus on developing interactive labeling tools that support both manual and semi-automated labeling, with enhancements in user interfaces, collaborative features, and gamification elements. Despite advancements, labeling remains a challenging and resource-intensive task, prompting continued research into efficient, scalable methods that can provide high-quality, large-scale annotations [23]. LabelMe [22] is an iconic example. It is a platform where


## Raw_Conclusion


To this end, our article systematises the field of image labelling and available ILS for CV applications to provide an understanding of the underlying concepts and features of image labelling and its implementation in software. We detailed annotation expressiveness, degree of automation, organisation of manual labelling, types of user interfaces, image labelling support techniques, as well as gamification. We provide a real-world benefit for research and business by providing a systematisation and overview of current ILS as well as guidance for ILS selection. Likewise, system vendors and developers can use the overview to add new functionalities to their tools and applications or be inspired for further improvements. Furthermore, using this schema, we discuss five dominant use archetypes (complex scene understanding, diagnosis and classification, image retrieval, instance identification, and statistics generation) as well as present the key application areas of autonomous driving, heal


## Raw_Survey_Statistics


Much labelling software was developed for specific applications or at least to be used in selected domains only. The most frequent domain is healthcare (24 publications), which may be due to the inclusion of the PubMed database. Here, the automated analysis of images is a trending topic in the area of computer-aided diagnosis (CADx). Additional application areas are the analysis of television data (7) and the annotation of street scenes for autonomous driving (7). Also, the evaluation of surveillance videos or the mapping of aerial images is covered in multiple publications.

During the analysis, we assigned keywords to the corpus. For the distribution see Figure 2. Most of the publications cover only image labelling (58). However, some also support the labelling of video data (24), while others only focus on a specific aspect or method related to labelling (38). There is a large variability of features in image labelling. While 26 publications support semi-automated labelling, more and more features concerned with semantics (16) or user interaction (10) were developed in recent years. Also, the Internet and social media influenced labelling software by enabling collaboration and crowdsourcing or crawling (relational) meta data from online sources. Today, the implementation of privacy-preserving methods or modules for the explanation of machine annotations is still a minor field. We expect more research on these topics in the future.


## Raw_The_Space_Of_Labelme_Images


A number of recent papers have used large data sets of images in conjunction with nonparametric methods for computer vision [9], [34]- [36], [70] and graphics applications [20], [58], [61]. The main observation is that when large amounts of images are available, image indexing techniques can be used to retrieve images with similar object arrangements as the query image. This observation suggests a nonparametric approach for scene understanding. With a large enough database, we can find some images in the database that are close to a query image, such as similar scenes with similar objects arranged in similar spatial configurations. If the images in the retrieval set are partially labeled, then we can transfer the knowledge of the labeling to the query image.


## Raw_Introduction


tus Hill Research Institute [81]. For a review and discussion of current data sets we refer to [41]. The goal of LabelMe is to provide a large variety of images with many annotated objects. Available data sets in computer vision have focused on getting annotated data for a set of predefined object categories [5], [11] or in collecting images of one or few prominent objects [14], [18].


## Raw_Need_For_Image_Labelling_And_Image_Labelling_Software


Thus, the basic idea of image labelling is the construction of a mapping of visual features with semantic and spatial labels to provide a good description of the image content. Existing literature uses label and annotation interchangeably to describe the outcome of this process. In the following, we speak of ILS, while image annotation software is used synonymously in CV.


## Raw_Full_Text


d data.
Additionally, a semi-supervised phase can complete the training with both labeled and
unlabeled target data.
While there is a large literature in MSL, research in FSL and, even more, in FAL, have
been much more sparsely addressed. Yet, they represent the most common settings
in industry because of the cost of data annotation, and sometimes even its collection.
This discrepancy between research and industry interests motivated the work presented
in this thesis.
1.2.3
Issues addressed
Throughout this thesis, we are interested in applications to Computer Vision prob-
lems, with a focus on Image Classification and Object Detection tasks. As detailed
7


## Synthese


Cet article propose la première revue systématique du champ des logiciels d'étiquetage d'images (Image Labelling Software, ILS), un maillon jugé critique mais jusqu'ici peu étudié du développement de systèmes de vision par ordinateur (CV) fondés sur l'apprentissage supervisé. Les auteurs partent du constat que la qualité des modèles de machine learning dépend directement de la disponibilité de grands volumes d'images annotées par des humains, un processus estimé représenter plus de 80 % de la durée totale des projets de données et dont le marché devrait passer de 500 millions à 1,2 milliard de dollars entre 2018 et 2023. Face à l'absence d'investigation structurée de l'état de l'art des ILS, les auteurs construisent un schéma de systématisation des concepts et fonctionnalités existants, puis comparent sept implémentations open source pour en dégager des archétypes d'application et de domaine. L'article structure ensuite son analyse autour de cinq dimensions : l'expressivité de l'annotation, le degré d'automatisation, l'organisation du travail manuel, la conception des interfaces utilisateur et les techniques de support à l'étiqueteur. La discussion et la conclusion de cette revue de littérature structurée soulignent que, malgré les avancées technologiques en IA et en apprentissage automatique, l'entraînement supervisé des systèmes de vision par ordinateur (CV) dépend toujours de larges corpus d'exemples annotés, ce qui confère un rôle central aux systèmes d'étiquetage d'images (ILS) comme interface entre l'expertise humaine et la base d'apprentissage des machines. Les auteurs proposent un schéma de systématisation du domaine articulé autour de cinq dimensions — expressivité de l'annotation, degré d'automatisation, organisation du travail manuel, types d'interfaces utilisateur, techniques de support à l'étiquetage et gamification — appliqué à sept implémentations open source d'ILS. Cette systématisation permet de dégager cinq archétypes d'usage dominants (compréhension de scène complexe, diagnostic et classification, recherche d'images, identification d'instances et génération de statistiques) ainsi que des domaines d'application clés tels que la conduite autonome, la santé, la cartographie et la surveillance, la recherche et la télévision. Les auteurs reconnaissent la nature qualitative et sommative de leur étude et appellent à des travaux futurs portant sur une évaluation quantitative standardisée des ILS, sur l'intelligence hybride en santé, ainsi que sur l'essor de l'apprentissage actif ou par renforcement pour réduire l'effort d'étiquetage manuel.

Cet article propose la première revue systématique du champ des logiciels d'étiquetage d'images (Image Labelling Software, ILS), un maillon jugé critique mais jusqu'ici peu étudié du développement de systèmes de vision par ordinateur (CV) fondés sur l'apprentissage supervisé. Les auteurs partent du constat que la qualité des modèles de machine learning dépend directement de la disponibilité de grands volumes d'images annotées par des humains, un processus estimé représenter plus de 80 % de la durée totale des projets de données et dont le marché devrait passer de 500 millions à 1,2 milliard de dollars entre 2018 et 2023. Face à l'absence d'investigation structurée de l'état de l'art des ILS, les auteurs construisent un schéma de systématisation des concepts et fonctionnalités existants, puis comparent sept implémentations open source pour en dégager des archétypes d'application et de domaine. L'article structure ensuite son analyse autour de cinq dimensions : l'expressivité de l'annotation, le degré d'automatisation, l'organisation du travail manuel, la conception des interfaces utilisateur et les techniques de support à l'étiqueteur.


## Methodologie


Cet article propose la première revue systématique du champ des logiciels d'étiquetage d'images (Image Labelling Software, ILS), un maillon jugé critique mais jusqu'ici peu étudié du développement de systèmes de vision par ordinateur (CV) fondés sur l'apprentissage supervisé. Les auteurs partent du constat que la qualité des modèles de machine learning dépend directement de la disponibilité de grands volumes d'images annotées par des humains, un processus estimé représenter plus de 80 % de la durée totale des projets de données et dont le marché devrait passer de 500 millions à 1,2 milliard de dollars entre 2018 et 2023. Face à l'absence d'investigation structurée de l'état de l'art des ILS, les auteurs construisent un schéma de systématisation des concepts et fonctionnalités existants, puis comparent sept implémentations open source pour en dégager des archétypes d'application et de domaine. L'article structure ensuite son analyse autour de cinq dimensions : l'expressivité de l'annotation, le degré d'automatisation, l'organisation du travail manuel, la conception des interfaces utilisateur et les techniques de support à l'étiqueteur.


## Raw_Systematisation_And_Guidance_For_Image_Labelling_Software_Selection


In the following, we map the identified image labelling features and concepts to a schema to structure a survey of current ILS. To keep the systematisation concise and clear, we did not include some marginal concepts found in specific ILS only. Table 3 summarises the schema.


## Raw_Survey_Procedure


We summarised the results of the literature search by qualitative and quantitative means to identify concepts and features of image labelling. We mapped the results to the identified applications and domains for image labelling, showing which concepts and features are suitable in which context. In addition, we compared a selection of ILS in a concept matrix as proposed by Webster and Watson (2002).


## Raw_Image_Labeling_Platform


LabelMe [22] is a web-based tool and database designed for image annotation, primarily used to build a large collection of images with labeled objects for computer vision research. It allows users to annotate images by drawing polygonal boundaries around objects, supporting detailed labeling with minimal supervision. LabelMe is a traditional tool for labeling images, and this research will focus on sketch-based labeling and provide feedback to users.

LabelMe [22] is a web-based tool and database designed for image annotation, primarily used to build a large collection of images with labeled objects for computer vision research. It allows users to annotate images by drawing polygonal boundaries around objects, supporting detailed labeling with minimal supervision. LabelMe is a traditional tool for labeling images, and this research will focus on sketch-based labeling and provide feedback to users.
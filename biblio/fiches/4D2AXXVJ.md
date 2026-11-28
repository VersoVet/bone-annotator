# Modelling Crowdsourcing Originated Keywords within the Athletics Domain



## Quote


Modelling Crowdsourcing Originated Keywords within the Athletics Domain

This study explores the modeling of crowdsourced keywords in the specific domain of athletics.

Our Playsourcing framework depicted in Fig. 1 is based on the idea to augment previously learned models from only a few expert annotations with crowdsourcing labels [1].

Our Playsourcing framework depicted in Fig. 1 is based on the idea to augment previously learned models from only a few expert annotations with crowdsourcing labels

The study suggests that traditional computer vision methods remain relevant for modeling keywords from crowdsourcing.


## Raw_Full_Text


Modelling Crowdsourcing Originated Keywords
411
Fig. 6. Accuracy of the correctly classiﬁed instances using the LMT data classiﬁer
Table 1. Average classiﬁcation accuracy values (%) for the diﬀerent classiﬁers
Classiﬁer
HOG SIFT MPEG-7 Overall
SMO
72.5
69.38
81.25
74.38
LibSVM
73.13 68.13
71.25
70.83
Random Forest
70.0
69.38
73.13
70.83
LMT
71.88 61.25
72.5
68.54
4
Conclusions and Future Work
We present an experimental evaluation of modelling crowdsourcing originated key-
words within the athletics domain. Speciﬁcally, 8 diﬀerent keywords were modeled
using various low-level features and data classiﬁers. According to our experimen-
tal results, nearly all created models can classify the images into the 8 classes with
medium to high classiﬁcation accuracy. Although there is a signiﬁcant variation
on the eﬃciency of the various classiﬁers with the SMO having the highest perfor-
mance, a great improvement can achieved when the MPEG-7 features are used.
Our future perspectives involve the

Modelling Crowdsourcing Originated Keywords
within the Athletics Domain
Zenonas Theodosiou and Nicolas Tsapatsoulis
Dept. of Communication and Internet Studies,
Cyprus University of Technology,
31 Archbishop Kyprianos Str., CY-3036, Limassol
{zenonas.theodosiou,nicolas.tsapatsoulis}@cut.ac.cy
Abstract. Image classiﬁcation arises as an important phase in the over-
all process of automatic image annotation and image retrieval. Usually, a
set of manually annotated images is used to train supervised systems and
classify images into classes. The act of crowdsourcing has largely focused
on investigating strategies for reducing the time, cost and eﬀort required
for the creation of the annotated data. In this paper we experiment with
the eﬃciency of various classiﬁers in building visual models for keywords
through crowdsourcing with the aid of Weka tool and a variety of low-
level features. A total number of 500 manually annotated images related
to athletics domain are used to build and test 8

elated
to the athletics domain created during the FP6 Boemie project [11] and deal
with the experimental evaluation of the eﬃciency of various low-level features
and data classiﬁers in modelling crowdsourcing originated keywords. A set of
images was annotated by 15 users using a predeﬁned set of keywords. Images
sharing a common keyword are grouped together and used to create the visual
model which corresponds to this keyword. Eight diﬀerent keyword models are
created using low-level features and tested with the aid of well known data
classiﬁers. We have used publicly available tools for the computation of the low
level features [12], [13] and the model creation (the Weka tool [14]) and classiﬁed
the images into 8 keyword classes.
This paper is organized as follows: Section 2 gives a detailed description of the
method we have followed to create the dataset and build the visual models while
Section 3 presents and discusses the experimental results. Finally, conclusions
are drawn and fur

, Li, M., Ma, W.Y., Zhang, H.J.: A probabilistic semantic
model for image annotation and multi-modal image retrieval. Multimedia Sys-
tems 12(1), 27–33 (2006)
6. Volker, T., Thom, A., Tahaghoghi, S.M.M.: Modelling human judgment of digital
imagery for multimedia retrieval. IEEE Transactions on Multimedia 9(5), 967–974
(2007)
7. Howe, J.: Crowdsourcing: Why the Power of the Crowd Is Driving the Future of
Business. Crown Publishing Group (2008)
8. Kazai, G., Kamps, J., Koolen, M., Milic-Frayling, N.: Crowdsourcing for book
search evaluation: Impact of quality on comparative system ranking. In: Proc. of the
34th Annual International ACM SIGIR Conference on Research and Development
in Information Retrieval. ACM Press, New York NY (2011)
9. Amazon Mechanical Turk - Artiﬁcial Artiﬁcial Intelligence, http://www.mturk.com
10. Eickhoﬀ, C., de Vries, A.P.: How Crowdsourcable is Your Task? In: Proc. of the
Workshop on Crowdsourcing for Search and Data Mining, Hong Kong, China
(2011)
11. BOEMIE -

ther work hints are given in Section 4.
2
Method Overview
This section presents the method we have followed to model the crowdsourced
keywords. It consists of 3 main steps: the dataset creation, the feature extraction,
and the keyword modelling. The overall procedure is illustrated in Fig. 1.
2.1
Dataset Creation
The crowdsourcing annotation was based on a randomly selected set of 500
images taken from a large dataset created during the BOEMIE project [11].
The dataset was manually annotated by 15 users using the MuLVAT annotation
tool [15] with the aid of a structured xml dictionary consists of 33 diﬀerent
keywords. For our experiments we have selected 8 representative keywords and
for each keyword, 50 images that were annotated from more than 5 annotators
with this keyword were grouped together to create a set of 8 diﬀerent groups of
images (Fig. 2).

Modelling Crowdsourcing Originated Keywords
405
On the other hand, manual image tagging annotation is an extremely diﬃcult
and elaborate task and cannot always be considered as correct due to visual infor-
mation that always lets the possibility for more individual interpretation and am-
biguity [6]. Crowdsourcing [7] has magnetized the interest of several researchers,
since it is a very attractive solution to the problem of cheaply and quickly ac-
quiring annotations and has a potential to improve evaluation of information
retrieval systems by scaling up relevance assessments and creating test collec-
tions with more complete judgments [8]. Amazon Mechanical Turk [9] opened a
new way of satisfying the need for large collections of human-annotated data as
presented in the recent past [10] by extending the interactivity of crowdsourcing
tasks using more comprehensive user interfaces and micro-payment mechanisms.
In this paper we get the advantage of the availability of a large dataset r

Modelling Crowdsourcing Originated Keywords
413
17. Platt, J.: Fast Training of Support Vector Machines using Sequential Minimal
Optimization. In: Schoelkopf, B., Burges, C., Smola, A. (eds.) Advances in Kernel
Methods-Support Vector Learning. MIT Press (1998)
18. Fan, R.-E., Chen, P.-H., Lin, C.-J.: Working set selection using the second order
information for training SVM. Journal of Machine Learning Research 6, 1889–1918
(2005)
19. Breiman, L.: Random Forests. Machine Learning 45(1), 5–32 (2001)
20. Landwehr, N., Hall, M., Frank, E.: Logistic Model Trees. Machine Learning 59(1),
161–205 (2005)


## Resume


Modelling Crowdsourcing Originated Keywords within the Athletics Domain

Image classification arises as an important phase in the overall process of automatic image annotation and image retrieval. Usually, a set of manually annotated images is used to train supervised systems and classify images into classes. The act of crowdsourcing has largely focused on investigating strategies for reducing the time, cost and effort required for the creation of the annotated data. In this paper we experiment with the efficiency of various classifiers in building visual models for keywords through crowdsourcing with the aid of Weka tool and a variety of low-level features. A total number of 500 manually annotated images related to athletics domain are used to build and test 8 visual models. The experimental results have been examined using the classification accuracy and are very promising showing the ability of the visual models to classify the images into the corresponding classes with the highest average classification accuracy of 74.38% in the purpose of SMO data clas

Template-Based Structured Reporting

Crowdsourcing of Real-world Image Annotation via Visual Properties

Recent advances in data-centric artificial intelligence highlight inherent limitations in object recognition datasets. One of the primary issues stems from the semantic gap problem, which results in complex many-to-many mappings between visual data and linguistic descriptions. This bias adversely affects performance in computer vision tasks. This paper proposes an image annotation methodology that integrates knowledge representation, natural language processing, and computer vision techniques, aiming to reduce annotator subjectivity by applying visual property constraints. We introduce an interactive crowdsourcing framework that dynamically asks questions based on a predefined object category hierarchy and annotator feedback, guiding image annotation by visual properties. Experiments demonstrate the effectiveness of this methodology, and annotator feedback is discussed to optimize the crowdsourcing setup.


## Insight


novelty: L'article présente une approche originale de modélisation de mots-clés issus du crowdsourcing appliquée au domaine de l'athlétisme.
L'originalité de cette étude réside dans son application spécifique au domaine de l'athlétisme, où les mots-clés sont extraits via le crowdsourcing. Contrairement à de nombreuses études qui se concentrent sur des domaines généraux ou des jeux de données standardisés, cette recherche explore un contexte particulier avec des classes bien définies et des caractéristiques visuelles spécifiques. Cela permet d'évaluer l'adaptabilité des méthodes de vision par ordinateur à des domaines spécialisés. Cependant, l'article ne fournit pas de comparaison directe avec des méthodes récentes basées sur l'apprentissage profond, ce qui limite la portée comparative de l'approche.

novelty: L'originalité de l'étude réside dans l'application de la modélisation visuelle à des mots-clés issus spécifiquement du crowdsourcing, dans le domaine peu exploré de l'athlétisme.
Cette recherche se distingue par son ancrage dans un contexte de crowdsourcing pour l'annotation d'images, plutôt que dans une annotation experte traditionnelle, ce qui pose la question spécifique de la robustesse des modèles visuels construits à partir de mots-clés potentiellement plus hétérogènes ou moins précis qu'une annotation professionnelle. L'application au domaine spécifique de l'athlétisme, avec des classes fines distinguant des gestes techniques proches (par exemple Long Jump versus Triple Jump, ou Discus versus Hammer), constitue également un terrain d'évaluation exigeant pour les descripteurs visuels testés. Cette combinaison originale — crowdsourcing et domaine sportif spécialisé — permet de tester la généralisabilité des approches classiques de vision par ordinateur (HOG, MPEG-7, SIFT) à un contexte d'annotation moins contrôlé que celui des benchmarks académiques traditionnels.

population: L'échantillon comprend 500 images annotées manuellement par 15 utilisateurs, issues du projet FP6 Boemie, réparties en 8 classes sémantiques liées à l'athlétisme.
La population d'étude est constituée de N=500 images liées au domaine de l'athlétisme, extraites d'un jeu de données de plus grande envergure créé dans le cadre du projet européen FP6 Boemie. Ces images ont fait l'objet d'une annotation manuelle par 15 utilisateurs distincts, à l'aide d'un ensemble prédéfini de mots-clés, dans une démarche typique de crowdsourcing appliqué à l'annotation d'images. Les images ainsi annotées ont ensuite été regroupées par mot-clé commun afin de former huit classes sémantiques cohérentes correspondant à des disciplines et gestes techniques de l'athlétisme : Discus, Hammer, High Jump, Hurdles, Javelin, Long Jump, Running et Triple Jump. Cette taille d'échantillon relativement modeste (500 images pour 8 classes, soit une moyenne théorique de 62,5 images par classe) constitue une limite potentielle pour la robustesse statistique des modèles entraînés, notamment pour les classifieurs les plus complexes.


## Conclusion


L'étude présente une évaluation expérimentale de la modélisation de mots-clés issus du crowdsourcing dans le domaine de l'athlétisme, en utilisant 8 mots-clés modélisés avec diverses caractéristiques de bas niveau et classifieurs. Bien qu'il existe une variation significative de l'efficacité des différents classifieurs, SMO ayant la performance la plus élevée, une amélioration importante peut être obtenue lorsque les caractéristiques MPEG-7 sont utilisées. Les perspectives futures incluent l'évaluation de la méthode proposée sur des jeux de données plus grands et différents, ainsi que l'expérimentation d'algorithmes d'apprentissage supplémentaires et d'autres schémas de classification. L'efficacité d'autres caractéristiques de bas niveau dans la création de modèles visuels sera également investiguée dans de futurs travaux.


## Synthese


L'objectif de cette étude était d'expérimenter l'efficacité de divers classifieurs et caractéristiques de bas niveau pour construire des modèles visuels précis à partir de mots-clés issus du crowdsourcing dans le domaine spécifique de l'athlétisme. Ce travail s'inscrit dans le contexte scientifique plus large de la vision par ordinateur appliquée à des annotations non-expertes, où la question centrale est de déterminer si des mots-clés générés par une communauté d'annotateurs non spécialisés peuvent servir de base fiable à l'entraînement de modèles de classification d'images. Les auteurs cherchaient spécifiquement à évaluer la capacité des modèles construits à classifier correctement des images dans huit classes sémantiques distinctes correspondant à des disciplines et gestes de l'athlétisme. L'hypothèse implicite testée était que certaines combinaisons de classifieurs et de descripteurs visuels seraient significativement plus performantes que d'autres pour ce type de tâche.

L'objectif principal de cette étude est d'évaluer l'efficacité de différents classifieurs et caractéristiques bas-niveau dans la modélisation de mots-clés issus du crowdsourcing dans le domaine de l'athlétisme. Les auteurs cherchent à identifier les combinaisons de classifieurs et de caractéristiques les plus performantes pour la classification d'images selon huit classes de mots-clés. Cette recherche s'inscrit dans le contexte plus large de l'automatisation de l'annotation d'images via le crowdsourcing, où la précision et la fiabilité des modèles sont des critères clés. Les hypothèses testées incluent l'idée que certains classifieurs, comme SMO, et certaines caractéristiques, comme MPEG-7, pourraient offrir de meilleures performances que d'autres.

Cet article explore l'efficacité de différents classifieurs et caractéristiques bas-niveau dans la modélisation de mots-clés issus du crowdsourcing dans le domaine de l'athlétisme. L'objectif principal est d'évaluer l'efficacité de quatre classifieurs (SMO, LibSVM, Random Forest, LMT) et trois types de caractéristiques visuelles (HOG, SIFT, MPEG-7) pour la classification d'images d'athlétisme selon huit classes de mots-clés : Discus, Hammer, High Jump, Hurdles, Javelin, Long Jump, Running, et Triple Jump. L'ensemble de données comprend 500 images manuellement annotées, avec 50 images par classe. Les modèles ont été entraînés sur 80 % des données et testés sur 20 %. Les résultats montrent que le classifieur SMO atteint une précision moyenne de 74,38 %, la plus élevée parmi tous les modèles testés. Les caractéristiques MPEG-7 se distinguent également, avec une précision moyenne oscillant entre 71,25 % et 81,25 %. Les classes correspondant à des objets ou mouvements à formes bien définies, comme Discus et Hurdles, atteignent une précision de 95 %. En revanche, les classes plus complexes ou ambiguës présentent des performances plus faibles. Les auteurs concluent que SMO et MPEG-7 sont les méthodes les plus performantes pour modéliser des mots-clés issus du crowdsourcing, tout en soulignant que l'utilisation de jeux de données plus vastes et d'autres algorithmes pourrait améliorer davantage les résultats. Les limites de l'étude incluent la taille modeste de l'ensemble de données et l'absence de validation croisée plus robuste.


## Discussion


Les résultats obtenus suggèrent que les méthodes classiques de vision par ordinateur, comme les classifieurs SMO et les caractéristiques MPEG-7, restent pertinentes pour la modélisation de mots-clés issus du crowdsourcing dans le domaine de l'athlétisme. Cela est particulièrement vrai pour les classes associées à des objets ou mouvements à formes bien définies, comme Discus et Hurdles. Cependant, les auteurs soulignent que l'utilisation de jeux de données plus vastes et de méthodes d'apprentissage plus avancées pourrait améliorer davantage les performances. Les résultats sont globalement cohérents avec la littérature existante sur l'efficacité des méthodes classiques dans des contextes spécialisés. Les limites de l'étude incluent la taille modeste de l'ensemble de données et l'absence de validation croisée. En outre, l'article ne compare pas les méthodes testées avec des modèles d'apprentissage profond, ce qui réduit la portée comparative de l'approche.

Les auteurs interprètent leurs résultats comme démontrant la faisabilité globale de la construction de modèles visuels fiables à partir de mots-clés issus du crowdsourcing, avec toutefois une hétérogénéité notable de performance selon le choix du classifieur et du descripteur visuel utilisés. La supériorité de SMO combiné à MPEG-7 constitue le résultat le plus saillant, suggérant que ce couple pourrait servir de référence pour des applications similaires de classification d'images sportives. L'étude ne compare pas explicitement ses résultats à d'autres travaux antérieurs sur le crowdsourcing ou la classification d'images dans le texte fourni, ce qui limite la contextualisation des performances obtenues par rapport à l'état de l'art. Sur le plan pratique, ces résultats pourraient orienter le choix des outils pour des systèmes d'indexation ou de recherche d'images sportives basés sur des annotations collaboratives. Les limites principales résident dans la taille restreinte de l'échantillon (500 images, 8 classes) et l'absence de tests statistiques inférentiels formels pour établir la significativité des différences de performance observées entre classifieurs et descripteurs. Les auteurs appellent explicitement à des validations complémentaires sur des jeux de données plus vastes et diversifiés, ainsi qu'à l'exploration d'algorithmes d'apprentissage et de descripteurs visuels supplémentaires.


## Raw_Methods


Our Playsourcing framework depicted in Fig. 1 is based on the idea to augment previously learned models from only a few expert annotations with crowdsourcing labels [1]. Reducing the amount of "noisy" annotations to a minimum and having a positive impact on the crowds' motivation, our playsourcing concept allows collecting annotations for unlabeled data as well as to refine already detected and miss-/classified objects for high-sensitive applications. We propose to embed the data into a star shape, employing extracted or previously learned features, and place resulting star objects into a common games canvas.


## Raw_Related_Work_2.1_Image_Labeling


Crowdsourcing is widely used for image labeling tasks [50,51,57,58]. However, general platforms like Amazon Mechanical Turk often lack domain-specific expertise. Specialized platforms have emerged to address this limitation [36,48]. For example, CrowdMed facilitates crowdsourcing medical diagnoses for patients with undiagnosed illnesses [36], and LabintheWild enables recruitment of participants with specific expertise from diverse backgrounds [48]. However, these approaches are expensive, requiring the recruitment of costly experts to ensure accurate and reliable labeling.

Crowdsourcing is widely used for image labeling tasks [50,51,57,58]. However, general platforms like Amazon Mechanical Turk often lack domain-specific expertise. Specialized platforms have emerged to address this limitation [36,48]. For example, CrowdMed facilitates crowdsourcing medical diagnoses for patients with undiagnosed illnesses [36], and LabintheWild enables recruitment of participants with specific expertise from diverse backgrounds [48]. However, these approaches are expensive, requiring the recruitment of costly experts to ensure accurate and reliable labeling.


## Raw_Tagging


pre-defined keywords.


## Raw_Introduction


The construction of non-generative image datasets in the field of computer vision typically involves crowdsourcing techniques [22]. During the crowdsourcing annotation process, annotators are presented with images and asked to select the most appropriate label from a set of words that are predefined categories, as introduced in some datasets, e.g., ImageNet [3] and CIFAR [19]. The labelling of images in such datasets is obtained by requiring annotators to verify if the image matches a predefined category or synonym set. For instance, if the synonym set is "bear," all images deemed by annotators to contain "bear" are categorized under this label. A widely discussed issue in this construction methodology is the many-to-many matching problem between categories and images [10,41]. This issue, where an image containing multiple objects is described by a single label, introduces confusing erroneous information into object recognition models, negatively impacting recognition accuracy. The adv

The construction of non-generative image datasets in the field of computer vision typically involves crowdsourcing techniques [22]. During the crowdsourcing annotation process, annotators are presented with images and asked to select the most appropriate label from a set of words that are predefined categories, as introduced in some datasets, e.g., ImageNet [3] and CIFAR [19]. The labelling of images in such datasets is obtained by requiring annotators to verify if the image matches a predefined category or synonym set. For instance, if the synonym set is "bear," all images deemed by annotators to contain "bear" are categorized under this label. A widely discussed issue in this construction methodology is the many-to-many matching problem between categories and images [10,41]. This issue, where an image containing multiple objects is described by a single label, introduces confusing erroneous information into object recognition models, negatively impacting recognition accuracy. The adv
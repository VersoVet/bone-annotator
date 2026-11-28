# HANOLISTIC: A Hierarchical Automatic Image Annotation System Using Holistic Approach



## Resume


HANOLISTIC: A Hierarchical Automatic Image Annotation System Using Holistic Approach

PDF - HANOLISTIC: A Hierarchical Automatic Image Annotat...

Automatic image annotation is the process of assigning keywords to digital images depending on the content information. In one sense, it is a mapping from the visual content information to the semantic context information. In this study, we propose a novel approach for automatic image annotation problem, where the annotation is formulated as a multivariate mapping from a set of independent descriptor spaces, representing a whole image, to a set of words, representing class labels. For this purpose, a hierarchical annotation architecture, named as HANOLISTIC (Hierarchical Image Annotation System Using Holistic Approach), is defined with two layers. The first layer, called level-0 consists of annotators each of which is fed by a set of distinct descriptors, extracted from the whole image. This enables us to represent the image at each annotator by a different visual property of a descriptor. Since, we use the whole image, the problematic segmentation process is avoided. Training of each annotator is accomplished by a supervised learning paradigm, where each word is considered as a class label. Note that, this approach is slightly different then the classical training approaches, where each data has a unique label. In the proposed system, since each image has one or more annotating words, we assume that an image belongs to more than one class. The output of the level-0 annotators indicate the membership values of the words in the vocabulary, to belong an image. These membership values from each annotator is, then, aggregated at the second layer to obtain meta-level annotator. Finally, a set of words from the vocabulary is selected based on the ranking of the output of meta-level. The hierarchical annotation system proposed in this study outperforms state of the art annotation systems based on segmental and holistic approaches.

Automatic Image Annotation Using Convex Deep Learning Models

Speeding up scientific imaging workflows: Design of automated image annotation tool

A learning-based hybrid tagging and browsing approach for efficient manual image annotation


## Raw_B._Motivation


The proposed system in this study, named as HANOLIS-TIC (Hierarchical image ANnotation system using HOLIS-TIC approach), is a holistic approach to the annotation problem. In this approach, global features are extracted from the whole image to represent the content information. On the other hand, the annotation words represent the the context information.


## Synthese


L'annotation automatique d'images, telle que définie dans cette étude, consiste à attribuer des mots-clés aux images numériques en se basant sur leur contenu. L'article présente l'architecture HANOLISTIC, qui combine des approches holistiques et segmentales pour améliorer la précision de l'annotation. Les résultats obtenus sur un ensemble de données de 5 000 images issues de la collection Corel, validés par une validation croisée de 10 fois, montrent que HANOLISTIC surpasse les systèmes d'annotation existants. Cette étude propose une architecture hiérarchique pour l'annotation automatique d'images, adoptant une approche holistique et comparant les résultats obtenus avec d'autres méthodes de la littérature. Les auteurs soulignent que les approches basées sur des instances couplées à des méthodes holistiques se révèlent particulièrement prometteuses, notamment sur le dataset Corel. Cependant, cette conclusion reste limitée par la possible biais du dataset, et les auteurs prévoient d'étendre leurs travaux à d'autres ensembles de données pour évaluer la robustesse de leur architecture.

L'annotation automatique d'images consiste, dans sa forme la plus simple, à associer des mots-clés à des images numériques, un processus dont les critères d'assignation peuvent varier selon les approches. Dans le cadre de cette étude, les auteurs adoptent une perspective fondée sur le contenu visuel de l'image comme base de l'annotation. Cette approche est illustrée à partir de la collection de référence Corel Stock Photo, qui sert de jeu de données standard pour l'expérimentation. Le système proposé, HANOLISTIC, s'appuie sur une architecture hiérarchique à deux couches combinant plusieurs annotateurs de niveau-0 basés sur des descripteurs MPEG-7 et un méta-niveau d'agrégation, dans le but de surpasser les systèmes d'annotation existants fondés sur des approches segmentales ou holistiques.

L'annotation automatique d'images, telle que définie dans cette étude, consiste à attribuer des mots-clés aux images numériques en se basant sur leur contenu. L'article présente l'architecture HANOLISTIC, qui combine des approches holistiques et segmentales pour améliorer la précision de l'annotation. Les résultats obtenus sur un ensemble de données de 5 000 images issues de la collection Corel, validés par une validation croisée de 10 fois, montrent que HANOLISTIC surpasse les systèmes d'annotation existants.

L'annotation automatique d'images consiste, dans sa forme la plus simple, à associer des mots-clés à des images numériques, un processus dont les critères d'assignation peuvent varier selon les approches. Dans le cadre de cette étude, les auteurs adoptent une perspective fondée sur le contenu visuel de l'image comme base de l'annotation. Cette approche est illustrée à partir de la collection de référence Corel Stock Photo, qui sert de jeu de données standard pour l'expérimentation. Le système proposé, HANOLISTIC, s'appuie sur une architecture hiérarchique à deux couches combinant plusieurs annotateurs de niveau-0 basés sur des descripteurs MPEG-7 et un méta-niveau d'agrégation, dans le but de surpasser les systèmes d'annotation existants fondés sur des approches segmentales ou holistiques. Cette étude a proposé HANOLISTIC, une architecture hiérarchique à deux couches pour l'annotation automatique d'images, combinant plusieurs annotateurs de niveau-0 fondés sur des descripteurs holistiques MPEG-7 distincts et un méta-niveau d'agrégation. Les trois variantes de méta-niveau testées (Summation, Weighted Summation, Selection of Maximum) ont produit des résultats globalement comparables, ce qui a conduit les auteurs à retenir le Weighted Summation Annotator pour la comparaison avec la littérature. Sur le jeu de données Corel, la combinaison d'une approche holistique et d'une méthode à base d'instances (instance-based, k-NN) s'est révélée la plus performante parmi les techniques comparées, bien que ce résultat ne puisse être généralisé sans validation sur d'autres jeux de données, notamment en raison du biais favorable aux méthodes du plus proche voisin identifié dans Corel par Tang et Lewis. Les auteurs soulignent la dépendance de la littérature à ce jeu de données malgré ce biais, faute d'alternatives largement disponibles, et mentionnent le jeu de données proposé par Torralba comme piste alternative. Comme perspective, les auteurs prévoient d'appliquer leur architecture à d'autres jeux de données d'annotation afin d'évaluer sa robustesse et ses limites de manière plus générale.


## Methodologie


L'annotation automatique d'images consiste, dans sa forme la plus simple, à associer des mots-clés à des images numériques, un processus dont les critères d'assignation peuvent varier selon les approches. Dans le cadre de cette étude, les auteurs adoptent une perspective fondée sur le contenu visuel de l'image comme base de l'annotation. Cette approche est illustrée à partir de la collection de référence Corel Stock Photo, qui sert de jeu de données standard pour l'expérimentation. Le système proposé, HANOLISTIC, s'appuie sur une architecture hiérarchique à deux couches combinant plusieurs annotateurs de niveau-0 basés sur des descripteurs MPEG-7 et un méta-niveau d'agrégation, dans le but de surpasser les systèmes d'annotation existants fondés sur des approches segmentales ou holistiques.

L'annotation automatique d'images, telle que définie dans cette étude, consiste à attribuer des mots-clés aux images numériques en se basant sur leur contenu. L'article présente l'architecture HANOLISTIC, qui combine des approches holistiques et segmentales pour améliorer la précision de l'annotation. Les résultats obtenus sur un ensemble de données de 5 000 images issues de la collection Corel, validés par une validation croisée de 10 fois, montrent que HANOLISTIC surpasse les systèmes d'annotation existants.


## Quote


In this study we proposed a hierarchical architecture for automatic image annotation problem. We took a holistic approach and employed a bunch of descriptors.

In this study we proposed a hierarchical architecture for automatic image annotation problem. We took a holistic approach and employed a bunch of descriptors.

HANOLISTIC outperforms state of the art annotation systems based on segmental and holistic approaches.

Address the challenge of annotation-efficient deep learning for medical imaging with a holistic approach

Our annotation system incorporates different kinds of labeling heuristics to improve productivity, and can be extended to different types of image annotation.

Our annotation system incorporates different kinds of labeling heuristics to improve productivity, and can be extended to different types of image annotation.


## Conclusion


L'architecture HANOLISTIC, basée sur une approche holistique et hiérarchique, améliore les performances de l'annotation automatique d'images. Les méthodes basées sur l'approche holistique et instance-based sont plus prometteuses que les méthodes segmentales. Les résultats obtenus sur le Corel Dataset ne peuvent pas être généralisés sans des études supplémentaires sur d'autres ensembles de données.

Une architecture hiérarchique à deux couches pour l'annotation automatique d'images, évitant la segmentation en utilisant une approche holistique multi-descripteurs, constitue une approche novatrice et efficace du problème d'annotation. Sur le jeu de données Corel, l'approche holistique combinée à une méthode à base d'instances (fuzzy k-NN) s'est révélée la technique la plus puissante pour l'annotation, mais ce résultat ne peut pas être généralisé sans recherches supplémentaires sur d'autres jeux de données d'annotation. Le jeu de données Corel est reconnu par Tang et Lewis comme étant biaisé en faveur des approches par plus proches voisins (nearest neighbor), ce qui limite la portée des conclusions. Les travaux futurs prévoient d'appliquer l'architecture HANOLISTIC à d'autres jeux de données d'annotation d'images afin d'évaluer sa robustesse et ses forces/faiblesses de manière plus générale.


## Raw_Conclusion


In this study we proposed a hierarchical architecture for automatic image annotation problem. We took a holistic approach and employed a bunch of descriptors. We compared the obtained results with other studies in the literature. We realized that, in terms of annotation algorithms instance based approaches and in terms of image description holistic approaches are more promising in the considered problem domain. However, this result cannot be generalized as instance based methods with holistic approaches are more powerful in annotation than other methods before making further research with other annotation datasets.


## Insight


résultats: L'architecture HANOLISTIC démontre une supériorité par rapport aux systèmes d'annotation existants, qu'ils soient basés sur des approches holistiques ou segmentales.

efficacy: L'architecture hiérarchique HANOLISTIC, combinant des annotateurs de niveau-0 basés sur des descripteurs MPEG-7 distincts et un méta-niveau d'agrégation, surpasserait les systèmes d'annotation de l'état de l'art fondés sur des approches segmentales et holistiques.

methodology: Les organisateurs prônent une approche holistique pour répondre au défi de l’annotation-efficient deep learning en imagerie médicale.

méthodologie: L'architecture HANOLISTIC adopte une approche holistique combinée à des méthodes basées sur des instances, démontrant des performances supérieures par rapport aux systèmes existants sur le dataset Corel.


## Discussion


Cette étude propose une architecture hiérarchique pour l'annotation automatique d'images, adoptant une approche holistique et comparant les résultats obtenus avec d'autres méthodes de la littérature. Les auteurs soulignent que les approches basées sur des instances couplées à des méthodes holistiques se révèlent particulièrement prometteuses, notamment sur le dataset Corel. Cependant, cette conclusion reste limitée par la possible biais du dataset, et les auteurs prévoient d'étendre leurs travaux à d'autres ensembles de données pour évaluer la robustesse de leur architecture.

Cette étude a proposé HANOLISTIC, une architecture hiérarchique à deux couches pour l'annotation automatique d'images, combinant plusieurs annotateurs de niveau-0 fondés sur des descripteurs holistiques MPEG-7 distincts et un méta-niveau d'agrégation. Les trois variantes de méta-niveau testées (Summation, Weighted Summation, Selection of Maximum) ont produit des résultats globalement comparables, ce qui a conduit les auteurs à retenir le Weighted Summation Annotator pour la comparaison avec la littérature. Sur le jeu de données Corel, la combinaison d'une approche holistique et d'une méthode à base d'instances (instance-based, k-NN) s'est révélée la plus performante parmi les techniques comparées, bien que ce résultat ne puisse être généralisé sans validation sur d'autres jeux de données, notamment en raison du biais favorable aux méthodes du plus proche voisin identifié dans Corel par Tang et Lewis. Les auteurs soulignent la dépendance de la littérature à ce jeu de données malgré ce biais, faute d'alternatives largement disponibles, et mentionnent le jeu de données proposé par Torralba comme piste alternative. Comme perspective, les auteurs prévoient d'appliquer leur architecture à d'autres jeux de données d'annotation afin d'évaluer sa robustesse et ses limites de manière plus générale.


## Raw_Realization_Of_Meta-Level


Here are some image annotation examples by HANOLIS-TIC: In these examples, HANOLISTIC assigns annotation words which do not appear in the manual annotation but are really related to the image content. For example, the first image is annotated with words clouds and smoke, which are really related to the image.

Performance of HANOLISTIC in terms of precision, recall, number of words with recall greater than zero and f-score for three different meta-level approaches are provided in Table . Comparison of HANOLISTIC with other systems in the literature is provided in II. For this comparison, we employed the weighted summation annotator in the meta level. Results obtained for other techniques of the meta-level are not much different and we think that this comparison is adequate. In this table, UEVD and CSD-prop are instance based methods which employ the k-nearest neighbor algorithm, while the other studies are based on eager learning. Another similarity of these methods with HANOLISTIC is that they use holistic approach for image description while the other systems use segmental approaches.


## Raw_Full_Text


on relationships between image concepts, and also
other semantic relationships such as contextual and spatial relations. Fuzzy descrip-
tion logics are used as a formalism to represent our ontology and to deal with the
uncertainty and the imprecision of concept relationships.
In order to assess the eﬀectiveness of the built structured knowledge models, we
propose subsequently to use them in a framework for image annotation. We propose
therefore an approach, based on the structure of semantic hierarchies, to eﬀectively
perform hierarchical image classiﬁcation. Furthermore, we propose a generic approach
for image annotation combining machine learning techniques, such as hierarchical im-
age classiﬁcation, and fuzzy ontological-reasoning in order to achieve a semantically
relevant image annotation. Empirical evaluations of our approaches have shown sig-
niﬁcant improvement in the image annotation accuracy.
Keywords:
Automatic Image Annotation, Hierarchical Image Classiﬁcation, Multimedia
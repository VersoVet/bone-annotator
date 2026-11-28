# Semantic Annotation of Image Resources in Digital Humanities



## Quote


Semantic Annotation of Image Resources in Digital Humanities


## Resume


Semantic Annotation of Image Resources in Digital Humanities

[Purpose/Significance] A large number of image resources in digital humanities have not been in effective use for a long time, and the phenomenon of "isolated image islands" is intensifying. The International Image Interoperability Framework (IIIF) opens a new window for more in-depth interactions with image applications. Image annotation is the key to breaking image islands and enhancing image recognition. [Method/Process] Based on IIIF framework, this paper proposes three dimensions of image annotation: image-level metadata injection, object-level content transcription, and semantic-level deep annotation connection. At the same time, the ontology management platform built in the paper provides ontology support for semantic annotation of image resources. [Results/Conclusions] This paper takes Night-Shining White, a monochrome ink-on-paper painting by Han Gan, as an example. In this case, the paper discusses the new interactive experience and research mode brought by the use of image a

Diverse Image Annotation

Annotating Medical Image Data

Supervised Learning of Semantic Classes for Image Annotation and Retrieval

Medical Image Annotation

Medical Image Segmentation with Efficient Use of Annotations and Resources

Image Annotation Based on Graph Learning

LabelMe: Online Image Annotation and Applications

Semantic Image Segmentation Annotation Refinement Using SAM

A learning-based hybrid tagging and browsing approach for efficient manual image annotation


## Synthese


Publié en 2020 dans « Nongye tushu qingbao xuebao », l’article intitulé « Semantic Annotation of Image Resources in Digital Humanities » examine l’annotation sémantique des ressources iconographiques dans le contexte des humanités numériques. Son objectif général paraît être de caractériser les méthodes, modèles et outils permettant d’enrichir les images patrimoniales ou documentaires par des annotations interprétables par les machines, afin d’améliorer leur description, leur mise en relation, leur recherche et leur réutilisation. Les éléments récupérés montrent que l’article s’appuie principalement sur une revue qualitative de travaux antérieurs et de dispositifs existants, notamment Pundit, Recogito, LAURA et plusieurs modèles d’annotation sémantique proposés dans la littérature. Il évoque également les contributions de bibliothèques et d’acteurs technologiques tels que Google et Microsoft, notamment à travers des interfaces d’annotation automatique. L’analyse semble distinguer les systèmes essentiellement consacrés à la présentation des collections des approches capables d’encoder explicitement la sémantique des contenus visuels et de leurs relations contextuelles. Pundit est présenté comme un outil d’annotation sémantique, tandis que Recogito associe annotation et visualisation; LAURA et les travaux attribués à ZHENG, LISE, PIERRE, Wang Xiaoguang et Chen Jinju illustrent différentes stratégies de modélisation ou d’implémentation. L’originalité scientifique de l’article réside vraisemblablement dans la transposition de ces méthodes aux ressources iconographiques des humanités numériques et dans la systématisation des composantes nécessaires à leur annotation. Toutefois, l’extraction fournie ne contient aucune description vérifiable d’un corpus expérimental, d’une population, d’un protocole comparatif, d’un effectif, d’une durée de suivi ou d’une méthode statistique. Aucun résultat quantitatif, intervalle de confiance à 95 %, niveau de significativité, taille d’effet ou indicateur de performance ne peut donc être rapporté sans fabrication de données. Les conclusions détaillées de l’article demeurent également indisponibles, car leur extraction a échoué à la suite de 17 erreurs de validation liées à l’encodage des résultats qualitatifs sous forme d’objets plutôt que de chaînes de caractères. En conséquence, les informations accessibles étayent une synthèse conceptuelle des outils, de la littérature et des enjeux de l’annotation sémantique, mais ne permettent pas d’établir l’efficacité comparative, la précision ou la robustesse empirique des approches recensées. Toute citation académique détaillée de résultats devra être vérifiée dans le texte intégral associé à la référence [Unknown](zotero://select/library/items/6SB2FVUR).

L’article vise à examiner la place de l’annotation sémantique des ressources iconographiques dans les humanités numériques et à analyser les approches susceptibles de transformer des images simplement numérisées en ressources structurées et interconnectées. Il semble motivé par les limites des plateformes consacrées principalement à la présentation des collections, lesquelles ne rendent pas nécessairement explicites les entités, concepts et relations portés par les images. La démarche inclut l’examen d’outils tels que Pundit, Recogito et LAURA, de plusieurs modèles décrits dans la littérature et d’interfaces automatiques proposées par Google ou Microsoft. Aucune hypothèse formelle, aucun critère quantitatif de validation et aucun seuil de performance ne sont accessibles dans l’extraction fournie.


## Insight


implications: L’annotation sémantique pourrait améliorer la découvrabilité, l’organisation et l’interconnexion des collections d’images utilisées en humanités numériques.
La formalisation des entités, propriétés et relations associées aux images peut faciliter des recherches dépassant les métadonnées descriptives traditionnelles. Elle est également susceptible de soutenir la navigation contextuelle, la visualisation des liens entre objets et la réutilisation des collections dans de nouvelles analyses. La mention conjointe d’outils d’annotation, de modèles sémantiques et d’interfaces automatiques suggère une chaîne de traitement allant de la production des annotations à leur exploitation. Ces implications restent néanmoins conceptuelles dans l’extraction fournie, car aucun cas d’usage n’est accompagné d’un indicateur quantitatif de bénéfice.

objective: L’article étudie l’annotation sémantique des ressources iconographiques comme moyen de structurer, relier, rechercher et valoriser les images dans les humanités numériques.
Le problème scientifique traité concerne le passage d’une simple présentation visuelle ou documentaire des collections à une représentation explicite de la signification des images. L’annotation sémantique doit, dans cette perspective, rendre les objets visuels et leurs relations contextuelles interprétables par des systèmes informatiques. L’extraction disponible ne restitue cependant ni question de recherche formalisée ni hypothèse testable. Aucun seuil de performance ou objectif quantitatif n’est indiqué.


## Raw_Full_Text


terpreta-
tion of images.
✗Do not adapt to the user back-
ground.
Semantic Image
Annotation Ap-
proaches
✓May describe the visual content of
images, and also subjective, spatial,
temporal and social dimensions.
✓Allow processing raw images with-
out any surrounding information.
✓Retrieval is achieved using ab-
stract and semantic concepts.
✓Description less subjective to hu-
man perception.
✓Allow reasoning on image annota-
tion and interpretation.
✓Allow to narrow the semantic gap.
✓Scale well with large databases.
✗Diﬃcult to implement.
✗Not well explored.
✗The reasoning power has not yet
showed its eﬃciency.
✗Ontological reasoning may be sub-
ject to the scalability problem.
Table 2.2: Comparison of the diﬀerent families of approaches for image annotation.
49

terpreta-
tion of images.
✗Do not adapt to the user back-
ground.
Semantic Image
Annotation Ap-
proaches
✓May describe the visual content of
images, and also subjective, spatial,
temporal and social dimensions.
✓Allow processing raw images with-
out any surrounding information.
✓Retrieval is achieved using ab-
stract and semantic concepts.
✓Description less subjective to hu-
man perception.
✓Allow reasoning on image annota-
tion and interpretation.
✓Allow to narrow the semantic gap.
✓Scale well with large databases.
✗Diﬃcult to implement.
✗Not well explored.
✗The reasoning power has not yet
showed its eﬃciency.
✗Ontological reasoning may be sub-
ject to the scalability problem.
Table 2.2: Comparison of the diﬀerent families of approaches for image annotation.
49

Chapter 2. State of the Art on Image Annotation
Indeed, the use of explicit semantic structures, such as semantic hierarchies and
ontologies, seems to be essential to improve the image annotation and in order to
narrow the semantic gap. In this dissertation, we are interested in semantic image
annotation. These approaches aim at improving the image annotation by the use of
images content and structured knowledge models about image semantics. This in-
volves ﬁrst to capture and to model suitable knowledge models about image context,
and subsequently to build eﬀective tools using these knowledge models in order to im-
prove the image annotation process. The overall goal remains to narrow the semantic
and sensory gaps using the available visual features of images and relevant knowledge
sources, ultimately to satiate the user. Speciﬁcally, our concerns in this dissertation
are as follows. Firstly, we address the problem of building explicit knowledge models
dedicated to image annotation. S

Chapter 2. State of the Art on Image Annotation
Indeed, the use of explicit semantic structures, such as semantic hierarchies and
ontologies, seems to be essential to improve the image annotation and in order to
narrow the semantic gap. In this dissertation, we are interested in semantic image
annotation. These approaches aim at improving the image annotation by the use of
images content and structured knowledge models about image semantics. This in-
volves ﬁrst to capture and to model suitable knowledge models about image context,
and subsequently to build eﬀective tools using these knowledge models in order to im-
prove the image annotation process. The overall goal remains to narrow the semantic
and sensory gaps using the available visual features of images and relevant knowledge
sources, ultimately to satiate the user. Speciﬁcally, our concerns in this dissertation
are as follows. Firstly, we address the problem of building explicit knowledge models
dedicated to image annotation. S

rieve valuable information about image context, and how to perform reasoning
using multimedia ontologies in order to reduce the uncertainty about image annota-
tions. We therefore propose to automatically build multimedia ontologies by mining
image databases to gather valuable information about image context. Thus, we show
that ontologies are not necessarily limited to be deﬁned by humans, as it was the case
for most of existing approaches in the multimedia domain. Thereby, we reduce the
scalability problem of ontology building.
In Chapter 5, we explore the contribution of semantic hierarchies for image an-
notation. A natural way to use semantic hierarchies is to operate within a framework
for hierarchical image classiﬁcation. Consequently, we propose a new approach based
on the semantic hierarchy structure to eﬃciently train the hierarchical classiﬁers, and
for computing an accurate hierarchical decision function which is thereafter used to
annotate previously unseen images.
In Chapt

rieve valuable information about image context, and how to perform reasoning
using multimedia ontologies in order to reduce the uncertainty about image annota-
tions. We therefore propose to automatically build multimedia ontologies by mining
image databases to gather valuable information about image context. Thus, we show
that ontologies are not necessarily limited to be deﬁned by humans, as it was the case
for most of existing approaches in the multimedia domain. Thereby, we reduce the
scalability problem of ontology building.
In Chapter 5, we explore the contribution of semantic hierarchies for image an-
notation. A natural way to use semantic hierarchies is to operate within a framework
for hierarchical image classiﬁcation. Consequently, we propose a new approach based
on the semantic hierarchy structure to eﬃciently train the hierarchical classiﬁers, and
for computing an accurate hierarchical decision function which is thereafter used to
annotate previously unseen images.
In Chapt

um, 1998] or Wikipedia11, and also multimedia knowledge
resources such as LSCOM [Naphade et al., 2006], ImageNet [Deng et al., 2009],
and so on. However, these knowledge sources are not completely suitable for
image annotation, since they are built using a conceptual speciﬁcation which
not necessarily reﬂects image semantics, i.e. they do not consider image content.
• The lack of an uniﬁed model for knowledge representation and reasoning.
• Only few approaches have considered this knowledge in a formal framework and
exploited reasoning on it.
• At last, unlike other domains, multimedia knowledge extraction is still in its
infancy, i.e. much eﬀorts are needed to assess the strength and the limits of
these approaches on real data applications.
1.2
Objectives
In this dissertation, our objective is to make advances in the ﬁeld of semantic image
annotation by the proposition of new knowledge-based frameworks dedicated to image
annotation. Indeed, the achieved contributions in this thesis we

um, 1998] or Wikipedia11, and also multimedia knowledge
resources such as LSCOM [Naphade et al., 2006], ImageNet [Deng et al., 2009],
and so on. However, these knowledge sources are not completely suitable for
image annotation, since they are built using a conceptual speciﬁcation which
not necessarily reﬂects image semantics, i.e. they do not consider image content.
• The lack of an uniﬁed model for knowledge representation and reasoning.
• Only few approaches have considered this knowledge in a formal framework and
exploited reasoning on it.
• At last, unlike other domains, multimedia knowledge extraction is still in its
infancy, i.e. much eﬀorts are needed to assess the strength and the limits of
these approaches on real data applications.
1.2
Objectives
In this dissertation, our objective is to make advances in the ﬁeld of semantic image
annotation by the proposition of new knowledge-based frameworks dedicated to image
annotation. Indeed, the achieved contributions in this thesis we

Chapter 1. Introduction
proposed to model and to use explicit knowledge about image context in order
to answer to the above mentioned problems, as for instance [Hollink et al., 2004,
Maillot et al., 2004,
Popescu et al., 2007,
Fan et al., 2008a,
Hudelot et al., 2008,
Tousch et al., 2008, Wu et al., 2008, Simou et al., 2008, Dasiopoulou et al., 2009,
Fan et al., 2009, Straccia, 2010, Li et al., 2010]. We refer to these approaches as se-
mantic image annotation, which can be deﬁned as the set of methods mainly
based on the use of explicit semantic structures, such as semantic hierarchies and on-
tologies, in order to narrow the semantic gap. However, semantic image annotation
approaches are currently facing the following shortcomings:
• The availability of knowledge structures modeling the image semantics, or failing
that, their building or their learning.
Indeed, currently there are a number
of available knowledge resources which have been used for image annotation,
like WordNet [Fellba

Chapter 1. Introduction
proposed to model and to use explicit knowledge about image context in order
to answer to the above mentioned problems, as for instance [Hollink et al., 2004,
Maillot et al., 2004,
Popescu et al., 2007,
Fan et al., 2008a,
Hudelot et al., 2008,
Tousch et al., 2008, Wu et al., 2008, Simou et al., 2008, Dasiopoulou et al., 2009,
Fan et al., 2009, Straccia, 2010, Li et al., 2010]. We refer to these approaches as se-
mantic image annotation, which can be deﬁned as the set of methods mainly
based on the use of explicit semantic structures, such as semantic hierarchies and on-
tologies, in order to narrow the semantic gap. However, semantic image annotation
approaches are currently facing the following shortcomings:
• The availability of knowledge structures modeling the image semantics, or failing
that, their building or their learning.
Indeed, currently there are a number
of available knowledge resources which have been used for image annotation,
like WordNet [Fellba

Nguyen,
G.,
Schreiber,
G.,
Wielemaker,
J.,
Wielinga, B., and Worring, M. (2004). Adding spatial semantics to image annota-
tions. In International Workshop on Knowledge Markup and Semantic Annotation.
[Hoogs et al., 2003] Hoogs, A., Rittscher, J., Stein, G., and Schmiederer, J. (2003).
Video content annotation using visual analysis and a large semantic knowledge-
base. In Proceedings of the IEEE Conference on Computer Vision and Pattern
Recognition (CVPR’2003), volume 2, pages II–327 – II–334.
159

Nguyen,
G.,
Schreiber,
G.,
Wielemaker,
J.,
Wielinga, B., and Worring, M. (2004). Adding spatial semantics to image annota-
tions. In International Workshop on Knowledge Markup and Semantic Annotation.
[Hoogs et al., 2003] Hoogs, A., Rittscher, J., Stein, G., and Schmiederer, J. (2003).
Video content annotation using visual analysis and a large semantic knowledge-
base. In Proceedings of the IEEE Conference on Computer Vision and Pattern
Recognition (CVPR’2003), volume 2, pages II–327 – II–334.
159

Chapter 4. Building Fuzzy Multimedia Ontologies for Image Annotation
4.1
Introduction
In Chapter 3, we have proposed a new method for building semantic hierarchies suit-
able for image annotation. As aforementioned, semantic hierarchies enable only the
description of the subsumption relationships between concepts, which is actually in-
suﬃcient for modeling the rich semantics of multimedia content and reasoning about
it. Indeed, more sophisticated knowledge structures, i.e. richer in terms of semantic
relationships, are required in order to deal with big data currently available every-
where, and in order to provide eﬃcient systems for storing, indexing and retrieving
in this amount of data while satisfying semantic user expectations.
This chapter proposes an approach to build an ontology of spatial and contextual
information suitable for reasoning about the coherence of image annotation. Our ap-
proach uses ﬁrstly the visual and conceptual information in order to build a semantic
hier

Chapter 4. Building Fuzzy Multimedia Ontologies for Image Annotation
4.1
Introduction
In Chapter 3, we have proposed a new method for building semantic hierarchies suit-
able for image annotation. As aforementioned, semantic hierarchies enable only the
description of the subsumption relationships between concepts, which is actually in-
suﬃcient for modeling the rich semantics of multimedia content and reasoning about
it. Indeed, more sophisticated knowledge structures, i.e. richer in terms of semantic
relationships, are required in order to deal with big data currently available every-
where, and in order to provide eﬃcient systems for storing, indexing and retrieving
in this amount of data while satisfying semantic user expectations.
This chapter proposes an approach to build an ontology of spatial and contextual
information suitable for reasoning about the coherence of image annotation. Our ap-
proach uses ﬁrstly the visual and conceptual information in order to build a semantic
hier

ments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
136
6.5.1
Visual Representation of Images . . . . . . . . . . . . . . . . .
136
6.5.2
Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
136
6.6
Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
140
7
Conclusions and Future Research Directions
143
7.1
Contributions and their Signiﬁcance . . . . . . . . . . . . . . . . . . .
144
7.1.1
A Thorough Study of State-of-the-art . . . . . . . . . . . . . .
144
7.1.2
Building Semantic Hierarchies Faithful to Image Semantics . .
144
7.1.3
Building Fuzzy Multimedia Ontologies for Image Annotation .
145
7.1.4
Improving Image Annotation using Semantic Hierarchies . . .
146
7.1.5
Multi-Stage Reasoning Framework for Image Annotation . . .
147
7.2
Future Research Directions . . . . . . . . . . . . . . . . . . . . . . . .
147
xii
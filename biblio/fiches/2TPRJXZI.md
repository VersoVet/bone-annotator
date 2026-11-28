# Generation of Textual Explanations in XAI: the Case of Semantic Annotation



## Resume


Generation of Textual Explanations in XAI: the Case of Semantic Annotation

Semantic image annotation is a field of paramount importance in which deep learning excels. However, some application domains, like security or medicine, may need an explanation of this annotation. Explainable Artificial Intelligence is an answer to this need. In this work, an explanation is a sentence in natural language that is dedicated to human users to provide them clues about the process that leads to the decision: the labels assignment to image parts. We focus on semantic image annotation with fuzzy logic that has proven to be a useful framework that captures both image segmentation imprecision and the vagueness of human spatial knowledge and vocabulary. In this paper, we present an algorithm for textual explanation generation of the semantic annotation of image regions.

PDF - Generation of Textual Explanations in XAI: the Cas...

Semantic image annotation is a field of paramount importance in which deep learning excels. However, some application domains, like security or medicine, may need an explanation of this annotation. Explainable Artificial Intelligence is an answer to this need. In this work, an explanation is a sentence in natural language that is dedicated to human users to provide them clues about the process that leads to the decision: the labels assignment to image parts. We focus on semantic image annotation with fuzzy logic that has proven to be a useful framework that captures both image segmentation imprecision and the vagueness of human spatial knowledge and vocabulary. In this paper, we present an algorithm for textual explanation generation of the semantic annotation of image regions.

Semantic Image Segmentation Annotation Refinement Using SAM

Semi-automatic video semantic annotation based on active learning

Supervised Learning of Semantic Classes for Image Annotation and Retrieval

Explainable artificial intelligence (XAI) in deep learning-based medical image analysis

An Interactive Annotation Method Based on Incremental Learning

Image Annotation Based on Graph Learning

Semantic segmentation with less annotation efforts

Image Segmentation and Labeling Using Free-Form Semantic Annotation

Reducing Annotation Effort by Identifying and Labeling Contextually Diverse Classes for Semantic Segmentation Under Domain Shift

Active learning based image annotation


## Quote


Semantic Annotation of Image Resources in Digital Humanities

Les annotations ont été obtenues par conversion de segmentations sémantiques, annotation manuelle assistée par SAM et pipeline semi-automatique avec validation humaine.


## Methodologie


L'article présente une étude comparative portant sur deux approches d'explication textuelle générée automatiquement à partir d'annotations sémantiques d'images. Les résultats obtenus auprès d'un échantillon de 40 participants montrent que l'approche 2 est jugée plus concise, lisible et structurée que l'approche 1. De plus, environ 60 à 65 % des participants jugent la communication de l'incertitude satisfaisante, et la confiance dans l'étiquetage automatique est plus élevée avec l'approche 2. Ces résultats soulignent l'importance des méthodes de génération d'explications dans l'IA explicable (XAI), en particulier lorsqu'elles s'appuient sur des modèles formels comme la logique floue pour la modélisation des relations spatiales.


## Synthese


L'article présente une étude comparative portant sur deux approches d'explication textuelle générée automatiquement à partir d'annotations sémantiques d'images. Les résultats obtenus auprès d'un échantillon de 40 participants montrent que l'approche 2 est jugée plus concise, lisible et structurée que l'approche 1. De plus, environ 60 à 65 % des participants jugent la communication de l'incertitude satisfaisante, et la confiance dans l'étiquetage automatique est plus élevée avec l'approche 2. Ces résultats soulignent l'importance des méthodes de génération d'explications dans l'IA explicable (XAI), en particulier lorsqu'elles s'appuient sur des modèles formels comme la logique floue pour la modélisation des relations spatiales.

L'article présente une étude comparative portant sur deux approches d'explication textuelle générée automatiquement à partir d'annotations sémantiques d'images. Les résultats obtenus auprès d'un échantillon de 40 participants montrent que l'approche 2 est jugée plus concise, lisible et structurée que l'approche 1. De plus, environ 60 à 65 % des participants jugent la communication de l'incertitude satisfaisante, et la confiance dans l'étiquetage automatique est plus élevée avec l'approche 2. Ces résultats soulignent l'importance des méthodes de génération d'explications dans l'IA explicable (XAI), en particulier lorsqu'elles s'appuient sur des modèles formels comme la logique floue pour la modélisation des relations spatiales. Dans cette partie, les auteurs présentent les résultats obtenus avec l'approche d'explication textuelle basée sur un graphe de connaissances. L'approche privilégie la concision et la structure des descriptions en exploitant principalement des relations directionnelles. L'exemple montre une explication organisée selon un ordre imposé par le quadrant, réduisant ainsi la redondance et améliorant la lisibilité. Les résultats préliminaires suggèrent que cette méthode génère des explications plus claires et structurées. Cette étude compare deux approches de génération d'explications textuelles pour l'annotation sémantique d'images médicales, en mettant l'accent sur leur clarté, leur concision et leur capacité à communiquer l'incertitude. Les résultats, obtenus à partir d'un questionnaire administré à 40 participants (médecins, informaticiens et autres professionnels), montrent que la seconde approche est globalement plus performante, notamment en termes de lisibilité et d'ordre des éléments. Les participants ont également exprimé un niveau de confiance plus élevé dans l'approche 2, bien que des limites soient identifiées, notamment concernant la représentation spatiale des images.


## Raw_Algorithm


Algo 2 presents the algorithm to generate concise explanation for semantic annotation.


## Raw_Sentence_Annotation_Generation_(Sag)


oach for automatic generation of annotations.


## Raw_Explainable_Ai


Explainable AI (XAI) plays a vital role in enhancing human comprehension of DNNs and has gained significant attention from researchers [221]. It is worth noting that pixelbased XAI methods currently in use explain DNN decisions by identifying key pixels, while concept-based XAI methods aim to provide explanations using concepts. However, the interpretation of pixels can be challenging, and the imprecision of XAI methods can impact their reliability. Additionally, prior concept-based approaches either require human annotation or are limited to predefined concept sets.


## Insight


methodology: Les annotations ont été obtenues par conversion de segmentations sémantiques, annotation manuelle assistée par SAM et traitement semi-automatique assorti d’une validation humaine.

implications: L’annotation sémantique pourrait améliorer la découvrabilité, l’organisation et l’interconnexion des collections d’images utilisées en humanités numériques.
La formalisation des entités, propriétés et relations associées aux images peut faciliter des recherches dépassant les métadonnées descriptives traditionnelles. Elle est également susceptible de soutenir la navigation contextuelle, la visualisation des liens entre objets et la réutilisation des collections dans de nouvelles analyses. La mention conjointe d’outils d’annotation, de modèles sémantiques et d’interfaces automatiques suggère une chaîne de traitement allant de la production des annotations à leur exploitation. Ces implications restent néanmoins conceptuelles dans l’extraction fournie, car aucun cas d’usage n’est accompagné d’un indicateur quantitatif de bénéfice.


## Raw_Interpretability_Of_Ai_Applications


Recently, the need to make AI reasoning transparent and intelligible to human readers has strongly emerged, with the aim to see, study, and understand how inputs are mathematically mapped into outputs [149,150] and to clarify the patterns within the inner mechanisms of AI systems. An AI system able to describe its behavioror the behavior of AI-controlled entitiesis called eXplainable AI (XAI), a term first introduced by Van Lent et al. in 2004 for simulation-game applications [151]. The term "explainability" can also be expressed as "understandability" [152], "comprehensibility" [153], "intelligibility" [154], or "interpretability" [149]: it is however clear from these definitions that the development of XAI systems should not in any way affect the classification/prediction performance of the models, but only their explainability, as shown in Fig. 3.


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

re.
In this dissertation, we address the problem of automatic image annotation from
the perspective of building and using explicit semantic models, such as semantic hier-
archies and ontologies. Our overall goal is to narrow the semantic gap and to achieve
a semantically consistent image annotation. Indeed, recent eﬀorts on knowledge mod-
eling and knowledge-driven approaches for image annotation have shown that it is
possible to reduce the semantic gap.
Our concern in this thesis was therefore to
demonstrate this assumption, and to show how it would be possible to use these
explicit and structured knowledge models to improve image annotation.
The remaining of this chapter is structured as follows. The ﬁrst part reviews the
diﬀerent contributions proposed in this PhD work and their signiﬁcance. Speciﬁcally,
we focus on how these contributions can improve existing systems for image anno-
tation and what issues could be answered/narrowed using the proposed knowledge
models. In the second

re.
In this dissertation, we address the problem of automatic image annotation from
the perspective of building and using explicit semantic models, such as semantic hier-
archies and ontologies. Our overall goal is to narrow the semantic gap and to achieve
a semantically consistent image annotation. Indeed, recent eﬀorts on knowledge mod-
eling and knowledge-driven approaches for image annotation have shown that it is
possible to reduce the semantic gap.
Our concern in this thesis was therefore to
demonstrate this assumption, and to show how it would be possible to use these
explicit and structured knowledge models to improve image annotation.
The remaining of this chapter is structured as follows. The ﬁrst part reviews the
diﬀerent contributions proposed in this PhD work and their signiﬁcance. Speciﬁcally,
we focus on how these contributions can improve existing systems for image anno-
tation and what issues could be answered/narrowed using the proposed knowledge
models. In the second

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


## Raw_Conclusion


In this paper, we presented our work on the generation of textual explanations of image annotation. The first part provides a form of explanation that was not pertinent for humans. The second part is an improvement of the first one that generates a more concise explanation. It relies on a more sophisticated selection of the constraints that are used in the explanation, based on cognitive science principles.


## Raw_Methods


Large language models have significantly advanced the healthcare domain, enhancing tasks such as medical diagnosis and patient monitoring. However, the complexity of these models necessitates interpretability for reliable decision-making [83]. This section discusses "eXplainable and Interpretable Artificial Intelligence" (XIAI) and examines recent XIAI methods by their functionality and scope. Despite challenges such as the difficulty in quantifying interpretability and the lack of standardized evaluation metrics, opportunities exist in integrating XIAI to add interpretability for LLMs in healthcare. Notable XIAI methods include SHAP [84], which quantifies feature contributions, LIME [85,86], which generates interpretable models through input perturbations, t-SNE for visualizing high-dimensional data [87], attention mechanisms that highlight key features [15], and knowledge graphs that structure contextual relationships [88], all of which provide crucial insights into model decision-ma
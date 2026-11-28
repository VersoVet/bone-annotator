# Annotix: An Integrated Desktop Platform for Multi-Modal Data Annotation, Collaborative Labeling, and End-to-End Machine Learning Training



## Resume


Annotix: An Integrated Desktop Platform for Multi-Modal Data Annotation, Collaborative Labeling, and End-to-End Machine Learning Training

The preparation of annotated datasets remains a critical bottleneck in the machine learning (ML) pipeline. Existing tools are fragmented across cloud-hosted services, self-hosted web applications, and lightweight desktop tools—none simultaneously ad-dressing diverse annotation modalities, offline-first operation, integrated training, and serverless collaboration. We present Annotix, an open-source, cross-platform desktop application built on a Rust backend (Tauri 2) and React 19 frontend, designed to unify the entire ML data preparation workflow within a single privacy-preserving environ-ment. To evaluate its practical utility, we conducted a controlled annotation efficiency study using 60 synthetic images (bounding box and mask tasks) annotated by three expert evaluators across Annotix, CVAT, and Label Studio, analyzed via Krus-kal-Wallis with Dunn–Bonferroni post-hoc tests, and a heuristic usability evaluation over standardized tasks on real medical images (retinographies and otoscop

Cross-Model Image Annotation Platform with Active Learning

We have seen significant leapfrog advancement in machine learning in recent decades. The central idea of machine learnability lies on constructing learning algorithms that learn from good data. The availability of more data being made publicly available also accelerates the growth of AI in recent years. In the domain of computer vision, the quality of image data arises from the accuracy of image annotation. Labeling large volume of image data is a daunting and tedious task. This work presents an End-to-End pipeline tool for object annotation and recognition aims at enabling quick image labeling. We have developed a modular image annotation platform which seamlessly incorporates assisted image annotation (annotation assistance), active learning and model training and evaluation. Our approach provides a number of advantages over current image annotation tools. Firstly, the annotation assistance utilizes reference hierarchy and reference images to locate the objects in the images, thus re

PDF - Interactive Machine Learning-Based Multi-Label Seg...

Featured Application: The proposed interactive segmentation method can be used to facilitate faster and consistent creation of annotations for large-scale studies, to enable subsequent computational analyses. The proposed method combines strengths of expert-based annotations and machine learning.

Deep Learning-Based Annotation Transfer between Molecular Imaging Modalities: An Automated Workflow for Multimodal Data Integration

Hands-On Tutorial: Labeling with LLM and Human-in-the-Loop

Training and deploying machine learning models relies on a large amount of human-annotated data. As human labeling becomes increasingly expensive and time-consuming, recent research has developed multiple strategies to speed up annotation and reduce costs and human workload: generating synthetic training data, active learning, and hybrid labeling. This tutorial is oriented toward practical applications: we will present the basics of each strategy, highlight their benefits and limitations, and discuss in detail real-life case studies. Additionally, we will walk through best practices for managing human annotators and controlling the quality of the final dataset. The tutorial includes a hands-on workshop, where attendees will be guided in implementing a hybrid annotation setup. This tutorial is designed for NLP practitioners from both research and industry backgrounds who are involved in or interested in optimizing data labeling projects.

Smart Data Annotation: Accelerating Data Labeling Processes through Deep Learning

LabelMe: Online Image Annotation and Applications

LabelMe: A Database and Web-Based Tool for Image Annotation


## Conclusion


L'outil présenté constitue la première plateforme modulaire d'annotation d'images intégrant de façon transparente l'annotation assistée, l'active learning et l'entraînement/évaluation de modèles. L'assistance à l'annotation via hiérarchie de référence et images de référence réduit le besoin d'annotateurs spécialisés, ouvrant la possibilité que l'annotation soit réalisée par un plus large éventail de personnes. L'active learning priorise efficacement les images à annoter, réduisant la charge cognitive des annotateurs. L'approche modulaire permet l'incorporation de nouveaux algorithmes de classification d'images, et le pipeline d'entraînement/évaluation fournit des statistiques de performance comparatives entre algorithmes sur différents sous-ensembles de données. Des travaux futurs sont prévus : incorporation de nouveaux modèles d'annotation d'images, amélioration de l'active learning via différentes méthodes d'échantillonnage, support des annotations multiples sur une même image avec calcul de l'accord inter-annotateurs, et investigation de l'effet des propriétés des images sur les résultats des modèles.


## Insight


methodology: La plateforme proposée constitue le premier outil modulaire intégrant simultanément assistance à l'annotation d'images, apprentissage actif et pipeline d'entraînement/évaluation de modèles au sein d'un même système.

methodology: La plateforme développée constitue le premier outil modulaire combinant assistance à l'annotation, apprentissage actif et pipeline d'entraînement/évaluation de modèles au sein d'un même système.

méthodologie: L'approche hybride combinant LLM et annotations humaines dans un cadre d'apprentissage actif permet d'optimiser à la fois la précision et le coût de l'annotation.


## Discussion


Les auteurs concluent en présentant leur plateforme comme la première solution modulaire intégrant à la fois l'annotation d'images, l'assistance à l'annotation via hiérarchie de référence, l'apprentissage actif et un pipeline d'entraînement et d'évaluation de modèles. Cette approche modulaire permet d'incorporer de nouveaux algorithmes de classification d'images et de comparer leurs performances sur différents sous-ensembles de données. Les auteurs soulignent que l'assistance à l'annotation réduit le besoin d'annotateurs spécialisés pour les objets spécifiques à un domaine, tandis que l'apprentissage actif diminue la charge cognitive en priorisant les images à annoter. Le développement futur portera sur l'intégration de nouveaux modèles, l'amélioration des méthodes d'échantillonnage pour l'apprentissage actif, le support des annotations multiples par image avec calcul de l'accord inter-annotateurs, ainsi que l'étude de l'influence des propriétés des images sur les résultats des modèles.

Cette conclusion présente une plateforme modulaire d'annotation d'images qui intègre pour la première fois assistance à l'annotation, apprentissage actif et pipeline d'entraînement/évaluation de modèles. L'assistance via une hiérarchie de référence et des images de référence facilite l'identification d'objets spécifiques à un domaine, réduisant le besoin d'annotateurs spécialisés, tandis que l'apprentissage actif priorise les images à annoter afin de diminuer la charge cognitive des annotateurs. L'architecture modulaire permet d'intégrer de nouveaux algorithmes de classification d'images et fournit des statistiques de performance comparatives sur différents sous-ensembles de données. Les auteurs annoncent des développements futurs portant sur l'intégration de nouveaux modèles, l'amélioration des méthodes d'échantillonnage pour l'apprentissage actif, le support d'annotations multiples par image avec calcul d'accord inter-annotateurs, ainsi qu'une investigation approfondie de l'influence des propriétés des images sur les résultats des modèles.

Cette conclusion présente la plateforme développée comme le premier outil modulaire d'annotation d'images intégrant à la fois l'assistance à l'annotation, l'apprentissage actif et un pipeline d'entraînement/évaluation de modèles. L'assistance à l'annotation, fondée sur une hiérarchie de référence et des images de référence, facilite l'identification d'objets spécifiques à un domaine et réduit ainsi la dépendance à des annotateurs spécialisés, ouvrant la tâche à un public plus large. L'apprentissage actif permet de hiérarchiser les images à annoter, diminuant la charge cognitive des annotateurs, tandis que l'architecture modulaire autorise l'intégration de nouveaux algorithmes de classification et fournit des statistiques de performance comparatives selon les sous-ensembles de données. Les auteurs indiquent que la plateforme continuera d'évoluer, avec des travaux en cours sur l'intégration de nouveaux modèles, l'amélioration des méthodes d'échantillonnage de l'apprentissage actif, la prise en charge d'annotations multiples par image et le calcul de l'accord inter-annotateurs, ainsi qu'une investigation future sur l'influence des propriétés des images sur les résultats des modèles.


## Raw_Supervised_Annotation


Active Learning Tools Active learning annotation tools bridge the gap between the need for highly supervised labels and the current abundance of less informative annotations. Such works seek to ease the annotation process by using computational approaches to assist the human annotator. For example, in [168], a platform was developed for creating nuclei and gland segmentation ground truth labels quickly and efficiently. A convolutional neural network (CNN), trained on similar cohort data, was used to segment nuclei and glands with different mouse actions [168]. Alternatively, Awan et al. [169] presented the HistoMapr ™ platform to assist in diagnosis and ground truth data collection. Through this tool, a pathologist selects one of several proposed classes for each given ROI, thus mitigating the need for hand-drawn annotations or manual textual input [169]. Similarly, an active learning model called the Human-Augmenting Labeling System (HALS) [279] was developed to increase data efficien


## Quote


A very general approach, ActiveLab can be used: with any type of classifier model (or ensemble of multiple models) and data modality, for active learning with multiple annotators where the set of annotators changes over time, for traditional active learning where each example is labeled at most once (Appendix D), and for active label cleaning where all data is already labeled by at least one annotator

These models can be used as an assistive tool, automatically annotating the data, where the user can focus more on checking the actual annotations. This can speed up the whole annotation process, making the data labelling more effective.


## Resultats


L'étude démontre l'efficacité d'une méthodologie d'annotation hybride, combinant l'usage des modèles de langage à très grande échelle (LLM) et l'expertise humaine, pour améliorer la classification de texte. Les résultats obtenus sur trois ensembles de données distincts montrent que cette approche est adaptable à différentes complexités de classification tout en réduisant les coûts par rapport aux méthodes humaines seules. Les seuils de confiance des modèles LLM jouent un rôle clé dans la sélection des échantillons à annoter manuellement, ce qui permet de reproduire les principes de l'apprentissage actif. De plus, la validation par proxy s'est révélée être un indicateur fiable de la qualité globale des données, renforçant la robustesse de l'approche.


## Synthese


Ce document présente un tutoriel de pointe consacré aux stratégies hybrides d'annotation de données combinant humains et modèles de langage (LLM), destiné aux praticiens en NLP issus de la recherche et de l'industrie. L'objectif est de présenter les fondements de la génération de données synthétiques, de l'active learning et du labeling hybride, tout en discutant de leurs avantages, limites et cas d'usage concrets. Le format proposé est une session en présentiel d'une demi-journée, structurée en sept parties, incluant un atelier pratique de 30 minutes sur Google Colab permettant d'implémenter une annotation hybride combinant la plateforme de crowdsourcing Toloka et le prompting/fine-tuning d'un LLM sur un jeu de données de classification multiclasse. S'agissant d'une proposition de tutoriel et non d'une étude empirique, aucun résultat quantitatif n'est rapporté. Les auteurs concluent néanmoins que le maintien d'un humain dans la boucle reste essentiel pour garantir la qualité des annotations, et que les approches hybrides permettent de réduire le budget d'étiquetage tout en améliorant la précision, les bénéfices de ces stratégies l'emportant sur les risques d'une dépendance excessive à l'automatisation.
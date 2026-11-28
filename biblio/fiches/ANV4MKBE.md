# Foundation Models Meet Medical Image Interpretation.



## Resume


Foundation Models Meet Medical Image Interpretation.

Facing challenges such as limited annotated data and insufficient model generalization in medical deep learning, foundation models (FMs) are reshaping the paradigm of medical image interpretation through large-scale pretraining and efficient fine-tuning. Unlike traditional models focused on single modality and task, FMs enable multi-modal representation and task-agnostic transfer, adapting to various downstream applications without extensive annotation or retraining. This paper systematically reviews the research progress on medical FMs, focusing on medical tasks, datasets, and evaluation metrics. It covers key interpretation tasks such as classification, segmentation, generation, and prognosis prediction. At the data level, it integrates multi-source data including 2-dimensional (2D)/3D medical imaging, vision-language data, electronic health records (EHRs), physiological signals, and bioinformatics data, and summarizes the evaluation metrics for each task. On this basis, the paper ca

Foundation Models for Biomedical Image Segmentation: A Survey

Adaptation of Foundation Models for Medical Image Analysis: Strategies, Challenges, and Future Directions

Foundation models (FMs) have emerged as a transformative paradigm in medical image analysis, offering the potential to provide generalizable, task-agnostic solutions across a wide range of clinical tasks and imaging modalities. Their capacity to learn transferable representations from large-scale data has the potential to address the limitations of conventional task-specific models. However, adaptation of FMs to real-world clinical practice remains constrained by key challenges, including domain shifts, limited availability of high-quality annotated data, substantial computational demands, and strict privacy requirements. This review presents a comprehensive assessment of strategies for adapting FMs to the specific demands of medical imaging. We examine approaches such as supervised fine-tuning, domain-specific pretraining, parameter-efficient fine-tuning, self-supervised learning, hybrid methods, and multimodal or cross-modal frameworks. For each, we evaluate reported performance gain

Foundation Models for Volumetric Medical Imaging: Opportunities, Challenges, and Future Directions

Foundation models, known as the large-scale, pretrained models capable of generalizing across diverse tasks, have significantly advanced the field of medical image analysis. While most early applications focused on 2D modalities, the unique challenges and opportunities associated with volumetric medical imaging have recently attracted growing interest. This study provides a comprehensive overview of the current landscape of foundation models tailored for volumetric medical image analysis, with a focus on CT, MRI, and PET imaging. We examine key components of these models, including 3D architectures, training strategies, and supported modalities. In addition, we highlight their contribution to major clinical tasks such as classification and prediction, segmentation, image registration, quality enhancement, and visual question answering. Critical challenges of these models, including high computational cost, limited and less diverse 3D datasets, and domain adaptation, are discussed alongside the promising solutions and future research directions. By synthesizing recent advances in volumetric foundation models and outlining key technical and clinical challenges, this review provides a thorough roadmap toward the development of scalable, generalizable, and clinically applicable AI systems for volumetric medical images.

Language-Guided Segmentation of Medical Images: A Review of Foundation Models.

Vision-language foundation models have transformed medical image segmentation over the past three years. These models pair large image encoders with text prompts, so a single model can segment many anatomical structures, lesion types, and imaging modalities through natural language. This survey reviews vision-language foundation models designed for medical image segmentation. We describe the technical background from contrastive vision-language pretraining to the Segment Anything Model and its medical variants. We propose a three-part taxonomy that covers text-prompt-guided models, large-language-model-embedded architectures, and hybrid frameworks. We examine adaptation strategies such as full fine-tuning, Low-Rank Adaptation, adapters, and prompt engineering. We organize the literature by modality and cover computed tomography, magnetic resonance imaging, pathology, chest radiography, and ultrasound. We discuss clinical uses such as organ segmentation, tumor delineation, and radiother

Foundation models for X-ray interpretation: a narrative review of current techniques and future perspectives in diagnostic imaging.

<h4>Background and objective</h4>The scarcity of high-quality annotated data is a primary bottleneck in developing artificial intelligence (AI) for chest X-ray (CXR) interpretation. Foundation models (FMs), trained on broad datasets via self-supervision, present a transformative solution. This narrative review analyzes the current state of vision and vision-language foundation models (VLFMs) specifically for CXR, evaluating their potential to bridge research and clinical practice through a novel analytical framework.<h4>Methods</h4>Following PRISMA 2020 guidelines, we conducted a narrative review of literature from 2021-2025. We introduced and applied a novel four-pillar analytical taxonomy to structure the field: (I) core model architecture; (II) training framework; (III) clinical application adaptation; and (IV) quality assurance (QA). This framework guided the synthesis of evidence from over 150 studies, enabling a structured analysis of model designs, training paradigms, adaptation

Foundation models for radiology—the position of the AI for Health Imaging (AI4HI) network

Abstract Foundation models are large models trained on big data which can be used for downstream tasks. In radiology, these models can potentially address several gaps in fairness and generalization, as they can be trained on massive datasets without labelled data and adapted to tasks requiring data with a small number of descriptions. This reduces one of the limiting bottlenecks in clinical model construction—data annotation—as these models can be trained through a variety of techniques that require little more than radiological images with or without their corresponding radiological reports. However, foundation models may be insufficient as they are affected—to a smaller extent when compared with traditional supervised learning approaches—by the same issues that lead to underperforming models, such as a lack of transparency/explainability, and biases. To address these issues, we advocate that the development of foundation models should not only be pursued but also accompanied by the

A Review on Medical Image Segmentation: Datasets, Technical Models, Challenges and Solutions

ABSTRACT
                  Medical image segmentation is prerequisite in computer‐aided diagnosis. As the field experiences tremendous paradigm changes since the introduction of foundation models, technicality of deep medical segmentation model is no longer a privilege limited to computer science researchers. A comprehensive educational resource suitable for researchers of broad, different backgrounds such as biomedical and medicine, is needed. This review strategically covers the evolving trends that happens to different fundamental components of medical image segmentation such as the emerging of multimodal medical image datasets, updates on deep learning libraries, classical‐to‐contemporary development in deep segmentation models and latest challenges with focus on enhancing the interpretability and generalizability of model. Last, the conclusion section highlights on future trends in deep medical segmentation that worth further attention and investigations.


## Quote


Foundation models for X-ray interpretation: a narrative review of current techniques and future perspectives in diagnostic imaging.

it remains unclear whether these foundation models can be applied to medical image segmentation due to the essential differences between natural images and medical images

This study evaluates the possibility of using foundation models for image segmentation as a basis for landmarking medical X-rays.

Revue narrative (narrative review) sur les foundation models pour l'interprétation des radiographies thoraciques (X-ray).


## Raw_Conclusion


Together, these components enable effective transfer of video-based foundation models to medical imaging analysis.

Together, these components enable effective transfer of video-based foundation models to medical imaging analysis.


## Table


Tableau: TABLE 5 Recent foundation models and transformer alternatives relevant to medical image analysis.
| Frontiers in Artificial Intelligence |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Model/study | Model category | Primary domain | Methodological contribution | Relevance to medical image | Main limitation |  |  |
|  |  |  |  | analysis |  |  |  |  |  |
| MedSAM (Ma et al., | Medical foundation | Multimodal medical | Adapts the Segment Anything Model to medical | Provides a general-purpose segmentation | Performance | remains | prompt |
| 2024a) | model for promptable | image segmentation | imaging through large-scale medical segmentation | framework across diverse medical modalities and | dependent and requires further external, |
|  | segmentation |  | data and prompt-based segmentation using box or | reduces dependence on task-specific segmentation | multi-center, and clinically oriented |
|  |  |  | point guidance. | model design. | validation. |  |  |  |
| U-Mamba | Transformer alternative | 2D and 3D biomedical | Combines a U-shaped architecture with Mamba | Offers an efficient alternative to attention-based | It is not a pure Transformer model |
| (Ma et al., 2024b) | based on state-space | image segmentation | state-space modules to capture local features and | Transformers for high-resolution and volumetric | and should be interpreted as a long- |
|  | modeling |  | long-range dependencies with linear | medical segmentation tasks. | range modeling alternative rather than a |
|  |  |  | computational complexity. |  | transformer-based architecture. |  |  |
| UNI | Pathology foundation | Computational | Learns transferable histopathology representations | Supports multiple downstream pathology tasks, | Not | primarily | designed | as | a |
| (Chen R. J. et al., | model | pathology and | from large-scale H&E-stained whole-slide images | including tissue classification, retrieval, | segmentation-specific | model; |
| 2024) |  | whole-slide image | using self-supervised ViT-based representation | region-level analysis, and representation transfer. | downstream segmentation requires |
|  |  | analysis | learning. |  | adaptation or coupling with task-specific |
|  |  |  |  |  | heads. |  |  |  |  |
| CONCH (Lu et al., | Vision-language | Computational | Uses contrastive image-text pre-training to align | Enables retrieval, classification, captioning, and | Not a standalone segmentation model; |
| 2024) | pathology foundation | pathology and | histopathology image representations with | more interpretable pathology analysis through | pixel-level or region-level segmentation |
|  | model | image-text learning | biomedical language. | vision-language alignment. | requires additional adaptation. |  |  |


## Raw_Foundation_Models


Foundation models is the generic term used to describe models which can be used on a number of downstream tasks, acting as a common basis [12]. In a way, this term is self-aggrandising [13], but it captures in broad strokes the purpose of their development -acting as a large and ultimately robust model on top of which other applications can be built. While earlier foundation models for image-based tasks were trained using classification objectives [14,12], more recent image foundation models focus on hybrid tasks or self-supervised learning [15,16,17,18]. To highlight their potential popularity in clinical predictive modelling, we note that, recently, Moor et al. proposed in Nature the development of foundation models for "generalist medical artificial intelligence" [19]; in other words, models capable of generating medical insight -explanations, recommendations or, as we explore here, image annotations.

Foundation models is the generic term used to describe models which can be used on a number of downstream tasks, acting as a common basis [12]. In a way, this term is self-aggrandising [13], but it captures in broad strokes the purpose of their development -acting as a large and ultimately robust model on top of which other applications can be built. While earlier foundation models for image-based tasks were trained using classification objectives [14,12], more recent image foundation models focus on hybrid tasks or self-supervised learning [15,16,17,18]. To highlight their potential popularity in clinical predictive modelling, we note that, recently, Moor et al. proposed in Nature the development of foundation models for "generalist medical artificial intelligence" [19]; in other words, models capable of generating medical insight -explanations, recommendations or, as we explore here, image annotations.


## Raw_(Continued)


In addition to general segmentation, foundation models in computational pathology are also rapidly becoming an important direction in medical image analysis. As a general foundational model for pathology images, UNI focuses on learning transferable representations from whole-slide images and can be used for various tasks such as classification, retrieval, clustering, and histological analysis. On the other hand, CONCH, focusing on joint image and language modeling, attempts to strengthen the connection between histological images and text/linguistic information for tasks such as classification, captioning, and image text retrieval. The addition of these models to the present review demonstrates that the research trend in the field of transformers and foundational medical models is not limited to improving classification or segmentation architectures, but is moving toward more general, multi-task, multimodal, and large-scale transferable models (Chen R. J. et al., 2024;Lu et al., 2024).


## Insight


Cadre conceptuel: Dans l’imagerie médicale, l’IA générative et les modèles de fondation élargissent les possibilités de synthèse et de transformation des images, tout en favorisant l’adaptation de modèles à plusieurs tâches cliniques et analytiques. [Unknown](zotero://select/library/items/3VTMAMS8)


## Methodologie


Cet article de position, issu du consensus d'experts techniques et cliniques du réseau AI4HI (EuCanImage, CHAIMELEON, INCISIVE, ProCAncer-I et PRIMAGE), situe les foundation models et les modèles génératifs dans le contexte plus large de l'IA médicale en imagerie radiologique. Si les systèmes d'IA en imagerie médicale démontrent un potentiel réel pour réduire la charge de travail des radiologues et améliorer le parcours patient, notamment via des gains de sensibilité en détection de cancer du sein, en radiologie thoracique ou en contourage radiothérapeutique, ce potentiel reste conditionné à une vigilance accrue sur la robustesse, la généralisabilité et la conformité éthique des modèles. Les auteurs soulignent que les défaillances de généralisation à des jeux de données externes ou à des populations sous-représentées, les biais démographiques différentiels et la stratification cachée constituent des risques majeurs pouvant conduire à un sur- ou sous-traitement selon la direction du biais. Ces limites persistent en partie avec les foundation models, qui peuvent certes réduire le fardeau de l'annotation et améliorer l'équité, mais demeurent affectés par un manque de transparence, des hallucinations et l'oubli catastrophique, en raison notamment des différences structurelles entre images naturelles et images cliniques (taille des jeux de données, dimensionnalité 3D, variabilité inter-observateurs).


## Synthese


Cet article de position, issu du consensus d'experts techniques et cliniques du réseau AI4HI (EuCanImage, CHAIMELEON, INCISIVE, ProCAncer-I et PRIMAGE), situe les foundation models et les modèles génératifs dans le contexte plus large de l'IA médicale en imagerie radiologique. Si les systèmes d'IA en imagerie médicale démontrent un potentiel réel pour réduire la charge de travail des radiologues et améliorer le parcours patient, notamment via des gains de sensibilité en détection de cancer du sein, en radiologie thoracique ou en contourage radiothérapeutique, ce potentiel reste conditionné à une vigilance accrue sur la robustesse, la généralisabilité et la conformité éthique des modèles. Les auteurs soulignent que les défaillances de généralisation à des jeux de données externes ou à des populations sous-représentées, les biais démographiques différentiels et la stratification cachée constituent des risques majeurs pouvant conduire à un sur- ou sous-traitement selon la direction du biais. Ces limites persistent en partie avec les foundation models, qui peuvent certes réduire le fardeau de l'annotation et améliorer l'équité, mais demeurent affectés par un manque de transparence, des hallucinations et l'oubli catastrophique, en raison notamment des différences structurelles entre images naturelles et images cliniques (taille des jeux de données, dimensionnalité 3D, variabilité inter-observateurs).

Cette revue narrative examine l'émergence des foundation models (modèles de fondation) appliqués à l'interprétation des radiographies thoraciques, un domaine en évolution rapide au sein de l'imagerie diagnostique. L'objectif de l'article est de synthétiser les techniques actuelles et de dégager des perspectives d'avenir pour ce type de modèles appliqués à la radiographie thoracique. La méthode repose sur une revue narrative de la littérature, avec une recherche documentaire structurée menée sur PubMed le 15 mars 2025, combinant des termes liés aux foundation models, à la radiographie thoracique et aux méthodes d'apprentissage, restreinte aux articles de revue en anglais publiés entre janvier 2021 et mars 2025. Cette stratégie de recherche ciblée permet de circonscrire un corpus récent et spécifique à l'intersection de ces trois thématiques. L'article s'inscrit ainsi dans une démarche de synthèse qualitative plutôt que systématique, visant à cartographier l'état de l'art et à orienter les développements futurs dans ce champ de l'imagerie médicale computationnelle.


## Discussion


Les modèles de fondation (FMs) constituent, selon les auteurs, un changement de paradigme en analyse d’images médicales (MIA), en raison de leur flexibilité, de leur scalabilité et de leur généralisabilité pour de nombreuses tâches cliniques. Cette revue examine l’évolution architecturale, les stratégies d’adaptation et les enjeux de déploiement conditionnant leur intégration dans les workflows médicaux, depuis les architectures transformer jusqu’aux approches multimodales et d’apprentissage auto-supervisé. Les auteurs soulignent toutefois des limites persistantes : adaptations souvent statiques, gourmandes en données et insuffisamment validées en conditions cliniques. Ils identifient cinq tendances convergentes pour la prochaine génération d’adaptation des FMs — apprentissage continuel, adaptation fédérée préservant la confidentialité, apprentissage auto-supervisé hybride, adaptation data-centrique (données synthétiques et boucles human-in-the-loop), et benchmarking robuste aligné sur la variabilité clinique réelle — marquant un passage de modèles étroitement ajustés et pilotés par les benchmarks vers des systèmes adaptatifs, fiables et cliniquement intégrés. Le progrès dépendrait d’une perspective holistique alliant innovation architecturale et stratégies de déploiement pragmatiques (confidentialité, interprétabilité, robustesse inter-institutions et inter-populations), ainsi que d’une collaboration interdisciplinaire et de protocoles d’évaluation standardisés.

Les modèles de fondation (FMs) constituent, selon les auteurs, un changement de paradigme en analyse d’images médicales (MIA), en raison de leur flexibilité, de leur scalabilité et de leur généralisabilité pour de nombreuses tâches cliniques. Cette revue examine l’évolution architecturale, les stratégies d’adaptation et les enjeux de déploiement conditionnant leur intégration dans les workflows médicaux, depuis les architectures transformer jusqu’aux approches multimodales et d’apprentissage auto-supervisé. Les auteurs soulignent toutefois des limites persistantes : adaptations souvent statiques, gourmandes en données et insuffisamment validées en conditions cliniques. Ils identifient cinq tendances convergentes pour la prochaine génération d’adaptation des FMs — apprentissage continuel, adaptation fédérée préservant la confidentialité, apprentissage auto-supervisé hybride, adaptation data-centrique (données synthétiques et boucles human-in-the-loop), et benchmarking robuste aligné sur la variabilité clinique réelle — marquant un passage de modèles étroitement ajustés et pilotés par les benchmarks vers des systèmes adaptatifs, fiables et cliniquement intégrés. Le progrès dépendrait d’une perspective holistique alliant innovation architecturale et stratégies de déploiement pragmatiques (confidentialité, interprétabilité, robustesse inter-institutions et inter-populations), ainsi que d’une collaboration interdisciplinaire et de protocoles d’évaluation standardisés.

En se concentrant spécifiquement sur l'intersection entre foundation models et radiographie thoracique, cette revue positionne son analyse dans un champ émergent et en évolution rapide de l'imagerie médicale computationnelle. La nature narrative, et non systématique, de la revue implique une synthèse qualitative orientée par le jugement des auteurs plutôt que par une méthodologie exhaustive et reproductible.


## Raw_Introduction


Drawing inspiration from the remarkable achievements of foundation models in natural language processing, researchers at Meta FAIR introduced a versatile foundation model for image segmentation, termed the Segment Anything Model (SAM) [3]. It is widely recognized that foundation models in any domain often confront challenges stemming from limited data diversity. Despite the considerable scale of the dataset utilized to train SAM (referred to as the SA-1B dataset), comprising over one billion masks, the model's performance fell short in medical image segmentation tasks [10]. This shortfall can be attributed in part to the composition of the SA-1B dataset, which primarily comprises photographs of natural scenes captured by cameras, thus lacking the nuanced features characteristic of medical images. In response to this challenge, Ma et al. curated a diverse and extensive medical image segmentation dataset encompassing 15 modalities, upon which they fine-tuned SAM [10]. Their refined model


## Raw_Medical_Segment_Anything_Model


arned features in medical foundation models do not necessarily lead to significant performance improvements when compared to much smaller known models [2]. Effectively and efficiently utilizing foundation models for downstream medical imaging tasks undoubtedly offers significant benefits but also presents substantial challenges.

arned features in medical foundation models do not necessarily lead to significant performance improvements when compared to much smaller known models [2]. Effectively and efficiently utilizing foundation models for downstream medical imaging tasks undoubtedly offers significant benefits but also presents substantial challenges.
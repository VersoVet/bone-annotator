# Large-vocabulary segmentation for medical images with text prompts



## Resume


Large-vocabulary segmentation for medical images with text prompts

Deep learning medical image segmentation

Learning With Context Feedback Loop for Robust Medical Image Segmentation

Interactive image segmentation

Volumetric memory network for interactive medical image segmentation

Progressive medical image annotation with convolutional neural network-based interactive segmentation method

Self-prompting Large Vision Models for Few-Shot Medical Image Segmentation

Medical Image Segmentation with Efficient Use of Annotations and Resources

Language-Guided Segmentation of Medical Images: A Review of Foundation Models.

Vision-language foundation models have transformed medical image segmentation over the past three years. These models pair large image encoders with text prompts, so a single model can segment many anatomical structures, lesion types, and imaging modalities through natural language. This survey reviews vision-language foundation models designed for medical image segmentation. We describe the technical background from contrastive vision-language pretraining to the Segment Anything Model and its medical variants. We propose a three-part taxonomy that covers text-prompt-guided models, large-language-model-embedded architectures, and hybrid frameworks. We examine adaptation strategies such as full fine-tuning, Low-Rank Adaptation, adapters, and prompt engineering. We organize the literature by modality and cover computed tomography, magnetic resonance imaging, pathology, chest radiography, and ultrasound. We discuss clinical uses such as organ segmentation, tumor delineation, and radiother

VR-based annotation assistance system for volumetric medical image segmentation

Learning normalized inputs for iterative estimation in medical image segmentation

An improved algorithm for interactive medical image segmentation based on Intelligent scissors

MedCLIP-SAM: Bridging Text and Image Towards Universal Medical Image Segmentation

Human-Machine Collaboration for Medical Image Segmentation

SLIP: Segmentation with Low-latency Interactive Prompting for 3D Medical Images

PyMIC: A deep learning toolkit for annotation-efficient medical image segmentation

LVIS: A Dataset for Large Vocabulary Instance Segmentation

Active learning with noise modeling for medical image annotation

Visual and structural feature combination in an interactive machine learning system for medical image segmentation

Deep learning and its application to medical image segmentation

Enabling Large Language Models to Generate Text with Citations

An annotation tool for dermoscopic image segmentation


## Raw_Discussion


(2) Automatic prompt generation Prompt augmentation proves an effective strategy for SAM-based methods [65,66]. In this study, we investigate its effectiveness for lesion segmentation under concept-based prompting, using text and/or image exemplars. Our initial results indicate that relying solely on text prompts is insufficient for accurate lesion localization, primarily due to the low contrast of lesions and their visual similarity to surrounding tissues or organs. While combining text prompts with image exemplars significantly improves performance, this approach remains inefficient and potentially impractical in clinical settings, as it requires manual identification of lesion exemplars for each image slice.


## Raw_General_Image_Pretrained


Medical Image Fine-Tuning


## Raw_Consistency_Training


ervised segmentation in medical imaging.


## Raw_Generating_Language_Prompts


Although language prompts enable injecting rich information into VLSMs, manually crafting individual image-specific prompts becomes impractical for large-scale evaluations. Thus, we implement an automated prompt generation system for extensive assessments of medical VLSMs. This involves incorporating semantic concepts such as size, position, color, and specific medical attributes like gender, age, and pathology.

Although language prompts enable injecting rich information into VLSMs, manually crafting individual image-specific prompts becomes impractical for large-scale evaluations. Thus, we implement an automated prompt generation system for extensive assessments of medical VLSMs. This involves incorporating semantic concepts such as size, position, color, and specific medical attributes like gender, age, and pathology.


## Quote


Discuter des orientations de recherche vers une segmentation d’images médicales sans annotations


## Synthese


L'article intitulé *MedCLIP-SAM: Bridging Text and Image Towards Universal Medical Image Segmentation* présente un modèle innovant de segmentation médicale universelle, interagissant via des prompts textuels, en combinant les architectures CLIP et SAM. Le contexte scientifique repose sur la nécessité de développer des modèles de segmentation capables de généraliser à travers différentes modalités d'imagerie médicale sans nécessiter une quantité importante de données annotées. L'objectif principal est de proposer MedCLIP-SAM, un cadre intégrant BiomedCLIP et SAM, ainsi qu’un nouveau critère de perte DHN-NCE pour améliorer le fine-tuning avec des petits jeux de données. Les auteurs ont validé leur modèle sur trois tâches distinctes : la segmentation d’ultrasons mammaires (BUSI), la segmentation de tumeurs cérébrales en IRM, et la détection de nodules pulmonaires en RX thoracique. La population étudiée comprend 866 images issues de trois jeux de données publics. Les résultats principaux montrent que MedCLIP-SAM atteint une précision élevée, particulièrement sur les tâches de segmentation de poumons en RX, avec une amélioration significative par rapport aux méthodes existantes. L’utilisation de gScoreCAM, une technique de cartographie de pertinence adaptée à l’imagerie médicale, a permis d’obtenir des cartes de saliency plus précises. Cependant, les performances sont moins optimales sur les images d’ultrasons et les IRM cérébrales, ce qui soulève des limites liées à la complexité des contrastes et à la nature tridimensionnelle de certaines modalités. Les auteurs soulignent que leur modèle est un pas en avant vers la segmentation médicale universelle, mais qu’une validation sur un plus grand éventail de tâches et de modalités est nécessaire. Les implications cliniques potentielles incluent l’usage éducatif interactif et l’intégration dans des systèmes d’aide à la décision. Les limites principales incluent la faible diversité des tâches testées, la dépendance aux mots-clés simples pour la génération de prompts, et la nécessité de valider davantage le modèle dans des contextes cliniques réels.

L'objectif principal de l'étude est de développer un modèle de segmentation d'images X-ray, FluoroSAM, capable de comprendre des prompts en langage naturel et de s'adapter à une grande variété de scénarios médicaux. Dans un contexte où les modèles de segmentation visuelle traditionnels se basent principalement sur des prompts visuels (points, boîtes), l'intégration de prompts textuels représente une avancée significative. L'hypothèse testée est que FluoroSAM, grâce à son entraînement sur des données synthétiques et à sa capacité d'interprétation du langage naturel, pourra outperformer les modèles existants dans des contextes diagnostiques et interventionnels. L'étude vise également à évaluer la généralisabilité du modèle sur des images réelles, malgré un entraînement sur des données synthétiques.
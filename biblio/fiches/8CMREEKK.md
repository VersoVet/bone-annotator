# A SAM based Tool for Semi-Automatic Food Annotation



## Resume


A SAM based Tool for Semi-Automatic Food Annotation

The advancement of artificial intelligence (AI) in food and nutrition research is hindered by a critical bottleneck: the lack of annotated food data. Despite the rise of highly efficient AI models designed for tasks such as food segmentation and classification, their practical application might necessitate proficiency in AI and machine learning principles, which can act as a challenge for non-AI experts in the field of nutritional sciences. Alternatively, it highlights the need to translate AI models into user-friendly tools that are accessible to all. To address this, we present a demo of a semi-automatic food image annotation tool leveraging the Segment Anything Model (SAM). The tool enables prompt-based food segmentation via user interactions, promoting user engagement and allowing them to further categorise food items within meal images and specify weight/volume if necessary. Additionally, we release a fine-tuned version of SAM's mask decoder, dubbed MealSAM, with the ViT-B backbon

PDF - A SAM based Tool for Semi-Automatic Food Annotatio...

The advancement of artificial intelligence (AI) in food and nutrition research is hindered by a critical bottleneck: the lack of annotated food data. Despite the rise of highly efficient AI models designed for tasks such as food segmentation and classification, their practical application might necessitate proficiency in AI and machine learning principles, which can act as a challenge for non-AI experts in the field of nutritional sciences. Alternatively, it highlights the need to translate AI models into user-friendly tools that are accessible to all. To address this, we present a demo of a semiautomatic food image annotation tool leveraging the Segment Anything Model (SAM) [15]. The tool enables prompt-based food segmentation via user interactions, promoting user engagement and allowing them to further categorise food items within meal images and specify weight/volume if necessary. Additionally, we release a finetuned version of SAM's mask decoder, dubbed MealSAM, with the ViT-B backbone tailored specifically for food image segmentation. Our objective is not only to contribute to the field by encouraging participation, collaboration, and the gathering of more annotated food data but also to make AI technology available for a broader audience by translating AI into practical tools.

An interactive tool for semi-automated leaf annotation

An interactive tool for manual, semi-automatic and automatic video annotation

Semantic Image Segmentation Annotation Refinement Using SAM

ByLabel: A Boundary Based Semi-Automatic Image Annotation Tool

Semi-automatic video semantic annotation based on active learning


## Quote


we present food image annotation tool that leverages a powerful prompt-based segmentation model (SAM) for seamless, user-friendly segmentation and categorisation, with optional weight/volume annotation of food items

The tool allows for optional weight/volume annotation of food items for quantitative analyses.

Future plans include supporting larger versions of Meal-SAM and allowing annotation at different levels of granularity depending on use cases

In this paper we introduced a labeling tool multiple manual, semi-automatic, and fully automatic annotation techniques


## Raw_Introduction


We acknowledge the labor-intensive nature of manually segmenting or annotating food items on a plate and, therefore, leverage AI's capabilities. Previous research has developed AI tools for imagebased automatic segmentation, focusing primarily on medical images, as described in [19]. It has also been seen that past works have ventured into semi-automatic food segmentation tools [21], but none, Figure 2: MealSAM vs SAM-variants on FoodSeg103 test set in terms of IoU (>=0.5) as a function of the number of clicks -average of three runs to our best knowledge, have been made publicly accessible. Therefore, this work presents a practical food annotation tool to simplify the food annotation tasks, covering segmentation, classification of food items, and, optionally, volume/weight annotation. To promote effective user interaction, we leverage the capabilities of an opensource prompt-driven segmentation model known as the Segment Anything Model (SAM) [15]. SAM receives image inputs alongside pr

Our primary contribution is an open-source tool, supporting not only pretrained versions of SAM but also MealSAM, which is a finetuned version of the SAM's mask decoder with the vision transformer base (ViT-B) backbone. As such, the tool is specifically designed to facilitate AI-driven food annotation. In this demo, we show the tool's capabilities by annotating meal images from the FoodSeg103 test set [33], covering segmentation, classification, and, optionally, weight/volume estimation. Our broader aim is to make AI accessible to a wider audience, including non-AI specialists, which is essential for advancing technology in nutrition research.


## Synthese


Face à la pénurie de données annotées en nutrition, cet article présente un outil semi-automatique d'annotation d'images alimentaires reposant sur le Segment Anything Model (SAM), conçu pour rendre la segmentation, la classification et l'estimation optionnelle du poids/volume des aliments accessibles à des utilisateurs non spécialistes de l'IA, tels que les diététiciens. Les auteurs ont développé MealSAM, une version finetunée du décodeur de masque de SAM (backbone ViT-B), entraînée sur 18 320 masques binaires issus du jeu de données FoodSeg103 avec l'optimiseur Adam et un échantillonnage aléatoire de points comme prompts. L'évaluation quantitative par IoU montre que MealSAM surpasse à la fois la variante ViT-B et la variante plus lourde ViT-L de SAM, tout en étant plus rapide que cette dernière, ce qui en fait le compromis privilégié en termes de vitesse et de précision. Dans l'exemple démontré, l'outil permet une annotation complète d'une image de repas (segmentation, catégorisation, poids/volume) en environ 33 secondes. Les auteurs concluent que cet outil réduit significativement le temps d'annotation manuelle tout en facilitant l'implication d'utilisateurs non experts, et annoncent la diffusion en open source de MealSAM afin de stimuler la collecte collaborative de données alimentaires annotées.

Cette étude explore une solution innovante pour surmonter le défi de la rareté des données annotées dans le domaine de la nutrition, en proposant un outil d'annotation semi-automatique d'images alimentaires basé sur le modèle Segment Anything Model (SAM). L'objectif principal est de rendre l'IA accessible aux non-experts tout en améliorant la qualité et la quantité des données annotées. L'outil intègre une version fine-tunée de SAM, appelée MealSAM, spécifiquement adaptée à la segmentation d'images alimentaires. Cette approche permet une segmentation et classification efficaces, ainsi qu'une annotation optionnelle du poids ou du volume des aliments, facilitant des analyses quantitatives. Le design de l'outil repose sur une interface utilisateur simple, développée en Python avec Tkinter, et intègre des outils de traitement d'images tels que PIL et OpenCV. Les résultats montrent que MealSAM atteint une meilleure moyenne de IoU (Intersection over Union) que les versions ViT-B et ViT-L de SAM, ce qui traduit une amélioration significative de la précision de la segmentation. De plus, l'outil réduit le temps nécessaire à l'annotation manuelle complète des images, ce qui est crucial pour la collecte à grande échelle de données alimentaires. Les implications de cette étude sont importantes pour le domaine de l'évaluation diététique, où la qualité et la quantité des données jouent un rôle central dans la précision des modèles d'IA. Cependant, certaines limites persistent, notamment l'absence de validation humaine des annotations générées et la dépendance à la qualité des images d'entrée. L'ouverture du code source de l'outil vise à encourager la collaboration communautaire et à améliorer continuellement les capacités de l'outil.

L'étude vise à développer un outil semi-automatique d'annotation d'images alimentaires basé sur SAM, incluant une version finetunée du décodeur de masque (MealSAM), afin de pallier le manque de données annotées en nutrition et de rendre l'IA accessible aux non-spécialistes tels que les diététiciens.

L'objectif principal de cette étude est de rendre les modèles d'IA pour l'annotation d'images alimentaires accessibles et utilisables par des non-experts en IA, tout en améliorant la qualité et la quantité des données annotées dans le domaine de la nutrition. Cet objectif est motivé par le défi persistant de la rareté des données annotées dans ce domaine, qui limite l'entraînement et l'évaluation de modèles d'IA. L'hypothèse testée est que l'outil d'annotation semi-automatique, basé sur MealSAM, permettra une segmentation et une annotation plus précises et rapides, facilitant ainsi la collecte à grande échelle de données alimentaires.

L'article présente SAM Med, un outil d'annotation d'images médicales basé sur le modèle Segment-Anything Model (SAM), conçu pour améliorer l'efficacité et l'automatisation de la segmentation d'images. SAM Med se compose de deux modules : SAM assist, qui facilite l'annotation manuelle en utilisant des prompts, et SAM auto, qui génère automatiquement des annotations. L'approche intégrée de SAM Med vise à répondre aux défis spécifiques de la segmentation médicale tout en conservant la flexibilité et la généralisation de SAM.


## Conclusion


L'outil d'annotation semi-automatique basé sur MealSAM améliore la qualité et la vitesse de l'annotation d'images alimentaires. L'outil rend l'IA accessible à un public plus large, y compris aux non-experts en IA. MealSAM est une version fine-tunée de SAM spécifiquement adaptée à la segmentation d'images alimentaires.

L'outil présenté facilite l'annotation d'images alimentaires (segmentation, catégorisation, poids/volume optionnel) de manière conviviale grâce à un modèle de segmentation basé sur des prompts (SAM) MealSAM, version finetunée du décodeur de masque de SAM, est spécifiquement conçue pour la segmentation d'images alimentaires et améliore la qualité par rapport aux variantes pré-entraînées L'outil réduit le temps nécessaire à l'annotation manuelle complète des aliments et encourage l'implication d'utilisateurs non spécialistes en IA L'outil contribue à résoudre le problème de rareté des données annotées dans le domaine de l'évaluation alimentaire Les auteurs prévoient de soutenir des versions plus larges de MealSAM et de permettre une annotation à différents niveaux de granularité En rendant l'outil open-source, les auteurs visent à favoriser une communauté de collaboration pour enrichir les données alimentaires disponibles

SAM Med, a novel framework for medical image annotation, capitalizes on the generalization and zero-shot capabilities of the large vision model SAM. The prompt-learning technique used to train the SAM assist model adapts the downstream medical segmentation task to the capabilities of the original SAM, providing an accurate semi-automatic segmentation tool that requires minimal user interaction. SAM auto, which automatically generates the input prompt, further expedites the annotation process; among different generation strategies investigated, the proposed SAP-Net achieves satisfactory segmentation accuracy. Point-based SAM assist achieved performance quite comparable to fine-tuning approaches such as MedSAM and MSA, while requiring a minimum of just 2 annotated slices instead of fully labeled data. Box-based SAM assist demonstrates compatible performances with various state-of-the-art fully-supervised methods. SAM auto trained with only five annotated slices achieved compatible performance with SAM assist, with average Dice coefficients of 0.84, 0.92 and 0.91 on Kidney-CT, Liver-CT and Lung-CT datasets respectively. The introduced features (including biased Dice loss) improved the baseline (vanilla PANet) from 73.2% to 84.0%. Generalizability is a fundamental characteristic of a medical annotation tool, and leveraging large-scale vision models shows strong potential in the field of medical image annotation. This work represents only an initial step, and further extensive experiments are required to validate the effectiveness of the SAM Med framework in real-world medical annotation scenarios.

SAM Med est un cadre amélioré d'annotation d'images médicales exploitant le grand modèle de vision SAM, composé de SAM assist (semi-automatique) et SAM auto (automatique). Le prompt-learning de SAM assist améliore nettement la segmentation : une précision acceptable est atteinte avec environ cinq points en entrée et seulement 2 coupes annotées. SAM assist basé sur les points atteint des performances comparables à celles des approches de fine-tuning (MedSAM, MSA), qui nécessitent des données entièrement annotées, et SAM assist basé sur les boîtes est comparable à diverses méthodes entièrement supervisées de l'état de l'art. Les coûts en temps (Table 3) montrent que SAM assist est faisable dans une procédure d'annotation avec humain dans la boucle, avec des besoins très faibles en annotation et en calcul par rapport au fine-tuning. La stratégie simple de « prompt propagation » par seuillage donne des résultats insatisfaisants, car elle dépend fortement du critère d'arrêt (sur-segmentation sur le rein, meilleurs résultats sur le foie). SAM auto avec le backbone SAP-Net, entraîné avec seulement cinq coupes annotées, atteint des performances comparables à SAM assist (Dice moyen de 0,84, 0,92 et 0,91 sur Kidney-CT, Liver-CT et Lung-CT) ; les features introduites font passer la baseline (PANet de base) de 73,2 % à 84,0 %. Les auteurs considèrent la généralisabilité comme une caractéristique fondamentale d'un outil d'annotation médicale, et le prompt-learning de SAM assist montre des capacités de généralisation prometteuses. Ce travail n'est qu'une première étape ; des expériences supplémentaires sont nécessaires pour valider SAM Med en situation réelle d'annotation médicale.


## Methodologie


L'étude présente un outil d'annotation semi-automatique d'images alimentaires basé sur le modèle Segment Anything Model (SAM) et une version fine-tunée, MealSAM. L'outil permet la segmentation, la classification et l'annotation optionnelle de poids/volume. Il a été développé en Python, utilisant Tkinter pour l'interface graphique, PIL et OpenCV pour le traitement d'images, et PyTorch pour le backend d'apprentissage automatique. L'outil permet aux utilisateurs d'interagir avec des clics pour guider la segmentation. Les résultats principaux incluent la précision de la segmentation, mesurée par la moyenne de IoU, et la réduction du temps d'annotation manuelle. Les résultats secondaires incluent l'annotation optionnelle du poids/volume. Les méthodes statistiques utilisées incluent des comparaisons de précision entre MealSAM et les versions non fine-tunées de SAM. La durée de suivi n'est pas mentionnée, car il s'agit d'une étude technique et non d'une étude clinique.

L'article présente SAM Med, un outil d'annotation d'images médicales basé sur le modèle Segment-Anything Model (SAM), conçu pour améliorer l'efficacité et l'automatisation de la segmentation d'images. SAM Med se compose de deux modules : SAM assist, qui facilite l'annotation manuelle en utilisant des prompts, et SAM auto, qui génère automatiquement des annotations. L'approche intégrée de SAM Med vise à répondre aux défis spécifiques de la segmentation médicale tout en conservant la flexibilité et la généralisation de SAM.


## Raw_Conclusion


In this work, we present food image annotation tool that leverages a powerful prompt-based segmentation model (SAM) for seamless, user-friendly segmentation and categorisation, with optional weight/volume annotation of food items. We also release the finetuned version of the mask decoder for the base architecture of SAM, MealSAM, specifically designed for food image segmentation. By enabling prompt-based interactions, our tool not only facilitates the generation of accurately annotated food data while reducing the time involved in fully manually annotating food items in images but also encourages the involvement of non-AI specialist users in the process. Our results showcase the tool's efficacy in producing high-quality, detailed annotations, contributing significantly to the field of dietary assessment and offering a solution to the ongoing challenge of data scarcity. Future plans include supporting larger versions of Meal-SAM and allowing annotation at different levels of granularity


## Insight


methodology: L'outil d'annotation intègre une interface utilisateur simple et un modèle fine-tuné, MealSAM, pour faciliter l'annotation semi-automatique.
L'outil a été développé en Python, utilisant Tkinter pour l'interface graphique, PIL et OpenCV pour le traitement d'images, et PyTorch pour le backend d'apprentissage automatique. MealSAM est une version fine-tunée du modèle SAM, spécifiquement adaptée à la segmentation d'images alimentaires. Cette approche permet une interaction utilisateur simple via des clics pour guider la segmentation. L'outil permet également l'annotation optionnelle du poids ou du volume des aliments, ce qui est essentiel pour des analyses quantitatives. La méthodologie intègre des fonctionnalités d'annotation semi-automatique, réduisant ainsi la charge cognitive des utilisateurs non experts.

primary_outcomes: MealSAM améliore la précision de la segmentation et réduit le temps d'annotation manuelle.
Les résultats principaux de l'étude montrent que MealSAM atteint une meilleure moyenne de IoU que les versions ViT-B et ViT-L de SAM, ce qui traduit une segmentation plus précise des images alimentaires. En outre, l'outil réduit le temps nécessaire à l'annotation manuelle complète des images, ce qui est crucial pour la collecte à grande échelle de données alimentaires. Ces améliorations soulignent l'efficacité de l'approche semi-automatique pour la génération de données d'annotation. L'outil permet également l'annotation optionnelle du poids ou du volume des aliments, ce qui est essentiel pour des analyses quantitatives.


## Raw_Prompt-Based_Semi-Automatic_Segmentation


In our annotation tool, prompts are equivalent to user clicks, thereby enhancing user engagement in image annotation. Our tool also allows users to select MealSAM or one of the three different pre-trained SAM model scales. Even though SAM can simultaneously generate multiple masks, we opt not to use this feature as we aim to create a singular mask for each food item for further annotation per food item. Each user interaction, through clicks, must target a specific food item, which is then processed to produce a single mask output. Users can mark desired areas (foreground) for masking with a left click, indicating the regions to be included. When using pre-trained variants of SAM, users can also denote unwanted areas (background) with a right click to mark exclusion from the mask. This approach is beneficial for accurately segmenting complex, layered food items. Upon a mask prediction, users are then prompted to categorise the segmented food/container item within the mask to complete th


## Resultats


Les résultats principaux de l'étude montrent que MealSAM atteint une meilleure moyenne de IoU que les versions ViT-B et ViT-L de SAM, ce qui traduit une segmentation plus précise des images alimentaires. En outre, l'outil réduit le temps nécessaire à l'annotation manuelle complète des images, ce qui est crucial pour la collecte à grande échelle de données alimentaires. L'outil permet également l'annotation optionnelle du poids ou du volume des aliments, ce qui est essentiel pour des analyses quantitatives. Ces améliorations soulignent l'efficacité de l'approche semi-automatique pour la génération de données d'annotation. Les résultats secondaires montrent que l'outil est simple à utiliser et accessible aux non-experts en IA. Enfin, l'ouverture du code source de l'outil vise à encourager la collaboration communautaire et à améliorer continuellement les capacités de l'outil.


## Discussion


Les auteurs présentent un outil d’annotation semi-automatisée pour la gastro-entérologie, fondé sur un flux de travail combinant étapes algorithmiques et manuelles, conçu pour réduire significativement la charge des annotateurs experts et accélérer le processus par rapport aux outils existants. Le cadre proposé répartit l’annotation entre un expert, qui valide quelques images clés, et un non-expert assisté par l’IA pour annoter les trames adjacentes, ce qui permet de diminuer d’un facteur 20 le volume de travail expert sur leurs données tout en préservant une qualité d’annotation très élevée. Les auteurs rapportent une vitesse d’annotation plus que doublée, une précision comparable aux outils de l’état de l’art, et une saturation des gains liés à l’IA autour d’un F1-score d’environ 0,8. Ils publient en outre un logiciel open source comprenant deux interfaces (expert et non-expert) et indiquent que ces résultats soutiennent une amélioration marquée de l’annotation d’images et de vidéos endoscopiques, tout en soulignant les limites de l’étude et des pistes d’extension.
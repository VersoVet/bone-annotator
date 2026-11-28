# OHIF -SAM2: Accelerating Radiology Workflows with Meta Segment Anything Model 2



## Resume


OHIF -SAM2: Accelerating Radiology Workflows with Meta Segment Anything Model 2

OHIF-SAM2: Accelerating Radiology Workflows with Segment Anything Model 2

The release of Segment Anything Models (SAM1 and SAM2) by Meta has significantly influenced various domains, including medical imaging. However, existing implementations of SAM primarily focus on standalone tools that require local installation and configuration, limiting accessibility and ease of use. In this work, we present the web-based extension of SAM2 integrated into the Open Health Imaging Foundation (OHIF) viewer. Our solution supports all SAM2 prompt types, including points and bounding boxes, and enables multi-label predictions. This web-based integration eliminates installation requirements, offering a more user-friendly interface. The implementation is open-source and available at https://github.com/CCI-Bonn/OHIF-SAM2.

RepViT-MedSAM: Efficient Segment Anything in the Medical Images

Medical SAM 2: Segment medical images as video via Segment Anything Model 2

Medical image segmentation plays a pivotal role in clinical diagnostics and treatment planning, yet existing models often face challenges in generalization and in handling both 2D and 3D data uniformly. In this paper, we introduce Medical SAM 2 (MedSAM-2), a generalized auto-tracking model for universal 2D and 3D medical image segmentation. The core concept is to leverage the Segment Anything Model 2 (SAM2) pipeline to treat all 2D and 3D medical segmentation tasks as a video object tracking problem. To put it into practice, we propose a novel \emph{self-sorting memory bank} mechanism that dynamically selects informative embeddings based on confidence and dissimilarity, regardless of temporal order. This mechanism not only significantly improves performance in 3D medical image segmentation but also unlocks a \emph{One-Prompt Segmentation} capability for 2D images, allowing segmentation across multiple images from a single prompt without temporal relationships. We evaluated MedSAM-2 on

Reducing manual workload in CT and MRI annotation with the Segment Anything Model 2.

BACKGROUND: Volumetric segmentation in CT and MRI is valuable for artificial intelligence workflows in radiology, yet creating the large, precisely annotated datasets required for training segmentation models remains laborious. METHODS: Here, we tested in simulation whether the foundation model “Segment Anything Model 2” (SAM 2) can reduce expert annotation workload. In our workflow, annotators provide a single box at the object’s center, and SAM 2 automatically segments the object across slices; annotators then review and correct the masks as needed. Workload reduction was defined as the proportion of SAM 2’s predicted segmentation masks that were accepted without modification. Downstream segmentation models were then trained on the SAM 2-assisted masks and compared with reference models trained on ground truth masks. RESULTS: For femoral bone segmentation in MRI and liver tumor segmentation in CT, 36,614 sagittal and 16,311 axial slices were annotated, with 30% and 53% of SAM 2-gener

Hemo-FS-SAM2: Few-Shot Tuning on Hemorrhage Segmentation of Segment Anything Model 2

Trans-SAM: Transfer Segment Anything Model to medical image segmentation with Parameter-Efficient Fine-Tuning

How Segment Anything Model (Sam) Boost Medical Image Segmentation: A Survey

A review of the Segment Anything Model (SAM) for medical image analysis: Accomplishments and perspectives

Biomedical SAM 2: Segment Anything in Biomedical Images and Videos

Medical image segmentation and video object segmentation are essential for diagnosing and analyzing diseases by identifying and measuring biological structures. Recent advances in natural domain have been driven by foundation models like the Segment Anything Model 2 (SAM-2). To explore the performance of SAM-2 in biomedical applications, we designed three evaluation pipelines for single-frame 2D image segmentation, multi-frame 3D image segmentation and multi-frame video segmentation with varied prompt designs, revealing SAM-2's limitations in medical contexts. Consequently, we developed BioSAM-2, an enhanced foundation model optimized for biomedical data based on SAM-2. Our experiments show that BioSAM-2 not only surpasses the performance of existing state-of-the-art foundation models but also matches or even exceeds specialist models, demonstrating its efficacy and potential in the medical domain.

Segment Anything Model (SAM) for Medical Image Segmentation: A Preliminary Review


## Synthese


Cette étude propose une preuve de concept pour intégrer le Segment Anything Model 2 (SAM 2) dans les flux d'annotation d'imagerie médicale volumétrique (CT et IRM), afin de réduire la charge de travail manuelle inhérente à la délinéation experte requise pour l'entraînement des modèles de segmentation profonde. Le protocole méthodologique repose sur quatre étapes : prétraitement des données, simulation d'un workflow d'annotation assisté par SAM 2 avec des degrés variables d'interaction utilisateur (à partir d'une seule boîte englobante placée sur la coupe centrale d'un objet), entraînement de modèles de segmentation en aval sur les masques ainsi générés, puis évaluation comparative de la réduction de charge de travail et de la performance des modèles par rapport à des modèles entraînés sur des masques de vérité terrain. Cette évaluation a été conduite sur deux cas d'usage représentatifs : la segmentation de l'os fémoral en IRM et celle des tumeurs hépatiques en CT. Les résultats indiquent que SAM 2 réduit substantiellement la charge de travail d'annotation manuelle tout en maintenant la performance des modèles de segmentation en aval, avec respectivement 30 % et 53 % des masques prédits par SAM 2 acceptés sans modification pour l'os fémoral et les tumeurs hépatiques, et des performances de segmentation comparables aux modèles de référence (DSC de 98,5 % contre 98,7 % pour l'os fémoral ; 77,3 % contre 77,0 % pour les tumeurs hépatiques).


## Methodologie


Cette étude propose une preuve de concept pour intégrer le Segment Anything Model 2 (SAM 2) dans les flux d'annotation d'imagerie médicale volumétrique (CT et IRM), afin de réduire la charge de travail manuelle inhérente à la délinéation experte requise pour l'entraînement des modèles de segmentation profonde. Le protocole méthodologique repose sur quatre étapes : prétraitement des données, simulation d'un workflow d'annotation assisté par SAM 2 avec des degrés variables d'interaction utilisateur (à partir d'une seule boîte englobante placée sur la coupe centrale d'un objet), entraînement de modèles de segmentation en aval sur les masques ainsi générés, puis évaluation comparative de la réduction de charge de travail et de la performance des modèles par rapport à des modèles entraînés sur des masques de vérité terrain. Cette évaluation a été conduite sur deux cas d'usage représentatifs : la segmentation de l'os fémoral en IRM et celle des tumeurs hépatiques en CT. Les résultats indiquent que SAM 2 réduit substantiellement la charge de travail d'annotation manuelle tout en maintenant la performance des modèles de segmentation en aval, avec respectivement 30 % et 53 % des masques prédits par SAM 2 acceptés sans modification pour l'os fémoral et les tumeurs hépatiques, et des performances de segmentation comparables aux modèles de référence (DSC de 98,5 % contre 98,7 % pour l'os fémoral ; 77,3 % contre 77,0 % pour les tumeurs hépatiques).


## Insight


methodology: MedSAM-2 traite l'ensemble des tâches de segmentation d'images médicales, en 2D comme en 3D, comme un problème unifié de suivi d'objets vidéo, en s'appuyant sur l'architecture de Segment Anything Model 2 (SAM 2).

methodology: Le modèle Segment Anything Model 2 (SAM 2) de Meta AI, une méthode innovante de segmentation d'images et de vidéos, offre une précision élevée permettant une segmentation fiable des marqueurs sur des séquences continues d'images CBCT.
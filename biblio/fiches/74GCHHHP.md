# Hemo-FS-SAM2: Few-Shot Tuning on Hemorrhage Segmentation of Segment Anything Model 2



## Resume


Hemo-FS-SAM2: Few-Shot Tuning on Hemorrhage Segmentation of Segment Anything Model 2

Trans-SAM: Transfer Segment Anything Model to medical image segmentation with Parameter-Efficient Fine-Tuning

Unlocking the Power of SAM 2 for Few-Shot Segmentation

Segment anything model for few-shot medical image segmentation with domain tuning

OHIF -SAM2: Accelerating Radiology Workflows with Meta Segment Anything Model 2

Sam-Rsp: A New Few-Shot Segmentation Method Based on Segment Anything Model and Rough Segmentation Prompts

Rethinking Few-Shot Medical Image Segmentation by SAM2: A Training-Free Framework with Augmentative Prompting and Dynamic Matching

The reliance on large labeled datasets presents a significant challenge in medical image segmentation. Few-shot learning offers a potential solution, but existing methods often still require substantial training data. This paper proposes a novel approach that leverages the Segment Anything Model 2 (SAM2), a vision foundation model with strong video segmentation capabilities. We conceptualize 3D medical image volumes as video sequences, departing from the traditional slice-by-slice paradigm. Our core innovation is a support-query matching strategy: we perform extensive data augmentation on a single labeled support image and, for each frame in the query volume, algorithmically select the most analogous augmented support image. This selected image, along with its corresponding mask, is used as a mask prompt, driving SAM2's video segmentation. This approach entirely avoids model retraining or parameter updates. We demonstrate state-of-the-art performance on benchmark few-shot medical image

Biomedical SAM 2: Segment Anything in Biomedical Images and Videos

Medical image segmentation and video object segmentation are essential for diagnosing and analyzing diseases by identifying and measuring biological structures. Recent advances in natural domain have been driven by foundation models like the Segment Anything Model 2 (SAM-2). To explore the performance of SAM-2 in biomedical applications, we designed three evaluation pipelines for single-frame 2D image segmentation, multi-frame 3D image segmentation and multi-frame video segmentation with varied prompt designs, revealing SAM-2's limitations in medical contexts. Consequently, we developed BioSAM-2, an enhanced foundation model optimized for biomedical data based on SAM-2. Our experiments show that BioSAM-2 not only surpasses the performance of existing state-of-the-art foundation models but also matches or even exceeds specialist models, demonstrating its efficacy and potential in the medical domain.

Vessel-SAM2: Adapting Segment Anything 2 for Patch-Free Retinal Vessel Segmentation in Ultra-High Resolution Fundus Images

Segment Anything Model (SAM) for Medical Image Segmentation: A Preliminary Review

Towards an automated Segment Anything Model (SAM) for lesion segmentation in oncological PET/CT images


## Quote


we present Few-Shot Segment Anything Model (FSSAM) to appropriately use the matching ability of SAM 2, i.e., convert the matching between different objects (support&query) to that between same objects (query).


## Synthese


Cette étude propose une preuve de concept pour intégrer le Segment Anything Model 2 (SAM 2) dans les flux d'annotation d'imagerie médicale volumétrique (CT et IRM), afin de réduire la charge de travail manuelle inhérente à la délinéation experte requise pour l'entraînement des modèles de segmentation profonde. Le protocole méthodologique repose sur quatre étapes : prétraitement des données, simulation d'un workflow d'annotation assisté par SAM 2 avec des degrés variables d'interaction utilisateur (à partir d'une seule boîte englobante placée sur la coupe centrale d'un objet), entraînement de modèles de segmentation en aval sur les masques ainsi générés, puis évaluation comparative de la réduction de charge de travail et de la performance des modèles par rapport à des modèles entraînés sur des masques de vérité terrain. Cette évaluation a été conduite sur deux cas d'usage représentatifs : la segmentation de l'os fémoral en IRM et celle des tumeurs hépatiques en CT. Les résultats indiquent que SAM 2 réduit substantiellement la charge de travail d'annotation manuelle tout en maintenant la performance des modèles de segmentation en aval, avec respectivement 30 % et 53 % des masques prédits par SAM 2 acceptés sans modification pour l'os fémoral et les tumeurs hépatiques, et des performances de segmentation comparables aux modèles de référence (DSC de 98,5 % contre 98,7 % pour l'os fémoral ; 77,3 % contre 77,0 % pour les tumeurs hépatiques).

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).

Cette étude propose une preuve de concept pour intégrer le Segment Anything Model 2 (SAM 2) dans les flux d'annotation d'imagerie médicale volumétrique (CT et IRM), afin de réduire la charge de travail manuelle inhérente à la délinéation experte requise pour l'entraînement des modèles de segmentation profonde. Le protocole méthodologique repose sur quatre étapes : prétraitement des données, simulation d'un workflow d'annotation assisté par SAM 2 avec des degrés variables d'interaction utilisateur (à partir d'une seule boîte englobante placée sur la coupe centrale d'un objet), entraînement de modèles de segmentation en aval sur les masques ainsi générés, puis évaluation comparative de la réduction de charge de travail et de la performance des modèles par rapport à des modèles entraînés sur des masques de vérité terrain. Cette évaluation a été conduite sur deux cas d'usage représentatifs : la segmentation de l'os fémoral en IRM et celle des tumeurs hépatiques en CT. Les résultats indiquent que SAM 2 réduit substantiellement la charge de travail d'annotation manuelle tout en maintenant la performance des modèles de segmentation en aval, avec respectivement 30 % et 53 % des masques prédits par SAM 2 acceptés sans modification pour l'os fémoral et les tumeurs hépatiques, et des performances de segmentation comparables aux modèles de référence (DSC de 98,5 % contre 98,7 % pour l'os fémoral ; 77,3 % contre 77,0 % pour les tumeurs hépatiques). Cette étude de simulation en quatre étapes démontre que SAM 2, modèle de segmentation promptable généraliste, réduit substantiellement la charge de travail d'annotation manuelle dans des données d'imagerie médicale 3D, tout en préservant la performance des modèles de segmentation en aval, pour deux tâches représentatives : la segmentation de l'os fémoral en IRM et celle des tumeurs hépatiques en CT. Seules les régions inexactes des masques prédits par SAM 2 nécessitaient une correction manuelle, avec 30% des masques acceptés sans modification pour l'os fémoral et 53% pour les tumeurs hépatiques. La performance comparable des modèles entraînés sur des masques assistés par SAM 2 s'explique en partie par le fait que les écarts entre ces masques et la vérité terrain se situent souvent dans la plage de variabilité inter-évaluateurs typique, comme l'illustre le seuil de qualité modéré (DSC 74,0%) proche de la variabilité inter-évaluateurs rapportée pour les tumeurs hépatiques. Bien que le processus d'annotation ait été simulé plutôt que réalisé par des annotateurs humains, le protocole approximait un comportement réaliste, notamment par la variation des prompts en boîte englobante et par des corrections limitées aux erreurs majeures. Les auteurs soulignent des limites, dont l'absence de comparaison avec d'autres modèles de segmentation promptables et le caractère simulé de l'annotation, appelant à des études utilisateurs futures pour valider ces résultats en conditions réelles.


## Methodologie


Cette étude propose une preuve de concept pour intégrer le Segment Anything Model 2 (SAM 2) dans les flux d'annotation d'imagerie médicale volumétrique (CT et IRM), afin de réduire la charge de travail manuelle inhérente à la délinéation experte requise pour l'entraînement des modèles de segmentation profonde. Le protocole méthodologique repose sur quatre étapes : prétraitement des données, simulation d'un workflow d'annotation assisté par SAM 2 avec des degrés variables d'interaction utilisateur (à partir d'une seule boîte englobante placée sur la coupe centrale d'un objet), entraînement de modèles de segmentation en aval sur les masques ainsi générés, puis évaluation comparative de la réduction de charge de travail et de la performance des modèles par rapport à des modèles entraînés sur des masques de vérité terrain. Cette évaluation a été conduite sur deux cas d'usage représentatifs : la segmentation de l'os fémoral en IRM et celle des tumeurs hépatiques en CT. Les résultats indiquent que SAM 2 réduit substantiellement la charge de travail d'annotation manuelle tout en maintenant la performance des modèles de segmentation en aval, avec respectivement 30 % et 53 % des masques prédits par SAM 2 acceptés sans modification pour l'os fémoral et les tumeurs hépatiques, et des performances de segmentation comparables aux modèles de référence (DSC de 98,5 % contre 98,7 % pour l'os fémoral ; 77,3 % contre 77,0 % pour les tumeurs hépatiques).

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).


## Raw_Conclusion


Unlocking the Power of SAM 2 for Few-Shot Segmentation


## Insight


méthodologie: FSSAM utilise les mécanismes de correspondance d'objets de SAM 2 pour faciliter la segmentation few-shot en transformant les objets différents en objets similaires.

methodology: MedSAM-2 traite l'ensemble des tâches de segmentation d'images médicales, en 2D comme en 3D, comme un problème unifié de suivi d'objets vidéo, en s'appuyant sur l'architecture de Segment Anything Model 2 (SAM 2).
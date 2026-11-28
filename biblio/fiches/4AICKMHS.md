# Few-shot Medical Image Segmentation with Cycle-resemblance Attention



## Resume


Few-shot Medical Image Segmentation with Cycle-resemblance Attention

Self-prompting Large Vision Models for Few-Shot Medical Image Segmentation

Boundary-Precise Semi-Supervised Medical Image Segmentation Via Prototypical Mutual Learning and Cyclic Task Consistency

Meta-Learning of NAS for Few-shot Learning in Medical Image Applications

Medical Image Segmentation with Efficient Use of Annotations and Resources

Rethinking Semi-Supervised Medical Image Segmentation: A Variance-Reduction Perspective

Human-Machine Collaboration for Medical Image Segmentation

Few-Shot Adaptation of Training-Free Foundation Model for 3D Medical Image Segmentation

Segment anything model for few-shot medical image segmentation with domain tuning

Hemo-FS-SAM2: Few-Shot Tuning on Hemorrhage Segmentation of Segment Anything Model 2

Deep Learning for Image Segmentation: A Focus on Medical Imaging

PCLMix: Weakly Supervised Medical Image Segmentation via Pixel-Level Contrastive Learning and Dynamic Mix Augmentation

PSAM: Prompt-based Segment Anything Model Adaption for Medical Image Segmentation

LoRA-Tuned Segment Anything Model for Few-Shot Polyp Segmentation in Colonoscopy Images

Gaze Assistance for Efficient Segmentation Correction of Medical Images

Deep learning medical image segmentation

Learning With Context Feedback Loop for Robust Medical Image Segmentation

Deep Interactive Segmentation of Medical Images: A Systematic Review and Taxonomy

Non-Iterative Scribble-Supervised Learning with Pacing Pseudo-Masks for Medical Image Segmentation


## Methodologie


Cet article introduit une méthode de segmentation d'images médicales en few-shot fondée sur un mécanisme d'attention par cycle-ressemblance, motivée par les limites des réseaux à prototypes existants. Les auteurs identifient trois faiblesses des approches prototypiques classiques : la perte d'information spatiale lors de l'agrégation par pooling, l'absence de prise en compte des relations inter-classes, et une interaction insuffisante entre les caractéristiques support et query durant l'entraînement. Pour y remédier, ils proposent le Cycle-Resemblance Attention Prototype Network (CRAPNet), qui compare la similarité entre paires de pixels appariées de façon cycle-consistante entre images support et query, construisant ainsi une connexion support-query-support. Ce module s'appuie sur des opérations non locales, considérant les paires d'images support/query comme une séquence structurée analogue à un flux vidéo interrompu, afin de mieux préserver l'information spatiale et d'améliorer l'interaction entre les deux branches du réseau.

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).


## Synthese


Cet article introduit une méthode de segmentation d'images médicales en few-shot fondée sur un mécanisme d'attention par cycle-ressemblance, motivée par les limites des réseaux à prototypes existants. Les auteurs identifient trois faiblesses des approches prototypiques classiques : la perte d'information spatiale lors de l'agrégation par pooling, l'absence de prise en compte des relations inter-classes, et une interaction insuffisante entre les caractéristiques support et query durant l'entraînement. Pour y remédier, ils proposent le Cycle-Resemblance Attention Prototype Network (CRAPNet), qui compare la similarité entre paires de pixels appariées de façon cycle-consistante entre images support et query, construisant ainsi une connexion support-query-support. Ce module s'appuie sur des opérations non locales, considérant les paires d'images support/query comme une séquence structurée analogue à un flux vidéo interrompu, afin de mieux préserver l'information spatiale et d'améliorer l'interaction entre les deux branches du réseau.

Cet article introduit une méthode de segmentation d'images médicales en few-shot fondée sur un mécanisme d'attention par cycle-ressemblance, motivée par les limites des réseaux à prototypes existants. Les auteurs identifient trois faiblesses des approches prototypiques classiques : la perte d'information spatiale lors de l'agrégation par pooling, l'absence de prise en compte des relations inter-classes, et une interaction insuffisante entre les caractéristiques support et query durant l'entraînement. Pour y remédier, ils proposent le Cycle-Resemblance Attention Prototype Network (CRAPNet), qui compare la similarité entre paires de pixels appariées de façon cycle-consistante entre images support et query, construisant ainsi une connexion support-query-support. Ce module s'appuie sur des opérations non locales, considérant les paires d'images support/query comme une séquence structurée analogue à un flux vidéo interrompu, afin de mieux préserver l'information spatiale et d'améliorer l'interaction entre les deux branches du réseau. L'évaluation expérimentale de CRAPNet, réseau prototype few-shot auto-supervisé intégrant un module Cycle-Resemblance Attention, a été menée par comparaison avec plusieurs méthodes état de l'art (ALPNet, SSL-PANet, SSL-ALPNet, SSL-RPNet) sur les jeux de données Abdominal-CT et Abdominal-MR, selon deux configurations expérimentales distinctes. Les résultats montrent que CRAPNet surpasse globalement l'ensemble des méthodes de référence, à l'exception de SSL-ALPNet sur les catégories rate et foie du jeu de données Abdominal-CT. Sur le jeu de données Abdominal-MR, CRAPNet obtient une amélioration moyenne significative par rapport à la meilleure baseline, de 0.95% en configuration 1 et de 2.5% en configuration 2, un écart de performance attribué à la meilleure qualité d'image de l'IRM comparée au CT. L'analyse qualitative des segmentations confirme ces résultats quantitatifs, CRAPNet produisant des prédictions plus précises, notamment au niveau des frontières d'organes tels que le rein gauche, ainsi que pour la rate et le foie sur les images IRM. Les auteurs concluent en présentant CRAPNet, une méthode prototype-based introduisant un module Cycle-Resemblance Attention (CRA) destiné à exploiter pleinement les relations pixel à pixel entre images query et support en segmentation médicale few-shot. Ce module permet de préserver les relations spatiales entre support et query, répondant ainsi au problème de perte d'information spatiale inhérent aux réseaux prototypiques classiques. Sur le dataset abdominal-CT, la méthode proposée atteint une amélioration de plus de 10% du score de Dice moyen sur l'ensemble des labels par rapport à l'état de l'art. Les études d'ablation confirment la contribution de chaque composant du réseau, les auteurs concluant que leur approche constitue une solution intuitive et efficace pour la segmentation sémantique d'images médicales en contexte de données annotées limitées.

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).

Cette étude expérimentale propose un cadre de segmentation médicale few-shot fondé sur SAM2, dans lequel les volumes 3D sont traités comme des séquences de tranches 2D afin d’exploiter les capacités de propagation vidéo du modèle. À partir d’une image support annotée, la méthode génère de nombreuses augmentations, sélectionne pour chaque tranche requête l’exemple augmenté le plus analogue, puis insère son image et son masque comme prompt de masque dans la séquence. Cette approche ne nécessite ni mise à jour des paramètres, ni réentraînement, ni modification architecturale de SAM2, ce qui limite les besoins en annotations et les coûts de calcul liés à l’adaptation. Selon les auteurs, elle dépasse les méthodes de l’état de l’art en score Dice de 1,50 % sur Synapse-CT, de 0,40 % sur CHAOS-MRI et de 5,39 % sur CMR [Unknown](zotero://select/library/items/82VSJEUM).


## Raw_General_Image_Pretrained


Medical Image Fine-Tuning


## Raw_Introduction


Addressing the challenge of limited labeled data availability, researchers have extensively explored few-shot segmentation (FSS) methods in the context of medical imaging [19]. FSS aims to delineate the target in a query image with the assistance of a small number of pixel-wise annotated support images. In general, FSS techniques rely on meta-learning approaches built upon prototype networks [18]. These methods typically involve a two-step process: creating representative prototypes from known classes, then using these to segment new, unseen images. It usually requires substantial labeled training data from known object categories in the first step. However, in medical imaging, such extensive annotations are costly and time-consuming. Therefore, we need to develop new few-shot segmentation methods that do not require large amounts of labeled medical data.

Addressing the challenge of limited labeled data availability, researchers have extensively explored few-shot segmentation (FSS) methods in the context of medical imaging [19]. FSS aims to delineate the target in a query image with the assistance of a small number of pixel-wise annotated support images. In general, FSS techniques rely on meta-learning approaches built upon prototype networks [18]. These methods typically involve a two-step process: creating representative prototypes from known classes, then using these to segment new, unseen images. It usually requires substantial labeled training data from known object categories in the first step. However, in medical imaging, such extensive annotations are costly and time-consuming. Therefore, we need to develop new few-shot segmentation methods that do not require large amounts of labeled medical data.


## Discussion


Les auteurs concluent en présentant CRAPNet, une méthode prototype-based introduisant un module Cycle-Resemblance Attention (CRA) destiné à exploiter pleinement les relations pixel à pixel entre images query et support en segmentation médicale few-shot. Ce module permet de préserver les relations spatiales entre support et query, répondant ainsi au problème de perte d'information spatiale inhérent aux réseaux prototypiques classiques. Sur le dataset abdominal-CT, la méthode proposée atteint une amélioration de plus de 10% du score de Dice moyen sur l'ensemble des labels par rapport à l'état de l'art. Les études d'ablation confirment la contribution de chaque composant du réseau, les auteurs concluant que leur approche constitue une solution intuitive et efficace pour la segmentation sémantique d'images médicales en contexte de données annotées limitées.
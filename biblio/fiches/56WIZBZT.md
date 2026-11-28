# Iterative Pseudo-Labeling with Deep Feature Annotation and Confidence-Based Sampling



## Resume


Iterative Pseudo-Labeling with Deep Feature Annotation and Confidence-Based Sampling

PDF - Iterative Pseudo-Labeling with Deep Feature Annota...

Training deep neural networks is challenging when large and annotated datasets are unavailable. Extensive manual annotation of data samples is time-consuming, expensive, and error-prone, notably when it needs to be done by experts. To address this issue, increased attention has been devoted to techniques that propagate uncertain labels (also called pseudo labels) to large amounts of unsupervised samples and use them for training the model. However, these techniques still need hundreds of supervised samples per class in the training set and a validation set with extra supervised samples to tune the model. We improve a recent iterative pseudo-labeling technique, Deep Feature Annotation (DeepFA), by selecting the most confident unsupervised samples to iteratively train a deep neural network. Our confidence-based sampling strategy relies on only dozens of annotated training samples per class with no validation set, considerably reducing user effort in data annotation. We first ascertain the best configuration for the baseline -a self-trained deep neural network -and then evaluate our confidence DeepFA for different confidence thresholds. Experiments on six datasets show that DeepFA already outperforms the self-trained baseline, but confidence DeepFA can considerably outperform the original DeepFA and the baseline.

Iterative Confidence-Based Pseudo-Labeling for Semi-Supervised Lung Cancer Segmentation Under Annotation Scarcity

Deep Active Re-Labeling: Toward Noise-Resilient Annotation Efficiency

Adapl: Adaptive Pseudo Labeling for Deep Active Learning in Image Classification

3D Image Annotation using Deep Learning and View-based Image Features

Smart Data Annotation: Accelerating Data Labeling Processes through Deep Learning

Robust image annotation refinement via graph-based learning

Active Learning With Sampling by Uncertainty and Density for Data Annotations

Image Annotation Based on Graph Learning

Supervised Learning of Semantic Classes for Image Annotation and Retrieval

An incremental learning framework combining sample confidence and discrimination with an application to automatic image annotation

Diverse Image Annotation

Learning Weakly Supervised Semantic Segmentation Through Cross-Supervision and Contrasting of Pixel-Level Pseudo-Labels

Active learning based image annotation

Label refinement for noisy annotation in weakly supervised segmentation

Pseudo Label-based Multi-View Annotation for Semi-Supervised Medical Image Segmentation

Image annotation via learning the image-label interrelations

Suggestive Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Iterative annotation to ease neural network training: Specialized machine learning in medical image analysis


## Raw_Introduction


In this work, we improve an iterative meta pseudo-labeling strategy, named Deep Feature Annotation (DeepFA) [15], using the confidence of the auxiliary model used for label propagation to select the unsupervised samples for training the primary model. In DeepFA, the auxiliary model is a combination of the t-SNE projection technique [16] applied to a latent feature space (the last convolutional layer) of the primary model, and a semi-supervised optimum-path forest (OPFSemi) classifier [17]. The primary model is trained with a small supervised set, generating the first latent feature set for label propagation by the auxiliary model. In DeepFA, the auxiliary model propagates labels to all unsupervised samples, similar to [18]. This may increase label propagation errors since unsupervised samples, which are far away from supervised ones, may receive incorrect labels. As OPFSemi has no parameters to optimize, DeepFA does not need an extra validation set with supervised samples.


## Raw_Loss_Function


Iterative Fine-Level Supervision.


## Quote


Annotation-Efficient Deep Learning for Medical Imaging

Annotation-Efficient Deep Learning for Medical Imaging


## Raw_Deep_Feature_Annotation


As a semi-supervised method, DeepFA [20] iteratively repeats three steps -deep feature learning, feature space projection, and pseudo-labeling -as described next (see also Fig. 1).


## Synthese


Cette étude propose une amélioration de la méthode d'annotation itérative DeepFA, appelée conf-DeepFA, en intégrant la confiance du modèle auxiliaire pour sélectionner les échantillons non supervisés les plus fiables. Les résultats montrent que cette approche améliore significativement la précision de classification et de propagation d'étiquettes, notamment avec une quantité très réduite d'échantillons supervisés (1 %). L'extraction de caractéristiques s'avère plus efficace que le fine-tuning dans ce contexte, et l'approche conf-DeepFA s'adapte bien à différents jeux de données, bien que sa performance dépende du seuil de confiance choisi. L'article évalue l'impact de l'échantillonnage basé sur la confiance (confidence sampling) dans le processus itératif de pseudo-annotation avec DeepFA. Les résultats montrent que l'approche conf-DeepFA améliore significativement la précision de classification et de propagation d'étiquettes, en particulier sur les jeux de données les plus complexes. De plus, l'utilisation de VGG-16 en mode d'extraction de caractéristiques (feature extraction) s'avère plus efficace que le fine-tuning dans ce contexte d'apprentissage semi-supervisé.

Cette étude propose une amélioration de la méthode d'annotation itérative DeepFA, appelée conf-DeepFA, en intégrant la confiance du modèle auxiliaire pour sélectionner les échantillons non supervisés les plus fiables. Les résultats montrent que cette approche améliore significativement la précision de classification et de propagation d'étiquettes, notamment avec une quantité très réduite d'échantillons supervisés (1 %). L'extraction de caractéristiques s'avère plus efficace que le fine-tuning dans ce contexte, et l'approche conf-DeepFA s'adapte bien à différents jeux de données, bien que sa performance dépende du seuil de confiance choisi.


## Raw_Related_Work


[5] extend the Core-Set [32] AL algorithm to hand pose estimation with a Bayesian formulation. While we also propose an extension to CoreSet in this paper, our AL strategy relies on geometric intuitions and does not require expensive Bayesian inference. Additionally, [5] estimates 3D pose from a single depth camera, while we take RGB images from multiple calibrated cameras as input. Self-Training and Pseudo-Labeling: Besides active learning, self-training [3, 28,41,48] is another prominent approach to increasing annotation efficiency. Building on the principle of knowledge distillation [13], these methods perform iterative pseudo-labeling and re-training with unlabeled data. For image classification, this paradigm has been shown to improve model generalization and robustness without increasing the amount of human-annotated labels.

[5] extend the Core-Set [32] AL algorithm to hand pose estimation with a Bayesian formulation. While we also propose an extension to CoreSet in this paper, our AL strategy relies on geometric intuitions and does not require expensive Bayesian inference. Additionally, [5] estimates 3D pose from a single depth camera, while we take RGB images from multiple calibrated cameras as input. Self-Training and Pseudo-Labeling: Besides active learning, self-training [3, 28,41,48] is another prominent approach to increasing annotation efficiency. Building on the principle of knowledge distillation [13], these methods perform iterative pseudo-labeling and re-training with unlabeled data. For image classification, this paradigm has been shown to improve model generalization and robustness without increasing the amount of human-annotated labels.


## Methodologie


Cette étude propose une amélioration de la méthode d'annotation itérative DeepFA, appelée conf-DeepFA, en intégrant la confiance du modèle auxiliaire pour sélectionner les échantillons non supervisés les plus fiables. Les résultats montrent que cette approche améliore significativement la précision de classification et de propagation d'étiquettes, notamment avec une quantité très réduite d'échantillons supervisés (1 %). L'extraction de caractéristiques s'avère plus efficace que le fine-tuning dans ce contexte, et l'approche conf-DeepFA s'adapte bien à différents jeux de données, bien que sa performance dépende du seuil de confiance choisi.
# Adapl: Adaptive Pseudo Labeling for Deep Active Learning in Image Classification



## Resume


Adapl: Adaptive Pseudo Labeling for Deep Active Learning in Image Classification

BoostMIS: Boosting Medical Image Semi-supervised Learning with Adaptive Pseudo Labeling and Informative Active Annotation

Active learning based image annotation

Active learning for hierarchical multi-label classification

Deep Active Re-Labeling: Toward Noise-Resilient Annotation Efficiency

Semantic-Gap-Oriented Active Learning for Multilabel Image Annotation

Iterative Pseudo-Labeling with Deep Feature Annotation and Confidence-Based Sampling

DILIE: Deep Internal Learning for Image Enhancement

Suggestive Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Attention, Suggestion and Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Deep learning based active learning technique for data annotation and improve the overall performance of classification models

LabelMe: Online Image Annotation and Applications

Adaptive image denoising using a deep neural network with a noise correction map

Smart Data Annotation: Accelerating Data Labeling Processes through Deep Learning

Effective image annotation via active learning

Diverse Image Annotation

Deep Learning and Data Labeling for Medical Applications

UniSAL: Unified Semi-supervised Active Learning for histopathological image classification.

Histopathological image classification using deep learning is crucial for accurate and efficient cancer diagnosis. However, annotating a large amount of histopathological images for training is costly and time-consuming, leading to a scarcity of available labeled data for training deep neural networks. To reduce human efforts and improve efficiency for annotation, we propose a Unified Semi-supervised Active Learning framework (UniSAL) that effectively selects informative and representative samples for annotation. First, unlike most existing active learning methods that only train from labeled samples in each round, dual-view high-confidence pseudo training is proposed to utilize both labeled and unlabeled images to train a model for selecting query samples, where two networks operating on different augmented versions of an input image provide diverse pseudo labels for each other, and pseudo label-guided class-wise contrastive learning is introduced to obtain better feature representati


## Raw_Active_Learning


Active learning is a machine learning technique that searches the most representative training samples to reduce the label cost [8]. This is very useful when labels are scarce, and has shown to require fewer training data in image categorization [19,20] and soldering defect detection [21]. For example, Wang et al. [19] propose a cost-effective sample selection method to choose many high-confidence samples for deep learning. The goal of these methods is to increase the performance of the classifier with the fewest labeled images. Our goal is different, and we focus on classifying every image under manual confirmation in the shortest time. Recently, active learning is employed to 3D shape classification or annotation. Yi et al. [22] propose an active framework for annotating massive 3D shape datasets. Song et al. [23,24] further realize iterative 3D shape classification by combining active learning and online learning. Our method is inspired by these work, and extending them to support p
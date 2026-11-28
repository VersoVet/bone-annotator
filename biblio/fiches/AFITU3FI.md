# Effective image annotation via active learning



## Resume


Effective image annotation via active learning

PDF - Effective image annotation via active learning...

Images must be annotated to support keyword searches. Sometimes, annotation can he extracted from the surrounding text, but often times, laborious manual annotation cannot he avoided. To minimize effort in manual annotation, we propose using active learning. Active learning selects the most semantically ambiguous images for users to label, and then propagates these labels to the rest of the images. Our experiments on a sample image-dataset show that active learning can drastically reduce manual annotation effort (by as much as 70%) to achieve high annotation accuracy.

Active learning based image annotation

Scalable histopathological image analysis via active learning.

Training an effective and scalable system for medical image analysis usually requires a large amount of labeled data, which incurs a tremendous annotation burden for pathologists. Recent progress in active learning can alleviate this issue, leading to a great reduction on the labeling cost without sacrificing the predicting accuracy too much. However, most existing active learning methods disregard the "structured information" that may exist in medical images (e.g., data from individual patients), and make a simplifying assumption that unlabeled data is independently and identically distributed. Both may not be suitable for real-world medical images. In this paper, we propose a novel batch-mode active learning method which explores and leverages such structured information in annotations of medical images to enforce diversity among the selected data, therefore maximizing the information gain. We formulate the active learning problem as an adaptive submodular function maximization probl

Active learning with noise modeling for medical image annotation

Consistency-based Semi-supervised Evidential Active Learning Framework for Robust Classification of Radiology Images.

Deep learning offers high performance for radiology image classification, but relies on large, expert annotated datasets. Semi-supervised learning and active learning approaches can leverage unlabelled samples and mitigate the annotation burden. Combining these techniques via semi-supervised active learning (SSAL) can compound their benefits, yet the effectiveness of this approach may be hindered by unreliable uncertainty estimation and consistency enforcement. To address these challenges, we propose Consistency-based Semi-supervised Evidential Active Learning (CSEAL). CSEAL is a principled SSAL framework leveraging evidential learning for reliable estimation of predictive uncertainty for consistency enforcement and prioritised sampling. First, we develop evidential counterparts of leading semi-supervised methods with different consistency enforcement mechanisms: Pseudo-labelling, Virtual Adversarial Training, Mean Teacher, and NoTeacher, and demonstrate customisability of CSEAL. Secon

Semi-automatic video semantic annotation based on active learning

Efficient annotation of image data sets for computer vision applications

Minimization of annotation work: diagnosis of mammographic masses via active learning.

The prerequisite for establishing an effective prediction system for mammographic diagnosis is the annotation of each mammographic image. The manual annotation work is time-consuming and laborious, which becomes a great hindrance for researchers. In this article, we propose a novel active learning algorithm that can adequately address this problem, leading to the minimization of the labeling costs on the premise of guaranteed performance. Our proposed method is different from the existing active learning methods designed for the general problem as it is specifically designed for mammographic images. Through its modified discriminant functions and improved sample query criteria, the proposed method can fully utilize the pairing of mammographic images and select the most valuable images from both the mediolateral and craniocaudal views. Moreover, in order to extend active learning to the ordinal regression problem, which has no precedent in existing studies, but is essential for mammogra

When uncertainty guides learning: a highly effective approach to kidney disease classification in CT imaging.

The high cost of expert annotations significantly hinders the advancement of deep learning models for clinical medical imaging. This work introduces an efficient entropy-based active learning framework that achieves outstanding classification performance for renal abnormalities (Normal, Cyst, Stone, Tumor) in CT scans while requiring only a minimal amount of labeled data. The dataset comprises 12,446 CT slices split 70/15/15 into training (8,716), validation (1,865), and test (1,865) partitions via stratified sampling. Starting with only 200 randomly selected images and employing predictive entropy for uncertainty sampling on a pretrained ResNet-50 backbone, the proposed method attains 99.71% ± 0.25% mean test accuracy (95% CI: [99.30, 99.94]) across five independent runs after just six query cycles on the standard 12,446-image CT kidney dataset. Our method uses only 2,000 labeled training images, representing 22.9% of the 8,716-image training partition (a 77.1% reduction in required annotations relative to full supervision of the training set). This performance matches or exceeds prior fully supervised methods trained on the complete labeled training partition while demonstrating substantially improved sample efficiency, particularly in early annotation cycles where entropy-guided selection converges significantly faster than random sampling. Statistical testing across five repeated runs confirms that results are stable (Shapiro-Wilk
                    p
                    = 0.148). The framework exhibits exceptional sample efficiency as described by an empirically fitted power-law curve with a fitted exponent of 1.2, and empirically observed uncertainty decay with a rate of 0.92. These results offer both practical insights into annotation efficiency and substantial application value in the medical imaging domain.

Context Aware Image Annotation in Active Learning with Batch Mode

Robust image annotation refinement via graph-based learning

A learning-based hybrid tagging and browsing approach for efficient manual image annotation

Active Learning With Sampling by Uncertainty and Density for Data Annotations

PDF - Active learning based image annotation...

Automatic image annotation is the computer vision task of assigning a set of appropriate textual tags to a novel image. The aim is to eventually bridge the semantic gap of visual and textual representations with the help of these tags. This also has applications in designing scalable image retrieval systems and providing multilingual interfaces. Though a wide varieties of powerful machine learning algorithms have been explored for the image annotation problem in the recent past, nearest neighbor techniques still yield superior results to them. A challenge ahead of the present day annotation schemes is the lack of sufficient training data. In this paper, an active Learning based image annotation model is proposed. We leverage the image-toimage and image-to-tag similarities to decide the best set of tags describing the semantics of an image. The advantages of the proposed model includes: (a). It is able to output the variable number of tags for images which improves the accuracy. (b). It is effectively able to choose the difficult samples that needs to be manually annotated and thereby reducing the human annotation efforts. Studies on Corel and IAPR TC-12 datasets validate the effectiveness of this model.

Image annotation via learning the image-label interrelations

Automatic Image Annotation Using Convex Deep Learning Models

Active learning with applications in biomedical document annotation

Cascade active learning for SAR image annotation

Annotation cost-sensitive active learning by tree sampling

Deep learning based active learning technique for data annotation and improve the overall performance of classification models

An Interactive Annotation Method Based on Incremental Learning


## Raw_Interactive_Support_For_Image_Labeling


One line of research aims to provide interactive support for the iterative refinement process [8,32,41,52]. Current works offer such support in two primary ways: First, existing works recommend images for labeling with confident-based approaches or active learning [14,32,33]. For instance, Lu et al. [32] provides the system confidence level to help users quickly and correctly identify the images that need to be inspected. Second, existing approaches use data visualization to assist users in refining annotations more effectively. For example, Bashar et al. [8] introduced EasyClick, an interactive tool that provides real-time feedback via a visualization dashboard, enabling annotators to quickly identify and correct errors.

One line of research aims to provide interactive support for the iterative refinement process [8,32,41,52]. Current works offer such support in two primary ways: First, existing works recommend images for labeling with confident-based approaches or active learning [14,32,33]. For instance, Lu et al. [32] provides the system confidence level to help users quickly and correctly identify the images that need to be inspected. Second, existing approaches use data visualization to assist users in refining annotations more effectively. For example, Bashar et al. [8] introduced EasyClick, an interactive tool that provides real-time feedback via a visualization dashboard, enabling annotators to quickly identify and correct errors.


## Quote


Active learning prioritizes the images to annotate, reducing the cognitive load on the annotators.


## Synthese


L'article présente une méthode d'annotation d'images efficace basée sur l'apprentissage actif, appliquée à un ensemble de 2000 images Corel et provenant d'Internet. L'étude compare trois scénarios d'annotation initiale (0 %, 10 %, 20 %) et trois stratégies de sélection des étiquettes (ordre séquentiel, aléatoire avec remise, aléatoire sans remise). L'apprentissage actif est utilisé pour itérativement sélectionner les images les plus ambiguës, améliorant ainsi la précision du modèle tout en réduisant l'effort d'annotation manuelle. Les résultats montrent que l'apprentissage actif améliore significativement la couverture d'annotation, indépendamment de la méthode de requête utilisée. L'annotation initiale, même faible (0 %), permet d'atteindre une couverture de 80 % après 200 itérations, tandis qu'une annotation initiale de 10 % conduit à 90 % de couverture. Ces résultats soulignent l'efficacité de la combinaison de la propagation d'étiquettes et de l'apprentissage actif pour réduire l'effort d'annotation manuelle. L'article conclut que l'approche en deux étapes, combinant l'apprentissage automatique (SVM-OPC) et l'apprentissage actif intégré au feedback de pertinence, améliore significativement la qualité des annotations d'images. Les résultats montrent que l'ordre d'annotation n'a pas d'impact sur la progression de l'amélioration, ce qui permet une collecte d'annotations efficace par le biais d'un système accessible au public. Les auteurs soulignent également la nécessité d'explorer les problèmes d'évolutivité pour appliquer ces techniques à des bases de données plus grandes.

L'article présente une méthode d'annotation d'images efficace basée sur l'apprentissage actif, appliquée à un ensemble de 2000 images Corel et provenant d'Internet. L'étude compare trois scénarios d'annotation initiale (0 %, 10 %, 20 %) et trois stratégies de sélection des étiquettes (ordre séquentiel, aléatoire avec remise, aléatoire sans remise). L'apprentissage actif est utilisé pour itérativement sélectionner les images les plus ambiguës, améliorant ainsi la précision du modèle tout en réduisant l'effort d'annotation manuelle.


## Methodologie


L'article présente une méthode d'annotation d'images efficace basée sur l'apprentissage actif, appliquée à un ensemble de 2000 images Corel et provenant d'Internet. L'étude compare trois scénarios d'annotation initiale (0 %, 10 %, 20 %) et trois stratégies de sélection des étiquettes (ordre séquentiel, aléatoire avec remise, aléatoire sans remise). L'apprentissage actif est utilisé pour itérativement sélectionner les images les plus ambiguës, améliorant ainsi la précision du modèle tout en réduisant l'effort d'annotation manuelle.
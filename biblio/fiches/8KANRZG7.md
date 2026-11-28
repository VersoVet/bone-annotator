# Efficiency and safety of automated label cleaning on multimodal retinal images.



## Resume


Efficiency and safety of automated label cleaning on multimodal retinal images.

Label noise is a common and important issue that would affect the model's performance in artificial intelligence. This study assessed the effectiveness and potential risks of automated label cleaning using an open-source framework, Cleanlab, in multi-category datasets of fundus photography and optical coherence tomography, with intentionally introduced label noise ranging from 0 to 70%. After six cycles of automatic cleaning, significant improvements are achieved in label accuracies (3.4-62.9%) and dataset quality scores (DQS, 5.1-74.4%). The majority (86.6 to 97.5%) of label errors were accurately modified, with minimal missed (0.5-2.8%) or misclassified (0.4-10.6%). The classification accuracy of RETFound significantly improved by 0.3-52.9% when trained with the datasets after cleaning. We also developed a DQS-guided cleaning strategy to mitigate over-cleaning. Furthermore, external validation on EyePACS and APTOS-2019 datasets boosted label accuracy by 1.3 and 1.8%, respectively. Th

Reliable Label-Efficient Learning for Biomedical Image Recognition.

The use of deep neural networks for biomedical image analysis requires a sufficient number of labeled datasets. To acquire accurate labels as the gold standard, multiple observers with specific expertise are required for both annotation and proofreading. This process can be time-consuming and labor-intensive, making high-quality, and large-annotated biomedical datasets difficult. To address this problem, we propose a deep active learning framework that enables the active selection of both informative queries and reliable experts. To measure the uncertainty of the unlabeled data, a dropout-based strategy is integrated with a similarity criterion for both data selection and random error elimination. To select the reliable labelers, we adopt an expertise estimator to learn the expertise levels of labelers via offline-testing and online consistency evaluation. The proposed method is applied to classification tasks on two types of medical images including confocal endomicroscopy images and

PDF - An Efficient High-Quality Medical Lesion Image Dat...

The rapid development of artificial intelligence has allowed deep learning technology to change our lives and has brought considerable convenience, but deep learning cannot succeed without a sufficient quantity and quality of data. In medical systems, due to the special nature of medical data resources, labeling and screening require professional input from doctors at considerable cost. However, if these data cannot be used effectively, then resources are wasted. To solve this problem, this paper proposes an effective high-quality medical lesion image data labeling method based on active learning, which labels the most representative and high-quality medical image data with artificial assistance. First, we generated subregions for all unlabeled images and predicted their classifications. Second, multifactor calculations were performed on all images. Finally, the values of multiple factors were used to sort all images, and the top-ranked images were selected and labeled with artificial assistance. The above steps were repeated until a suitable number of datasets had been labeled. The experimental results showed that a model trained on the labeled high-quality dataset could achieve the same quality as the model trained on all the data and save a considerable amount of time on manual labeling, which demonstrates the effectiveness of the method. The method ensures that the labeled data are valuable, high quality and rich in information to reduce the labeling workload and avoid wasting data resources.

A survey of image labelling for computer vision applications

Is Complete Labeling Necessary? Understanding Active Learning in Longitudinal Medical Imaging

Detecting changes in longitudinal medical imaging using deep learning requires a substantial amount of accurately labeled data. However, labeling these images is notably more costly and time-consuming than labeling other image types, as it requires labeling across various time points, where new lesions can be minor, and subtle changes are easily missed. Deep Active Learning (DAL) has shown promise in minimizing labeling costs by selectively querying the most informative samples, but existing studies have primarily focused on static tasks like classification and segmentation. Consequently, the conventional DAL approach cannot be directly applied to change detection tasks, which involve identifying subtle differences across multiple images. In this study, we propose a novel DAL framework, named Longitudinal Medical Imaging Active Learning (LMI-AL), tailored specifically for longitudinal medical imaging. By pairing and differencing all 2D slices from baseline and follow-up 3D images, LMI-

An Efficient High-Quality Medical Lesion Image Data Labeling Method Based on Active Learning

The rapid development of artificial intelligence has allowed deep learning technology to change our lives and has brought considerable convenience, but deep learning cannot succeed without a sufficient quantity and quality of data. In medical systems, due to the special nature of medical data resources, labeling and screening require professional input from doctors at considerable cost. However, if these data cannot be used effectively, then resources are wasted. To solve this problem, this paper proposes an effective high-quality medical lesion image data labeling method based on active learning, which labels the most representative and high-quality medical image data with artificial assistance. First, we generated subregions for all unlabeled images and predicted their classifications. Second, multifactor calculations were performed on all images. Finally, the values of multiple factors were used to sort all images, and the top-ranked images were selected and labeled with artificial

PDF - A survey of image labelling for computer vision ap...

Supervised machine learning methods for image analysis require large amounts of labelled training data to solve computer vision problems. The recent rise of deep learning algorithms for recognising image content has led to the emergence of many ad-hoc labelling tools. With this survey, we capture and systematise the commonalities as well as the distinctions between existing image labelling software. We perform a structured literature review to compile the underlying concepts and features of image labelling software such as annotation expressiveness and degree of automation. We structure the manual labelling task by its organisation of work, user interface design options, and user support techniques to derive a systematisation schema for this survey. Applying it to available software and the body of literature, enabled us to uncover several application archetypes and key domains such as image retrieval or instance identification in healthcare or television.

Multi-Label Active Learning Algorithms for Image Classification

Image classification is a key task in image understanding, and multi-label image classification has become a popular topic in recent years. However, the success of multi-label image classification is closely related to the way of constructing a training set. As active learning aims to construct an effective training set through iteratively selecting the most informative examples to query labels from annotators, it was introduced into multi-label image classification. Accordingly, multi-label active learning is becoming an important research direction. In this work, we first review existing multi-label active learning algorithms for image classification. These algorithms can be categorized into two top groups from two aspects respectively: sampling and annotation. The most important component of multi-label active learning is to design an effective sampling strategy that actively selects the examples with the highest informativeness from an unlabeled data pool, according to various information measures. Thus, different informativeness measures are emphasized in this survey. Furthermore, this work also makes a deep investigation on existing challenging issues and future promises in multi-label active learning with a focus on four core aspects: example dimension, label dimension, annotation, and application extension.


## Raw_Need_For_Image_Labelling_And_Image_Labelling_Software


(1) labelling a large set of images in a limited amount of time, (2) supporting the creation of a complete and balanced image dataset, (3) increasing the labelling efficiency, thereby reducing the human workload, (4) assuring and maintaining high accuracy while avoiding label noise, and (5) encoding the extracted knowledge in an efficient and structured way.


## Insight


efficacy: ActiveLab surpasse significativement les méthodes concurrentes d'active learning, en configuration single-model comme en configuration ensemble, sur des données de modalités variées, et se révèle même supérieur à une méthode spécifiquement conçue pour le nettoyage actif de labels (Bernhardt et al., 2022).

methodology: Pour la tâche d'active label cleaning, ActiveLab dépasse même une méthode spécifiquement conçue à cet effet (Bernhardt et al., 2022), ce qui en fait la meilleure méthode évaluée sur cette tâche.

methodology: Pour la tâche de nettoyage actif des labels, ActiveLab surpasse même une méthode dédiée à ce problème (Bernhardt et al., 2022), grâce à une estimation qui intègre le nombre d'annotations disponibles par exemple ainsi que la qualité des annotateurs.

methodology: ActiveLab se révèle être la meilleure méthode pour l'active label cleaning, dépassant même une approche conçue spécifiquement pour cette tâche.

methodology: L'avantage d'ActiveLab en nettoyage de labels provient de sa prise en compte conjointe du nombre d'annotations par exemple et de la qualité des annotateurs, deux facteurs ignorés par les méthodes existantes.


## Raw_Introduction


To solve the above problems with medical data resources, this paper proposes an efficient high-quality medical image data labeling method that uses active learning ideas and artificial assistance to select and label unprocessed multiple disease medical lesion image data. Labeled images are the most representative and have the highest amount of information. Our key contributions are as follows:

In medical image applications, different cases may have different types and numbers of corresponding structures. Therefore, we propose to feed different label pairs randomly into training, one corresponding pair at each iteration for each image pair, so that a minibatch optimisation scheme takes an equal number of image-and label pairs in each minibatch. Considering all the label pairs given an image pair being the conditionally independent data of the likelihood function representing voxel correspondence, the gradient computed from this minibatch is still an unbiased estimator of the gradient of the loss function using the entire training set, as in stochastic gradient descent [15]. Furthermore, large number of manual labels are in general prone to errors and can be difficult to verify thoroughly. To mitigate labelling uncertainty, we sample higher confidence labels more frequently (as described in Section 3). This weights the objective function towards the subset of labels having the


## Quote


ActiveLab est la meilleure méthode pour l'active label cleaning, surpassant même une méthode conçue spécifiquement pour cette tâche (Bernhardt et al., 2022)

ActiveLab est la meilleure méthode pour l'active label cleaning, dépassant même une méthode spécifiquement conçue pour cette tâche (Bernhardt et al., 2022)

L'avantage d'ActiveLab en nettoyage de labels provient de sa prise en compte du nombre d'annotations par exemple et de la qualité des annotateurs, contrairement aux méthodes existantes

Active Label Cleaning (Bernhardt et al., 2022). This approach was recently proposed for efficiently re-labeling an already-labeled dataset with multiple annotators.


## Raw_Collection_And_Cultivation_Of_Epb-Mscs


ibrator and used to determine the labelling efficiency.


## Synthese


L'objectif de cette étude est de développer une nouvelle méthode d'apprentissage actif multi-label, LRMMAL, destinée à optimiser la sélection d'images médicales à annoter en tenant compte simultanément du bruit intrinsèque des images, de l'incertitude des labels et de la corrélation entre labels. Ce travail est motivé par le constat que les méthodes existantes d'apprentissage actif multi-label pour l'annotation d'images médicales ne prennent en compte que l'incertitude et la corrélation de label, en négligeant la qualité intrinsèque (bruit) des images candidates, ce qui peut conduire à sélectionner préférentiellement des exemples informatifs mais dont la qualité d'image compromettrait la fiabilité de l'annotation ou de l'apprentissage. L'hypothèse sous-jacente est qu'une mesure de bruit robuste, indépendante du type et du motif de bruit, combinée aux critères classiques, permettrait d'améliorer l'efficacité globale du processus d'échantillonnage actif. Cette hypothèse est testée sur un cas d'usage concret d'annotation d'organes sur des images CT thoraciques.

L'article vise à concevoir une méthode d'annotation automatique d'images qui soit à la fois précise et rapide, condition jugée nécessaire pour un déploiement dans des applications réelles. Le contexte scientifique qui motive ce travail est le constat que les méthodes antérieures d'annotation d'images modélisent la relation image-label de façon trop simpliste, limitée à une présence ou absence binaire de labels, ce qui restreint leur capacité prédictive. Les auteurs formulent l'hypothèse que l'apprentissage explicite et soigné d'une interrelation image-label, via un cadre de régression combiné à une régularisation label-biased, permettrait d'obtenir une modélisation plus effective et significative que les approches à relations simples, tout en conservant une complexité computationnelle réduite grâce à une résolution en forme close.


## Discussion


Les auteurs interprètent leurs résultats comme démontrant que l'intégration d'une mesure de bruit d'image robuste et indépendante du type de bruit, en complément des critères usuels d'incertitude et de corrélation de label, améliore l'efficacité de la sélection d'exemples dans un cadre d'apprentissage actif multi-label appliqué à l'imagerie médicale. Cette contribution se positionne comme une extension méthodologique des approches classiques d'apprentissage actif multi-label, qui ne considéraient jusque-là que deux dimensions (incertitude et corrélation) sans tenir compte de la qualité intrinsèque des images candidates à l'annotation. La principale limite explicitement reconnue par les auteurs concerne le réglage actuellement manuel des paramètres de pondération entre les trois mesures combinées, dont l'automatisation est annoncée comme perspective de travaux futurs. Par ailleurs, le texte disponible pour cette synthèse ne permet pas d'évaluer la comparaison des résultats de LRMMAL avec la littérature plus large sur l'apprentissage actif en imagerie médicale au-delà des quatre méthodes directement comparées dans l'étude, ni de juger de la robustesse statistique des gains de performance rapportés en l'absence de valeurs chiffrées précises.


## Raw_Domain_Context


The image labeling domain is integral to computer vision applications, enabling supervised machine learning models to recognize and interpret visual data by mapping spatial information in images with semantic labels. This process provides essential training data for computer vision systems used in areas like autonomous driving [8], healthcare diagnostics [6], and even micropalaeontology [11]. While traditional labeling methods are accurate, they are highly labor-intensive, requiring considerable human expertise and time [9]. Current efforts focus on developing interactive labeling tools that support both manual and semi-automated labeling, with enhancements in user interfaces, collaborative features, and gamification elements. Despite advancements, labeling remains a challenging and resource-intensive task, prompting continued research into efficient, scalable methods that can provide high-quality, large-scale annotations [23]. LabelMe [22] is an iconic example. It is a platform where

The image labeling domain is integral to computer vision applications, enabling supervised machine learning models to recognize and interpret visual data by mapping spatial information in images with semantic labels. This process provides essential training data for computer vision systems used in areas like autonomous driving [8], healthcare diagnostics [6], and even micropalaeontology [11]. While traditional labeling methods are accurate, they are highly labor-intensive, requiring considerable human expertise and time [9]. Current efforts focus on developing interactive labeling tools that support both manual and semi-automated labeling, with enhancements in user interfaces, collaborative features, and gamification elements. Despite advancements, labeling remains a challenging and resource-intensive task, prompting continued research into efficient, scalable methods that can provide high-quality, large-scale annotations [23]. LabelMe [22] is an iconic example. It is a platform where


## Raw_Human_Feedback_In_Inductive_Logic_Learning


The overview of our image labeling approach.

The overview of our image labeling approach.


## Raw_Related_Work


In order solve the problem of data resources in the medical field, an efficient high-quality medical image data labeling method was proposed. We use the active learning idea and combine the deep learning model and a certain calculation strategy to label the most representative and high-quality medical images through artificial assistance. The labeled image data are continuously iterated to modify the model with fewer data. Then, we can obtain an excellent model, reduce the workload of labeling, and avoid the waste of data resources.
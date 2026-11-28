# Training Strategies for Radiology Deep Learning Models in Data-limited Scenarios.



## Resume


Training Strategies for Radiology Deep Learning Models in Data-limited Scenarios.

Data-driven approaches have great potential to shape future practices in radiology. The most straightforward strategy to obtain clinically accurate models is to use large, well-curated and annotated datasets. However, patient privacy constraints, tedious annotation processes, and the limited availability of radiologists pose challenges to building such datasets. This review details model training strategies in scenarios with limited data, insufficiently labeled data, and/or limited expert resources. This review discusses strategies to enlarge the data sample, decrease the time burden of manual supervised labeling, adjust the neural network architecture to improve model performance, apply semisupervised approaches, and leverage efficiencies from pretrained models. <b>Keywords:</b> Computer-aided Detection/Diagnosis, Transfer Learning, Limited Annotated Data, Augmentation, Synthetic Data, Semisupervised Learning, Federated Learning, Few-Shot Learning, Class Imbalance.

Foundation Models in Radiology: What, How, When, Why and Why Not

Recent advances in artificial intelligence have witnessed the emergence of large-scale deep learning models capable of interpreting and generating both textual and imaging data. Such models, typically referred to as foundation models, are trained on extensive corpora of unlabeled data and demonstrate high performance across various tasks. Foundation models have recently received extensive attention from academic, industry, and regulatory bodies. Given the potentially transformative impact that foundation models can have on the field of radiology, this review aims to establish a standardized terminology concerning foundation models, with a specific focus on the requirements of training data, model training paradigms, model capabilities, and evaluation strategies. We further outline potential pathways to facilitate the training of radiology-specific foundation models, with a critical emphasis on elucidating both the benefits and challenges associated with such models. Overall, we envisio

Machine Learning/Deep Learning in Medical Image Processing

Foundation models for radiology—the position of the AI for Health Imaging (AI4HI) network

Abstract Foundation models are large models trained on big data which can be used for downstream tasks. In radiology, these models can potentially address several gaps in fairness and generalization, as they can be trained on massive datasets without labelled data and adapted to tasks requiring data with a small number of descriptions. This reduces one of the limiting bottlenecks in clinical model construction—data annotation—as these models can be trained through a variety of techniques that require little more than radiological images with or without their corresponding radiological reports. However, foundation models may be insufficient as they are affected—to a smaller extent when compared with traditional supervised learning approaches—by the same issues that lead to underperforming models, such as a lack of transparency/explainability, and biases. To address these issues, we advocate that the development of foundation models should not only be pursued but also accompanied by the

Feasibility of a deep-learning based anatomical region labeling tool for Cone-Beam Computed Tomography scans in radiotherapy.

Deep Learning and Data Labeling for Medical Applications

Regularized deep learning models for multi-anatomy segmentation in pediatric imaging

<jats:title>Modèles d’apprentissage profond régularisés pour la segmentation multi-anatomie en imagerie pédiatrique</jats:title>
                <jats:p xml:lang="fr">En imagerie médicale, la segmentation basée sur l’apprentissage profond permet de générer automatiquement des modèles anatomiques qui sont cruciaux pour l’évaluation morphologique. Cependant, la rareté des ressources d’imagerie pédiatrique peut entraîner une diminution de la précision et des performances de généralisation des réseaux de segmentation. Pour atténuer ces problèmes, notre première approche consiste en un nouveau schéma d’optimisation exploitant des à priori de formes visant à imposer des prédictions globalement cohérentes et un réseau antagoniste qui encourage des délimitations plus précises. Dans notre deuxième stratégie, nous concevons un nouveau réseau multi-tâche et multi-domaine optimisé sur des ensembles de données d’imagerie multi-anatomie. Pour améliorer la généralisation, nous démêlons les représenta

ENRICHing Medical Imaging Training Sets Enables More Efficient Machine Learning

<jats:title>Abstract</jats:title>
                <jats:sec>
                  <jats:title>Objective</jats:title>
                  
                    Deep learning (DL) has been applied in proofs of concept across biomedical imaging, including across modalities and medical specialties
                    <jats:sup>1–17</jats:sup>
                    . Labeled data is critical to training and testing DL models, but human expert labelers are limited. In addition, DL traditionally requires copious training data, which is computationally expensive to process and iterate over. Consequently, it is useful to prioritize using those images that are most likely to improve a model’s performance, a practice known as instance selection. The challenge is determining how best to prioritize. It is natural to prefer straightforward, robust, quantitative metrics as the basis for prioritization for instance selection. However, in current practice such metrics are not tailored to, and almost never used


## Quote


Furthermore, all recently described deeplearning methods have been designed to perform a single task. To be useful in clinical practice, multiple deep-learning algorithms will need to be combined in a single pipeline to evaluate every possible abnormality in bone and soft tissue on radiographs, similar to the interpretation of the imaging studies by clinical radiologists.

Regarding the issue of lack of training data, It is expected that various techniques of transfer learning will be considered such as training the DL model on large unlabeled image datasets and next transferring the knowledge to train the DL model on a small number of labeled images for the same task.


## Raw_Datasets


2.1 Pretraining Datasets for Radiology Domain Adaptation.


## Raw_Full_Text


T. Mahmood et al.: Recent Advancements and Future Prospects in Active Deep Learning
learning are used, but their implementation remains
constrained.
• Deep learning models face challenges in collecting
medical imaging data that meets clinical standards due to
sensitivity to variations in image accession parameters,
resolution, and patient demographics. This results in
heterogeneity in data, making it difficult for models to
generalize across different data types. Future research
should use cognitive thinking and training techniques
to improve DL-based models’ generalization in medical
image applications.
• The study highlights suboptimal surveillance, transfer
learning, and multi-task learning strategies for improved
classification predictions in limited labeled data.
• This review discusses innovative computer-aided diag-
nosis (CAD) methods for the early detection of
cancerous tumors, focusing on DL-based and hybrid
approaches for tumor prognosis.
• The study addresses challenges in

T. Mahmood et al.: Recent Advancements and Future Prospects in Active Deep Learning
FIGURE 3. The comprehensive array of electromagnetic (EM) scanning methodologies used for monitoring and diagnosing various medical
conditions within the human body.
aids in the diagnosis of physiological processes within
biological tissues. These characteristics are exhibited by
gamma radiation, which has a frequency greater than
1019 hertz and a wavelength less than ten picometers.
MRI and Ultrasound imaging methods are founded on non-
ionizing radiation principles; X-rays, SPECT, CT, and PET
rely on ionizing radiation, as evidenced by prior research [9].
B. OPEN SOURCE DATASETS
Deep learning researchers face challenges in obtaining
sufficient data for training deep learning systems. However,
numerous imaging data sources are available for experiments.
Deep learning segmentation networks require large amounts
of labeled training data, but medical image annotation is
challenging due to the need for med

seases and complex lesions, necessitating
the development of additional DL-based techniques. These
analytical undertakings encompass the identification of
obstacles, the development of predictive models, and other
vital elements that constitute the foundational components
within the context of clinical intelligence-guided decision-
making [32], [33], [34].
This study examines the operational utilization of deep
learning (DL)-based models in medical image analysis,
focusing on critical application domains. It evaluates the
limitations and challenges of DL-based models, including
architectural simplicity, inadequacies in existing training
methodologies, prolonged training periods, unlabeled data
annotation, and countering sample biases. The study also
identifies intricacies associated with DL-based models, such
as reliance on rudimentary deep network architectures,
unexplored potential in extant training methods, and the
complexity of model parameters. The evolution of updated
automatic


## Raw_Dealing_With_Data_Shortage_Problem


In training deep learning models, lack of training data may lead to overfitting [11]. However, acquiring an extensive data set in medical cases is not readily achievable, similar to the situation where abnormal cases are validated with a second expensive imaging modality. Therefore, we propose to use knowledge transferring, transfer learning, and data augmentation techniques to tackle the problem of data shortage and making our networks more generalizable and robust against over-fitting.


## Conclusion


Le deep learning montre une grande promesse en radiologie, avec une diversité d'applications et des performances rapportées dans une variété de tâches de vision par ordinateur L'étape la plus chronophage d'un projet de deep learning est la constitution du dataset (collecte et curation des données structurées ou non structurées), suivie du fine tuning du modèle Les principales limitations sont la disponibilité d'annotations expertes, la mise en commun de données provenant de plusieurs sites, et le besoin de curation des données pour obtenir un dataset de haute qualité L'apprentissage fédéré ou distribué (partage des poids de modèles entraînés localement) pourrait être une solution pour surmonter les préoccupations de confidentialité liées au partage de données à l'échelle multi-institutionnelle


## Insight


methodology: Les algorithmes de deep learning actuellement décrits en imagerie musculosquelettique sont tous conçus pour accomplir une tâche unique, ce qui limite leur utilité clinique et impose de les combiner au sein d'un pipeline unique pour reproduire l'évaluation exhaustive d'un radiologue.

méthodologie: L'approche proposée combine un pré-entraînement général, un instruction tuning, puis un pré-entraînement spécialiste sur des données radiologiques, permettant une adaptation plus efficace des LLM pour des tâches domain-spécifiques.


## Raw_D._Curriculum_Learning


In data curriculum learning, non-uniform sampling of examples or mini-batches from the entire training data, rather than uniform-sampling as in standard deep network training, is used in model training. Therefore, the core tasks are how to rank the training examples and how to guide the order of presentation of examples based on this ranking [133]. Thus, it is flexible to incorporate prior knowledge about the data and task. It has been empirically demonstrated that this learning paradigm is useful in avoiding bad local minima and in achieving better generalization ability [134]. Data curriculum learning has recently been used in several medical applications, especially location and classification tasks [78], [135]- [137] but few in segmentation tasks [138], [139]. To train a deep network for the classification and location of thoracic diseases on chest radiographs, Tang et al. [135] first ranked the training images according to the difficulty (indicated by the severity-levels of the di


## Discussion


Dans la conclusion de cette revue narrative, les auteurs soulignent l’importance de bien comprendre les capacités et les limites des grands modèles de langage (LLM) en radiologie. Ils estiment que le préentraînement sur des données spécifiques à la radiologie demeure peu réaliste pour la plupart des laboratoires et des services à vocation applicative. Ils recommandent plutôt une démarche itérative : optimiser d’abord le prompting de modèles généralistes, enrichir ensuite le contexte par l’apprentissage en contexte et la génération augmentée par récupération (RAG), donner accès à des outils adaptés, puis procéder à un fine-tuning si nécessaire, sous réserve d’une curation rigoureuse des jeux de données. Ils préconisent le déploiement local de modèles ouverts afin de protéger les données sensibles et de favoriser la reproductibilité. Enfin, l’évaluation par des experts humains et la collaboration interdisciplinaire entre radiologues et informaticiens sont présentées comme les piliers d’un développement et d’un usage sûrs et efficaces des LLM en radiologie, tout en rappelant que ces bonnes pratiques doivent être périodiquement réévaluées.

Cette revue narrative synthétise les étapes chronologiques nécessaires à la conduite d'un projet de deep learning en radiologie, depuis la définition de la tâche clinique jusqu'au déploiement et au passage à l'échelle du modèle, en s'appuyant sur un exemple prototypique appliqué aux métastases hépatiques colorectales. Malgré l'accessibilité croissante des solutions techniques, la constitution du jeu de données (collecte, curation de données structurées ou non structurées) demeure l'étape la plus consommatrice de temps, suivie de l'optimisation par ajustement fin du modèle (fine tuning). À l'échelle multi-institutionnelle, le partage de données volumineuses représente une opportunité majeure pour l'entraînement de modèles complexes, mais se heurte à des limites persistantes : disponibilité d'annotations expertes, mise en commun des données entre plusieurs sites, et exigence de curation pour garantir la qualité du jeu de données. Face aux enjeux de confidentialité liés au partage de données, l'apprentissage fédéré (ou distribué) — consistant à entraîner localement plusieurs modèles puis à partager uniquement leurs poids — est présenté comme une stratégie prometteuse pour concilier collaboration multicentrique et protection des données patients.


## Raw_Different_Training_And_Optimization_Techniques


In this section we will discuss about different training and optimization techniques for deep learning models.

In this section we will discuss about different training and optimization techniques for deep learning models.


## Raw_Introduction


The utilization of deep learning in medical image segmentation has become increasingly pivotal, facilitating accurate and automated analysis of medical images. However, traditional deep learning approaches suffer from several limitations, notably the reliance on large-scale labeled datasets and the requirement for training models from scratch, which contribute to exorbitant labeling and computational expenses.

The utilization of deep learning in medical image segmentation has become increasingly pivotal, facilitating accurate and automated analysis of medical images. However, traditional deep learning approaches suffer from several limitations, notably the reliance on large-scale labeled datasets and the requirement for training models from scratch, which contribute to exorbitant labeling and computational expenses.

With the increasing availability of radiological technologies, there is a pressing need for accurate and efficient medical image segmentation to aid the study, diagnosis, and treatment of various medical conditions [29]. Deep learning (DL) techniques have been established as state-of-the-art in the domain, but current methods often face three major limitations, hindering their widespread clinical adoption. First, the lack of large well-annotated data sets is a major bottleneck for DL model development. Second, the lack of interactability and interpretability limits the credence of the methods. Lastly, most trained models are taskand contrast/modality-specific with low flexibility. While many self-and weakly supervised methods [4,8,30] have been proposed to tackle training data efficiency and explainable AI (XAI) methods (e.g., uncertainty estimation [21,19] and saliency map [2,3]) are being actively investigated, cross-domain generalization has been a challenge. Recently, the introduct


## Raw_When_To_Expect_Radiology_Fms?


In developing FMs for radiology, leveraging large-scale, diverse datasets is the foremost critical need for pre-training robust models for analyzing complex tasks. In this section, we will delve into the largest publicly available datasets used for FM pre-training and tuning and discuss the requirements for future datasets.


## Raw_Results


4.6.1 Method. We develop a deep learning model that maps a radiology report directly to the corresponding X-ray image labels.


## Raw_Related_Work_A._Automatic_Image_Annotation


and large-scale image datasets for training process.
# Deep Learning for Video Fluoroscopic Swallowing Study Analysis: A Survey on Classification, Detection, and Segmentation Techniques



## Resume


Deep Learning for Video Fluoroscopic Swallowing Study Analysis: A Survey on Classification, Detection, and Segmentation Techniques

PDF - Deep Learning for Video Fluoroscopic Swallowing St...

Deep learning has significantly advanced the analysis of Video Fluoroscopic Swallowing Study data, an essential diagnostic tool for dysphagia assessment. This review explores recent applications of deep learning across key VFSS analysis tasks, including classification, detection, and segmentation. Classification methods utilizing convolutional neural networks achieve high accuracy, ranging from 91.7% to 95.98%, and Area Under the ROC Curve scores between 0.71 and 0.97, thus enhancing the consistency and reliability of swallowing phase identification. Detection approaches employing advanced deep learning architectures effectively localize anatomical landmarks and temporal swallowing events, reaching Mean Average Precision values of up to 0.89 and tracking errors as low as 2.38 pixels. Segmentation techniques based on variants of U-Net and related architectures accurately delineate critical anatomical regions, with Dice Similarity Coefficients ranging from 0.67 to 0.90. Collectively, these advances substantially improve VFSS interpretation by increasing accuracy, reducing subjective variability, and streamlining clinical workflows. This survey summarizes recent methodologies and discusses strategies for dataset collection and preprocessing, including both proprietary and limited publicly available datasets, discusses ongoing challenges such as computational demands and dataset diversity, and highlights future directions in leveraging deep learning to enhance dysphagia diagnosis and treatment.

Automated detection of chewing movements in videofluoroscopic swallowing studies using deep learning for landmark detection and motion analysis.

Deep Learning for Image Segmentation: A Focus on Medical Imaging

Real-Time Medical Video Denoising with Deep Learning: Application to Angiography.

This paper describes the design, training, and evaluation of a deep neural network for removing noise from medical fluoroscopy videos. The method described in this work, unlike the current standard techniques for video denoising, is able to deliver a result quickly enough to be used in real-time scenarios. Furthermore, this method is able to produce results of a similar quality to the existing industry-standard denoising techniques.

Automatic annotation of cervical vertebrae in videofluoroscopy images via deep learning.

Judging swallowing kinematic impairments via videofluoroscopy represents the gold standard for the detection and evaluation of swallowing disorders. However, the efficiency and accuracy of such a biomechanical kinematic analysis vary significantly among human judges affected mainly by their training and experience. Here, we showed that a novel machine learning algorithm can with high accuracy automatically detect key anatomical points needed for a routine swallowing assessment in real-time. We trained a novel two-stage convolutional neural network to localize and measure the vertebral bodies using 1518 swallowing videofluoroscopies from 265 patients. Our network model yielded high accuracy as the mean distance between predicted points and annotations was 4.20 ± 5.54 pixels. In comparison, human inter-rater error was 4.35 ± 3.12 pixels. Furthermore, 93% of predicted points were less than five pixels from annotated pixels when tested on an independent dataset from 70 subjects. Our model

Detecting Airway Invasion in Variable-Length Videofluoroscopic Swallowing Studies: A Vision Transformer Approach for Oropharyngeal Dysphagia.

<b>Background:</b> Dysphagia from aging, neurodegeneration, structural anomalies, or cognitive decline harms quality of life. The videofluoroscopic swallowing study (VFSS) is the diagnostic gold standard but manual interpretation is labor-intensive and costly, motivating automation. <b>Methods:</b> We introduce a Vision Transformer (ViT) using a temporal sliding window and 3D patch tokenization to capture spatio-temporal dependencies in variable-length VFSS via attention. Training/evaluation used 1154 VFSS sequences from 107 individuals (548 abnormal, 606 normal) with 5-fold cross-validation and comparisons to VGG-16, ResNet-50, EfficientNet-V1/V2, and MobileNet. <b>Results:</b> The ViT achieved 84.37 ± 1.15% accuracy, 90.81 ± 2.11% sensitivity, 79.49 ± 1.66% specificity, 82.94 ± 2.76% precision, 85.68 ± 1.54% F1-score, and AUC 0.878 (5-fold). It outperformed all CNN baselines across metrics; paired <i>t</i>-tests confirmed significant gains (<i>p</i> < 0.05). <b>Conclusions:</b> The p


## Synthese


Cette revue narrative examine les approches de deep learning appliquées à l'analyse de la Video Fluoroscopic Swallowing Study (VFSS), un outil diagnostique de référence pour l'évaluation de la dysphagie et de ses complications, notamment l'aspiration et la pneumonie d'aspiration. Les auteurs structurent les méthodes existantes autour de trois tâches principales — classification, détection et segmentation — en s'appuyant sur des architectures telles que les CNN (VGG, I3D, ResNet), les modèles de détection (SSD, HRNet) et les réseaux de segmentation (U-Net et ses variantes). Sur le plan méthodologique, la modélisation temporelle des séquences vidéo repose historiquement sur les réseaux de neurones récurrents (RNN), tandis que les modèles à base de transformateurs, grâce au mécanisme d'auto-attention, permettent de capturer des dépendances à longue portée sur l'ensemble de la séquence de manière plus efficace. Les auteurs soulignent également que la rareté des jeux de données VFSS accessibles publiquement, liée à des contraintes éthiques et de confidentialité, constitue une limite structurelle majeure pour le développement et la validation de ces modèles.

Cette revue narrative examine les approches de deep learning appliquées à l'analyse de la Video Fluoroscopic Swallowing Study (VFSS), un outil diagnostique de référence pour l'évaluation de la dysphagie et de ses complications, notamment l'aspiration et la pneumonie d'aspiration. Les auteurs structurent les méthodes existantes autour de trois tâches principales — classification, détection et segmentation — en s'appuyant sur des architectures telles que les CNN (VGG, I3D, ResNet), les modèles de détection (SSD, HRNet) et les réseaux de segmentation (U-Net et ses variantes). Sur le plan méthodologique, la modélisation temporelle des séquences vidéo repose historiquement sur les réseaux de neurones récurrents (RNN), tandis que les modèles à base de transformateurs, grâce au mécanisme d'auto-attention, permettent de capturer des dépendances à longue portée sur l'ensemble de la séquence de manière plus efficace. Les auteurs soulignent également que la rareté des jeux de données VFSS accessibles publiquement, liée à des contraintes éthiques et de confidentialité, constitue une limite structurelle majeure pour le développement et la validation de ces modèles. Cette revue narrative souligne que, malgré les avancées notables de l'apprentissage profond dans l'automatisation de la classification, de la détection et de la segmentation en analyse VFSS, plusieurs limitations structurelles freinent son adoption clinique. La rareté des jeux de données publics de grande taille, les déséquilibres de classes affectant la détection d'anomalies rares comme l'aspiration, les exigences computationnelles élevées et le manque d'interprétabilité constituent les principaux obstacles identifiés. Les auteurs préconisent des efforts collaboratifs pour constituer des bases de données VFSS anonymisées à l'échelle de projets comme ImageNet ou MIMIC-III, ainsi que le recours à l'augmentation de données, à la distillation de connaissances et à des méthodes d'explicabilité telles que Grad-CAM. La synthèse conclut que l'intégration de l'apprentissage profond favorise la standardisation des évaluations de la dysphagie et la réduction du temps clinique d'interprétation, tout en appelant au développement de systèmes légers, interprétables et multimodaux pour une adoption clinique élargie.

L'introduction souligne l'importance clinique de l'étude vidéo-fluoroscopique du déglutition (VFSS) dans le diagnostic et le suivi des troubles de la déglutition, tout en mettant en évidence les défis liés à son interprétation manuelle. Les méthodes d'apprentissage profond, notamment la classification, la détection et la segmentation, sont présentées comme des outils prometteurs pour automatiser et améliorer la précision de l'analyse VFSS. Les méthodes sont ensuite organisées selon leurs tâches principales, avec une attention particulière portée aux modèles récurrents et aux modèles basés sur les transformateurs pour capturer les dépendances temporelles dans les séquences vidéo.

L'introduction souligne l'importance clinique de l'étude vidéo-fluoroscopique du déglutition (VFSS) dans le diagnostic et le suivi des troubles de la déglutition, tout en mettant en évidence les défis liés à son interprétation manuelle. Les méthodes d'apprentissage profond, notamment la classification, la détection et la segmentation, sont présentées comme des outils prometteurs pour automatiser et améliorer la précision de l'analyse VFSS. Les méthodes sont ensuite organisées selon leurs tâches principales, avec une attention particulière portée aux modèles récurrents et aux modèles basés sur les transformateurs pour capturer les dépendances temporelles dans les séquences vidéo. L'apprentissage profond a transformé l'analyse de la vidéofluoroscopie de la déglutition (VFSS) en automatisant les tâches de classification, détection et segmentation, améliorant ainsi la précision et l'efficacité diagnostiques. Cependant, des défis persistants, tels que la rareté des données, les déséquilibres de classes et les exigences computationnelles élevées, limitent l'adoption clinique. Des efforts futurs visant à standardiser les bases de données, à améliorer l'interprétabilité des modèles et à optimiser les architectures sont nécessaires pour renforcer la robustesse et l'applicabilité clinique de ces méthodes.


## Methodologie


Cette revue narrative examine les approches de deep learning appliquées à l'analyse de la Video Fluoroscopic Swallowing Study (VFSS), un outil diagnostique de référence pour l'évaluation de la dysphagie et de ses complications, notamment l'aspiration et la pneumonie d'aspiration. Les auteurs structurent les méthodes existantes autour de trois tâches principales — classification, détection et segmentation — en s'appuyant sur des architectures telles que les CNN (VGG, I3D, ResNet), les modèles de détection (SSD, HRNet) et les réseaux de segmentation (U-Net et ses variantes). Sur le plan méthodologique, la modélisation temporelle des séquences vidéo repose historiquement sur les réseaux de neurones récurrents (RNN), tandis que les modèles à base de transformateurs, grâce au mécanisme d'auto-attention, permettent de capturer des dépendances à longue portée sur l'ensemble de la séquence de manière plus efficace. Les auteurs soulignent également que la rareté des jeux de données VFSS accessibles publiquement, liée à des contraintes éthiques et de confidentialité, constitue une limite structurelle majeure pour le développement et la validation de ces modèles.

L'introduction souligne l'importance clinique de l'étude vidéo-fluoroscopique du déglutition (VFSS) dans le diagnostic et le suivi des troubles de la déglutition, tout en mettant en évidence les défis liés à son interprétation manuelle. Les méthodes d'apprentissage profond, notamment la classification, la détection et la segmentation, sont présentées comme des outils prometteurs pour automatiser et améliorer la précision de l'analyse VFSS. Les méthodes sont ensuite organisées selon leurs tâches principales, avec une attention particulière portée aux modèles récurrents et aux modèles basés sur les transformateurs pour capturer les dépendances temporelles dans les séquences vidéo.


## Raw_Evaluations


We present a detailed evaluation of the performance of various deep learning methods applied to VFSS analysis, as outlined in the methods section. The results are organized to provide insights into the effectiveness of these methods across classification, detection, and segmentation. Our focus is on highlighting the strengths and limitations of each approach, discussing their experimental setups, and interpreting their outcomes in the context of automating swallowing studies. By systematically analyzing the results, we aim to provide a comprehensive understanding of the capabilities of these methods in addressing the challenges of video fluoroscopy analysis, paving the way for future advancements in this field.


## Raw_Introduction


In the context of VFSS analysis, deep learning approaches can be categorized into three primary tasks: classification, detection, and segmentation as shown in Fig. 1. Classification involves categorizing video frames or sequences into predefined classes, such as normal, penetration, or aspiration, leveraging models like VGG [13], I3D [14], and ResNet [15]. Detection focuses on identifying specific swallowing events or localizing anatomical landmarks, using architectures such as SSD [16] and HRNet [17] to balance accuracy and efficiency. Segmentation methods delineate anatomical structures and regions of interest, enabling precise tracking of the bolus or hyoid bone, with U-Net [18] and its variants playing a pivotal role in this domain. Together, these methods offer a comprehensive framework for automating VFSS analysis, facilitating a deeper understanding of swallowing mechanics and enhancing diagnostic precision.

The videofluoroscopic swallowing study (VFSS) is considered the gold standard for the diagnosis and monitoring of dysphagia. VFSS involves recording video images using a fluoroscope while patients swallow foods of different viscosities, allowing physicians to observe the trajectories and kinematics of the bolus from the oral phase to the stomach [5][6][7]. These video recordings are subsequently analyzed by experts for diagnostic purposes. Each subject requires multiple recordings for each food consistency, which must be assessed frame-by-frame. Consequently, this process is labor-intensive, necessitating specialized expertise, thereby increasing the cost and reducing the availability of the examination [8].


## Raw_Methods


This study used routinely acquired VFSS examinations to train and test an automated deep learning model that classifies entire studies as normal or abnormal with respect to swallow safety. For each patient, the full fluoroscopic video sequence was collected and preprocessed in a standardized way, then provided to a computer-based pattern recognition system that learns image and motion patterns associated with normal versus abnormal swallowing without any manual frame selection or region of interest annotation by human experts. Methodologically, this corresponds to a binary video classification task that we address using a vision transformer-based architecture adapted to handle 3D patches extracted from the single channel VFSS videos. Unlike standard 2D patch-based vision transformers that model spatial information frame by frame, our approach operates on small spatio-temporal patches that jointly encode spatial appearance and temporal evolution, which are then fed into a transformer en


## Raw_)_Pharyngeal_Phase_Classification


Pharyngeal phase classification is essential in VFSS analysis for identifying critical events during swallowing. Various studies have applied deep learning approaches to automate this task. Lee and Park [36] utilized Inflated 3D ConvNet (I3D) networks to classify the pharyngeal phase in VFSS videos. By extending 2D convolutional filters to 3D, I3D captures both spatial and temporal features, making it well-suited for video data. To improve classification, the authors tested three input modalities: RGB frames, optical flow, and a combined stream (RGB + optical flow). Each modality emphasized different aspects of swallowing dynamics, with pre-trained models on ImageNet and Kinetics [50] datasets ensuring robust feature extraction.


## Quote


For each patient, the full fluoroscopic video sequence was collected and preprocessed in a standardized way, then provided to a computer-based pattern recognition system that learns image and motion patterns associated with normal versus abnormal swallowing without any manual frame selection or region of interest annotation by human experts. Methodologically, this corresponds to a binary video classification task that we address using a vision transformer-based architecture adapted to handle 3D patches extracted from the single channel VFSS videos.

Deep Learning-based Model for Automatic Bone Stromal Cell Segmentation of Fluorescence Microscopy Images


## Raw_Foundations_Of_Deep_Learning_For_Vfss_Analysis


Classification, detection, and segmentation are core tasks in VFSS analysis, often relying on annotated fluoroscopic images or video sequences that capture the dynamic swallowing process. These video sequences highlight structures such as the pharynx, larynx, and bolus pathways, providing essential training data for deep learning models. However, the availability of public VFSS datasets is limited due to privacy concerns associated with medical imaging. As a result, research frequently depends on proprietary datasets acquired under stringent ethical and legal protocols to safeguard patient confidentiality. We also elaborate on data collection processes, emphasizing their importance to model performance and reliability in Section III. Understanding these foundational aspects is critical, as the quality and diversity of the training data directly influence the adaptability and efficacy of the employed network architectures.


## Raw_Deep_Learning_Approaches_In_Vfss_Analysis


The application of deep learning in VFSS analysis has transformed the field by automating critical clinical tasks, including classification, detection, and segmentation. Table 1 summarizes the diverse approaches employed, highlighting the evolution of state-of-the-art architectures in addressing the unique challenges of VFSS data. Classification methods have leveraged models like I3D [36] and VGG16 [8] to identify swallowing phases and events. Detection tasks, such as localizing the hyoid bone or tracking its displacement, utilize architectures like SSD [40] and Full-HRNet [33]. For segmentation, U-Net variants, including U-Net++ [47] and Video-SwinUNet [35], have been widely applied to delineate anatomical structures and regions of interest. These deep learning techniques demonstrate significant progress in capturing both spatial and temporal dynamics, providing robust tools for advancing VFSS analysis and improving clinical outcomes.


## Raw_B._Detection


Detection methods in VFSS analysis, as shown in Fig. 4, focus on identifying anatomical structures and temporal events critical to understanding swallowing mechanics and diagnosing related disorders. These approaches utilize stateof-the-art deep learning frameworks, Table 3, designed to capture both spatial and temporal features in VFSS data. Object detection techniques localize key anatomical landmarks, such as the hyoid bone and larynx, leveraging architectures that balance detection accuracy with computational efficiency. Temporal action localization methods focus on identifying subtle, short-duration swallowing events, often employing coarse-to-fine refinement strategies. Advanced spatiotemporal models, such as 3D CNNs, ResNet3D, and I3D, process sequential video data, while mechanisms like self-attention and bidirectional processing improve tracking and localization accuracy. Normalizing anatomical landmark positions relative to stable reference points ensures robustness across va


## Raw_Segmentation


Segmentation plays a vital role in VFSS analysis, isolating and tracking anatomical structures and regions of interest essential for evaluating swallowing mechanics. By delineating structures such as the hyoid bone, bolus, and pharynx, segmentation techniques enable clinicians to assess movement patterns, detect abnormalities, and understand spatial relationships during swallowing events. In Fig. 5, we provide an overview of how segmentation techniques are employed in VFSS research and in Table 4, we compare the model architectures used for the segmentation task.


## Raw_Conclusion


In this paper, we have provided an in-depth review of deep learning in the application of VFSS, exploring the tasks of classification, detection, and segmentation. We highlighted the strengths and limitations of various deep learning models commonly utilized in VFSS research, emphasizing their significant role in enhancing diagnostic accuracy, consistency, and reliability in the assessment of dysphagia.


## Raw_)_Penetration_And_Aspiration_Detection


The study by Kim et al. [7] proposed a deep learning approach to classify VFSS frames into three categories: normal, penetration, and aspiration. They utilized several CNN architectures, including EfficientNet, MobileNet, Incep-tionV3, and ResNet50, each tailored to capture anatomical and physiological movements during swallowing. Efficient-Net balanced model size and accuracy, MobileNet offered lightweight efficiency for small datasets, InceptionV3 captured multi-scale features, and ResNet50 leveraged residual connections for training stability. By analyzing key frames with high anatomical significance, the models achieved precise categorization of swallowing events, demonstrating the potential of CNNs to automate VFSS analysis.


## Discussion


L'apprentissage profond a transformé l'analyse de la vidéofluoroscopie de la déglutition (VFSS) en automatisant les tâches de classification, détection et segmentation, améliorant ainsi la précision et l'efficacité diagnostiques. Cependant, des défis persistants, tels que la rareté des données, les déséquilibres de classes et les exigences computationnelles élevées, limitent l'adoption clinique. Des efforts futurs visant à standardiser les bases de données, à améliorer l'interprétabilité des modèles et à optimiser les architectures sont nécessaires pour renforcer la robustesse et l'applicabilité clinique de ces méthodes.
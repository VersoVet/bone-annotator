# Reducing annotation effort in muscle MRI segmentation through cross-anatomy learning



## Resume


Reducing annotation effort in muscle MRI segmentation through cross-anatomy learning

Iterative annotation to ease neural network training: Specialized machine learning in medical image analysis

Assisted annotation in Deep LOGISMOS: Simultaneous multi-compartment 3D MRI segmentation of calf muscles.

<h4>Background</h4>Automated segmentation of individual calf muscle compartments in 3D MR images is gaining importance in diagnosing muscle disease, monitoring its progression, and prediction of the disease course. Although deep convolutional neural networks have ushered in a revolution in medical image segmentation, achieving clinically acceptable results is a challenging task and the availability of sufficiently large annotated datasets still limits their applicability.<h4>Purpose</h4>In this paper, we present a novel approach combing deep learning and graph optimization in the paradigm of assisted annotation for solving general segmentation problems in 3D, 4D, and generally n-D with limited annotation cost.<h4>Methods</h4>Deep LOGISMOS combines deep-learning-based pre-segmentation of objects of interest provided by our convolutional neural network, FilterNet+, and our 3D multi-objects LOGISMOS framework (layered optimal graph image segmentation of multiple objects and surfaces) that

Active learning with noise modeling for medical image annotation

An Annotation Sparsification Strategy for 3D Medical Image Segmentation via Representative Selection and Self-Training

Image segmentation is critical to lots of medical applications. While deep learning (DL) methods continue to improve performance for many medical image segmentation tasks, data annotation is a big bottleneck to DL-based segmentation because (1) DL models tend to need a large amount of labeled data to train, and (2) it is highly time-consuming and label-intensive to voxel-wise label 3D medical images. Significantly reducing annotation effort while attaining good performance of DL segmentation models remains a major challenge. In our preliminary experiments, we observe that, using partially labeled datasets, there is indeed a large performance gap with respect to using fully annotated training datasets. In this paper, we propose a new DL framework for reducing annotation effort and bridging the gap between full annotation and sparse annotation in 3D medical image segmentation. We achieve this by (i) selecting representative slices in 3D images that minimize data redundancy and save annotation effort, and (ii) self-training with pseudo-labels automatically generated from the base-models trained using the selected annotated slices. Extensive experiments using two public datasets (the HVSMR 2016 Challenge dataset and mouse piriform cortex dataset) show that our framework yields competitive segmentation results comparing with state-of-the-art DL methods using less than ∼20% of annotated data.

Region-based Active Learning for Reducing Annotation Effort of ECG Waveform Segmentation

A Minimal Annotation Pipeline for Deep Learning Segmentation of Skeletal Muscles.

Translating quantitative skeletal muscle MRI biomarkers into clinics requires efficient automatic segmentation methods. The purpose of this work is to investigate a simple yet effective iterative methodology for building a high-quality automatic segmentation model while minimizing the manual annotation effort. We used a retrospective database of quantitative MRI examinations (n = 70) of healthy and pathological thighs for training a nnU-Net segmentation model. Healthy volunteers and patients with various neuromuscular diseases, broadly categorized as dystrophic, inflammatory, neurogenic, and unlabeled NMDs. We designed an iterative procedure, progressively adding cases to the training set and using a simple visual five-level rating scale to judge the validity of generated segmentations for clinical use. On an independent test set (n = 20), we assessed the quality of the segmentation in 13 individual thigh muscles using standard segmentation metrics-dice coefficient (DICE) and 95% Hausd

A Minimal Annotation Pipeline for Deep Learning Segmentation of Skeletal Muscles.

Translating quantitative skeletal muscle MRI biomarkers into clinics requires efficient automatic segmentation methods. The purpose of this work is to investigate a simple yet effective iterative methodology for building a high-quality automatic segmentation model while minimizing the manual annotation effort. We used a retrospective database of quantitative MRI examinations (n = 70) of healthy and pathological thighs for training a nnU-Net segmentation model. Healthy volunteers and patients with various neuromuscular diseases, broadly categorized as dystrophic, inflammatory, neurogenic, and unlabeled NMDs. We designed an iterative procedure, progressively adding cases to the training set and using a simple visual five-level rating scale to judge the validity of generated segmentations for clinical use. On an independent test set (n = 20), we assessed the quality of the segmentation in 13 individual thigh muscles using standard segmentation metrics-dice coefficient (DICE) and 95% Hausd

A Minimal Annotation Pipeline for Deep Learning Segmentation of Skeletal Muscles.

Translating quantitative skeletal muscle MRI biomarkers into clinics requires efficient automatic segmentation methods. The purpose of this work is to investigate a simple yet effective iterative methodology for building a high-quality automatic segmentation model while minimizing the manual annotation effort. We used a retrospective database of quantitative MRI examinations (n = 70) of healthy and pathological thighs for training a nnU-Net segmentation model. Healthy volunteers and patients with various neuromuscular diseases, broadly categorized as dystrophic, inflammatory, neurogenic, and unlabeled NMDs. We designed an iterative procedure, progressively adding cases to the training set and using a simple visual five-level rating scale to judge the validity of generated segmentations for clinical use. On an independent test set (n = 20), we assessed the quality of the segmentation in 13 individual thigh muscles using standard segmentation metrics-dice coefficient (DICE) and 95% Hausd

Semantic segmentation with less annotation efforts

Annotating Medical Image Data

An integrated iterative annotation technique for easing neural network training in medical image analysis.

Neural networks promise to bring robust, quantitative analysis to medical fields. However, their adoption is limited by the technicalities of training these networks and the required volume and quality of human-generated annotations. To address this gap in the field of pathology, we have created an intuitive interface for data annotation and the display of neural network predictions within a commonly used digital pathology whole-slide viewer. This strategy used a 'human-in-the-loop' to reduce the annotation burden. We demonstrate that segmentation of human and mouse renal micro compartments is repeatedly improved when humans interact with automatically generated annotations throughout the training process. Finally, to show the adaptability of this technique to other medical imaging fields, we demonstrate its ability to iteratively segment human prostate glands from radiology imaging data.

How to select slices for annotation to train best-performing deep learning segmentation models for cross-sectional medical images?

Automated segmentation of medical images heavily relies on the availability of precise manual annotations. However, generating these annotations is often time-consuming, expensive, and sometimes requires specialized expertise (especially for cross-sectional medical images). Therefore, it is essential to optimize the use of annotation resources to ensure efficiency and effectiveness. In this paper, we systematically address the question: "in a non-interactive annotation pipeline, how should slices from cross-sectional medical images be selected for annotation to maximize the performance of the resulting deep learning segmentation models?" We conducted experiments on 4 medical imaging segmentation tasks with varying annotation budgets, numbers of annotated cases, numbers of annotated slices per volume, slice selection techniques, and mask interpolations. We found that:   1) It is almost always preferable to annotate fewer slices per volume and more volumes given an annotation budget. 2)

A Semi-Automatic Magnetic Resonance Imaging Annotation Algorithm Based on Semi-Weakly Supervised Learning.

The annotation of magnetic resonance imaging (MRI) images plays an important role in deep learning-based MRI segmentation tasks. Semi-automatic annotation algorithms are helpful for improving the efficiency and reducing the difficulty of MRI image annotation. However, the existing semi-automatic annotation algorithms based on deep learning have poor pre-annotation performance in the case of insufficient segmentation labels. In this paper, we propose a semi-automatic MRI annotation algorithm based on semi-weakly supervised learning. In order to achieve a better pre-annotation performance in the case of insufficient segmentation labels, semi-supervised and weakly supervised learning were introduced, and a semi-weakly supervised learning segmentation algorithm based on sparse labels was proposed. In addition, in order to improve the contribution rate of a single segmentation label to the performance of the pre-annotation model, an iterative annotation strategy based on active learning was

An annotation tool for dermoscopic image segmentation

Few Slices Suffice: Multi-faceted Consistency Learning with Active Cross-Annotation for Barely-Supervised 3D Medical Image Segmentation

Light mixed‐supervised segmentation for 3D medical image data

Abstract
                  
                    Background
                    Accurate 3D semantic segmentation models are essential for many clinical applications. To train a model for 3D segmentation, voxel‐level annotation is necessary, which is expensive to obtain due to laborious work and privacy protection. To accurately annotate 3D medical data, such as MRI, a common practice is to annotate the volumetric data in a slice‐by‐slice contouring way along principal axes.
                  
                  
                    Purpose
                    In order to reduce the annotation effort in slices, weakly supervised learning with a bounding box (Bbox) was proposed to leverage the discriminating information via a tightness prior assumption. Nevertheless, this method requests accurate and tight Bboxes, which will significantly drop the performance when tightness is not held, that is when a relaxed Bbox is applied. Therefore, there is a need to train a stable model based on relaxed Bbox annotation.
                  
                  
                    Methods
                    This paper presents a mixed‐supervised training strategy to reduce the annotation effort for 3D segmentation tasks. In the proposed approach, a fully annotated contour is only required for a single slice of the volume. In contrast, the rest of the slices with targets are annotated with relaxed Bboxes. This mixed‐supervised method adopts fully supervised learning, relaxed Bbox prior, and contrastive learning during the training, which ensures the network exploits the discriminative information of the training volumes properly. The proposed method was evaluated on two public 3D medical imaging datasets (MRI prostate dataset and Vestibular Schwannoma [VS] dataset).
                  
                  
                    Results
                    The proposed method obtained a high segmentation Dice score of 85.3% on an MRI prostate dataset and 83.3% on a VS dataset with relaxed Bbox annotation, which are close to a fully supervised model. Moreover, with the same relaxed Bbox annotations, the proposed method outperforms the state‐of‐the‐art methods. More importantly, the model performance is stable when the accuracy of Bbox annotation varies.
                  
                  
                    Conclusions
                    The presented study proposes a method based on a mixed‐supervised learning method in 3D medical imaging. The benefit will be stable segmentation of the target in 3D images with low accurate annotation requirement, which leads to easier model training on large‐scale datasets.

Efficient musculoskeletal annotation using free-form deformation.

Traditionally, constructing training datasets for automatic muscle segmentation from medical images involved skilled operators, leading to high labor costs and limited scalability. To address this issue, we developed a tool that enables efficient annotation by non-experts and assessed its effectiveness for training an automatic segmentation network. Our system allows users to deform a template three-dimensional (3D) anatomical model to fit a target magnetic-resonance image using free-form deformation with independent control points for axial, sagittal, and coronal directions. This method simplifies the annotation process by allowing non-experts to intuitively adjust the model, enabling simultaneous annotation of all muscles in the template. We evaluated the quality of the tool-assisted segmentation performed by non-experts, which achieved a Dice coefficient greater than 0.75 compared to expert segmentation, without significant errors such as mislabeling adjacent muscles or omitting mus

Learning with Limited Annotations: A Survey on Deep Semi-Supervised Learning for Medical Image Segmentation


## Raw_Introduction


In this paper, we proposed a new framework to reduce the efforts of doctors in annotating medical images. There are two major contributions, including (1) using suggestive annotation to reduce annotation candidates; (2) developing an annotation platform of fine annotation to alleviate annotating efforts on each candidate. We took MR brain tissue segmentation as an example to evaluate the proposed method. Extensive experiments using the IBSR18 (dataset 1: https://www. nitrc.org/frs/?group_id = 48) and MRBrainS18 Challenge (dataset 2: https://mrbrains18.isi.uu.nl/data/) datasets showed that our proposed method attained state-of-the-art segmentation performance by using only 60% training data, and the annotation efforts were cut down at least 44%, 44%, 47% for CSF, GM, WM, respectively. Meanwhile, our proposed method was proven to be effective for annotation of clinical data collected from our hospital, where the annotation workload of the doctor was alleviated by at least 32% on WM and t

generalize learning across complex medical imaging tasks, reducing the need for extensive, task-specific annotated datasets.


## Methodologie


L'introduction situe la segmentation d'images médicales comme une étape fondamentale du diagnostic, de la planification chirurgicale et du traitement, tout en soulignant que les données annotées sont rares et coûteuses, car leur annotation exige l'expertise de spécialistes. Les approches existantes (apprentissage faiblement supervisé, apprentissage actif, suggestion d'annotation) visent surtout à réduire le nombre de candidats à annoter, sans prendre en compte l'effort du médecin pour chacun d'eux. Les auteurs proposent donc un cadre combinant l'annotation suggestive, qui réduit le nombre de candidats, et une plateforme d'annotation fine, qui allège l'effort par candidat. La méthode, illustrée par la segmentation des tissus cérébraux en IRM, repose sur un réseau en U de type U-Net, dont la dernière couche produit quatre canaux (fond, LCR, SG, SB), entraîné avec une fonction de perte DSC. Cette perte a été préférée à l'erreur quadratique moyenne, qui sous-pondère le LCR, classe peu représentée. Les auteurs rapportent des performances de pointe avec 60 % des données d'entraînement, une réduction de l'effort d'annotation d'au moins 44 % (LCR), 44 % (SG) et 47 % (SB), et une réduction d'au moins 32 % de la charge sur la SB pour les données cliniques.


## Synthese


L'introduction situe la segmentation d'images médicales comme une étape fondamentale du diagnostic, de la planification chirurgicale et du traitement, tout en soulignant que les données annotées sont rares et coûteuses, car leur annotation exige l'expertise de spécialistes. Les approches existantes (apprentissage faiblement supervisé, apprentissage actif, suggestion d'annotation) visent surtout à réduire le nombre de candidats à annoter, sans prendre en compte l'effort du médecin pour chacun d'eux. Les auteurs proposent donc un cadre combinant l'annotation suggestive, qui réduit le nombre de candidats, et une plateforme d'annotation fine, qui allège l'effort par candidat. La méthode, illustrée par la segmentation des tissus cérébraux en IRM, repose sur un réseau en U de type U-Net, dont la dernière couche produit quatre canaux (fond, LCR, SG, SB), entraîné avec une fonction de perte DSC. Cette perte a été préférée à l'erreur quadratique moyenne, qui sous-pondère le LCR, classe peu représentée. Les auteurs rapportent des performances de pointe avec 60 % des données d'entraînement, une réduction de l'effort d'annotation d'au moins 44 % (LCR), 44 % (SG) et 47 % (SB), et une réduction d'au moins 32 % de la charge sur la SB pour les données cliniques.

L'introduction situe la segmentation d'images médicales comme une étape fondamentale du diagnostic, de la planification chirurgicale et du traitement, tout en soulignant que les données annotées sont rares et coûteuses, car leur annotation exige l'expertise de spécialistes. Les approches existantes (apprentissage faiblement supervisé, apprentissage actif, suggestion d'annotation) visent surtout à réduire le nombre de candidats à annoter, sans prendre en compte l'effort du médecin pour chacun d'eux. Les auteurs proposent donc un cadre combinant l'annotation suggestive, qui réduit le nombre de candidats, et une plateforme d'annotation fine, qui allège l'effort par candidat. La méthode, illustrée par la segmentation des tissus cérébraux en IRM, repose sur un réseau en U de type U-Net, dont la dernière couche produit quatre canaux (fond, LCR, SG, SB), entraîné avec une fonction de perte DSC. Cette perte a été préférée à l'erreur quadratique moyenne, qui sous-pondère le LCR, classe peu représentée. Les auteurs rapportent des performances de pointe avec 60 % des données d'entraînement, une réduction de l'effort d'annotation d'au moins 44 % (LCR), 44 % (SG) et 47 % (SB), et une réduction d'au moins 32 % de la charge sur la SB pour les données cliniques. L'étude met en évidence l'efficacité du modèle U-shape network par rapport au VoxResNet en termes de performance et de temps de segmentation. Les résultats soulignent également la variabilité des données d'entraînement optimales selon le modèle utilisé, ouvrant des perspectives d'amélioration par la combinaison de stratégies. La plateforme d'annotation proposée s’affirme comme mieux adaptée aux besoins spécifiques de l'annotation médicale, et plusieurs axes d’amélioration sont identifiés pour la rendre encore plus précise et utile dans un contexte clinique.
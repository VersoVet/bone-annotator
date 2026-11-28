# Automatic Lumbar Vertebra Landmark Localization and Segmentation for Pedicle Screw Placement



## Resume


Automatic Lumbar Vertebra Landmark Localization and Segmentation for Pedicle Screw Placement

A Deep-Learning-Based Lumbosacral Localization and Landmark Detection Network for Automatic Lumbar Stability and Spondylolisthesis Grading Assessment

A Morphometric Study of Lumbar Vertebra Pedicles and Its Use in Transpedicular Screw Fixation

Segmentation-Guided Coordinate Regression for Robust Landmark Detection on X-Rays: Application to Automated Assessment of Lower Limb Alignment

SLD: Segmentation-Based Landmark Detection for Spinal Ligaments

Autonomous lumbar spine pedicle screw planning using machine learning: A validation study

Introduction: Several techniques for pedicle screw placement have been described including freehand techniques, fluoroscopy assisted, computed tomography (CT) guidance, and robotics. Image-guided surgery offers the potential to combine the benefits of CT guidance without the added radiation. This study investigated the ability of a neural network to place lumbar pedicle screws with the correct length, diameter, and angulation autonomously within radiographs without the need for human involvement.
Materials and Methods: The neural network was trained using a machine learning process. The method combines the previously reported autonomous spine segmentation solution with a landmark localization solution. The pedicle screw placement was evaluated using the Zdichavsky, Ravi, and Gertzbein grading systems.
Results: In total, the program placed 208 pedicle screws between the L1 and S1 spinal levels. Of the 208 placed pedicle screws, 208 (100%) had a Zdichavsky Score 1A, 206 (99.0%) of all sc

PDF - SLD: Segmentation-Based Landmark Detection for Spi...

In biomechanical modeling, the representation of ligament attachments is crucial for a realistic simulation of the forces acting between the vertebrae. These forces are typically modeled as vectors connecting ligament landmarks on adjacent vertebrae, making precise identification of these landmarks a key requirement for constructing reliable spine models. Existing automated detection methods are either limited to specific spinal regions or lack sufficient accuracy. This work presents a novel approach for detecting spinal ligament landmarks, which first performs shape-based segmentation of 3D vertebrae and subsequently applies domain-specific rules to identify different types of attachment points. The proposed method outperforms existing approaches by achieving high accuracy and demonstrating strong generalization across all spinal regions. Validation on two independent spinal datasets from multiple patients yielded a mean absolute error (MAE) of 0.7 mm and a root mean square error (RMSE) of 1.1 mm. 1

Lumbar spine segmentation method based on deep learning.

Aiming at the difficulties of lumbar vertebrae segmentation in computed tomography (CT) images, we propose an automatic lumbar vertebrae segmentation method based on deep learning. The method mainly includes two parts: lumbar vertebra positioning and lumbar vertebrae segmentation. First of all, we propose a lumbar spine localization network of Unet network, which can directly locate the lumbar spine part in the image. Then, we propose a three-dimensional XUnet lumbar vertebrae segmentation method to achieve automatic lumbar vertebrae segmentation. The method proposed in this paper was validated on the lumbar spine CT images on the public dataset VerSe 2020 and our hospital dataset. Through qualitative comparison and quantitative analysis, the experimental results show that the method proposed in this paper can obtain good lumbar vertebrae segmentation performance, which can be further applied to detection of spinal anomalies and surgical treatment.

A Localisation-Segmentation Approach for Multi-label Annotation of Lumbar Vertebrae using Deep Nets

Multi-class segmentation of vertebrae is a non-trivial task mainly due to the high correlation in the appearance of adjacent vertebrae. Hence, such a task calls for the consideration of both global and local context. Based on this motivation, we propose a two-staged approach that, given a computed tomography dataset of the spine, segments the five lumbar vertebrae and simultaneously labels them. The first stage employs a multi-layered perceptron performing non-linear regression for locating the lumbar region using the global context. The second stage, comprised of a fully-convolutional deep network, exploits the local context in the localised lumbar region to segment and label the lumbar vertebrae in one go. Aided with practical data augmentation for training, our approach is highly generalisable, capable of successfully segmenting both healthy and abnormal vertebrae (fractured and scoliotic spines). We consistently achieve an average Dice coefficient of over 90 percent on a publicly a

Segmentation-guided coordinate regression for robust landmark detection on X-rays: application to automated assessment of lower limb alignment_supp1-3394895.pdf

A Deep Learning-Based Fully Automated Vertebra Segmentation and Labeling Workflow.

Aims/Background Spinal disorders, such as herniated discs and scoliosis, are highly prevalent conditions with rising incidence in the aging global population. Accurate analysis of spinal anatomical structures is a critical prerequisite for achieving high-precision positioning with surgical navigation robots. However, traditional manual segmentation methods are limited by issues such as low efficiency and poor consistency. This work aims to develop a fully automated deep learning-based vertebral segmentation and labeling workflow to provide efficient and accurate preoperative analysis support for spine surgery navigation robots.
                  Methods In the localization stage, the You Only Look Once version 7 (YOLOv7) network was utilized to predict the bounding boxes of individual vertebrae on computed tomography (CT) sagittal slices, transforming the 3D localization problem into a 2D one. Subsequently, the Density-Based Spatial Clustering of Applications with Noise (DBSCAN) clustering algorithm was employed to aggregate the 2D detection results into 3D vertebral centers. This approach significantly reduces inference time and enhances localization accuracy. In the segmentation stage, a 3D U-Net model integrated with an attention mechanism was trained using the region of interest (ROI) based on the vertebral center as input, effectively extracting the 3D structural features of vertebrae to achieve precise segmentation. In the labeling stage, a vertebra labeling network was trained by combining deep learning architectures—ResNet and Transformer, which are capable of extracting rich intervertebral features, to obtain the final labeling results through post-processing based on positional logic analysis. To verify the effectiveness of this workflow, experiments were conducted on a dataset comprising 106 spinal CT datasets sourced from various devices, covering a wide range of clinical scenarios.
                  Results The results demonstrate that the method performed excellently in the three key tasks of localization, segmentation, and labeling, with a Mean Localization Error (MLE) of 1.42 mm. The segmentation accuracy metrics included a Dice Similarity Coefficient (DSC) of 0.968 ± 0.014, Intersection over Union (IoU) of 0.879 ± 0.018, Pixel Accuracy (PA) of 0.988 ± 0.005, mean symmetric distance (MSD) of 1.09 ± 0.19 mm, and Hausdorff Distance (HD) of 5.42 ± 2.05 mm. The degree of classification accuracy reached up to 94.36%.
                  Conclusion These quantitative assessments and visualizations confirm the effectiveness of our method (vertebra localization, vertebra segmentation and vertebra labeling), indicating its potential for deployment in spinal surgery navigation robots to provide accurate and efficient preoperative analysis and navigation support for spinal surgeries.


## Raw_Discussion


In this work, we presented a novel segmentation-based method for the automated detection of spinal ligament landmarks, generalized across the cervical, thoracic, and lumbar regions. The proposed approach achieved high accuracy and outperformed existing automated methods in terms of MAE and RMSE, demonstrating strong generalization across spinal regions. Beyond its accuracy, the method proved robust across datasets of varying mesh quality and anatomical diversity, requiring no manual annotation or user interaction, unlike in the method of Al-Dhamari et al. [3]. Its modular design enables seamless integration into existing segmentation or registration workflows, providing a reliable preprocessing step for the automated construction of biomechanical models. Registration-based state-of-the-art methods [3,7,8] tend to exhibit higher localization errors due to imperfect registration, whereas the proposed rule-based approach eliminates this dependency and achieves more robust performance. Fut


## Raw_Detection_Of_Spinal_Ligament_Landmarks


The localization of the ligament landmarks is performed on the corresponding vertebra regions of the previously segmented geometry. They are detected using the following methods for fitting them to the surface of the geometry:


## Synthese


Blomenkamp et al. (2026) proposent SLD (Segmentation-based Landmark Detection), une nouvelle méthode automatisée pour détecter les points de repère des ligaments spinaux sur des géométries vertébrales 3D, généralisable aux régions cervicale, thoracique et lombaire. La méthode repose sur trois étapes : préparation des géométries vertébrales par remaillage et lissage avec extraction de caractéristiques, segmentation des vertèbres en composants anatomiques, puis application de règles spécifiques au domaine pour identifier les sites d'attache ligamentaire. L'évaluation a été conduite sur 57 modèles de surface vertébrale issus de trois jeux de données indépendants (VerSe, Sawbone, et un jeu de données cervical publié antérieurement), annotés manuellement par des professionnels médicaux comme vérité terrain. La méthode atteint une précision globale élevée (MAE de 0,7 mm, RMSE de 1,1 mm) et surpasse généralement les méthodes de détection existantes basées sur l'enregistrement (registration), qui souffrent d'erreurs liées à un enregistrement imparfait. Contrairement à l'approche d'Al-Dhamari et al., SLD ne nécessite ni annotation manuelle ni interaction utilisateur, et les auteurs publient le jeu de données annoté ainsi qu'une implémentation en plugin public pour favoriser la reproductibilité et les applications en modélisation biomécanique de la colonne vertébrale.

L'article présente une méthode innovante, intitulée SLD (Segmentation-Based Landmark Detection), conçue pour détecter de manière automatisée les points d'ancrage des ligaments vertébraux à partir de modèles 3D de la colonne vertébrale. Cette détection est essentielle pour la construction de modèles biomécaniques précis, notamment dans les simulations de charge, de mouvement et d'analyse fonctionnelle. L'approche SLD combine une segmentation basée sur la géométrie des vertèbres avec des règles anatomiques spécifiques pour localiser les points d'ancrage des ligaments. L'étude a été validée sur un ensemble de 57 modèles 3D de vertèbres humaines, provenant de trois jeux de données indépendants (VerSe, Sawbone, et un jeu de données cervicales), et annotés manuellement par des professionnels médicaux. Les résultats montrent une précision élevée, avec une erreur moyenne absolue (MAE) globale de 0,7 mm et une erreur quadratique moyenne (RMSE) de 1,1 mm. Les ligaments ALL (Anterior Longitudinal Ligament) ont présenté les meilleures performances (MAE = 0,4 mm, RMSE = 0,6 mm), tandis que les ligaments ITL (Intertransverse Ligament) et CL (Capsular Ligaments) ont montré des erreurs plus élevées. La méthode SLD a surpassé les méthodes existantes en termes de précision et de robustesse, notamment en réduisant les erreurs liées aux problèmes de registration. Les auteurs soulignent que cette approche permet une généralisation à travers les différentes régions vertébrales (cervicale, thoracique, lombaire) et offre une modularité utile pour l’intégration dans des workflows de segmentation ou de registration. Cependant, des limites persistent, notamment pour les ligaments très variables comme l'ITL et l'SSL, ainsi que pour les vertèbres cervicales supérieures (C1-C2). L'article propose également la publication d’un jeu de données annoté et de l’implémentation de la méthode, facilitant ainsi la reproductibilité et l’extension des recherches futures. Les résultats suggèrent que cette méthode pourrait transformer la modélisation biomécanique de la colonne vertébrale en permettant des simulations automatisées, précises et personnalisées.


## Conclusion


La méthode de segmentation proposée pour la détection automatisée des landmarks des ligaments spinaux atteint une haute précision et surpasse les méthodes automatisées existantes en termes de MAE et RMSE La méthode démontre une forte généralisation à travers les régions cervicale, thoracique et lombaire La méthode est robuste face aux jeux de données de qualité de maillage et de diversité anatomique variables, sans nécessiter d'annotation manuelle ni d'interaction utilisateur, contrairement à la méthode d'Al-Dhamari et al. La conception modulaire permet une intégration transparente dans les workflows existants de segmentation ou d'enregistrement, fournissant une étape de prétraitement fiable pour la construction automatisée de modèles biomécaniques L'approche offre des bénéfices potentiels pour les applications cliniques et de recherche, incluant les simulations par éléments finis (FE) et systèmes multicorps (MBS) spécifiques au patient, la conception d'implants et l'analyse fonctionnelle de la colonne vertébrale


## Raw_Full_Text


due to com-
plex anatomical structures and variations between patients,
manual positioning of these screws is prone to errors, while
these errors can be partly reduced by preoperative screw
planning. Material and Methods: This study proposes an
automatic pedicle screw planning frame work based on image
segmentation and key point detection techniques, applicable to
2D lumbar spine CT images. We developed and annotated a
comprehensive dataset comprising lumbar spine CT scans,
each image marked by ten keypoints corresponding to the
endpoints of ﬁve line segments that deﬁne screw locations,
screw maximum diameter constraints, and reference lines.
Results: Using a heatmap-based keypoint detection approach,
our method accurately localizes the positions and orientations
of pedicle screws. The proposed method demonstrates su-
perior performance on standard keypoint detection metrics,
including object keypoint similarity (OKS) and average
precision (AP). Furthermore, we introduce three special

al. Ctspine1k: A large-
scale dataset for spinal vertebrae segmentation in computed tomography. arXiv preprint arXiv:2105.14711,
2021. 4
[14] L. Di Angelo and P. Di Stefano. A new method for the automatic identification of the dimensional features
of vertebrae. Computer methods and programs in biomedicine, 121(1):36–48, 2015. 6
[15] V. P. Dwivedi, C. K. Joshi, A. T. Luu, T. Laurent, Y. Bengio, and X. Bresson. Benchmarking graph neural
networks. Journal of Machine Learning Research, 24(43):1–48, 2023. 3
[16] M. C. Fischer, F. Krooß, J. Habor, and K. Radermacher. A robust method for automatic identification of
landmarks on surface models of the pelvis. Scientific Reports, 9(1):13322, 2019. 5
[17] R. Girdhar, D. F. Fouhey, M. Rodriguez, and A. Gupta. Learning a predictable and generative vector
representation for objects. In European Conference on Computer Vision, pages 484–499. Springer, 2016.
4, 5, 6, 7
[18] A. J. Grossberg, A. S. Mohamed, H. Elhalawani, W. C. Bennett, K. E. Smith, T. S


## Quote


The proposed approach uses segmentation based on vertebral shape, followed by landmark identification using specific anatomical rules.
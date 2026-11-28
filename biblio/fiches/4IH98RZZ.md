# Enhanced landmark detection model in pelvic fluoroscopy using 2D/3D registration loss



## Resume


Enhanced landmark detection model in pelvic fluoroscopy using 2D/3D registration loss

PDF - Enhanced landmark detection model in pelvic fluoro...

Automated landmark detection offers an efficient approach for medical professionals to understand patient anatomic structure and positioning using intra-operative imaging. While current detection methods for pelvic fluoroscopy demonstrate promising accuracy, most assume a fixed Antero-Posterior view of the pelvis. However, orientation often deviates from this standard view, either due to repositioning of the imaging unit or of the target structure itself. To address this limitation, we propose a novel framework that incorporates 2D/3D landmark registration into the training of a U-Net landmark prediction model. We analyze the performance difference by comparing landmark detection accuracy between the baseline U-Net, U-Net trained with Pose Estimation Loss, and U-Net fine-tuned with Pose Estimation Loss under realistic intra-operative conditions where patient pose is variable.

Anatomical landmark segmentation in uterine cervix images using deep learning

Multi-task deep learning for segmentation and landmark detection in obstetric sonography

Robust Landmark Detection in Volumetric Data with Efficient 3D Deep Learning

Learning-based landmark detection in pelvis x-rays with attention mechanism: data from the osteoarthritis initiative

Abstract
               Patients with developmental dysplasia of the hip can have this problem throughout their lifetime. The problem is difficult to detect by radiologists throughout x-ray because of an abrasion of anatomical structures. Thus, the landmarks should be automatically and precisely located. In this paper, we propose an attention mechanism of combining multi-dimension information on the basis of separating spatial dimension. The proposed attention mechanism decouples spatial dimension and forms width-channel dimension and height-channel dimension by 1D pooling operations in the height and width of spatial dimension. Then non-local means operations are performed to capture the correlation between long-range pixels in width-channel dimension, as well as that in height-channel dimension at different resolutions. The proposed attention mechanism modules are inserted into the skipped connections of U-Net to form a novel landmark detection structure. This landmark detection method was trained and evaluated through five-fold cross-validation on an open-source dataset, including 524 pelvis x-ray, each containing eight landmarks in pelvis, and achieved excellent performance compared to other landmark detection models. The average point-to-point errors of U-Net, HR-Net, CE-Net, and the proposed network were 3.5651 mm, 3.6118 mm, 3.3914 mm and 3.1350 mm, respectively. The results indicate that the proposed method has the highest detection accuracy. Furthermore, an open-source pelvis dataset is annotated and released for open research.

Collaborative regression-based anatomical landmark detection

A Fully Automated Deep Learning Pipeline for Anatomical Landmark Localization on Three-Dimensional Pelvic Surface Scans.

Accurate identification of anatomical landmarks on three-dimensional (3D) pelvic surface scans is essential for musculoskeletal assessment, yet manual procedures remain limited by operator dependence and soft tissue variability. This study presents a fully automated deep learning pipeline for localizing anatomical landmarks on the posterior pelvic region from raw 3D point cloud data. The pipeline integrates three modules: PelvicROINet for extracting the region of interest, PelvicAlignNet for rotation correction to standardize posture, and PelvicLandmarkNet for localizing six anatomical landmarks including the bilateral posterior superior iliac spines, bilateral iliac crests, L1, and L4. The models were trained independently with task-specific annotations and combined sequentially during inference. Under a subject-level split evaluation setting, the fully integrated system achieved a median error of 11.25 mm, demonstrating consistent localization performance across unseen subjects. Comp

landmarker: A Toolkit for Anatomical Landmark Localization in 2D/3D Images


## Quote


The integration of 2D/3D registration constraints through pose estimation loss can improve landmark detection accuracy when implemented through sequential fine-tuning instead of joint optimization.

This study revealed that the integration of 2D/3D registration constraints through pose estimation loss can improve landmark detection accuracy when implemented through sequential fine-tuning instead of joint optimization. By fine-tuning the baseline U-Net for one epoch, the fine-tuned model achieved higher registration accuracy in internal and external test sets. The declined performance of composite loss training and pose estimation loss only methods underscores the significance of suitable training curricula for medical imaging tasks.


## Raw_Conclusion


This study revealed that the integration of 2D/3D registration constraints through pose estimation loss can improve landmark detection accuracy when implemented through sequential fine-tuning instead of joint optimization. By fine-tuning the baseline U-Net for one epoch, the fine-tuned model achieved higher registration accuracy in internal and external test sets. The declined performance of composite loss training and pose estimation loss only methods underscores the significance of suitable training curricula for medical imaging tasks. The sequential method effectively maintains spatial understanding from segmentation training while incorporating geometric constraints for improved localization precision. These findings establish a viable framework for incorporating 3D anatomical constraints into 2D landmark detection, illustrating that geometric consistency may be efficiently utilized to improve clinical accuracy through better optimization additions.


## Raw_Landmarking


Landmark digitization was performed in 3D Slicer (version 5.2.2) on the exported pelvic surface meshes [18][19][20]. To ensure consistency, all landmarking was carried out by a single observer using a standardized landmark protocol. Because landmarking was performed by a single investigator, repeatability estimates reflect intra-observer consistency; inter-observer reliability was not assessed in the present study. A total of 14 threedimensional landmarks were recorded for each specimen (Figure 1). The landmark configuration was selected to provide a robust and repeatable representation of overall pelvic geometry in clinically derived CT data. Landmarks were restricted to clearly identifiable, anatomically homologous points that could be located consistently across individuals and across species, minimizing ambiguity due to variable image quality or subtle anatomical variation. The chosen set spans the major pelvic regions (ilium, ischium, pubis and the acetabular area), thereby captur


## Raw_Discussion


Although our proposed fine-tuning method yields promising results in enhancing landmark detection accuracy, several limitations require consideration. First, we adopted DiffDRR to generate simulated X-ray images for our evaluation. These images may not fully reflect the noise, artifacts, and variations in imaging that are present in real intraoperative fluoroscopy. 16 The effectiveness of our method on clinical images has yet to be confirmed. 17 The present study focused on eight anatomical landmarks on the pelvic bone. Expanding this methodology to a broader array of landmarks or alternative anatomical regions may uncover different optimization results. A further limitation is the extra processing power needed for the L-BFGS optimization to operate in the training loop. Solving a nonlinear optimization problem is needed for each forward pass, which makes training take longer than with standard segmentation methods.


## Insight


methodology: L’intégration d’une perte d’estimation de pose dans un U-Net de détection de landmarks pelviens vise à corriger la limitation des pertes de segmentation pixel-wise, qui ne pénalisent pas directement l’erreur géométrique de localisation, en couplant détection 2D et estimation de pose caméra pour le recalage 2D/3D.


## Synthese


La détection de landmarks anatomiques sur fluoroscopie pelvienne constitue un enjeu clinique pour la planification chirurgicale et l’alignement biomécanique, notamment en arthroplastie totale de hanche, mais demeure limitée par la variabilité anatomique, les superpositions osseuses et la géométrie irrégulière du bassin. Les approches fondées sur un U-Net entraîné par segmentation avec une perte pixel-wise de type cross-entropy ne pénalisent pas directement l’erreur spatiale de localisation, ce qui peut produire des cartes de probabilité satisfaisantes tout en décalant les landmarks de plusieurs pixels. Les auteurs proposent d’intégrer une perte d’estimation de pose issue du recalage 2D/3D, couplant localisation 2D et estimation de la pose caméra θ ∈ SE(3), afin de pénaliser explicitement la distance euclidienne entre coordonnées prédites et de référence. Trois stratégies d’entraînement sont comparées sur des projections générées via DiffDRR (rotations aléatoires ∈ [−45°, 45°], translations ∈ [−50, 50]) : perte de pose seule, perte composite, et fine-tuning séquentiel après pré-entraînement par segmentation. Le fine-tuning d’un epoch avec perte d’estimation de pose améliore la précision par rapport au baseline (8,58 mm vs 8,45 mm sur le jeu de vues nouvelles ; 5,58 mm vs 5,09 mm sur le sujet tenu à l’écart), tandis que l’entraînement conjoint composite ou par perte de pose seule dégrade ou fait diverger l’apprentissage. Dans une comparaison expérimentale portant sur un U-Net de détection de landmarks en fluoroscopie pelvienne, le fine-tuning séquentiel avec une pose estimation loss (PEL) composite après pré-entraînement par segmentation a amélioré la précision par rapport au U-Net baseline. Les RMSE moyens du baseline étaient de 8,58 mm (jeu interne) et 5,58 mm (jeu externe), contre 8,45 mm (+1,5 %) et 5,09 mm (+8,8 %) pour le modèle fine-tuné. À l’inverse, l’entraînement conjoint avec PEL composite a multiplié l’erreur par environ 2,4 (interne) et 2,1 (externe) par rapport au baseline, tandis que la PEL seule a conduit à une divergence (DIV). Tous les modèles ont présenté une erreur plus faible sur le jeu externe que sur le jeu interne, avec des réductions de RMSE d’environ 35 % (baseline) et 40 % (fine-tuning). Les auteurs reconnaissent que, malgré des gains de précision obtenus par fine-tuning séquentiel, plusieurs limites méthodologiques persistent. Les images d’évaluation ont été simulées avec DiffDRR et peuvent ne pas reproduire le bruit, les artéfacts et la variabilité de la fluoroscopie peropératoire réelle, de sorte que l’efficacité clinique reste à confirmer. L’étude se limite à huit landmarks pelviens et le recours à L-BFGS dans la boucle d’entraînement allonge le temps de calcul. Les résultats indiquent néanmoins qu’un fine-tuning d’une époque avec une perte d’estimation de pose améliore la précision par rapport au U-Net baseline (8,45 mm vs 8,58 mm en interne ; 5,09 mm vs 5,58 mm en externe), alors que l’optimisation jointe (perte composite ou PEL seule) dégrade ou fait diverger l’apprentissage. Les auteurs proposent comme perspectives une validation sur fluoroscopies cliniques annotées, des estimateurs de pose moins coûteux, une pondération adaptative des pertes et l’ajout de cohérence temporelle pour les séquences vidéo.

La détection de landmarks anatomiques sur fluoroscopie pelvienne constitue un enjeu clinique pour la planification chirurgicale et l’alignement biomécanique, notamment en arthroplastie totale de hanche, mais demeure limitée par la variabilité anatomique, les superpositions osseuses et la géométrie irrégulière du bassin. Les approches fondées sur un U-Net entraîné par segmentation avec une perte pixel-wise de type cross-entropy ne pénalisent pas directement l’erreur spatiale de localisation, ce qui peut produire des cartes de probabilité satisfaisantes tout en décalant les landmarks de plusieurs pixels. Les auteurs proposent d’intégrer une perte d’estimation de pose issue du recalage 2D/3D, couplant localisation 2D et estimation de la pose caméra θ ∈ SE(3), afin de pénaliser explicitement la distance euclidienne entre coordonnées prédites et de référence. Trois stratégies d’entraînement sont comparées sur des projections générées via DiffDRR (rotations aléatoires ∈ [−45°, 45°], translations ∈ [−50, 50]) : perte de pose seule, perte composite, et fine-tuning séquentiel après pré-entraînement par segmentation. Le fine-tuning d’un epoch avec perte d’estimation de pose améliore la précision par rapport au baseline (8,58 mm vs 8,45 mm sur le jeu de vues nouvelles ; 5,58 mm vs 5,09 mm sur le sujet tenu à l’écart), tandis que l’entraînement conjoint composite ou par perte de pose seule dégrade ou fait diverger l’apprentissage.


## Conclusion


L'intégration de contraintes de registration 2D/3D via pose estimation loss améliore la détection de landmarks lorsqu'elle est appliquée par fine-tuning séquentiel plutôt que par optimisation conjointe En fine-tunant le U-Net baseline pendant une époque, le modèle fine-tuné a obtenu une meilleure précision de registration sur les sets de test interne et externe La baisse de performance des méthodes composite loss et PEL seule souligne l'importance d'un curriculum d'entraînement adapté pour les tâches d'imagerie médicale La méthode séquentielle préserve la compréhension spatiale du pré-entraînement segmentation tout en intégrant des contraintes géométriques pour une localisation plus précise


## Methodologie


La détection de landmarks anatomiques sur fluoroscopie pelvienne constitue un enjeu clinique pour la planification chirurgicale et l’alignement biomécanique, notamment en arthroplastie totale de hanche, mais demeure limitée par la variabilité anatomique, les superpositions osseuses et la géométrie irrégulière du bassin. Les approches fondées sur un U-Net entraîné par segmentation avec une perte pixel-wise de type cross-entropy ne pénalisent pas directement l’erreur spatiale de localisation, ce qui peut produire des cartes de probabilité satisfaisantes tout en décalant les landmarks de plusieurs pixels. Les auteurs proposent d’intégrer une perte d’estimation de pose issue du recalage 2D/3D, couplant localisation 2D et estimation de la pose caméra θ ∈ SE(3), afin de pénaliser explicitement la distance euclidienne entre coordonnées prédites et de référence. Trois stratégies d’entraînement sont comparées sur des projections générées via DiffDRR (rotations aléatoires ∈ [−45°, 45°], translations ∈ [−50, 50]) : perte de pose seule, perte composite, et fine-tuning séquentiel après pré-entraînement par segmentation. Le fine-tuning d’un epoch avec perte d’estimation de pose améliore la précision par rapport au baseline (8,58 mm vs 8,45 mm sur le jeu de vues nouvelles ; 5,58 mm vs 5,09 mm sur le sujet tenu à l’écart), tandis que l’entraînement conjoint composite ou par perte de pose seule dégrade ou fait diverger l’apprentissage.


## Raw_Camera_Pose_And_Landmark-Based_2D/3D_Registration


By convention, landmark-based 2D/3D registration is computed by extracting the ground truth 3D coordinates of landmarks L GT ∈ M 8×3 (R) on the CT and the predicted 2D coordinates of landmarks l pred ∈ M 8×2 (R) that are output from U-Net, then finding the pose θ that aligns the projection of the 3D coordinates and the 2D coordinates. 10 We conduct the registration using a limited memory Broyden-Fletcher-Goldfarb-Shanno (L-BFGS) PyTorch optimizer, 11 aiming to minimize the loss function:


## Raw_Full_Text


Methods
Figure 1 shows the proposed pipeline. An unsupervised clustering
using t-SNE and k-means was applied to digitally reconstructed
radiograph (DRR) of each CT to understand the overall distribution of
the scanned anatomy. The clustering on 2D projection images instead
of the original 3D volumes helped reduce the amount of data while
keeping information sufﬁcient for detecting the FOV, which also
helped the human observer to look through a large number of 3D
volumes quickly. We selected 1,000 CT volumes that contain the
pelvis region and manually drew bounding boxes of the pelvis and
proximal femur on the DRR, which were used to train an object
detection network, YOLOv3 [1]. The trained pelvis and proximal
femur detector was applied to all the CT volumes in the database and
the pelvis regions were extracted. Then, a separately trained landmark
detection and semantic segmentation networks were applied to detect
seven landmarks in the pelvis and segment three bones and nine-teen
musc

manually transferred to an external system thereby breaking the
clinical workﬂow, being prone to error and time consuming.
We enhanced the original approach by using machine learning for
the identiﬁcation of the bony landmark points and integrating the
coordinate system construction directly into the web-based medical
imaging viewer. This enables the radiologist to do instantaneously
direct comparable measurements of organ positions inside the pelvis
across different patients or over time. No further interaction is required.
Methods
We used 68 female MRI-scans of the pelvis (sagittal and axial slices,
T2 weighted-imaging) to explore the feasibility of the automatic
landmark detection. None of the MRI-scans included tumors that
might distort the pelvic anatomy. The inferior pubic point, the
sacrococcygeal joint and the ischial spines where annotated by a
radiological expert. To compare the suitability of different convolu-
tional networks [2] we limited the initial problem to the detect


## Raw_Introduction


Anatomical landmark detection is the process of identifying clinically significant points on medical images that correspond to specific anatomical structures in the underlying physical anatomy. The landmarks in radiographic images function as reference points for surgical planning, post-operative assessment, and other biomechanical analyses. [1][2][3] This is particularly significant in orthopedic procedures for the pelvic region, where complex threedimensional (3D) bone structure is often interpreted from two-dimensional (2D) projections. Landmarking on the pelvic bone presents difficulties due to its wide anatomical differences between patients, overlapping bone structures in projected radiographs, and the irregular geometry of key structures such as the acetabulum and sacroiliac joints.
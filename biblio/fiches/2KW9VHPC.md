# Toward automatic C-arm positioning for standard projections in orthopedic surgery



## Resume


Toward automatic C-arm positioning for standard projections in orthopedic surgery

AbstractPurposeGuidance and quality control in orthopedic surgery increasingly rely on intra-operative fluoroscopy using a mobile C-arm. The accurate acquisition of standardized and anatomy-specific projections is essential in this process. The corresponding iterative positioning of the C-arm is error prone and involves repeated manual acquisitions or even continuous fluoroscopy. To reduce time and radiation exposure for patients and clinical staff and to avoid errors in fracture reduction or implant placement, we aim at guiding—and in the long-run automating—this procedure.MethodsIn contrast to the state of the art, we tackle this inherently ill-posed problem without requiring patient-individual prior information like preoperative computed tomography (CT) scans, without the need of registration and without requiring additional technical equipment besides the projection images themselves. We propose learning the necessary anatomical hints for efficient C-arm positioning fromin silicosimulations, leveraging masses of 3D CTs. Specifically, we propose a convolutional neural network regression model that predicts 5 degrees of freedom pose updates directly from a first X-ray image. The method is generalizable to different anatomical regions and standard projections.ResultsQuantitative and qualitative validation was performed for two clinical applications involving two highly dissimilar anatomies, namely the lumbar spine and the proximal femur. Starting from one initial projection, the mean absolute pose error to the desired standard pose is iteratively reduced across different anatomy-specific standard projections. Acquisitions of both hip joints on 4 cadavers allowed for an evaluation on clinical data, demonstrating that the approach generalizes without retraining.ConclusionOverall, the results suggest the feasibility of an efficient deep learning-based automated positioning procedure, which is trained on simulations. Our proposed 2-stage approach for C-arm positioning significantly improves accuracy on synthetic images. In addition, we demonstrated that learning based on simulations translates to acceptable performance on real X-rays.

Automated C-Arm Positioning via Conformal Landmark Localization

Accurate and reliable C-arm positioning is essential for fluoroscopy-guided interventions. However, clinical workflows rely on manual alignment that increases radiation exposure and procedural delays. In this work, we present a pipeline that autonomously navigates the C-arm to predefined anatomical landmarks utilizing X-ray images. Given an input X-ray image from an arbitrary starting location on the operating table, the model predicts a 3D displacement vector toward each target landmark along the body. To ensure reliable deployment, we capture both aleatoric and epistemic uncertainties in the model's predictions and further calibrate them using conformal prediction. The derived prediction regions are interpreted as 3D confidence regions around the predicted landmark locations. The training framework combines a probabilistic loss with skeletal pose regularization to encourage anatomically plausible outputs. We validate our approach on a synthetic X-ray dataset generated from DeepDRR. R

Autonomous skeletal landmark localization toward agentic C-arm control.

<h4>Purpose</h4>Automated C-arm positioning ensures timely treatment in patients requiring emergent interventions. When a conventional deep learning (DL) approach for C-arm control fails, clinicians must revert to manual operation, resulting in additional delays. Consequently, an agentic C-arm control framework based on multimodal large language models (MLLMs) is highly desirable, as it can incorporate clinician feedback and use reasoning to make adjustments toward more accurate positioning. Skeletal landmark localization is essential for C-arm control, and we investigate adapting MLLMs for autonomous landmark localization.<h4>Methods</h4>We used an annotated synthetic X-ray dataset and a real X-ray dataset. Each X-ray in both datasets is paired with several skeletal landmarks. We fine-tuned two MLLMs and tasked them with retrieving the closest landmarks from each X-ray. Quantitative evaluations of landmark localization were performed and compared against a leading DL approach. We furt


## Raw_Abstract


project with the aim of being integrated on a C-arm to get an intraoperative 3D image.


## Quote


our approach automatically predicts adjustments to the C-arm trajectory in real-time to actively exploit views onto the anatomy which are most consistent with the assumptions made in the tomographic reconstruction process

slightly re-positioning the C-arm to acquire a short scan trajectory that is tilted with respect to the standard plane already avoids many of the worst views, and would thus already result in considerably improved reconstruction quality without changes to the routine acquisition protocol

We see this contribution as a step toward fully autonomous C-arm systems capable of moving from any initial point to any desired target.

This was achieved by combining intraoperative fluoroscopy-based imaging using conventional C-arm technology with freehand surgical navigation principles. Modules were developed to automate digital X-ray image registration. This is in contrast to existing computed tomography-(CT) based spinal navigation systems, which require a vertebra-based registration procedure.


## Raw_Full_Text


ngle Shot C-Arm Pose Estimation using Deep Learning
S. Andreß1, H. Esfandiari2, M. Herrold3, P. Guy4, W. Bo¨cker1, S.
Weidert1, A. Hodgson2
1University Hospital, LMU Munich, Department of General, Trauma
& Reconstructive Surgery, Munich, Germany 2University of British
Columbia, Biomedical Engineering, Vancouver, Canada 3LMU
Munich, Faculty of Mathematics, Informatics and Statistics, Munich,
Germany 4University of British Columbia, Department
of Orthopaedics, Vancouver, Germany
Keywords Deep Learning, Orthopedics, Pose Estimation, DRR
Purpose
Accurate estimation of C-arm position relative to the patient is an
important task in many orthopaedic applications in which spatial
information of anatomical structures and surgical instrumentations are
desired. There exist different technologies for this purpose that either
require additional navigation apparatus (i.e. external optical tracking)
or precisely fabricated calibration phantoms.
In order to display the anatomical structures of interes

ed in Table 1.
Conclusion
In this study we implemented a patient-speciﬁc algorithm for intra-
operative C-arm position estimation. If trained preoperatively, our
model can predict the C-arm position with a high accuracy (transla-
tion error \ 1 mm - rotation error \ 1) based on a single X-ray
projection.
We showed that this clinically acceptable accuracy could be
reached within a potential preoperative time window. Therefore, this
study has high potential to improve treatment by allowing a new, easy
to setup ct to patient aliment for surgical guidance systems.
References
[1]
Belei P, Skwara A, Fuente MDL, Schkommodau E, Fuchs S,
Wirtz D-C, Ka¨mper C, Radermacher K (2007). Fluoroscopic
navigation system for hip surface replacement. Computer Aided
Surgery, 12(3), 160–167
[2]
Zheng G (2010) Statistical shape model-based reconstruction of
a scaled, patient-speciﬁc surface model of the pelvis from a
single standard AP x-ray radiograph. Medical Physics, 37(4),
1424–1439
Fig. 1 Example predi

tively acquired
CT volume to establish scale, we anticipate that the generation of an
accurate estimate of the C-arms position based on a single X-ray shot
is possible, which further can be use to generate patient-speciﬁc
predictive X-rays from arbitrary orientations. Given the emergence of
machine learning techniques in recent year, our goal in this study,
therefore, is to determine whether we can use a machine learning
technique to accurately estimate the C-arm’s position relative to the
patient’s anatomy only based on one X-ray projection.
Fig. 1 Bone density-based digitally reconstructed radiographs in our
3D-to-2D model-to-image registration techniques (Left) and hip joint
by using an image matching method (Right)
Fig. 2 The closest approach distance was measured using 3D-CAD
based on the dynamic analysis results
Int J CARS (2020) 15 (Suppl 1):S1–S214
S197
123


## Raw_Dose_To_Workers_In_Non-Vascular_Interventions


s becoming increasingly popular for extremity and spinal fixation procedures. An O-arm system combines the advantages of a CTgantry-based design with the flexibility of a C-arm-based design. It is essentially a C-arm system with a telescopic gantry that extends to complete the ring and become an O-arm for CT operation. As such, the gantry can function as a standard C-arm, or one can complete the O-ring and turn the system into a CT-like gantry where the FPD and the xray tube rotate freely. Usually, CBCT scanning is performed intra-operatively in a prone or supine position. A standing position for imaging of a weight-bearing knee and a sitting position with the upper or lower extremities extended (Zbijewski et al., 2011) have been described (Tuominen et al., 2013).

s becoming increasingly popular for extremity and spinal fixation procedures. An O-arm system combines the advantages of a CTgantry-based design with the flexibility of a C-arm-based design. It is essentially a C-arm system with a telescopic gantry that extends to complete the ring and become an O-arm for CT operation. As such, the gantry can function as a standard C-arm, or one can complete the O-ring and turn the system into a CT-like gantry where the FPD and the xray tube rotate freely. Usually, CBCT scanning is performed intra-operatively in a prone or supine position. A standing position for imaging of a weight-bearing knee and a sitting position with the upper or lower extremities extended (Zbijewski et al., 2011) have been described (Tuominen et al., 2013).


## Synthese


Cette étude propose un pipeline automatisé pour le positionnement du C-arm en fluoroscopie, formalisé comme une tâche de régression prédisant les déplacements nécessaires sur les trois axes positionnels pour atteindre des repères anatomiques cibles à partir d'une image radiographique d'entrée. Le modèle intègre une quantification de l'incertitude aléatoire (via des prédictions gaussiennes et une perte de log-vraisemblance négative) et de l'incertitude épistémique (via Monte Carlo Dropout), combinée à de la prédiction conforme pour construire des intervalles de confiance sphériques 3D autour des repères prédits, avec garanties de couverture statistique formelles. L'architecture repose sur un réseau backbone produisant une représentation latente, enrichie d'un encodage positionnel de la pose du C-arm, puis traitée par une tête de régression pour produire les déplacements prédits. Le système a été validé sur un jeu de données radiographiques synthétiques généré par DeepDRR à partir de tomodensitométries de la base NM-DID, incluant un cas d'usage de thrombectomie pour AVC, démontrant une localisation performante et des estimations d'incertitude calibrées. Les résultats qualitatifs de ce pipeline de repositionnement automatisé du C-arm sont illustrés par une comparaison entre des radiographies initiales sélectionnées aléatoirement et la position simulée du C-arm obtenue après application des déplacements prédits par le modèle. Pour chaque radiographie d'entrée capturée depuis une position arbitraire P=(x,y,z) dans un espace 3D normalisé, le modèle prédit les déplacements ΔPk nécessaires sur l'ensemble des axes positionnels pour atteindre un jeu de repères anatomiques cibles prédéfinis. L'observation qualitative de ces résultats montre que le modèle parvient systématiquement à positionner le C-arm au-dessus de l'ensemble des régions d'intérêt (ROIs) testées. Cette performance démontre la capacité de localisation du modèle dans un environnement simulé, bien qu'aucune quantification chiffrée (métriques d'erreur, taille d'échantillon) ne soit rapportée dans cette section pour étayer l'évaluation qualitative. Cette conclusion présente un pipeline de contrôle du C-arm conçu pour automatiser de façon sûre et fiable le positionnement en fluoroscopie interventionnelle, en s'appuyant sur la localisation de repères anatomiques et la quantification de la confiance/incertitude comme sous-modules intégrables à des systèmes autonomes plus larges. La méthode proposée atteint une bonne précision de localisation et une calibration fiable de la confiance sur plusieurs architectures de backbone, bien que les erreurs varient selon les repères, avec des valeurs plus élevées pour les régions anatomiquement dynamiques. Les auteurs soulignent plusieurs limites actuelles : le contrôle se limite à 3 des 6 degrés de liberté du C-arm (axes translationnels uniquement), la validation a été réalisée sur des radiographies numériques reconstruites (DRR) synthétiques plutôt que sur des données X-ray réelles, et l'application a été restreinte à la thrombectomie du stroke. Les travaux futurs envisagés incluent l'extension au contrôle rotationnel, la généralisation à d'autres procédures interventionnelles, la validation sur données radiographiques réelles, et le transfert des politiques apprises en simulation vers un C-arm physique.

Cette étude propose un pipeline automatisé pour le positionnement du C-arm en fluoroscopie, formalisé comme une tâche de régression prédisant les déplacements nécessaires sur les trois axes positionnels pour atteindre des repères anatomiques cibles à partir d'une image radiographique d'entrée. Le modèle intègre une quantification de l'incertitude aléatoire (via des prédictions gaussiennes et une perte de log-vraisemblance négative) et de l'incertitude épistémique (via Monte Carlo Dropout), combinée à de la prédiction conforme pour construire des intervalles de confiance sphériques 3D autour des repères prédits, avec garanties de couverture statistique formelles. L'architecture repose sur un réseau backbone produisant une représentation latente, enrichie d'un encodage positionnel de la pose du C-arm, puis traitée par une tête de régression pour produire les déplacements prédits. Le système a été validé sur un jeu de données radiographiques synthétiques généré par DeepDRR à partir de tomodensitométries de la base NM-DID, incluant un cas d'usage de thrombectomie pour AVC, démontrant une localisation performante et des estimations d'incertitude calibrées.


## Raw_C-Arm-Based_Cbct


(45) C-arm-based interventional CBCT systems. One can use the C-arm for fluoroscopy and projective angiography (including digitally subtracted angiography). However, by putting the C-arm in a fast-spin mode while acquiring images, one can obtain projection data that can be converted into relatively high-quality, highcontrast CT images. Interventional procedures are usually performed using fluoroscopy. The operator can use the CBCT mode intermittently for clarification and 3D localisation (Orth et al., 2008;Schafer et al., 2011). These machines, therefore, enable a seamless integration of these previously separate modalities. They are used in angiographic, surgical, orthopaedic, urologic, and other interventional settings.

(45) C-arm-based interventional CBCT systems. One can use the C-arm for fluoroscopy and projective angiography (including digitally subtracted angiography). However, by putting the C-arm in a fast-spin mode while acquiring images, one can obtain projection data that can be converted into relatively high-quality, highcontrast CT images. Interventional procedures are usually performed using fluoroscopy. The operator can use the CBCT mode intermittently for clarification and 3D localisation (Orth et al., 2008;Schafer et al., 2011). These machines, therefore, enable a seamless integration of these previously separate modalities. They are used in angiographic, surgical, orthopaedic, urologic, and other interventional settings.


## Conclusion


This work proposed a pipeline for C-arm control to achieve safe and reliable automation in interventional fluoroscopy. This contribution is seen as a step toward fully autonomous C-arm systems capable of moving from any initial point to any desired target. The method demonstrated strong localization accuracy and reliable confidence calibration across a range of backbone architectures.


## Insight


methodology: Le problème de positionnement du C-arm est formalisé comme une tâche de régression prédisant, à partir d'une image X-ray et de la pose actuelle, les déplacements nécessaires sur les axes x, y et z pour atteindre plusieurs repères anatomiques cibles prédéfinis de façon indépendante.

methodology: L'utilisation d'un scanner CT C-arm permettant l'acquisition d'images volumétriques sous des conditions de mise en charge réalistes (position debout à 0˚ et accroupie à 30˚) constitue une amélioration méthodologique par rapport aux études antérieures ayant recours à des positions non physiologiques telles que le décubitus dorsal ou l'appui partiel sur l'équipement.

efficacy: Le modèle parvient à positionner automatiquement le C-arm au-dessus de l'ensemble des régions d'intérêt testées, validant l'approche sur un jeu de données radiographiques synthétiques dérivé de tomodensitométries réelles, y compris dans un cas d'usage simulé de thrombectomie pour AVC.


## Discussion


Cette conclusion présente un pipeline de contrôle du C-arm conçu pour automatiser de façon sûre et fiable le positionnement en fluoroscopie interventionnelle, en s'appuyant sur la localisation de repères anatomiques et la quantification de la confiance/incertitude comme sous-modules intégrables à des systèmes autonomes plus larges. La méthode proposée atteint une bonne précision de localisation et une calibration fiable de la confiance sur plusieurs architectures de backbone, bien que les erreurs varient selon les repères, avec des valeurs plus élevées pour les régions anatomiquement dynamiques. Les auteurs soulignent plusieurs limites actuelles : le contrôle se limite à 3 des 6 degrés de liberté du C-arm (axes translationnels uniquement), la validation a été réalisée sur des radiographies numériques reconstruites (DRR) synthétiques plutôt que sur des données X-ray réelles, et l'application a été restreinte à la thrombectomie du stroke. Les travaux futurs envisagés incluent l'extension au contrôle rotationnel, la généralisation à d'autres procédures interventionnelles, la validation sur données radiographiques réelles, et le transfert des politiques apprises en simulation vers un C-arm physique.


## Raw_Methods


Fig. 1 Overview of our method: first, using a single 3D CT scan of the patient, we plan the intervention (i.e. the anatomical structures of interest are segmented and determine the optimal C-arm pose). Second, we train a neural network using randomized deformations and small randomized rigid transformations. Third, at the time of the intervention, the C-arm is adjusted to the planned pose, an X-ray image is acquired, and the network predicts in real-time the 3D deformation field from which we visually augment the fluoroscopic image.

In order to be clinically relevant, our registration framework is based upon the most common steps of image-guided interventions (see figure 1). At planning time, a 3D CT scan of the patient is acquired, structures of interest are segmented and the planning of the intervention is performed. At this stage, the pose of the C-arm and the pose of the patient are often chosen. Then, at treatment time, the patient and the C-arm are positioned following the treatment planning. To position the C-arm in the planned pose, a rigid registration must be performed. This step may be performed interactively [13] or automatically [14]. In either case, the C-arm cannot be aligned perfectly to the targeted pose, resulting in a small pose error that must be accounted for by the registration method. Finally, a non-rigid registration method is often needed to compensate for the possible large non-rigid deformations and map the segmented structures of interest onto the fluoroscopic image. Remember that our o

In a C-arm system, X-rays are emitted from a point source, pass through the patient-where they are attenuated according to tissue density-and are subsequently detected by a flat-panel detector, forming a two-dimensional projection. To model this mathematically for 3D reconstruction, the continuous physical space containing the patient is discretized into a 3D voxel grid (specifically defined in this study as a high-resolution 300 × 300 × 300 volumetric space). As illustrated in Fig. 2, a sparse-view setup involves simulating geometric rays originating from discrete source positions (e.g., 𝑆𝑆 1 and 𝑆𝑆 2 along a rotation arc) that intersect this voxelized domain. The fundamental task of the forward projection model is to calculate the cumulative attenuation along each ray path as it travels from the source to a corresponding pixel 𝐏𝐏 on the detector plane. The geometric magnification of the https://doi.org/10.1038/s41598-026-79689-3 resulting image and the specific sequence of voxels int

In a C-arm system, X-rays are emitted from a point source, pass through the patient-where they are attenuated according to tissue density-and are subsequently detected by a flat-panel detector, forming a two-dimensional projection. To model this mathematically for 3D reconstruction, the continuous physical space containing the patient is discretized into a 3D voxel grid (specifically defined in this study as a high-resolution 300 × 300 × 300 volumetric space). As illustrated in Fig. 2, a sparse-view setup involves simulating geometric rays originating from discrete source positions (e.g., 𝑆𝑆 1 and 𝑆𝑆 2 along a rotation arc) that intersect this voxelized domain. The fundamental task of the forward projection model is to calculate the cumulative attenuation along each ray path as it travels from the source to a corresponding pixel 𝐏𝐏 on the detector plane. The geometric magnification of the https://doi.org/10.1038/s41598-026-79689-3 resulting image and the specific sequence of voxels int


## Raw_Dataset


X-rays were acquired from anterior-posterior (AP), lateral, and oblique views using a clinical-grade mobile C-arm (Cios Spin®, Siemens Healthineers, Erlangen, Germany). The C-arm was rotated in 3 • increments over a transverse orbit of ±102 • and tilted in 3 • increments over a sagittal range of ±25 • . Additional lateral views were captured with 5 • sagittal tilts over a range of ±15 • . The X-ray beam was centered on the L3 vertebra to ensure full coverage of the lumbar spine. While the data for this specific study was acquired using a single C-arm model, the style transfer approach itself has been previously validated for its ability to generalize across different X-ray machines in our prior work 17 , supporting its robustness against device-specific overfitting.

X-rays were acquired from anterior-posterior (AP), lateral, and oblique views using a clinical-grade mobile C-arm (Cios Spin®, Siemens Healthineers, Erlangen, Germany). The C-arm was rotated in 3 • increments over a transverse orbit of ±102 • and tilted in 3 • increments over a sagittal range of ±25 • . Additional lateral views were captured with 5 • sagittal tilts over a range of ±15 • . The X-ray beam was centered on the L3 vertebra to ensure full coverage of the lumbar spine. While the data for this specific study was acquired using a single C-arm model, the style transfer approach itself has been previously validated for its ability to generalize across different X-ray machines in our prior work 17 , supporting its robustness against device-specific overfitting.


## Methodologie


Cette étude propose un pipeline automatisé pour le positionnement du C-arm en fluoroscopie, formalisé comme une tâche de régression prédisant les déplacements nécessaires sur les trois axes positionnels pour atteindre des repères anatomiques cibles à partir d'une image radiographique d'entrée. Le modèle intègre une quantification de l'incertitude aléatoire (via des prédictions gaussiennes et une perte de log-vraisemblance négative) et de l'incertitude épistémique (via Monte Carlo Dropout), combinée à de la prédiction conforme pour construire des intervalles de confiance sphériques 3D autour des repères prédits, avec garanties de couverture statistique formelles. L'architecture repose sur un réseau backbone produisant une représentation latente, enrichie d'un encodage positionnel de la pose du C-arm, puis traitée par une tête de régression pour produire les déplacements prédits. Le système a été validé sur un jeu de données radiographiques synthétiques généré par DeepDRR à partir de tomodensitométries de la base NM-DID, incluant un cas d'usage de thrombectomie pour AVC, démontrant une localisation performante et des estimations d'incertitude calibrées.


## Raw_Three-Dimensional_Imaging


Through the acquisition of a spin with the record imaging mode, C-arm systems can generate volumetric images that offer high spatial resolution but only moderate contrast resolution. A reconstruction algorithm then computes function µ Ω of the patient from the set of acquired measurements called projections.
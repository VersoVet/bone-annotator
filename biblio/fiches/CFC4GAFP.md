# PELE scores: pelvic X-ray landmark detection with pelvis extraction and enhancement.



## Resume


PELE scores: pelvic X-ray landmark detection with pelvis extraction and enhancement.

Pelvic X-ray (PXR) is widely utilized in clinical decision-making associated with the pelvis, the lower part of the trunk that supports and balances the trunk. In particular, PXR-based landmark detection facilitates downstream analysis and computer-assisted diagnosis and treatment of pelvic diseases. Although PXR has the advantages of low radiation and reduced cost compared to computed tomography (CT), it characterizes the 2D pelvis-tissue superposition of 3D structures, which may affect the accuracy of landmark detection in some cases. However, the superposition nature of PXR is implicitly handled by existing deep learning-based landmark detection methods, which mainly design the deep network structures for better detection performances. Explicit handling of the superposition nature of PXR is rarely done.

PDF - Enhanced landmark detection model in pelvic fluoro...

Automated landmark detection offers an efficient approach for medical professionals to understand patient anatomic structure and positioning using intra-operative imaging. While current detection methods for pelvic fluoroscopy demonstrate promising accuracy, most assume a fixed Antero-Posterior view of the pelvis. However, orientation often deviates from this standard view, either due to repositioning of the imaging unit or of the target structure itself. To address this limitation, we propose a novel framework that incorporates 2D/3D landmark registration into the training of a U-Net landmark prediction model. We analyze the performance difference by comparing landmark detection accuracy between the baseline U-Net, U-Net trained with Pose Estimation Loss, and U-Net fine-tuned with Pose Estimation Loss under realistic intra-operative conditions where patient pose is variable.

PFUS1: Premier pelvic floor ultrasound segmentation dataset. A resource for advancing research.

Fig. 1. Sharp angle values obtained with different patient positioning, demonstrating changes in pelvic inclination on an anteroposterior radiograph.

Learning to detect anatomical landmarks of the pelvis in X-rays from arbitrary views.

Minimally invasive alternatives are now available for many complex surgeries. These approaches are enabled by the increasing availability of intra-operative image guidance. Yet, fluoroscopic X-rays suffer from projective transformation and thus cannot provide direct views onto anatomy. Surgeons could highly benefit from additional information, such as the anatomical landmark locations in the projections, to support intra-operative decision making. However, detecting landmarks is challenging since the viewing direction changes substantially between views leading to varying appearance of the same landmark. Therefore, and to the best of our knowledge, view-independent anatomical landmark detection has not been investigated yet.

Multi-landmark environment analysis with reinforcement learning for pelvic abnormality detection and quantification

Landet: an efficient physics-informed deep learning approach for automatic detection of anatomical landmarks and measurement of spinopelvic alignment.

An efficient physics-informed deep learning approach for extracting spinopelvic measures from X-ray images is introduced and its performance is evaluated against manual annotations.

Fig. 1. Sharp's angle for different pelvic positions with changes in pelvic inclination on an anteroposterior radiograph.

Fig. 3. Method for measuring pelvic bone parameters: a, medial surface of the right pelvic bone; b, lateral surface of the right pelvic bone; c, pelvis. 1, anterior inferior iliac spine; 2, intersection point of the Y-shaped cartilage growth plate with the pubic crest; 3, intersection point of the Y-shaped cartilage growth plate with the obturator crest; 4, ischial spine; 5, reference point on the body of the S1 vertebra.


## Raw_Introduction


Anatomical landmark detection is the process of identifying clinically significant points on medical images that correspond to specific anatomical structures in the underlying physical anatomy. The landmarks in radiographic images function as reference points for surgical planning, post-operative assessment, and other biomechanical analyses. [1][2][3] This is particularly significant in orthopedic procedures for the pelvic region, where complex threedimensional (3D) bone structure is often interpreted from two-dimensional (2D) projections. Landmarking on the pelvic bone presents difficulties due to its wide anatomical differences between patients, overlapping bone structures in projected radiographs, and the irregular geometry of key structures such as the acetabulum and sacroiliac joints.

cture [2] for this domain, directly addressing the annotation bottleneck that renders supervised approaches impractical in this setting, (2) a reproducible evaluation benchmark for unsupervised pelvic MRI anomaly detection, and provide the first head-to-head comparison between reconstruction-based and generative detection paradigms, revealing complementary strengths that inform future system design and (3) clinically actionable real-time performance, delivering simultaneous frame-level slice flagging and spatially precise pixel-level anomaly maps immediately available at the scanner to adapt acquisition protocols immediately.


## Raw_Full_Text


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

ndmark points, that are easily identiﬁable for radiologists. The
inferior pubic point as the origin, the sacrococcygeal joint and two
points marking the ischial spines.
Any image points or measurements can subsequently be trans-
formed from the original scanner coordinate system to the newly
established pelvic coordinate system. The bony landmarks points, as
well as the image points and measurements currently need to be
Fig. 1 Interface to classify and validate segmentations in dataset
creation
Fig. 2 Prostate volume rendering performed by 3D Slicer from
ultrasound images segmented by the network
Int J CARS (2020) 15 (Suppl 1):S1–S214
S159
123


## Table


Tableau: Study characteristics: (A) pelvic radiograph and (B) ultrasonography.
| Study |
| --- |


## Quote


Case report with clinical, pelvic ultrasound (US), and non-contrast pelvic MRI correlation before tissue expulsion, followed by pathologic examination and 3-month imaging follow-up

The pelves were dissected, and the pelvic muscles and viscera were marked with barium paste and metallic wires for radiographic visualization.

manual measurements obtained from anteroposterior pelvic X-rays exhibit considerable errors and poor reproducibility. This is primarily due to the strong subjectivity involved in different observers' identification of anatomical landmarks


## Insight


methodology: L’intégration d’une perte d’estimation de pose dans un U-Net de détection de landmarks pelviens vise à corriger la limitation des pertes de segmentation pixel-wise, qui ne pénalisent pas directement l’erreur géométrique de localisation, en couplant détection 2D et estimation de pose caméra pour le recalage 2D/3D.

implications: L'échographie pelvienne a contribué au diagnostic, lequel a été confirmé par l'examen anatomopathologique, illustrant l'intérêt d'un bilan d'imagerie complémentaire dans ce contexte aux urgences.

methodology: Il s'agit de la première étude à appliquer une stratégie de landmarking (détection de points de repère) directement sur des échographies de hanche pour le diagnostic de la DDH, une approche jusque-là principalement utilisée sur des radiographies pelviennes, malgré la plus grande variabilité inhérente à l'imagerie échographique par rapport à l'imagerie radiographique.

efficacy: Pour mesurer l'efficacité d'un traitement dans les douleurs pelvipérinéales chroniques, le pourcentage d'amélioration sur l'échelle numérique apparaît comme l'indicateur le plus pertinent, permettant une appréciation individualisée de la réponse thérapeutique.


## Raw_Landmarking


Landmark digitization was performed in 3D Slicer (version 5.2.2) on the exported pelvic surface meshes [18][19][20]. To ensure consistency, all landmarking was carried out by a single observer using a standardized landmark protocol. Because landmarking was performed by a single investigator, repeatability estimates reflect intra-observer consistency; inter-observer reliability was not assessed in the present study. A total of 14 threedimensional landmarks were recorded for each specimen (Figure 1). The landmark configuration was selected to provide a robust and repeatable representation of overall pelvic geometry in clinically derived CT data. Landmarks were restricted to clearly identifiable, anatomically homologous points that could be located consistently across individuals and across species, minimizing ambiguity due to variable image quality or subtle anatomical variation. The chosen set spans the major pelvic regions (ilium, ischium, pubis and the acetabular area), thereby captur

ing both global shape variation and left-right differences relevant to object symmetry analyses. Landmarks 1 and 2 were placed on midline anatomical locations, whereas the remaining landmarks were positioned as bilateral pairs on the left and right sides of the pelvis, enabling object-symmetry analyses. All landmarks were defined at clearly identifiable anatomical points to maximize repeatability across specimens and between replicate digitizations.


## Raw_Discussion


y also be useful in the initial assessment of pelvic injuries.
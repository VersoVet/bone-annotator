# Learning to detect anatomical landmarks of the pelvis in X-rays from arbitrary views.



## Resume


Learning to detect anatomical landmarks of the pelvis in X-rays from arbitrary views.

Minimally invasive alternatives are now available for many complex surgeries. These approaches are enabled by the increasing availability of intra-operative image guidance. Yet, fluoroscopic X-rays suffer from projective transformation and thus cannot provide direct views onto anatomy. Surgeons could highly benefit from additional information, such as the anatomical landmark locations in the projections, to support intra-operative decision making. However, detecting landmarks is challenging since the viewing direction changes substantially between views leading to varying appearance of the same landmark. Therefore, and to the best of our knowledge, view-independent anatomical landmark detection has not been investigated yet.

Multi-landmark environment analysis with reinforcement learning for pelvic abnormality detection and quantification

PDF - Enhanced landmark detection model in pelvic fluoro...

Automated landmark detection offers an efficient approach for medical professionals to understand patient anatomic structure and positioning using intra-operative imaging. While current detection methods for pelvic fluoroscopy demonstrate promising accuracy, most assume a fixed Antero-Posterior view of the pelvis. However, orientation often deviates from this standard view, either due to repositioning of the imaging unit or of the target structure itself. To address this limitation, we propose a novel framework that incorporates 2D/3D landmark registration into the training of a U-Net landmark prediction model. We analyze the performance difference by comparing landmark detection accuracy between the baseline U-Net, U-Net trained with Pose Estimation Loss, and U-Net fine-tuned with Pose Estimation Loss under realistic intra-operative conditions where patient pose is variable.

PELE scores: pelvic X-ray landmark detection with pelvis extraction and enhancement.

Pelvic X-ray (PXR) is widely utilized in clinical decision-making associated with the pelvis, the lower part of the trunk that supports and balances the trunk. In particular, PXR-based landmark detection facilitates downstream analysis and computer-assisted diagnosis and treatment of pelvic diseases. Although PXR has the advantages of low radiation and reduced cost compared to computed tomography (CT), it characterizes the 2D pelvis-tissue superposition of 3D structures, which may affect the accuracy of landmark detection in some cases. However, the superposition nature of PXR is implicitly handled by existing deep learning-based landmark detection methods, which mainly design the deep network structures for better detection performances. Explicit handling of the superposition nature of PXR is rarely done.

Learning-based landmark detection in pelvis x-rays with attention mechanism: data from the osteoarthritis initiative

Abstract
               Patients with developmental dysplasia of the hip can have this problem throughout their lifetime. The problem is difficult to detect by radiologists throughout x-ray because of an abrasion of anatomical structures. Thus, the landmarks should be automatically and precisely located. In this paper, we propose an attention mechanism of combining multi-dimension information on the basis of separating spatial dimension. The proposed attention mechanism decouples spatial dimension and forms width-channel dimension and height-channel dimension by 1D pooling operations in the height and width of spatial dimension. Then non-local means operations are performed to capture the correlation between long-range pixels in width-channel dimension, as well as that in height-channel dimension at different resolutions. The proposed attention mechanism modules are inserted into the skipped connections of U-Net to form a novel landmark detection structure. This landmark detection method was trained and evaluated through five-fold cross-validation on an open-source dataset, including 524 pelvis x-ray, each containing eight landmarks in pelvis, and achieved excellent performance compared to other landmark detection models. The average point-to-point errors of U-Net, HR-Net, CE-Net, and the proposed network were 3.5651 mm, 3.6118 mm, 3.3914 mm and 3.1350 mm, respectively. The results indicate that the proposed method has the highest detection accuracy. Furthermore, an open-source pelvis dataset is annotated and released for open research.

Anatomical landmark detection on bi-planar radiographs for predicting spinopelvic parameters.

Accurate landmark detection is essential for precise analysis of anatomical structures, supporting diagnosis, treatment planning, and monitoring in patients with spinal deformities. Conventional methods rely on laborious landmark identification by medical experts, which motivates automation. The proposed deep learning pipeline processes bi-planar radiographs to determine spinopelvic parameters and Cobb angles without manual supervision.

Landet: an efficient physics-informed deep learning approach for automatic detection of anatomical landmarks and measurement of spinopelvic alignment.

An efficient physics-informed deep learning approach for extracting spinopelvic measures from X-ray images is introduced and its performance is evaluated against manual annotations.

Collaborative regression-based anatomical landmark detection

Anatomical landmark segmentation in uterine cervix images using deep learning

Region-guided adversarial learning for anatomical landmark detection in uterus ultrasound image

An artificial intelligence study: automatic description of anatomic landmarks on panoramic radiographs in the pediatric population.

Panoramic radiographs, in which anatomic landmarks can be observed, are used to detect cases closely related to pediatric dentistry. The purpose of the study is to investigate the success and reliability of the detection of maxillary and mandibular anatomic structures observed on panoramic radiographs in children using artificial intelligence.


## Raw_Task-Based_Evaluation


Fundamentally, the goal of DeepDRR is to enable the learning of models on synthetically generated data that generalizes to unseen clinical fluoroscopy with-out re-training or other domain adaptation strategies. To this end, we consider anatomical landmark detection in X-ray images of the pelvis from arbitrary views [9]. The authors annotated 23 anatomical landmarks in CT volumes of the pelvis (Fig. 3, last column) and generated DRRs with annotations on a spherical segment covering 120 • and 90 • in RAO/LAO and CRAN/CAUD, respectively. Then, a sequential prediction framework is learned and, upon convergence, used to predict the 23 anatomical landmarks in unseen, real X-ray images of cadaver studies. The network is learned twice: First, on conventionally generated DRRs assuming a single material and mono-energetic spectrum, and second, on Deep-DRRs as described in Sec. 2.2. Images had 615 × 479 pixels with 0.616 2 mm pixel size. We used the spectrum of a tungsten anode operated at 120 kV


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


## Raw_Introduction


Anatomical landmark detection is the process of identifying clinically significant points on medical images that correspond to specific anatomical structures in the underlying physical anatomy. The landmarks in radiographic images function as reference points for surgical planning, post-operative assessment, and other biomechanical analyses. [1][2][3] This is particularly significant in orthopedic procedures for the pelvic region, where complex threedimensional (3D) bone structure is often interpreted from two-dimensional (2D) projections. Landmarking on the pelvic bone presents difficulties due to its wide anatomical differences between patients, overlapping bone structures in projected radiographs, and the irregular geometry of key structures such as the acetabulum and sacroiliac joints.

Classical supervised machine learning approaches are particularly ill-suited, as many clinically relevant anomalies are rare, heterogeneous, and difficult to label [18]. Moreover, for interventional settings, it is impractical to collect large, well-annotated datasets representing adverse events [21]. This motivates the use of unsupervised anomaly detection, where models learn a representation of "normal" pelvic anatomy and dynamics from routine cases and flag deviations without requiring explicit labels [8]. Recent advances in deep learning, spatio-temporal modeling, and generative models can potentially detect subtle deviations that may be invisible to the naked eye or that emerge gradually over time [9,16]. However, translating these techniques to pelvic MRI poses unique challenges and requires due to the inherent data paucity bespoke methods [7,21]. This work contributes (1) a novel framework for unsupervised pelvic anomaly detection, systematically redesigning the Dinomaly archite


## Raw_Landmarking


ing both global shape variation and left-right differences relevant to object symmetry analyses. Landmarks 1 and 2 were placed on midline anatomical locations, whereas the remaining landmarks were positioned as bilateral pairs on the left and right sides of the pelvis, enabling object-symmetry analyses. All landmarks were defined at clearly identifiable anatomical points to maximize repeatability across specimens and between replicate digitizations.


## Quote


manual measurements obtained from anteroposterior pelvic X-rays exhibit considerable errors and poor reproducibility. This is primarily due to the strong subjectivity involved in different observers' identification of anatomical landmarks

A radiomics-based machine-learning algorithm was developed to rapidly diagnose fractures in pelvic X-ray images and classify pelvic instability.

The proposed approach uses segmentation based on vertebral shape, followed by landmark identification using specific anatomical rules.


## Raw_Anatomy-Grounded_Symmetric_Warping


Given the input PXR image, our method first produces ROI of the anterior pelvis and anatomically-grounded warp to reveal the bilateral symmetry of the anatomy. The steps of ROI and warp generation are illustrated in Figure 2. First, a powerful graph-based landmark detection [19] is applied to detect 16 skeletal landmarks, including 7 pairs of bilateral symmetric landmarks and 2 points on pubic symphysis. From the landmarks, a line of bilateral symmetry is regressed, and the image is flipped with respect to it. Since we focus on detecting anterior pelvic fractures, where the dangers of massive bleeding is high and fractures are hard to detect, we extract ROIs of the anterior pelvis from the two images as a bounding box of landmarks on the pubis and ischium, which are referred as I and I f . A pixel-to-pixel warp from I f to I is generated from the corresponding landmarks in I f and I using the classic TPS warp [3], denoted as T . Note, the warp T is not directly used to align the images
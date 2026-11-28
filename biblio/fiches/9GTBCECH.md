# Atlas-based automatic planning and 3D–2D fluoroscopic guidance in pelvic trauma surgery



## Resume


Atlas-based automatic planning and 3D–2D fluoroscopic guidance in pelvic trauma surgery

Abstract
                  Percutaneous screw fixation in pelvic trauma surgery is a challenging procedure that often requires long fluoroscopic exposure times and trial-and-error insertion attempts along narrow bone corridors of the pelvis. We report a method to automatically plan surgical trajectories using preoperative CT and assist device placement by augmenting the fluoroscopic scene with planned trajectories.
                  A pelvic shape atlas was formed from 40 CT images and used to construct a statistical shape model (SSM). Each member of the atlas included expert definition of volumetric regions representing safe trajectory within bone corridors for fixating 10 common fracture patterns. Patient-specific planning is obtained by mapping the SSM to the (un-segmented) patient CT via active shape model (ASM) registration and free-form deformation (FFD), and the resulting transformation is used to transfer the atlas trajectory volumes to the patient CT. Fluoroscopic images acquired during K-wire placement are in turn augmented with projection of the planned trajectories via 3D–2D registration. Registration performance was evaluated via leave-one-out cross-validation over the 40-member atlas, computing the root mean square error (RMSE) in pelvic surface alignment (volumetric registration error), the positive predicted value (PPV) of volumetric trajectories within bone corridors (safety of the automatically planned trajectories), and the distance between trajectories within the planned volume and the bone cortex (absence of breach). A cadaver study was conducted in which K-wires were placed under fluoroscopic guidance to validate 3D–2D registration accuracy and evaluate the potential utility of augmented fluoroscopy with planned trajectories.
                  The leave-one-out cross-validation achieved surface RMSE of 2.2  ±  0.3 mm after ASM registration and 1.8  ±  0.2 mm after FFD refinement. Automatically determined surgical plans conformed within bone corridors with PPV  &gt;  90% and centerline trajectory within 3–5 mm of the bone cortex. 3D–2D registration in the cadaver study achieved 0.3  ±  0.8 mm accuracy (in-plane translation) and  &lt;4° accuracy (in-plane rotation). Fluoroscopic images augmented with planning data exhibited  &gt;90% conformance of volumetric planning data overlay within bone, and all centerline trajectories were within safe corridors.
                  The approach yields a method for both automatic planning of pelvic fracture fixation and augmentation of fluoroscopy for improved surgical precision and safety. The method does not require segmentation of the patient CT, operates without additional hardware (e.g. tracking systems), and is consistent with common workflow in fluoroscopically guided procedures. The approach has the potential to reduce operating time and radiation dose by minimizing trial-and-error attempts in percutaneous screw placement.

Patch-Based Image Similarity for Intraoperative 2D/3D Pelvis Registration During Periacetabular Osteotomy

Periacetabular osteotomy is a challenging surgical procedure for treating developmental hip dysplasia, providing greater coverage of the femoral head via relocation of a patient's acetabulum. Since fluoroscopic imaging is frequently used in the surgical workflow, computer-assisted X-Ray navigation of osteotomes and the relocated acetabular fragment should be feasible. We use intensity-based 2D/3D registration to estimate the pelvis pose with respect to fluoroscopic images, recover relative poses of multiple views, and triangulate landmarks which may be used for navigation. Existing similarity metrics are unable to consistently account for the inherent mismatch between the preoperative intact pelvis, and the intraoperative reality of a fractured pelvis. To mitigate the effect of this mismatch, we continuously estimate the relevance of each pixel to solving the registration and use these values as weightings in a patch-based similarity metric. Limiting computation to randomly selected su

Fast 2D-3D marker-based registration of CT and X-ray fluoroscopy images for image-guided surgery

A new approach to computer-aided spine surgery: fluoroscopy-based surgical navigation

A Fully Automated Deep Learning Pipeline for Anatomical Landmark Localization on Three-Dimensional Pelvic Surface Scans.

Accurate identification of anatomical landmarks on three-dimensional (3D) pelvic surface scans is essential for musculoskeletal assessment, yet manual procedures remain limited by operator dependence and soft tissue variability. This study presents a fully automated deep learning pipeline for localizing anatomical landmarks on the posterior pelvic region from raw 3D point cloud data. The pipeline integrates three modules: PelvicROINet for extracting the region of interest, PelvicAlignNet for rotation correction to standardize posture, and PelvicLandmarkNet for localizing six anatomical landmarks including the bilateral posterior superior iliac spines, bilateral iliac crests, L1, and L4. The models were trained independently with task-specific annotations and combined sequentially during inference. Under a subject-level split evaluation setting, the fully integrated system achieved a median error of 11.25 mm, demonstrating consistent localization performance across unseen subjects. Comp

PDF - Enhanced landmark detection model in pelvic fluoro...

Automated landmark detection offers an efficient approach for medical professionals to understand patient anatomic structure and positioning using intra-operative imaging. While current detection methods for pelvic fluoroscopy demonstrate promising accuracy, most assume a fixed Antero-Posterior view of the pelvis. However, orientation often deviates from this standard view, either due to repositioning of the imaging unit or of the target structure itself. To address this limitation, we propose a novel framework that incorporates 2D/3D landmark registration into the training of a U-Net landmark prediction model. We analyze the performance difference by comparing landmark detection accuracy between the baseline U-Net, U-Net trained with Pose Estimation Loss, and U-Net fine-tuned with Pose Estimation Loss under realistic intra-operative conditions where patient pose is variable.

Enhanced landmark detection model in pelvic fluoroscopy using 2D/3D registration loss

Spinal navigation with AI-driven 3D-reconstruction of fluoroscopy images: an ex-vivo feasibility study.

<h4>Background</h4>With the increasing number of surgeries utilizing spinal instrumentation, three-dimensional surgical navigation aims to improve the accuracy of implant placement. However, its widespread clinical adaption has been hindered by factors such as high radiation exposure and interference with standard surgical workflows.<h4>Methods</h4>X23D is a novel AI-based fluoroscopy reconstruction technique that generates a 3D anatomical model of the spine from only four fluoroscopy images. Based on this technology, we developed a prototype for the surgical navigation of pedicle screws placement of the lumbar spine, visualizing the 3D-reconstructed spine anatomy and the surgical drill position in real-time. An ex-vivo study was conducted to compare the accuracy of the X23D-based navigation approach with fluoroscopy-aided freehand instrumentation. Five board-certified surgeons placed pedicle screws on six human torsi within a realistic surgical environment. Breach rate, site and exten

3D path planning for robot-assisted vertebroplasty from arbitrary Bi-plane X-ray via differentiable rendering

Robotic systems are transforming image-guided interventions by enhancing accuracy and minimizing radiation exposure. A significant challenge in robotic assistance lies in surgical path planning, which often relies on the registration of intraoperative 2D images with preoperative 3D CT scans. This requirement can be burdensome and costly, particularly in procedures like vertebroplasty, where preoperative CT scans are not routinely performed. To address this issue, we introduce a differentiable rendering-based framework for 3D transpedicular path planning utilizing bi-planar 2D X-rays. Our method integrates differentiable rendering with a vertebral atlas generated through a Statistical Shape Model (SSM) and employs a learned similarity loss to refine the SSM shape and pose dynamically, independent of fixed imaging geometries. We evaluated our framework in two stages: first, through vertebral reconstruction from orthogonal X-rays for benchmarking, and second, via clinician-in-the-loop path planning using arbitrary-view X-rays. Our results indicate that our method outperformed a normalized cross-correlation baseline in reconstruction metrics (DICE: 0.75 vs. 0.65) and achieved comparable performance to the state-of-the-art model ReVerteR (DICE: 0.77), while maintaining generalization to arbitrary views. Success rates for bipedicular planning reached 82% with synthetic data and 75% with cadaver data, exceeding the 66% and 31% rates of a 2D-to-3D baseline, respectively. In conclusion, our framework demonstrates the feasibility of versatile, CT-free 3D path planning for robot-assisted vertebroplasty, accommodating diverse intraoperative imaging conditions without requiring preoperative CT scans.

2D/3D registration based on biplanar X-ray and CT images for surgical navigation.

Image-based 2D/3D registration is a crucial technology for fluoroscopy-guided surgical interventions. However, traditional registration methods relying on a single X-ray image into surgical navigation systems. This study proposes a novel 2D/3D registration approach utilizing biplanar X-ray images combined with computed tomography (CT) to significantly reduce registration and navigation errors. The method is successfully implemented in a surgical navigation system, enhancing its precision and reliability.


## Synthese


Cet article publié dans Physics in Medicine and Biology en 2019 présente une méthode de planification automatique de trajectoires chirurgicales percutanées pour la fixation de fractures pelviennes, couplée à un guidage par fluoroscopie augmentée. Les auteurs construisent un atlas de forme statistique pelvien à partir de 40 CT préopératoires (20 hommes, 20 femmes) issus de la Cancer Imaging Archive, sur lequel sont définis des corridors de trajectoires sûres pour dix patterns de fracture courants. Le recalage patient-spécifique combine un modèle de forme actif (ASM) et une déformation en champ libre (FFD), évité ainsi toute segmentation manuelle du CT du patient, puis les trajectoires planifiées sont projetées sur la scène fluoroscopique intraopératoire via un recalage 3D-2D. La validation croisée leave-one-out sur l'atlas montre que le raffinement FFD améliore significativement la précision du recalage et la conformité des trajectoires par rapport à l'ASM seul, tandis que le recalage 3D-2D atteint une précision sous-millimétrique en translation dans le plan. Une étude cadavérique confirme la faisabilité clinique de l'approche, révèle des risques de brèche corticale peu visibles en projection 2D seule, et démontre des temps de calcul intraopératoires (~5-13 s) compatibles avec un flux de travail chirurgical step-and-shoot. Les auteurs concluent que cette méthode, ne nécessitant ni segmentation patient-spécifique ni matériel de tracking supplémentaire, pourrait réduire le temps opératoire et la dose de radiation en limitant les tentatives d'essai-erreur lors du placement percutané des vis.

L'étude vise à développer et valider une méthode de planification automatique de trajectoires chirurgicales percutanées pour la fixation de fractures pelviennes à partir du CT préopératoire, associée à un guidage par augmentation de la fluoroscopie intraopératoire, sans segmentation manuelle du CT patient ni système de tracking additionnel.


## Quote


L'atlas de forme pelvienne (40 CT) et le recalage ASM+FFD permettent une planification automatique précise des trajectoires chirurgicales sans segmentation du CT patient

The use of intraoperative 3D imaging, planning, and navigation allowed for the precise positioning of implants around the previously installed pelvic hardware despite significant metallic artifacts.

X23D is capable of directly generating a 3D anatomical model of the lumbar spine solely based on a sparse set of three to four intraoperative fluoroscopy images. We combined the X23D-based anatomy reconstruction with optical tool tracking to create a surgical navigation prototype, offering 3D visualization and guidance for PSP without preoperative CT or intraoperative CBCT data.


## Insight


novelty: La méthode proposée permet une planification automatique de trajectoires chirurgicales pelviennes directement à partir d'un atlas de forme statistique, sans nécessiter de segmentation manuelle du CT du patient.


## Raw_Full_Text


cancer in a pelvic cavity by targeting pelvic and retroperitoneal
structures. Patient-tailored image-guided navigation surgery espe-
cially for challenging cases will enhance surgical quality and patient
safety.
References
[1]
Kwak JM, Romagnolo L, Wijsmuller A, Gonzalez C, Agnus V,
Lucchesi FR, Melani A, Marescaux J, Dallemagne B. Stereo-
tactic Pelvic Navigation With Augmented Reality for Transanal
Total
Mesorectal
Excision.
Dis
Colon
Rectum.
2019;62:123–129
[2]
Atallah S, Nassif G, Larach S. Stereotactic navigation for
TAMIS-TME: opening the gateway to frameless, image-guided
abdominal and pelvic surgery. Surg Endosc. 2015;29:207–211
3D evaluation compared for before and after periacetabular
osteotomy using of image matching method
H. Gondo1, T. Shimoto2, S. Hamai1, Y. Nakashima1, A. Ishikawa3, H.
Higaki3
1Kyushu University, Department of Orthopaedic Surgery, Fukuoka,
Japan 2Fukuoka Institute of Technology, Faculty of Information
Engineering, Fukuoka, Japan 3Kyushu Sangyo Universit

ince the anatomy of the
femurhead is disturbed, the correct anatomical position with respect to
the femur is difﬁcult to obtain. This new position (which is approx-
imate)
is
secured
with
a
standard
90
angle
plate
(Synthescondylarplate). The use of patient-speciﬁc 3D models may
improve the planning process, resulting in less OR and ﬂuoroscopy
time [1]. In other applications, such as distal femoral osteotomy, the
use of 3D surgical guides is described, resulting in increased precision
of the OR and less OR and ﬂuoroscopy time [2].
Methods
The pre-operative CT scan is imported into specialized software
(D2P, 3D systems). Both the affected and the healthy site are seg-
mented using this software. The healthy sited is mirrored and is used
as reference for the optimal planning of the osteotomy. The surgery is
virtually performed on the affected site to determine the optimal
cutting plane and the positioning of the screw holes and plate. A
surgical guide is designed based on this planning (


## Raw_Case_2


Both operations were done under general anaesthesia with the patient placed on a Jackson table in a supine position. The navigation system, Stealth Station (Medtronic), was connected to the O-arm machine (Medtronic). The machine was positioned isocentrically over the patient. A reference probe was fixed to the anterior superior iliac spine of the unaffected pelvis to serve as a signal receiver (Figure 3). To confirm the fracture site and position, first anteroposterior and lateral 2D radiographs were taken. Then 3D computerised tomography scan imaging was performed with all the medical personnel leaving the operating theatre. A 3D reconstruction image of the pelvis was generated and integrated together with the previous radiographs onto the Stealth Station screen to provide real-time imaging throughout the surgery.


## Methodologie


Les auteurs ont construit un atlas de forme statistique à partir de 40 CT pelviens avec des corridors de trajectoires définis par des experts pour dix patterns de fracture, puis développé un recalage patient-spécifique combinant modèle de forme actif et déformation en champ libre. La validation a été réalisée par cross-validation leave-one-out sur l'atlas ainsi que par une étude cadavérique évaluant le recalage 3D-2D et le placement de K-wires sous fluoroscopie augmentée.


## Discussion


Les auteurs soulignent que leur approche fournit à la fois un outil de planification automatique et un système d'augmentation de la fluoroscopie visant à améliorer la précision et la sécurité de la fixation percutanée des fractures pelviennes. L'absence de nécessité de segmentation patient-spécifique et de matériel de tracking supplémentaire, combinée à la compatibilité avec le flux de travail existant, en fait une solution potentiellement facile à intégrer en pratique clinique pour réduire le temps opératoire et l'exposition aux radiations.


## Raw_Conclusion


In this paper, we automatically segment MR pelvic images, with the goal to help medical professionals discern anatomical structures more efficiently. Our proposed methods address the three major challenges: high variation of organs' sizes and shapes often with the ambiguous boundaries, similar appearances of different organs, and small number of annotated MR images. To cope with these challenges, we propose Attention-Pyramid network and adopt a data augmentation strategy with image deformation. We experimentally demonstrate the effectiveness of our proposed methods over the baselines.


## Conclusion


La planification 3D préopératoire combinée à la fluoroscopie 2D standard permet une implantation précise et sécurisée d'implants de grande taille dans la région S1, même en présence d'anatomie dysmorphique. Cette technique fournit une alternative pratique aux trajectoires transverses standard lorsqu'elles sont limitées par la qualité osseuse ou l'anatomie pelvienne. Les résultats à court terme soutiennent la faisabilité technique et la sécurité de cette approche, mais des études prospectives sont nécessaires pour évaluer les résultats fonctionnels à long terme.

La planification 3D préopératoire combinée à la fluoroscopie 2D standard permet une implantation précise et sécurisée d'implants de grande taille dans la région S1, même en présence d'anatomie dysmorphique. Cette technique fournit une alternative pratique aux trajectoires transverses standard lorsqu'elles sont limitées par la qualité osseuse ou l'anatomie pelvienne. Les résultats à court terme soutiennent la faisabilité technique et la sécurité de cette approche, mais des études prospectives sont nécessaires pour évaluer les résultats fonctionnels à long terme.


## Raw_Methods


We recorded the patients' sex, age, cause of injury, time from injury to surgery, intraoperative blood loss, lengths of the iliac and sacral segments of the SIS, distances between the SIS entry point and the iliac fracture line, reduction quality, postoperative complications, and clinical outcomes. Upon admission, all patients underwent pelvic X-rays and thin-section CT scans (0.625 mm) to diagnose and classify the fractures and determine the surgical approach. The choice of patient positioning during surgery was determined based on the patient's physiological status and the selected reduction approach. The surgeries were performed by a single experienced trauma surgeon specializing in pelvic fracture treatment, with the assistance of the TiRobot system (TINAVI Medical Technologies, Beijing, China) for intraoperative navigation.
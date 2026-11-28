# Proximal femur fracture detection on plain radiography via feature pyramid networks.



## Resume


Proximal femur fracture detection on plain radiography via feature pyramid networks.

Hip fractures exceed 250,000 cases annually in the United States, with the worldwide incidence projected to increase by 240-310% by 2050. Hip fractures are predominantly diagnosed by radiologist review of radiographs. In this study, we developed a deep learning model by extending the VarifocalNet Feature Pyramid Network (FPN) for detection and localization of proximal femur fractures from plain radiography with clinically relevant metrics. We used a dataset of 823 hip radiographs of 150 subjects with proximal femur fractures and 362 controls to develop and evaluate the deep learning model. Our model attained 0.94 specificity and 0.95 sensitivity in fracture detection over the diverse imaging dataset. We compared the performance of our model against five benchmark FPN models, demonstrating 6-14% sensitivity and 1-9% accuracy improvement. In addition, we demonstrated that our model outperforms a state-of-the-art transformer model based on DINO network by 17% sensitivity and 5% accuracy,

Hierarchical fracture classification of proximal femur X-Ray images using a multistage Deep Learning approach

Automated anatomical landmark detection ondistal femur surface using convolutional neural network

Bone Fracture Detection Using Residual Neural Network

A Deep Learning-Based Method for Automatic Segmentation of Proximal Femur from Quantitative Computed Tomography Images

Purpose: Proximal femur image analyses based on quantitative computed tomography (QCT) provide a method to quantify the bone density and evaluate osteoporosis and risk of fracture. We aim to develop a deep-learning-based method for automatic proximal femur segmentation. Methods and Materials: We developed a 3D image segmentation method based on V-Net, an end-to-end fully convolutional neural network (CNN), to extract the proximal femur QCT images automatically. The proposed V-net methodology adopts a compound loss function, which includes a Dice loss and a L2 regularizer. We performed experiments to evaluate the effectiveness of the proposed segmentation method. In the experiments, a QCT dataset which included 397 QCT subjects was used. For the QCT image of each subject, the ground truth for the proximal femur was delineated by a well-trained scientist. During the experiments for the entire cohort then for male and female subjects separately, 90% of the subjects were used in 10-fold cr

Application of a deep learning algorithm for detection and visualization of hip fractures on plain pelvic radiographs

Femur Fracture Detection Based on Deep Learning Model YOLOv8

Automatic detection and classification of peri-prosthetic femur fracture.

Object classification and localization is a key task of computer-aided diagnosis (CAD) tool. Although there have been numerous generic deep learning (DL) models developed for CAD, there is no work in the literature to evaluate their effectiveness when utilized in diagnosing fractures in proximity of joint implants. In this work, we aim to assess the performance of existing classification systems on binary and multi-class problems (fracture types) using plain radiographs. In addition, we evaluated the performance of object detection systems using the one- and two-stage DL architectures.

Diagnosis of Bone Fracture Based on Deep Learning Networks

Bone and joint enhancement filtering: Application to proximal femur segmentation from uncalibrated computed tomography datasets.

Methods for reliable femur segmentation enable the execution of quality retrospective studies and building of robust screening tools for bone and joint disease. An enhance-and-segment pipeline is proposed for proximal femur segmentation from computed tomography datasets. The filter is based on a scale-space model of cortical bone with properties including edge localization, invariance to density calibration, rotation invariance, and stability to noise. The filter is integrated with a graph cut segmentation technique guided through user provided sparse labels for rapid segmentation. Analysis is performed on 20 independent femurs. Rater proximal femur segmentation agreement was 0.21 mm (average surface distance), 0.98 (Dice similarity coefficient), and 2.34 mm (Hausdorff distance). Manual segmentation added considerable variability to measured failure load and volume (CV

Bone Fracture Detection using Region-Based Convolutional Neural Network

Automated detection and classification of the proximal humerus fracture by using deep learning algorithm

Detection, classification, and characterization of proximal humerus fractures on plain radiographs.

The purpose of this study was to develop a convolutional neural network (CNN) for fracture detection, classification, and identification of greater tuberosity displacement ≥ 1 cm, neck-shaft angle (NSA) ≤ 100°, shaft translation, and articular fracture involvement, on plain radiographs.


## Conclusion


We evaluated deep learning models on end-to-end proximal femur fracture detection and localization from plain radiography with clinically relevant metrics, focusing on the state-of-the-art VarifocalNet FPN. Tested over 823 hip radiographs of 150 fracture subjects and 362 controls, VarifocalNet attained 0.94 specificity and 0.95 sensitivity, outperforming five benchmark FPNs. Taking the first steps in implementing a transformer model for our task, VarifocalNet further outperformed the transformer network DINO and confirmed FPNs as state-of-the-art for small-sample settings such as ours. Employing a highly sensitive and specific automated detection model for proximal femur fracture detection can aid experts in accurate diagnosis. This can reduce further advanced imaging requirements such as CT and MRI, saving patients and healthcare facilities time and resources. Collecting such annotations and extending VarifocalNet for classification and localization of proximal femur fractures of diverse types is an open direction. Our results established that for smallsample settings like ours, FPNs remain state-of-the-art compared to transformer models requiring thousands of annotated images for training 36,84 . Our proposed model based on VarifocalNet outperformed Faster-RCNN, Cascade-RCNN, RetinaNet, FCOS and GCNet by up to 6% AUC, 14% sensitivity, 9% accuracy, and 12% NPV with p-values < 10 -4 .

La méthode proposée, basée sur V-Net, permet une segmentation précise du fémur proximal à partir d'images QCT. Le modèle a démontré une forte performance, avec un potentiel d'application clinique, notamment dans l'analyse par éléments finis du fémur proximal pour l'évaluation de l'ostéoporose et du risque de fracture. Des améliorations sont nécessaires pour les zones à faible contraste, comme la tête fémorale.


## Raw_Full_Text


erates
nearly cost-free region proposals in a fully learnable manner.
Feature Pyramid Network (FPN) [39] is another devel-
opment within this family of methods, designed to enhance
object detection across multiple scales by constructing a
multi-level feature representation. Instead of relying solely
on the deepest layers of a convolutional backbone, where
semantic information is rich but spatial resolution is poor,
FPN introduces a top-down pathway with lateral connections.
This structure combines high-level semantic features with
lower-level spatial details, generating a set of feature maps
at different resolutions. By doing so, FPN enables detectors
to effectively recognize both small and large objects. It was
typically integrated into architectures such as R-CNN, where
it contributed to substantial improvements in detection
performance.
Although two-stage methods achieve high detection accu-
racy, and despite efforts to reduce their computational burden,
their architectural complexi

proximal femur fractures are essential for the indi-
cation of surgery and, if so, to choose the adequate surgical implant.
In order to determine the optimal treatment procedure or intervention,
the vascular anatomy of the femur plays a vital role. In this context,
the Arbetisgemeinschaft fu¨r Osteosynthesefragen (AO-Foundation)
established a generally applicable and valid classiﬁcation system for
fractures of all bones in the skeleton based on radiographs, including
the proximal femur. In this standard, fractures of type ‘‘A’’ are located
in the trochanteric region, whereas fractures of type ‘‘B’’ are found in
the femoral neck. Further subdivision of classes A and B depends on
the speciﬁc location of the fracture and its morphology. However,
several years of training are needed, and inter-reader agreement
ranges between 66 and 71% for trauma surgery residents and expe-
rienced trauma surgeons, respectively. Due to the success of
Convolutional Neural Networks (CNNs) to automatically e


## Raw_Discussion


Despite these limitations, this systematic review has notable strengths. It provides a comprehensive synthesis of available evidence examining the relationship between PF and HJ morphometry and HF patterns using clearly defined radiographic parameters. Rigorous methodology was applied, including adherence to PRISMA guidelines, independent study selection and quality assessment, and systematic data extraction. By focusing on comparable measurements derived from plain radiographs, the findings offer clinically applicable insights for everyday orthopedic practice. Moreover, this represents one of the largest systematic reviews with meta-analysis on this topic to date, incorporating a substantial pooled population, thereby enhancing the robustness of the conclusions. In routine orthopedic practice, proximal femur morphometry can be rapidly obtained from admission radiographs at no additional cost or imaging burden. Integration of these measurements into geriatric fracture pathways may help


## Raw_Introduction


In this paper, a deep-learning based method using a V-Net framework to automatically extract the proximal femur from QCT images is developed and validated.


## Quote


In this paper, a deep-learning based method using a V-Net framework to automatically extract the proximal femur from QCT images is developed and validated.

We proposed a V-Net based method to automatically segment the proximal femur in a QCT scan.

Instead, our approach performed end-to-end detection and localization of proximal femur fractures via one deep-learning model based on VarifocalNet. More importantly, we tested a transformer model for the first time for end-to-end hip fracture detection and localization from plain radiography

Our study focused on highly accurate detection of proximal femur fractures from radiographs but did not currently incorporate classification of fracture types 36 or grades 33 . Collecting such annotations and extending VarifocalNet for classification and localization of proximal femur fractures of diverse types is an open direction.


## Raw_Related_Work


Chai et. al. [15] proposed a Gray Level Cooccurrence Matrix (GLCM) based algorithm to detect the fracture in femur if it was existed. Also in [16], they detected the fracture of femur by using modified canny edge detection algorithm to extract femur contour, measuring neck-shaft angle from femur contour, and then using the neck-shaft angle to build the classification algorithms. In [17], the authors use processing techniques like pre-processing, segmentation, edge detection and feature extraction methods to preprocess the X-ray / CT images, and then use different types of classifier are used such as decision tree (DT) and neural network (NN) and meta-classifier to classify fractured and non-fractured image, and they get good accuracy of 85% on 40 images. The paper [7] used to an entropy-based segmentation method with an adaptive thresholding-based contour tracing localize the line-of-break for easy visualization of the fracture, and then identified its orientation, and assessed the ext


## Raw_Conclusion


We proposed a V-Net based method to automatically segment the proximal femur in a QCT scan. The proposed model achieved an average Dice score of 0.9815, sensitivity of 0.9852 and specificity of 0.9992. The algorithm we developed can be applied to automatically extract the proximal femur from a QCT image. In addition, it demonstrated a strong potential for clinical use, including the use in finite element analysis part of the proximal femur from QCT images.


## Discussion


Cette étude propose une approche pyramidale fondée sur un réseau de neurones convolutif (CNN) pour la détection automatique de repères anatomiques sur des radiographies haute résolution des membres inférieurs, permettant de calculer les angles caractéristiques (MFMTA, MLDFA, MPTA, LDTA, JLCA) et de classer les déformités par rapport à des plages de normalité définies médicalement. L'approche construit une pyramide gaussienne multi-échelle avec un mécanisme de rétroaction itératif, permettant une détection en une seule étape sans nécessiter d'extraction préalable de régions d'intérêt, contrairement aux méthodes antérieures utilisant une détection en deux temps. La performance est évaluée selon trois niveaux : l'erreur sur les coordonnées des repères, l'erreur sur les angles dérivés, et l'erreur de classification, avec une distinction entre cas primaires et cas incluant des révisions chirurgicales (par exemple arthroplastie totale de hanche). Les auteurs concluent que leur méthode atteint une précision compatible avec une application clinique directe, sans étape de segmentation additionnelle, et envisagent une extension vers l'analyse 3D des rotations fémorales et tibiales via une technique multi-vues.


## Raw_Methods


The proposed system for shoulder fracture detection is structured as a multi-model ensemble pipeline optimized for binary classification and spatial localization of radiographic abnormalities. The detection framework integrates three deep learning architectures: Faster R-CNN with Feature Pyramid Network (FPN), EfficientDet with an EfficientNet-B7 backbone, and Reformulated DETR (RF-DETR). Each model was trained independently and fused using both box-level and classification-level ensemble strategies to enhance predictive performance. Faster R-CNN is a two-stage object detection architecture widely adopted in medical image analysis due to its high precision and localization capabilities. It consists of four core components: the convolutional backbone, Feature Pyramid Network (FPN), Region Proposal Network (RPN), and a detection head with RoI Align.


## Raw_Results


To further demonstrate the performance of the designed femur segmentation model, we compared the model with other state-of-the-art approaches. The comparison is shown in Table 2. Before comparing our results, we first reviewed existing femur segmentation approaches listed in Table 2. In [21] and [23], the active shape model and conditional random field (CRF) were used to segment the femur from CT images. Both algorithms relied on handcraft features, which severely limited the model performance. In [6], a multi-atlas and registration based methods were employed to extract proximal femur. In [22], a multi-scale fully convolutional neural (FCN) was employed to capture the global features and generate the accurate segmentation results in narrow joint parts. In [24], a U-Net based network and a softmax classifier were used to classify femur voxels into foreground and background. On the contrary, our model generated the probability maps of the femur regions. Compared with the approaches list
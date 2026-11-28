# YOLO (YOU ONLY LOOK ONCE) Making Object detection work in Medical Imaging on Convolution detection System



## Resume


YOLO (YOU ONLY LOOK ONCE) Making Object detection work in Medical Imaging on Convolution detection System

Object Detection using You Only Look Once (YOLO) Algorithm in Convolution Neural Network (CNN)

PDF - A Comprehensive Systematic Review of YOLO for Medi...

YOLO (You Only Look Once) is an extensively utilized object detection algorithm that has found applications in various medical object detection tasks. This has been accompanied by the emergence of numerous novel variants in recent years, such as YOLOv7 and YOLOv8. This study encompasses a systematic exploration of the PubMed database to identify peer-reviewed articles published between 2018 and 2023. The search procedure found 124 relevant studies that employed YOLO for diverse tasks including lesion detection, skin lesion classification, retinal abnormality identification, cardiac abnormality detection, brain tumor segmentation, and personal protective equipment detection. The findings demonstrated the effectiveness of YOLO in outperforming alternative existing methods for these tasks. However, the review also unveiled certain limitations, such as well-balanced and annotated datasets, and the high computational demands. To conclude, the review highlights the identified research gaps and proposes future directions for leveraging the potential of YOLO for medical object detection.

YOLO Nano: a Highly Compact You Only Look Once Convolutional Neural Network for Object Detection

Abnormal Object Detection In Thoracic X-Ray Using You Only Look Once (YOLO)

An Approach to Improve Object Detection with You Only Look Once (YOLO) and Artificial Neural Networks

A Systematic Literature Review of You Only Look Once Architectures (v1-v12) in Healthcare Systems.

<b>Background/Objectives</b>: The integration of deep learning and computer vision into healthcare has improved medical diagnosis and image analysis. Among object detection algorithms, the YOLO family has attracted substantial attention due to its ability to analyze images in real time with reported improvements in detection performance across multiple studies. This systematic review examines the evolution of YOLO algorithms for diagnostic applications in healthcare from YOLOv1 to YOLOv12. <b>Methods</b>: Peer-reviewed scientific articles published up to 1 January 2026 were retrieved from major scientific databases in accordance with PRISMA 2020 guidelines. The included studies applied YOLO models to medical imaging tasks, including disease and lesion detection and support for clinical procedures. Performance was synthesized using reported metrics such as average precision, accuracy, inference time, and computational efficiency. <b>Results</b>: The reviewed literature suggests progress

YOLO (You Only Look Once) Technology and Its’ Impact in Field of Object Detection

This paper will discuss in length about YOLO (You Only Look Once), a path breaking addition concerning object detection, YOLO technology in detail, the advantages and risks it carries and how this technology will massively shape up the future generations. Two review papers are considered which explain YOLO technology and the latest version of YOLO, namely YOLOv3. Also discussed are the characteristics of YOLO technology along with its’ advantages, drawbacks and improvements. The Network design, architecture and the training provided to the neural network YOLOv3, a new updated version over YOLO technology and in comparison to its’ predecessor how does it fare is mentioned. How YOLO technology will shape up in future, what will be its impact. A clear insight about YOLO and its’ functionality is provided here.


## Raw_Introduction


for assisting healthcare professionals in diagnosing and treating various medical conditions [16]- [18]. One such object detection algorithm is You Only Look Once (YOLO) [19]- [22], which has gained significant attention.

You Only Look Once (YOLO) algorithm, which is one of the deep learning algorithms, is one of the most popular CNNs for object segmentation and detection. As the name suggests, the YOLO algorithm can detect objects in a single pass, providing fast and high-accuracy object detection and segmentation [11]. While other CNNs can also be used for object detection, YOLO is the latest version of object recognition models [12]. The initial version of this deep learning algorithm, YOLO-v1, had a fully connected output layer, supporting only the full input resolution during the testing phase [13]. YOLO-v2 was developed to address the shortcomings of YOLO-v1 and has the capability to detect up to 9000 objects, achieving more accurate results [14]. YOLO-v3, compared to its predecessors, introduces changes in the structure of the model, providing flexibility in terms of speed and accuracy [15]. YOLO-v4, aiming to overcome the limitations of previous versions, strives to find the best balance between

Survey Motivation: There are already existing review articles on YOLO, such as algorithmic developments in YOLO [25], challenges and architectural developments for object detection using YOLO in [23], and a review on object detection techniques in [42]. A survey on object detection for medical images using deep learning techniques was published in [43] and a comprehensive analysis of applying object detection methods for medical image analysis in [44]. In this paper, we focused on the YOLO architecture, its evolution, and applications for three key medical applications; medical images, personal protective equipment detection, and surgical procedures. To the best of our knowledge, it is the first article to discuss three key medical applications using the YOLO series architecture.

• Provide insights and recommendations for future research directions, improvements, and potential applications of YOLO in the medical domain. The rest of this section contains the following sub-sections: You Only Look Once (I-A), YOLO algorithm and architecture (I-B), YOLO in action (I-C), image annotation (I-D), how YOLO operates (I-E), and advantages and drawbacks of YOLO (I-F).

YOLO is a state-of-the-art, real time, end-to-end object detection algorithm that has gained significant attention in the computer vision community [23]. YOLO is a single-stage detector, which means that it can detect all the objects in an image in a single forward pass through a convolutional neural network (CNN). It uses a single neural network to predict the bounding boxes and class probabilities of the objects present in an image [24]. This makes YOLO very fast, and it can achieve real time speeds on even a modest GPU [25].


## Raw_Transformers


Within the broad category of computer vision and artificial intelligence, the YOLO algorithm [46], which stands for "you only look once", has gained a lot of popularity due to its performance in real-time object detection tasks. In the medical imaging field, the term "YOLO" is sometimes used more broadly to refer to implementations or systems that use one of the versions of the YOLO algorithm. It approaches object detection as a regression problem, predicting bounding box coordinates and class probabilities directly from the input image in a single pass through its underlying neural network (composed of backbone, neck, and head sections). This single-pass processing, where the image is The transformer-based approach has received a lot of attention due to its effectiveness, still with improvement opportunities [44]. The described innovations have been crucial in advancing the state of the art in medical image processing, covering machine learning tasks, such as classification, segmentat

Within the broad category of computer vision and artificial intelligence, the YOLO algorithm [46], which stands for "you only look once", has gained a lot of popularity due to its performance in real-time object detection tasks. In the medical imaging field, the term "YOLO" is sometimes used more broadly to refer to implementations or systems that use one of the versions of the YOLO algorithm. It approaches object detection as a regression problem, predicting bounding box coordinates and class probabilities directly from the input image in a single pass through its underlying neural network (composed of backbone, neck, and head sections). This single-pass processing, where the image is divided into a grid for simultaneous predictions, distinguishes YOLO from other approaches and contributes to its exceptional speed. Postprediction, nonmaximum suppression is applied to filter redundant and low-confidence predictions, ensuring that each object is detected only once. In the medical field,

YOLO has been used for a variety of imaging tasks, including cytology automation [47], detecting lung nodules in CT scans [48], segmentation of structures [49], detecting breast cancer in mammograms [50], or to track needles in ultrasound sequences [51], among others. YOLO's fast and accurate object detection capabilities make it an excellent choice for many medical imaging applications.


## Raw_Class_Probability


• Efficiency: YOLO's single-pass architecture is computationally efficient, allowing for faster processing speeds and reduced computational requirements, which is especially important for medical applications that demand rapid results. • Accuracy: YOLO's holistic approach to object detection considers contextual information, leading to accurate localization and classification of medical objects within complex medical images, supporting precise diagnoses. • Multi-medical Object Detection: YOLO excels in detecting multiple objects simultaneously, making it valuable for identifying various medical anomalies, tumors, lesions, pathologies factors, or abnormalities within a single image. • Adaptability: The YOLO architecture is versatile and can be fine-tuned for specific medical domains, such as surgical procedures, personal protective detection equipment, and medical images. • Minimal False Positives: YOLO's ability to incorporate global context reduces the likelihood of false positive det


## Raw_)_Advantages_Of_Yolo_For_Medical_Object_Detection


• Real-Time Detection: YOLO's inherent ability to detect objects in a single pass enables real time processing of medical images, which is crucial in time-sensitive medical scenarios such as surgeries or emergency diagnostics.


## Raw_Full_Text


L. T. Ramos, A. D. Sappa: Decade of You Only Look Once (YOLO) for Object Detection: A Review
FIGURE 39. Examples of YOLO-based detection in medical imaging,
encompassing tasks such as lesion identification, anatomical structure
localization, and diagnostic support across different imaging modalities.
to detect the presence and extent of oil contamination
on water surfaces, facilitating timely monitoring of industrial
pollution and accelerating containment and cleanup efforts.
Additionally, in the atmospheric domain, YOLO has been
applied to the detection of air pollutants and hazardous
gases, such as methane and aerosols [224], [225], which pose
serious threats to air quality and environmental health.
Another relevant application is waste detection and man-
agement. Several studies [226], [227], [228], [229], [230],
[231] have employed YOLO-based models to identify and
classify different types of waste in real time, supporting
cleanup operations, enabling automated recycling systems,
a

L. T. Ramos, A. D. Sappa: Decade of You Only Look Once (YOLO) for Object Detection: A Review
been employed to identify fractures in X-ray images [284],
[285], [286], [287], [288], [289], enabling faster and more
consistent assessment in emergency and trauma care. These
models localize disruptions in bone continuity or structural
anomalies indicative of fractures across various anatomical
regions, helping reduce diagnostic delays. Similarly, in dental
radiography, YOLO has been applied to detect caries, missing
teeth, and implants [290], [291], [292], [293], [294], [295],
supporting dental diagnostics and treatment planning through
automated analysis.
A further area of application is ophthalmology, where
YOLO models have been used to support the detection of
common eye diseases. For glaucoma, detection focuses on
analyzing structural features in the optic disc, such as the cup-
to-disc ratio, from retinal fundus images [296], [297], [298].
These indicators are essential for identifying

tical perspective on YOLO’s trajectory and ongoing transformation.
INDEX TERMS Object detection, deep learning, computer vision, You Only Look Once (YOLO), YOLOv5,
YOLOv8, YOLO-NAS, YOLOv11, YOLOv12, YOLOv13, agriculture, autonomous driving, medical image,
surveillance, remote sensing, environmental monitoring.
I. INTRODUCTION
Object detection is a key task in Computer Vision (CV) that
involves identifying and localizing all relevant objects within
a visual scene [1], [2]. The goal is to predict a set of bounding
boxes that accurately enclose each object, along with the
corresponding class labels [3]. This requires computational
models to jointly address spatial localization and semantic
recognition, often under real-time and resource-constrained
conditions, making object detection a technically demanding
and actively researched area [4].
Thanks to its capacity to extract structured informa-
tion from visual data, and to the rapid advancement
of deep learning techniques [4], [5], objec

es) retrieved with the query: ‘YOLO’ OR ‘You Only Look Once.’.
FIGURE 35. Examples of YOLO-based object detection tasks in the
domain of autonomous driving, where it contributes to road analysis,
traffic monitoring, and situational awareness for intelligent
transportation systems.
detection, speed estimation, and path planning essential for
autonomous navigation.
Beyond analyzing traffic dynamics and surrounding vehi-
cles, autonomous systems must also interpret the condition
of the driving surface. A notable application in this area is
pothole detection, where YOLO has been used in several
studies [106], [107], [108], [109], [110], [111] to identify road
surface defects that may pose safety risks or cause vehicle
damage. These systems typically rely on onboard cameras
to process visual input in real time, enabling autonomous
vehicles to adjust their trajectory or trigger maintenance
alerts.
VOLUME 13, 2025
192773


## Raw_Literature_Review


Since our research focus is also mainly on object detection and classification in pressure ulcer images, we outline several noteworthy publications that have used deep learning algorithms for detection and classification tasks in medical images in Table 3. YOLO (you only look once) is a recent deep learning approach used for object detection in medical images [60]. Compared to traditional CNN, YOLO is designed to be fast and efficient, making it well-suited for real-time object detection in medical images. YOLO divides the image into a grid and predicts bounding boxes and class probabilities for each cell. For example, in the case of lung cancer screening, the bounding boxes would represent the location of the lung nodules, and the class probabilities would indicate whether the nodule is cancerous or not. This can aid radiologists in the early detection and diagnosis of lung cancer, resulting in better patient outcomes. In medical imaging, YOLO has been applied to the detection of vari

ous structures, including tumors, organs, and blood vessels. For example, researchers have used YOLO to detect lung nodules in CT scans and retinal abnormalities in eye images; Boonrod et al. [61] used YOLO to detect abnormal cervical vertebrae in X-ray images, achieving higher accuracy and a faster processing time compared to traditional object detection methods. Similarly, Wojaczek et al. [62] used YOLO to detect the location and shape of prostate cancer in magnetic resonance images. Compared to traditional CNNs, YOLO has been shown to be faster and more efficient, while still achieving similar or even better performance in object detection tasks. Furthermore, YOLO is designed to be easy to train and implement, making it accessible to researchers and practitioners who may have limited experience with deep learning [63][64][65].


## Raw_B._Evidence_Synthesis


The key medical domains and applications where YOLO has been applied for medical object detection, along with their performance metrics used to evaluate the YOLO's effectiveness in these applications, with a focus on accuracy, precision, recall, and other relevant metrics, are categorized from the 48 included studies into three main domains as shown in YOLO has exhibited strong performance in various tasks and objects of interest within medical imaging [5], including lesion detection [28], [79], anomaly detection [80], organ segmentation [31], [81], and instrument tracking [82]- [84]. These applications highlight YOLO's potential to enhance diagnostic accuracy, improve workflow efficiency, and ultimately advance patient care in the field of medical imaging. One of the primary applications of YOLO in medical imaging is the detection and localization of lesions [85]. Lesions can include tumors, nodules, masses, or any abnormality that may indicate disease [86]. YOLO has demonstrated stro
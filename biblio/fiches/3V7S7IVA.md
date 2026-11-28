# A novel open-source ultrasound dataset with deep learning benchmarks for spinal cord injury localization and anatomical segmentation.



## Resume


A novel open-source ultrasound dataset with deep learning benchmarks for spinal cord injury localization and anatomical segmentation.

While deep learning has catalyzed breakthroughs across numerous domains, its broader adoption in clinical settings is inhibited by the costly and time-intensive nature of data acquisition and annotation. To further facilitate medical machine learning, we present an ultrasound dataset of 10,223 brightness-mode (B-mode) images consisting of sagittal slices of porcine spinal cords (N = 25) before and after a contusion injury. We additionally benchmark the performance metrics of several state-of-the-art object detection algorithms to localize the site of injury and semantic segmentation models to label the anatomy for comparison and creation of task-specific architectures. Finally, we evaluate the zero-shot generalization capabilities of the segmentation models on human ultrasound spinal cord images to determine whether training on our porcine dataset is sufficient for accurately interpreting human data. Our results show that the YOLOv8 detection model outperforms all evaluated models for

SCIseg: Automatic Segmentation of Intramedullary Lesions in Spinal Cord Injury on T2-weighted MRI Scans.

Purpose To develop a deep learning tool for the automatic segmentation of the spinal cord and intramedullary lesions in spinal cord injury (SCI) on T2-weighted MRI scans. Materials and Methods This retrospective study included MRI data acquired between July 2002 and February 2023. The data consisted of T2-weighted MRI scans acquired using different scanner manufacturers with various image resolutions (isotropic and anisotropic) and orientations (axial and sagittal). Patients had different lesion etiologies (traumatic, ischemic, and hemorrhagic) and lesion locations across the cervical, thoracic, and lumbar spine. A deep learning model, SCIseg (which is open source and accessible through the Spinal Cord Toolbox, version 6.2 and above), was trained in a three-phase process involving active learning for the automatic segmentation of intramedullary SCI lesions and the spinal cord. The segmentations from the proposed model were visually and quantitatively compared with those from three othe

Machine Learning and Deep Learning in Spinal Injury: A Narrative Review of Algorithms in Diagnosis and Prognosis

Spinal injuries, including cervical and thoracolumbar fractures, continue to be a major public health concern. Recent advancements in machine learning and deep learning technologies offer exciting prospects for improving both diagnostic and prognostic approaches in spinal injury care. This narrative review systematically explores the practical utility of these computational methods, with a focus on their application in imaging techniques such as computed tomography (CT) and magnetic resonance imaging (MRI), as well as in structured clinical data. Of the 39 studies included, 34 were focused on diagnostic applications, chiefly using deep learning to carry out tasks like vertebral fracture identification, differentiation between benign and malignant fractures, and AO fracture classification. The remaining five were prognostic, using machine learning to analyze parameters for predicting outcomes such as vertebral collapse and future fracture risk. This review highlights the potential benefit of machine learning and deep learning in spinal injury care, especially their roles in enhancing diagnostic capabilities, detailed fracture characterization, risk assessments, and individualized treatment planning.

Anatomy-inspired model for critical landmark localization in 3D spinal ultrasound volume data.

Three-dimensional (3D) spinal ultrasound imaging has demonstrated its promising potential in measuring spinal deformity through recent studies, and it is more suitable for massive early screening and longitudinal follow-up of adolescent idiopathic scoliosis (AIS) compared with X-ray imaging due to its radiation-free superiority. Moreover, some deformities with low observability, such as vertebral rotation, in X-ray images can also be reflected by critical landmarks in 3D ultrasound data. In this paper, we propose a localization network (LLNet) to extract lamina in 3D ultrasound data, which has been indicated as a meaningful anatomy for measuring vertebral rotation by clinical studies. First, the LLNet skillfully establishes a parallel anatomical prior embedding branch that implicitly explores the anatomical correlation between the lamina and another anatomy with more stable observability (spinous process) during the training phase and then introduces the correlation to highlight the po

Semi-supervised deep learning with malignet for bone lesion instance segmentation using bone scintigraphy

One challenge in applying deep learning to medical imaging is the lack of labeled data. Although large amounts of clinical data are available, acquiring labeled image data is difficult, especially for bone scintigraphy (i.e., 2D bone imaging) images. Bone scintigraphy images are generally noisy, and ground-truth or gold standard information from surgical or pathological reports may not be available. We propose a novel neural network model that can segment abnormal hotspots and classify bone cancer metastases in the chest area in a semi-supervised manner. Our proposed model, called MaligNet, is an instance segmentation model that incorporates ladder networks to harness both labeled and unlabeled data. Unlike deep learning segmentation models that classify each instance independently, MaligNet utilizes global information via an additional connection from the core network. To evaluate the performance of our model, we created a dataset for bone lesion instance segmentation using labeled an

CTSpine1K: A Large-Scale Dataset for Spinal Vertebrae Segmentation in Computed Tomography

Spine-related diseases have high morbidity and cause a huge burden of social cost. Spine imaging is an essential tool for noninvasively visualizing and assessing spinal pathology. Segmenting vertebrae in computed tomography (CT) images is the basis of quantitative medical image analysis for clinical diagnosis and surgery planning of spine diseases. Current publicly available annotated datasets on spinal vertebrae are small in size. Due to the lack of a large-scale annotated spine image dataset, the mainstream deep learning-based segmentation methods, which are data-driven, are heavily restricted. In this paper, we introduce a large-scale spine CT dataset, called CTSpine1K, curated from multiple sources for vertebra segmentation, which contains 1,005 CT volumes with over 11,100 labeled vertebrae belonging to different spinal conditions. Based on this dataset, we conduct several spinal vertebrae segmentation experiments to set the first benchmark. We believe that this large-scale dataset

Deep Learning-Based Segmentation in Musculoskeletal Imaging: A Review of Research Trends.

Deep learning-based segmentation has become a key tool for the precise and automated analysis of anatomical structures, such as bones, cartilage, and muscles, in musculoskeletal (MSK) imaging. This study examined the research trends by analyzing the number of related publications in PubMed since 2016 from both clinical and technical perspectives. Early studies primarily focused on the segmentation of major anatomical structures such as the spine and knee using large-scale datasets. However, recent studies have expanded to include the extremities and shoulders. In lesion segmentation, traditional topics such as body composition analysis, fractures, and tumors remain prominent, whereas deep learning-based detection and classification methods are increasingly integrated, leading to applications in newer areas. In addition, this study explored commonly used segmentation techniques and various applications of deep learning in MSK imaging. By systematically analyzing trends in deep learning-

Spinal disease image segmentation technology integrating U-ResNet and shape-aware attention.

The incidence of spinal diseases is rising and affecting younger people, making early and accurate diagnosis based on medical imaging crucial for treatment. However, traditional manual segmentation and measurement suffer from issues such as judgment discrepancies, time-consuming processes, and subjective errors. Existing deep learning segmentation methods still face challenges such as insufficient adaptability to complex pathological interference, high deployment barriers, and weak integration with clinical needs. This study designs an end-to-end deep learning model, with three core optimization modules: a customized U-ResNet backbone network that balances feature extraction depth and computational efficiency through multi-scale feature fusion strategies to adapt to structural differences in different spinal segments; a shape-aware attention module that integrates semantic features and contour prior features to enhance the ability to capture changes in spinal morphology and suppress ba

Lumbar spine segmentation in MR images: a dataset and a public benchmark

This paper presents a large publicly available multi-center lumbar spine magnetic resonance imaging (MRI) dataset with reference segmentations of vertebrae, intervertebral discs (IVDs), and spinal canal. The dataset includes 447 sagittal T1 and T2 MRI series from 218 patients with a history of low back pain and was collected from four different hospitals. An iterative data annotation approach was used by training a segmentation algorithm on a small part of the dataset, enabling semi-automatic segmentation of the remaining images. The algorithm provided an initial segmentation, which was subsequently reviewed, manually corrected, and added to the training data. We provide reference performance values for this baseline algorithm and nnU-Net, which performed comparably. Performance values were computed on a sequestered set of 39 studies with 97 series, which were additionally used to set up a continuous segmentation challenge that allows for a fair comparison of different segmentation alg


## Raw_Introduction


This study introduces a novel approach to lumbar spine segmentation, effectively addressing key challenges in data preprocessing and model training. Utilizing a carefully curated dataset and a modified deep learning model, the approach offers a robust solution that advances the state-of-the-art in medical image segmentation. The contributions presented have significant implications for clinical applications, with the potential to enhance diagnostic accuracy and treatment planning for patients experiencing low back pain.


## Quote


We introduced a novel open-source benchmarking platform for Biplanar X-rays to 3D bone reconstruction that has a careful collection of six publicly available but scattered datasets on four anatomies; experimental designs to study versatility and robustness against clinically important subgroups and domain shift due to misalignment errors; provides a set of preprocessing and utility tools, and reference implementations of several reconstruction models with no public source code, reference implementation of several clinical metrics for three anatomies.

We introduced a novel open-source benchmarking platform for Biplanar X-rays to 3D bone reconstruction that has a careful collection of six publicly available but scattered datasets on four anatomies; experimental designs to study versatility and robustness against clinically important subgroups and domain shift due to misalignment errors; provides a set of preprocessing and utility tools, and reference implementations of several reconstruction models with no public source code, reference implementation of several clinical metrics for three anatomies.

To the best of our knowledge, SCIseg is the first open-source, automatic method for lesion and spinal cord segmentation in SCI. It also generalizes to patients with DCM, producing accurate segmentations for both lesions and the spinal cord at the compression levels.

Le dataset, validé par des experts médicaux (radiologues et orthopédiste) et testé techniquement avec des modèles de deep learning (YOLOv8s/YOLOv8s-seg), constitue une ressource précieuse pour le développement et l'évaluation d'algorithmes d'apprentissage automatique pour le diagnostic des fractures osseuses

This dataset, with its detailed metadata, provides a valuable resource for biomarker discovery, the development of automated diagnostic tools, and disease progression modeling; Beyond classification, the lesion-level annotations provided for a subset of images pave the way for segmentation applications

The deep learning model in this study has good diagnostic efficiency for spinal infections, especially the sensitivity for lesion identification, which is much higher than that of radiologists.


## Discussion


Cette revue narrative, fondée sur l'analyse de 39 études mobilisant des données d'imagerie (CT, IRM) et des données cliniques tabulées, met en évidence l'importance croissante du machine learning et du deep learning dans la prise en charge des lésions spinales. Ces approches computationnelles ne se limitent pas à l'amélioration des méthodes diagnostiques des fractures vertébrales morphométriques, mais élargissent également le champ de la prédiction des fractures à court et long terme. Leur apport apparaît particulièrement significatif pour l'obtention de diagnostics plus précis et la différenciation entre fractures bénignes et malignes. Bien que moins nombreuses, les études pronostiques fournissent des informations importantes concernant la progression de l'affaissement vertébral et les facteurs de risque liés au traitement. Ces méthodes semblent aptes à appréhender la complexité et l'hétérogénéité des lésions spinales, ouvrant la voie à des stratégies de soins individualisées.

L'article présente une plateforme de benchmarking open-source pour la reconstruction 3D de structures osseuses à partir de radiographies biplanaires, intégrant six jeux de données publics et des architectures encodeur-décodeur. Les résultats montrent que les performances des modèles se dégradent sensiblement en cas de décalage de domaine, notamment pour les sous-groupes cliniquement pertinents tels que les os fracturés ou les implants. Bien que des métriques d'évaluation visuelle comme le DSC soient couramment utilisées, elles ne corrélatent pas toujours avec des améliorations des métriques cliniques. L'outil proposé constitue une base solide pour guider les recherches futures en reconstruction 2D-3D, notamment dans les contextes à ressources limitées.

L'article présente une plateforme de benchmarking open-source pour la reconstruction 3D de structures osseuses à partir de radiographies biplanaires, intégrant six jeux de données publics et des architectures encodeur-décodeur. Les résultats montrent que les performances des modèles se dégradent sensiblement en cas de décalage de domaine, notamment pour les sous-groupes cliniquement pertinents tels que les os fracturés ou les implants. Bien que des métriques d'évaluation visuelle comme le DSC soient couramment utilisées, elles ne corrélatent pas toujours avec des améliorations des métriques cliniques. L'outil proposé constitue une base solide pour guider les recherches futures en reconstruction 2D-3D, notamment dans les contextes à ressources limitées.


## Conclusion


FracAtlas comble une lacune importante en fournissant un dataset public de radiographies musculo-squelettiques largement annoté (classification, localisation, segmentation), contrairement aux datasets existants qui sont soit trop restreints en taille, soit limités à une seule région anatomique, soit dépourvus d'annotations adéquates Le dataset, validé par des experts médicaux (radiologues et orthopédiste) et testé techniquement avec des modèles de deep learning (YOLOv8s/YOLOv8s-seg), constitue une ressource précieuse pour le développement et l'évaluation d'algorithmes d'apprentissage automatique pour le diagnostic des fractures osseuses


## Raw_Full_Text


Abstract-based Programme 
 
 
9  
Wednesday 
Funding for this study: This study was funded by the KWF (project number 
14002). 
Author Disclosures: 
Jaap Stoker: Nothing to disclose 
Åsmund Fretland: Nothing to disclose 
Luuk Wagenaar: Nothing to disclose 
Geert Kazemier: Nothing to disclose 
Inez Margaretha Verpalen: Nothing to disclose 
Henk Marquering: Founder: Trianect, Nicolab 
Michiel Zeeuw: Nothing to disclose 
Marc G. Besselink: Nothing to disclose 
Jacqueline Isabel Bereska: Nothing to disclose 
 
RPS 105-4 
A deep learning-based pipeline for cervical spinal cord segmentation and 
labelling on heterogeneous T1w brain images 
*R. Magalhaes*, A. Liseune, S. van Eyndhoven, T. Billiet, N. Barros, 
D. Smeets, D. M. Sima; Leuven/BE 
(ricardo.lazarus@gmail.com) 
 
Purpose: The aim of this study was to develop a robust and automated deep 
learning-based method for cervical spinal cord measurements on T1w brain 
images. 
Methods or Backround: Measuring spinal cord (SC) cross-sectional
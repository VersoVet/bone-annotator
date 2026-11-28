# PatchSorter: a high throughput deep learning digital pathology tool for object labeling



## Resume


PatchSorter: a high throughput deep learning digital pathology tool for object labeling

AbstractThe discovery of patterns associated with diagnosis, prognosis, and therapy response in digital pathology images often requires intractable labeling of large quantities of histological objects. Here we release an open-source labeling tool, PatchSorter, which integrates deep learning with an intuitive web interface. Using &gt;100,000 objects, we demonstrate a &gt;7x improvement in labels per second over unaided labeling, with minimal impact on labeling accuracy, thus enabling high-throughput labeling of large datasets.

Breast cancer detection in pathological imaging using deep learning methods

Digital pathology annotation data for improved deep neural network classification

A deep learning pipeline for semantic facade segmentation

Smart Data Annotation: Accelerating Data Labeling Processes through Deep Learning

Evaluating Iterative Deep Learning as a Labeling-Efficient Strategy for Tubular Segmentation in Digital Nephropathology

Deep Learning and Data Labeling for Medical Applications

Deep learning approach for the prediction of diseases in medical images

Detection of food allergy using deep learning

PyMIC: A deep learning toolkit for annotation-efficient medical image segmentation

A machine learning pipeline for automatic segmentation and grading on digital pathology images that is robust to annotation noise and uses dynamic sampling

PDF - A deep learning-based iterative digital pathology ...

Well-annotated exemplars are an important prerequisite for supervised deep learning schemes.Unfortunately, generating these annotations is a cumbersome and laborious process, due to the large amount of time and effort needed. Here we present a deep-learning-based iterative digital pathology annotation tool that is both easy to use by pathologists and easy to integrate into machine vision systems. Our pathology image annotation tool greatly reduces annotation time from hours to a few minutes, while maintaining high fidelity with human-expert manual annotations. Here we demonstrate that our active learning tool can be used for a variety of pathology annotation tasks including masking tumor, stroma, and lymphocyte-rich regions, among others. This annotation automation system was validated on 90 unseen digital pathology images with tumor content from the CAMELYON16 database and it was found that pathologists' gold standard masks were re-produced successfully using our tool. That is, an average of 2.7 positive selections (mouse clicks) and 8.0 negative selections (mouse clicks) were sufficient to generate tumor masks similar to pathologists' gold standard in CAMELYON16 test WSIs. Furthermore, the developed image annotation tool has been used to build gold standard masks for hundreds of TCGA digital pathology images. This set was used to train a convolutional neural network for identification of tumor epithelium. The developed pan-cancer deep neural network was then tested on TCGA and internal data with comparable performance.The validated pathology image annotation tool described herein has the potential to be of great value in facilitating accurate, rapid pathological analysis of tumor biopsies.

Effective active learning in digital pathology: A case study in tumor infiltrating lymphocytes.

Deep learning methods have demonstrated remarkable performance in pathology image analysis, but they require a large amount of annotated training data from expert pathologists. The aim of this study is to minimize the data annotation need in these analyses.

Multi-label concept detection in imaging entities of biomedical literature leveraging deep learning-based classification and object detection

A deep learning-based iterative digital pathology annotation tool

ABSTRACT
                Well-annotated exemplars are an important prerequisite for supervised deep learning schemes. Unfortunately, generating these annotations is a cumbersome and laborious process, due to the large amount of time and effort needed. Here we present a deep-learning-based iterative digital pathology annotation tool that is both easy to use by pathologists and easy to integrate into machine vision systems. Our pathology image annotation tool greatly reduces annotation time from hours to a few minutes, while maintaining high fidelity with human-expert manual annotations. Here we demonstrate that our active learning tool can be used for a variety of pathology annotation tasks including masking tumor, stroma, and lymphocyte-rich regions, among others. This annotation automation system was validated on 90 unseen digital pathology images with tumor content from the CAMELYON16 database and it was found that pathologists’ gold standard masks were re-produced successfully using our tool. That is, an average of 2.7 positive selections (mouse clicks) and 8.0 negative selections (mouse clicks) were sufficient to generate tumor masks similar to pathologists’ gold standard in CAMELYON16 test WSIs. Furthermore, the developed image annotation tool has been used to build gold standard masks for hundreds of TCGA digital pathology images. This set was used to train a convolutional neural network for identification of tumor epithelium. The developed pan-cancer deep neural network was then tested on TCGA and internal data with comparable performance. The validated pathology image annotation tool described herein has the potential to be of great value in facilitating accurate, rapid pathological analysis of tumor biopsies.

MIXTURE of human expertise and deep learning-developing an explainable model for predicting pathological diagnosis and survival in patients with interstitial lung disease.

Interstitial pneumonia is a heterogeneous disease with a progressive course and poor prognosis, at times even worse than those in the main cancer types. Histopathological examination is crucial for its diagnosis and estimation of prognosis. However, the evaluation strongly depends on the experience of pathologists, and the reproducibility of diagnosis is low. Herein, we propose MIXTURE (huMan-In-the-loop eXplainable artificial intelligence Through the Use of REcurrent training), an original method to develop deep learning models for extracting pathologically significant findings based on an expert pathologist's perspective with a small annotation effort. The procedure of MIXTURE consists of three steps as follows. First, we created feature extractors for tiles from whole slide images using self-supervised learning. The similar looking tiles were clustered based on the output features and then pathologists integrated the pathologically synonymous clusters. Using the integrated clusters


## Synthese


L'étude vise à développer un algorithme de deep learning end-to-end permettant la détection et la segmentation de cellules individuelles en pathologie numérique à partir de point labels uniquement, sans nécessiter d'annotations pixel par pixel coûteuses.


## Raw_Introduction


In this paper, we propose a deep learning framework to classify the pathological images. The main contributions can be summarized as follows:

Digital pathology has transformed the field of histopathological analysis by employing advanced computational methods to enhance the diagnosis and prognosis of diseases [1], [2]. Semantic segmentation is a pivotal technique in digital pathology, which involves segmenting images into distinct regions that represent various tissue structures, cell types, or subcellular elements [3]- [5]. The precision and efficiency of semantic segmentation are crucial for a wide range of applications, including the detection, grading, and prediction of outcomes for tumors, as well as for the examination of tissue morphology and cell interactions. Consequently, the development and refinement of robust segmentation algorithms are of paramount importance for the continued progress in the field of digital pathology [6]- [8].

Digital pathology has transformed the field of histopathological analysis by employing advanced computational methods to enhance the diagnosis and prognosis of diseases [1], [2]. Semantic segmentation is a pivotal technique in digital pathology, which involves segmenting images into distinct regions that represent various tissue structures, cell types, or subcellular elements [3]- [5]. The precision and efficiency of semantic segmentation are crucial for a wide range of applications, including the detection, grading, and prediction of outcomes for tumors, as well as for the examination of tissue morphology and cell interactions. Consequently, the development and refinement of robust segmentation algorithms are of paramount importance for the continued progress in the field of digital pathology [6]- [8].

athology, segmentation and classification of tissue slides by neural networks will not only aid clinical diagnosis based on current guidelines and practice, but will likely facilitate the creation of refined and improved future diagnostic guidelines using quantitative computational metrics. Additionally, neural networks can generate searchable data repositories [20], providing practicing clinicians and students access to collections of domain knowledge, such as labeled images and associated clinical outcomes that were not previously available [21][22][23]. While this end goal necessitates a combination of curated pathological datasets, machine learning classifiers [4], automatic anomaly detection [24,25], and efficient searchable data hierarchies [22]; pipelines for creating easily viewable annotations on pathology images are a necessary first step. Towards this aim, we have developed an iterative interface between the successful semantic segmentation network DeepLab v2 [26] and the wi


## Raw_Developed_Solution


The human-in-the-loop annotation tool presented in Section II was used to develop patch-level tumor masks for 433 WSIs from ten different TCGA cohorts. This set was further used to train an inception v3 network as shown in Figure 6. Unfortunately, generating these annotations is a cumbersome and laborious process, due to the large amount of time and effort needed (24). We present a deep-learning based iterative digital pathology annotation tool that is both easy to use by the pathologist and easy to integrate with patch-based deep learning systems. Our pathology image annotation tool greatly reduces the time needed to generate patch-level masks from hours to a few minutes while maintaining mask /


## Raw_Methodological_Design


The paper focuses on how to label a high-quality dataset to design a technical scheme with artificial assistance. This problem is solved by combining deep learning with active learning and labeling a small quantity of high-quality data from a multiclass medical image dataset.


## Quote


deep learning models allow genomic subtype classification directly from digital histopathology images [4][5][6][7], and they show promise as tools for patient risk stratification [8], prognosis [9], and treatment selection [10]

In this study, we introduce DeepEdit, a method that enables an uncertainty-driven active learning workflow for labelling medical images using a framework that combines deep learning-based automatic segmentation and interactive edits.

In particular, the use of precise object labeling in a large image set and pixelwise image analysis utilizing a transformer network with a segmentation head resulted in a model that can simultaneously identify different pathologies, including subscores, from dental photographs (Fig. 2).


## Raw_Image_Labeling_Platform


Label Assistant [24] presents a sketch-based labeling tool to assist the annotation process in image segmentation tasks, especially for deep learning applications. The proposed workflow integrates various methods, including pre-labeling, image pre-processing, and post-assistance to aid annotators in labeling complex image datasets efficiently. The authors demonstrate the effectiveness of the workflow on two biomedical image segmentation datasets, showing that their approach reduces annotation effort while maintaining high-quality labels. However, they didn't provide feedback to users.

Label Assistant [24] presents a sketch-based labeling tool to assist the annotation process in image segmentation tasks, especially for deep learning applications. The proposed workflow integrates various methods, including pre-labeling, image pre-processing, and post-assistance to aid annotators in labeling complex image datasets efficiently. The authors demonstrate the effectiveness of the workflow on two biomedical image segmentation datasets, showing that their approach reduces annotation effort while maintaining high-quality labels. However, they didn't provide feedback to users.


## Raw_Supervised_Annotation


There are other active learning annotation tools proposed for different applications in computer vision that can be investigated for use in the pathology datasets. Such examples include methods to produce object segmentation masks for still images [281,282] as well as video [283]. One notable example is DatasetGAN [282]; the model is proposed as a training data creator, and it is shown that the model can produce segmentation masks with a small number of labelled images in the training data. While these systems are for general computer vision, they may be adoptable in computational pathology, and would facilitate the necessary relationship between pathologists and computer scientists in the development of CAD tools. As such, they may prove to be a valuable contributor to the CAD system development workflow. Tissue-Class and Disease Complexity Much of the current CPath research operates under the umbrella of supervised learning tasks, and correspondingly uses labeled data to develop auto
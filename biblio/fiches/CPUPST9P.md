# Quick Annotator: an open-source digital pathology based rapid image annotation tool



## Resume


Quick Annotator: an open-source digital pathology based rapid image annotation tool

Image based biomarker discovery typically requires an accurate segmentation of histologic structures (e.g., cell nuclei, tubules, epithelial regions) in digital pathology Whole Slide Images (WSI). Unfortunately, annotating each structure of interest is laborious and often intractable even in moderately sized cohorts. Here, we present an open-source tool, Quick Annotator (QA), designed to improve annotation efficiency of histologic structures by orders of magnitude. While the user annotates regions of interest (ROI) via an intuitive web interface, a deep learning (DL) model is concurrently optimized using these annotations and applied to the ROI. The user iteratively reviews DL results to either (a) accept accurately annotated regions, or (b) correct erroneously segmented structures to improve subsequent model suggestions, before transitioning to other ROIs. We demonstrate the effectiveness of QA over comparable manual efforts via three use cases. These include annotating (a) 337,386 nu

Speeding up scientific imaging workflows: Design of automated image annotation tool

Annotating Medical Image Data

PyTAGIT: a scalable and interactive human-in-the-loop tool for fast image annotation

Medical Image Annotation

An annotation tool for dermoscopic image segmentation

An interactive tool for manual, semi-automatic and automatic video annotation

PyMIC: A deep learning toolkit for annotation-efficient medical image segmentation

LabelMe: A Database and Web-Based Tool for Image Annotation

PDF - A deep learning-based iterative digital pathology ...

Well-annotated exemplars are an important prerequisite for supervised deep learning schemes.Unfortunately, generating these annotations is a cumbersome and laborious process, due to the large amount of time and effort needed. Here we present a deep-learning-based iterative digital pathology annotation tool that is both easy to use by pathologists and easy to integrate into machine vision systems. Our pathology image annotation tool greatly reduces annotation time from hours to a few minutes, while maintaining high fidelity with human-expert manual annotations. Here we demonstrate that our active learning tool can be used for a variety of pathology annotation tasks including masking tumor, stroma, and lymphocyte-rich regions, among others. This annotation automation system was validated on 90 unseen digital pathology images with tumor content from the CAMELYON16 database and it was found that pathologists' gold standard masks were re-produced successfully using our tool. That is, an average of 2.7 positive selections (mouse clicks) and 8.0 negative selections (mouse clicks) were sufficient to generate tumor masks similar to pathologists' gold standard in CAMELYON16 test WSIs. Furthermore, the developed image annotation tool has been used to build gold standard masks for hundreds of TCGA digital pathology images. This set was used to train a convolutional neural network for identification of tumor epithelium. The developed pan-cancer deep neural network was then tested on TCGA and internal data with comparable performance.The validated pathology image annotation tool described herein has the potential to be of great value in facilitating accurate, rapid pathological analysis of tumor biopsies.

A deep learning-based iterative digital pathology annotation tool

ABSTRACT
                Well-annotated exemplars are an important prerequisite for supervised deep learning schemes. Unfortunately, generating these annotations is a cumbersome and laborious process, due to the large amount of time and effort needed. Here we present a deep-learning-based iterative digital pathology annotation tool that is both easy to use by pathologists and easy to integrate into machine vision systems. Our pathology image annotation tool greatly reduces annotation time from hours to a few minutes, while maintaining high fidelity with human-expert manual annotations. Here we demonstrate that our active learning tool can be used for a variety of pathology annotation tasks including masking tumor, stroma, and lymphocyte-rich regions, among others. This annotation automation system was validated on 90 unseen digital pathology images with tumor content from the CAMELYON16 database and it was found that pathologists’ gold standard masks were re-produced successfully using our tool. That is, an average of 2.7 positive selections (mouse clicks) and 8.0 negative selections (mouse clicks) were sufficient to generate tumor masks similar to pathologists’ gold standard in CAMELYON16 test WSIs. Furthermore, the developed image annotation tool has been used to build gold standard masks for hundreds of TCGA digital pathology images. This set was used to train a convolutional neural network for identification of tumor epithelium. The developed pan-cancer deep neural network was then tested on TCGA and internal data with comparable performance. The validated pathology image annotation tool described herein has the potential to be of great value in facilitating accurate, rapid pathological analysis of tumor biopsies.

Diverse Image Annotation

LabelMe: Online Image Annotation and Applications

Digital pathology annotation data for improved deep neural network classification

Towards a better understanding of annotation tools for medical imaging: a survey

AI-Enhanced Annotation Tool for Aneurysm Medical Image Labeling

A machine learning pipeline for automatic segmentation and grading on digital pathology images that is robust to annotation noise and uses dynamic sampling


## Raw_Introduction


An optimal annotation tool should be easy to use by pathologists and require minimal time investment. A further feature would be the ability to annotate a variety of tissue and cell types such as tumor, stroma, and lymphocyte-infiltrated regions. In addition, it should have a webbased user interface that is ideal for sharing annotations between different research groups, as they avoid the need to install specific software on multiple systems (15). To our knowledge, none of the annotation approaches described above are provided as real-time web-accessible digital pathology annotation tools that are both easy to use by pathologists and easy to integrate into machine vision systems. Herein, we describe our development and validation of a digital image annotation tool that meets the criteria described above and demonstrate that it accurately reproduces the gold standard masks generated by pathologists. Our proposed image annotation tool aims to close the translation gap of artificial intel

ligence (AI) applications in digital pathology by increasing pathologist awareness of AI strengths and weaknesses in the domain of image annotation (16). Our proposed image annotation depends on the pathologist in the iterative process and in the review of generated masks and its interpretation (17). The proposed tool greatly reduces annotation time from hours to a few minutes, while maintaining high fidelity with human-expert manual annotations. Our active learning-based tool can be used for a variety of pathology annotation tasks including masking tumor, stroma, and lymphocyte-rich regions, among others.


## Raw_Supervised_Annotation


cy by guiding annotators to more informative slide sections. Quick Annotator (QA) [280] is another tool which provides an easy-to-use online interface for annotating ROIs and was designed to create a significant improvement in the annotation efficiency of histological structures by several orders of magnitude.


## Insight


novelty: L’étude propose une approche méthodologique intégrant des outils open source pour l’annotation d’images.
L’originalité de cette étude réside dans la combinaison d’outils open source tels que LabelImg et VGG Image Annotator (VIA), qui offrent une flexibilité accrue pour l’annotation d’images. Ces outils permettent une annotation semi-automatisée, facilitant la gestion de grands ensembles de données. En outre, l’article propose une configuration de processus d’annotation qui tient compte de la complexité des classes d’objets, ce qui est un apport méthodologique pertinent pour les applications en apprentissage automatique et en analyse d’images médicales.


## Raw_Discussion


arious forms according to the purpose of the annotation. 13,15 Labeling an image with keywords that correspond to its contents, either manually or automatically, is referred to as image annotation. 16 In ophthalmology, experts such as ophthalmologists typically annotate fundus photography and optical coherence tomography (OCT), serving as primary data sources in deep learning applications for identifying retinal diseases, including diabetic retinopathy, glaucoma, and retinopathy of prematurity. 11,14,[17][18][19] The main limitation of our study is that we focused on software related to artificial intelligence applications. Future studies should consider other applications in their reviews. Moreover, the field of image annotation software is rapidly changing, warranting updating this review in the future.


## Quote


To our knowledge, none of the annotation approaches described above are provided as real-time web-accessible digital pathology annotation tools that are both easy to use by pathologists and easy to integrate into machine vision sys

Annotation-Efficient Deep Learning for Medical Imaging

Annotation-Efficient Deep Learning for Medical Imaging

There is a need for innovative methodologies that enable annotation-efficient deep learning for medical imaging


## Conclusion


There is a need for innovative methodologies that enable annotation-efficient deep learning for medical imaging
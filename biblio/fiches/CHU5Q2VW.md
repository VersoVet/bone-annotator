# Augmenting Image Annotation: A Human-LMM Collaborative Framework for Efficient Object Selection and Label Generation



## Resume


Augmenting Image Annotation: A Human-LMM Collaborative Framework for Efficient Object Selection and Label Generation

Traditional image annotation tasks rely heavily on human effort for object selection and label assignment, making the process time-consuming and prone to decreased efficiency as annotators experience fatigue after extensive work. This paper introduces a novel framework that leverages the visual understanding capabilities of large multimodal models (LMMs), particularly GPT, to assist annotation workflows. In our proposed approach, human annotators focus on selecting objects via bounding boxes, while the LMM autonomously generates relevant labels. This human-AI collaborative framework enhances annotation efficiency by reducing the cognitive and time burden on human annotators. By analyzing the system's performance across various types of annotation tasks, we demonstrate its ability to generalize to tasks such as object recognition, scene description, and fine-grained categorization. Our proposed framework highlights the potential of this approach to redefine annotation workflows, offerin

Human-machine collaboration on data annotation of images by semi-automatic labeling

Enhancing Text Classification through LLM-Driven Active Learning and Human Annotation

In the context of text classification, the financial burden of annotation exercises for creating training data is a critical issue. Active learning techniques, particularly those rooted in uncertainty sampling, offer a cost-effective solution by pinpointing the most instructive samples for manual annotation. Similarly, Large Language Models (LLMs) such as GPT-3.5 provide an alternative for automated annotation but come with concerns regarding their reliability. This study introduces a novel methodology that integrates human annotators and LLMs within an Active Learning framework. We conducted evaluations on three public datasets. IMDB for sentiment analysis, a Fake News dataset for authenticity discernment, and a Movie Genres dataset for multi-label classification.The proposed framework integrates human annotation with the output of LLMs, depending on the model uncertainty levels. This strategy achieves an optimal balance between cost efficiency and classification performance. The empi

LabelMe: A Database and Web-Based Tool for Image Annotation

PDF - Enhancing Text Classification through LLM-Driven A...

In the context of text classification, the financial burden of annotation exercises for creating training data is a critical issue. Active learning techniques, particularly those rooted in uncertainty sampling, offer a cost-effective solution by pinpointing the most instructive samples for manual annotation. Similarly, Large Language Models (LLMs) such as GPT-3.5 provide an alternative for automated annotation but come with concerns regarding their reliability. This study introduces a novel methodology that integrates human annotators and LLMs within an Active Learning framework. We conducted evaluations on three public datasets. IMDB for sentiment analysis, a Fake News dataset for authenticity discernment, and a Movie Genres dataset for multi-label classification. The proposed framework integrates human annotation with the output of LLMs, depending on the model uncertainty levels. This strategy achieves an optimal balance between cost efficiency and classification performance. The empirical results show a substantial decrease in the costs associated with data annotation while either maintaining or improving model accuracy.

LabelMe: Online Image Annotation and Applications

DL-AAT: An Automatic Annotation Tool for Efficient Data Labeling in Vision-Based Systems

Cross-Model Image Annotation Platform with Active Learning

We have seen significant leapfrog advancement in machine learning in recent decades. The central idea of machine learnability lies on constructing learning algorithms that learn from good data. The availability of more data being made publicly available also accelerates the growth of AI in recent years. In the domain of computer vision, the quality of image data arises from the accuracy of image annotation. Labeling large volume of image data is a daunting and tedious task. This work presents an End-to-End pipeline tool for object annotation and recognition aims at enabling quick image labeling. We have developed a modular image annotation platform which seamlessly incorporates assisted image annotation (annotation assistance), active learning and model training and evaluation. Our approach provides a number of advantages over current image annotation tools. Firstly, the annotation assistance utilizes reference hierarchy and reference images to locate the objects in the images, thus re

Suggestive Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Attention, Suggestion and Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Image Segmentation and Labeling Using Free-Form Semantic Annotation

LabelBOT: A Human-in-the-Loop Classification Assistance in the BIIGLE Image Annotation Tool

In marine science and engineering, growing volumes of imaging data are used in exploration and monitoring. The process of manual annotation of this data (i.e. marking and describing objects of interest with labels), to extract quantitative data or to collect many examples for AI applications, is a very time-consuming task and requires a high level of expert experience to achieve annotations of sufficient quality and consistency. To address this challenge, we introduce LabelBOT, a human-in-the-loop classification annotation assistant that supports and accelerates the annotation process by providing relevant, real-time label suggestions. Rather than replacing human annotators, LabelBOT functions as a collaborative tool to reduce repetitive work, benefiting both experts and non-experts. LabelBOT operates on 384-dimensional feature vectors extracted using the DINOv2 self-supervised model and performs classification through cosine similarity-based Approximate-Nearest Neighbors (ANN) using t

Smart Data Annotation: Accelerating Data Labeling Processes through Deep Learning


## Raw_Llm_For_Annotation_Tasks


Wang et al. proposed a collaborative annotation framework by using LLMs and human annotators to improve annotation accuracy and efficiency. [35] In this research, LLMs first generated labels and provided rationalizations for their predictions. A separate verifier then assessed the quality of these annotations, and then selected potentially incorrect labels for human re-annotation. This human-LLM collaboration effectively balanced annotation cost and accuracy.

Wang et al. proposed a collaborative annotation framework by using LLMs and human annotators to improve annotation accuracy and efficiency. [35] In this research, LLMs first generated labels and provided rationalizations for their predictions. A separate verifier then assessed the quality of these annotations, and then selected potentially incorrect labels for human re-annotation. This human-LLM collaboration effectively balanced annotation cost and accuracy.

Empirical studies demonstrated that combining human annotators with LLM-generated explanations significantly improved labeling performance, especially by identifying errors and uncertainties in LLM outputs, thus highlighting the importance of explanation quality and prompt strategies in collaborative annotation tasks.

Empirical studies demonstrated that combining human annotators with LLM-generated explanations significantly improved labeling performance, especially by identifying errors and uncertainties in LLM outputs, thus highlighting the importance of explanation quality and prompt strategies in collaborative annotation tasks.


## Raw_Image_Labeling_Platform


Panoptic Image Annotation [30] presents a collaborative annotation framework where a human annotator and an automated assistant work together to efficiently create panoptic segmentation labels. The assistant leverages a set of predefined segments generated by Mask R-CNN and uses contextual cues from the annotator's actions to intelligently predict and modify other segments in the image. The study demonstrates that their method is faster without compromising label quality when tested on COCO and ADE20k datasets.

Panoptic Image Annotation [30] presents a collaborative annotation framework where a human annotator and an automated assistant work together to efficiently create panoptic segmentation labels. The assistant leverages a set of predefined segments generated by Mask R-CNN and uses contextual cues from the annotator's actions to intelligently predict and modify other segments in the image. The study demonstrates that their method is faster without compromising label quality when tested on COCO and ADE20k datasets.


## Raw_Label_Expert


Intuition. A majority of annotation errors are obvious even to non-experts and can be detected by vision-language models (VLMs) [69] trained on diverse and extensive imagetext datasets, given their strong performance in various image understanding tasks [2, 35,39,45,57]. Examples of such obvious errors include organ misplacement, abnormal shapes, disconnections, multiple predictions for a single organ, noise artifacts, and annotation inconsistencies due to poor CT quality. Mechanism. We propose Label Expert to select the higher quality annotations using a VLM guided by anatomical knowledge. At the initialization step for EM process, Label Expert compares model predictions generated by 19 existing models from the Touchstone Benchmark [5], with the existing pseudo annotations in D PanTS-XL-pseudo . During the EM process loop, Label Expert compares predictions with low DSC (<50%) from M verifier ( §2.1.1) with the existing pseudo annotations in D PanTS-XL-pseudo . Since pre-existing VLMs

Intuition. A majority of annotation errors are obvious even to non-experts and can be detected by vision-language models (VLMs) [69] trained on diverse and extensive imagetext datasets, given their strong performance in various image understanding tasks [2, 35,39,45,57]. Examples of such obvious errors include organ misplacement, abnormal shapes, disconnections, multiple predictions for a single organ, noise artifacts, and annotation inconsistencies due to poor CT quality. Mechanism. We propose Label Expert to select the higher quality annotations using a VLM guided by anatomical knowledge. At the initialization step for EM process, Label Expert compares model predictions generated by 19 existing models from the Touchstone Benchmark [5], with the existing pseudo annotations in D PanTS-XL-pseudo . During the EM process loop, Label Expert compares predictions with low DSC (<50%) from M verifier ( §2.1.1) with the existing pseudo annotations in D PanTS-XL-pseudo . Since pre-existing VLMs


## Raw_Domain_Context


LLM has been proven to be an effective tool for assisting humans, as prompt-based modules can significantly reduce deployment time for complex tasks [27]. Using LLMs for annotation tasks is cost-effective, but compared to human annotation, they may introduce bias and errors, especially in domain-specific and complex tasks [35]. Therefore, combining human expertise with LLMs is ideal to ensure precise and reliable annotations [35]. Specifically, for LLMassisted image labeling, the relationship between LLM outputs and labeling strokes requires further exploration.

LLM has been proven to be an effective tool for assisting humans, as prompt-based modules can significantly reduce deployment time for complex tasks [27]. Using LLMs for annotation tasks is cost-effective, but compared to human annotation, they may introduce bias and errors, especially in domain-specific and complex tasks [35]. Therefore, combining human expertise with LLMs is ideal to ensure precise and reliable annotations [35]. Specifically, for LLMassisted image labeling, the relationship between LLM outputs and labeling strokes requires further exploration.


## Conclusion


The paper demonstrates that combining Large Language Models (LLMs), such as GPT-3.5, with human annotators in an Active Learning framework significantly enhances text classification tasks. The methodology reduces data annotation expenses while maintaining or even improving model performance compared to traditional human-only annotation methods. The study also introduces the concept of proxy validation, which effectively estimates the quality of the entire unlabeled dataset, proving useful in optimizing the annotation process. The research highlights the benefits of integrating advanced AI models with human insights to create more efficient, accurate, and scalable solutions for text classification.


## Raw_Conclusion


The paper demonstrates that combining Large Language Models (LLMs), such as GPT-3.5, with human annotators in an Active Learning framework significantly enhances text classification tasks. This hybrid approach, which selectively employs either GPT-3.5 or human annotations based on confidence thresholds, efficiently balances cost and accuracy. The methodology reduces data annotation expenses while maintaining or even improving model performance compared to traditional human-only annotation methods. The study also introduces the concept of proxy validation, which effectively estimates the quality of the entire unlabeled dataset, proving useful in optimizing the annotation process. Overall, the research highlights the benefits of integrating advanced AI models with human insights to create more efficient, accurate, and scalable solutions for text classification.

In this work, we developed a web-based annotation tool that allows the labeling of objects and their location in images. Through the tool, we have collected a large annotated database of images spanning many different scene and object classes. We have observed constant growth of the database over time and, recently, significant contributions from a variety of online users. The database is intended as a resource for the computer vision and computer graphics communities, with the images and annotations immediately available for download. In addition, search tools have been developed to interact with the database online.


## Raw_Related_Work_2.1_Data_Labeling_Tools


Due to the importance of labeled data for supervised machine learning, various labeling tools have been proposed for different applications. For example, LabelMe [59] is a labeling tool for image object detection, wherein an annotator can label objects through bounding boxes and polygons. VoTT [49] supports bounding box and polygon annotation in images and video frames. Labelbox [38] enables annotation for classification, segmentation, and object detection in images and videos. VIA [24] allows annotators to label spatial regions and temporal segments in images, audios, and videos. These tools require intensive human labeling efforts.


## Raw_Related_Work


The Collaborations category contains approaches where the incentive for contribution is the annotated data itself. Russell et al. developed a web-based interface (LabelMe) for image annotation [15]. Objects or parts of an image can be selected and annotated with custom labels. Similarly, Yao et al. provide an annotation tool for the creation of a large, general purpose data set [27]. The labeling process creates a hierarchical segmentation of the image, from the individual objects to the overall scene. The resulting representations are used to automatically annotate new images.


## Raw_Introduction


We study how to improve labeling efficiency as well as extensibility, so that an annotation system can be easily adapted to new tasks. In most use cases, there are only three basic types of labels on an image: image-level tagging, bounding box, and polygon annotation. However, the semantic meanings of the annotations can differ dramatically between use cases. Therefore, we build a configurable annotation system that supports these three types of annotations. Moreover, we also introduce improvements to boost labeling efficiency, as described below. We tested our system in annotating real-world videos while extending it to additional types of labels, including drivable area and lane marking annotations. At the same time, we also collected efficient full-frame semantic instance segmentations. Our study shows that we can extend our labeling system to new types of annotation with minimal effort while still being able to label large-scale datasets.

We study how to improve labeling efficiency as well as extensibility, so that an annotation system can be easily adapted to new tasks. In most use cases, there are only three basic types of labels on an image: image-level tagging, bounding box, and polygon annotation. However, the semantic meanings of the annotations can differ dramatically between use cases. Therefore, we build a configurable annotation system that supports these three types of annotations. Moreover, we also introduce improvements to boost labeling efficiency, as described below. We tested our system in annotating real-world videos while extending it to additional types of labels, including drivable area and lane marking annotations. At the same time, we also collected efficient full-frame semantic instance segmentations. Our study shows that we can extend our labeling system to new types of annotation with minimal effort while still being able to label large-scale datasets.
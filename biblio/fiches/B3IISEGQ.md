# Sam-Rsp: A New Few-Shot Segmentation Method Based on Segment Anything Model and Rough Segmentation Prompts



## Resume


Sam-Rsp: A New Few-Shot Segmentation Method Based on Segment Anything Model and Rough Segmentation Prompts

PSAM: Prompt-based Segment Anything Model Adaption for Medical Image Segmentation

Self‐Prompting Segment Anything Model for Few‐Shot Medical Image Segmentation

ABSTRACT
                  Segmenting unlabelled medical images with a minimal amount of labelled data is a daunting task due to the complex feature landscapes and the prevalent noise and artefacts characteristic of medical imaging processes. The SAM has showcased the potential of large‐scale image segmentation models for achieving zero‐shot generalisation across previously unseen objects. However, directly applying SAM to medical image segmentation without incorporating prior knowledge of the target task can lead to unsatisfactory results. To address this, we enhance SAM by integrating prior knowledge of medical image segmentation tasks. This enables it to quickly adapt to few‐shot medical image segmentation tasks while ensuring efficient parameter training. Our method employs an ensemble learning strategy to train a simple classifier, producing a coarse mask for each test image. Importantly, this coarse mask generates more accurate prompt points and boxes, thus improving SAM's capacity for prompt‐driven segmentation. Furthermore, to refine SAM's ability to produce more precise masks, we introduce the Isolated Noise Removal (INR) module, which efficiently removes noise from the coarse masks. In addition, our novel Multi‐point Automatic Prompt (MPAP) module is designed to independently generate multiple effective and evenly distributed point prompts based on these coarse masks. Additionally, we introduce an innovative knee joint dataset benchmark specifically for medical image segmentation, contributing further to the research field. Extensive evaluations on three benchmark datasets confirm the superior performance of our approach compared to existing methods, demonstrating its efficacy and significant progress in the domain of few‐shot medical image segmentation.

Boosting Few-Shot Semantic Segmentation Via Segment Anything Model

In semantic segmentation, accurate prediction masks are crucial for downstream tasks such as medical image analysis and image editing. Due to the lack of annotated data, few-shot semantic segmentation (FSS) performs poorly in predicting masks with precise contours. Recently, we have noticed that the large foundation model segment anything model (SAM) performs well in processing detailed features. Inspired by SAM, we propose FSS-SAM to boost FSS methods by addressing the issue of inaccurate contour. The FSS-SAM is training-free. It works as a post-processing tool for any FSS methods and can improve the accuracy of predicted masks. Specifically, we use predicted masks from FSS methods to generate prompts and then use SAM to predict new masks. To avoid predicting wrong masks with SAM, we propose a prediction result selection (PRS) algorithm. The algorithm can remarkably decrease wrong predictions. Experiment results on public datasets show that our method is superior to base FSS methods i

Hemo-FS-SAM2: Few-Shot Tuning on Hemorrhage Segmentation of Segment Anything Model 2

Unlocking the Power of SAM 2 for Few-Shot Segmentation

A Survey on Segment Anything Model (SAM): Vision Foundation Model Meets Prompt Engineering

Segment Anything Model (SAM) for Medical Image Segmentation: A Preliminary Review

SAM-MPA: Applying SAM to Few-shot Medical Image Segmentation using Mask Propagation and Auto-prompting

Medical image segmentation often faces the challenge of prohibitively expensive annotation costs. While few-shot learning offers a promising solution to alleviate this burden, conventional approaches still rely heavily on pre-training with large volumes of labeled data from known categories. To address this issue, we propose leveraging the Segment Anything Model (SAM), pre-trained on over 1 billion masks, thus circumventing the need for extensive domain-specific annotated data. In light of this, we developed SAM-MPA, an innovative SAM-based framework for few-shot medical image segmentation using Mask Propagation-based Auto-prompting. Initially, we employ k-centroid clustering to select the most representative examples for labelling to construct the support set. These annotated examples are registered to other images yielding deformation fields that facilitate the propagation of the mask knowledge to obtain coarse masks across the dataset. Subsequently, we automatically generate visual

Self-prompting Large Vision Models for Few-Shot Medical Image Segmentation

Part-aware Prompted Segment Anything Model for Adaptive Segmentation

Precision medicine, such as patient-adaptive treatments assisted by medical image analysis, poses new challenges for segmentation algorithms in adapting to new patients, due to the large variability across different patients and the limited availability of annotated data for each patient. In this work, we propose a data-efficient segmentation algorithm, namely Part-aware Prompted Segment Anything Model ($P^2SAM$). Without any model fine-tuning, $P^2SAM$ enables seamless adaptation to any new patients relying only on one-shot patient-specific data. We introduce a novel part-aware prompt mechanism to select multiple-point prompts based on the part-level features of the one-shot data, which can be extensively integrated into different promptable segmentation models, such as SAM and SAM 2. Moreover, to determine the optimal number of parts for each specific case, we propose a distribution-guided retrieval approach that further enhances the robustness of the part-aware prompt mechanism. $P^

LoRA-Tuned Segment Anything Model for Few-Shot Polyp Segmentation in Colonoscopy Images

SwiftMedSAM: An Ultra-lightweight Prompt-Based Universal Medical Image Segmentation Model for Highly Constrained Environments

Prompt Once, Segment Everything: Leveraging SAM 2 Potential for Infinite Medical Image Segmentation with a Single Prompt

Semantic segmentation of medical images holds significant potential for enhancing diagnostic and surgical procedures. Radiology specialists can benefit from automated segmentation tools that facilitate identifying and isolating regions of interest in medical scans. Nevertheless, to obtain precise results, sophisticated deep learning models tailored to this specific task must be developed and trained, a capability not universally accessible. Segment Anything Model (SAM) 2 is a foundational model designed for image and video segmentation tasks, built on its predecessor, SAM. This paper introduces a novel approach leveraging SAM 2’s video segmentation capabilities to reduce the prompts required to segment an entire volume of medical images. The study first compares SAM and SAM 2’s performance in medical image segmentation. Evaluation metrics such as the Jaccard index and Dice score are used to measure precision and segmentation quality. Then, our novel approach is introduced. Statistical


## Raw_Introduction


Few-Shot Segmentation (FSS) (Shaban et al., 2017) has been introduced to address these issues, which can segment arbitrary classes by referring to a few annotated samples with the target class. The rationale lies in similarity-based feature matching, i.e., find matched objects in a query image, whose features are similar to that of annotated support samples. FSS would learn such pattern from some base classes, Unlocking the Power of SAM 2 for Few-Shot Segmentation and apply it to segment novel classes without re-train or fine-tune, making it a cheaper and generalizable solution.


## Raw_Conclusion


Unlocking the Power of SAM 2 for Few-Shot Segmentation


## Quote


we present Few-Shot Segment Anything Model (FSSAM) to appropriately use the matching ability of SAM 2, i.e., convert the matching between different objects (support&query) to that between same objects (query).


## Raw_Discussion


Few-shot methods in medical image segmentation often struggle with the need for large amounts of annotated data for pre-training. To address this issue, we propose the SAM-MPA framework, which leverages SAM for few-shot segmentation of medical images, effectively circumventing the demand for extensive labeled data. By automatically generating high-quality prompts for SAM, we successfully unlock its potential, achieving impressive segmentation results with just a handful of annotated samples (1, 5, or 10 masked images).

Few-shot methods in medical image segmentation often struggle with the need for large amounts of annotated data for pre-training. To address this issue, we propose the SAM-MPA framework, which leverages SAM for few-shot segmentation of medical images, effectively circumventing the demand for extensive labeled data. By automatically generating high-quality prompts for SAM, we successfully unlock its potential, achieving impressive segmentation results with just a handful of annotated samples (1, 5, or 10 masked images).
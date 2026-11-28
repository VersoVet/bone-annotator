# Segment anything model for medical image analysis: An experimental study



## Resume


Segment anything model for medical image analysis: An experimental study

Training segmentation models for medical images continues to be challenging due to the limited availability of data annotations. Segment Anything Model (SAM) is a foundation model trained on over 1 billion annotations, predominantly for natural images, that is intended to segment user-defined objects of interest in an interactive manner. While the model performance on natural images is impressive, medical image domains pose their own set of challenges. Here, we perform an extensive evaluation of SAM's ability to segment medical images on a collection of 19 medical imaging datasets from various modalities and anatomies. In our experiments, we generated point and box prompts for SAM using a standard method that simulates interactive segmentation. We report the following findings: (1) SAM's performance based on single prompts highly varies depending on the dataset and the task, from IoU=0.1135 for spine MRI to IoU=0.8650 for hip X-ray. (2) Segmentation performance appears to be better for

A review of the Segment Anything Model (SAM) for medical image analysis: Accomplishments and perspectives

Segment Anything Model (SAM) for Medical Image Segmentation: A Preliminary Review

Adapting Segment Anything Model 3 for Concept-Driven Lesion Segmentation in Medical Images: An Experimental Study

Accurate lesion segmentation is essential in medical image analysis, yet most existing methods are designed for specific anatomical sites or imaging modalities, limiting their generalizability. Recent vision-language foundation models enable concept-driven segmentation in natural images, offering a promising direction for more flexible medical image analysis. However, concept-prompt-based lesion segmentation, particularly with the latest Segment Anything Model 3 (SAM3), remains underexplored.   In this work, we present a systematic evaluation of SAM3 for lesion segmentation. We assess its performance using geometric bounding boxes and concept-based text and image prompts across multiple modalities, including multiparametric MRI, CT, ultrasound, dermoscopy, and endoscopy. To improve robustness, we incorporate additional prior knowledge, such as adjacent-slice predictions, multiparametric information, and prior annotations. We further compare different fine-tuning strategies, including p

Segment anything model for few-shot medical image segmentation with domain tuning

PDF - melSeg: An Adaptation of Segment Anything Model fo...

Background:The precise segmentation and classification of dermoscopic images remain prominent obstacles in automated skin cancer evaluation due, in part, to variability in lesions, low-contrast borders, and additional artifacts in the background. There have been recent developments in foundation models, with a particular emphasis on the Segment Anything Model (SAM)-these models exhibit strong generalization potential but require domainspecific adaptation to function effectively in medical imaging. The advent of new architectures, particularly Vision Transformers (ViTs), expands the means of implementing robust lesion identification; however, their strengths are limited without spatial priors. Methods: The proposed study lays out an integrated foundation-model-based framework that utilizes SAM-Adapter-fine-tuning for lesion segmentation and a ViT-based classifier that incorporates lesion-specific cropping derived from segmentation and cross-attention fusion. The SAM encoder is kept frozen while lightweight adapters are fine-tuned only, to introduce skin surface-specific capacity. Segmentation priors are incorporated during the classification stage through fusion with patch-embeddings from the images, creating lesion-centric reasoning. The entire pipeline is trained using a joint multi-task approach using data from the ISIC 2018, HAM10000, and PH2 datasets. Results: From extensive experimentation, the proposed method outperforms the state-of-the-art segmentation and classification across the dataset. On the ISIC 2018 dataset, it achieves a Dice score of 94.27% for segmentation and an accuracy of 95.88% for classification performance. On PH2, a Dice score of 95.62% is achieved, and for HAM10000, an accuracy of 96.37% is achieved. Several ablation analyses confirm that both the SAM-Adapters and lesion-specific cropping and cross-attention fusion contribute substantially to performance. Paired t-tests are used to confirm statistical significance for all the previously stated measures where improvements over strong baselines indicate a p < 0.01 for most comparisons and with large effect sizes. Conclusions: The results indicate that the combination of prior segmentation from foundation models, plus transformer-based classification, consistently and reliably improves the quality of lesion boundaries and diagnosis accuracy. Thus, the proposed SAM-ViT framework demonstrates a robust, generalizable, and lesion-centric automated dermoscopic analysis, and represents a promising initial step towards clinically deployable skin cancer decision-support system. Next steps will include model compression, improved pseudo-mask refinement and evaluation on real-world multi-center clinical cohorts.

The Role of Segment Anything Model (SAM) In Medical Image Segmentation: A Comprehensive Review

A probabilistic segment anything model for ambiguity‑aware medical image segmentation

PSAM: Prompt-based Segment Anything Model Adaption for Medical Image Segmentation

Segmentation of 3D brain tumor images using the segmentation anything model

How Segment Anything Model (Sam) Boost Medical Image Segmentation: A Survey

Segment Anything in Medical Images with nnUNet

RepViT-MedSAM: Efficient Segment Anything in the Medical Images

Trans-SAM: Transfer Segment Anything Model to medical image segmentation with Parameter-Efficient Fine-Tuning

Volumetric medical image segmentation via fully 3D adaptation of Segment Anything Model

Reducing Reliance on Expensive Annotations in Medical Image Segmentation Via Diffusion Models and Segment Anything Model

Foundation Models for Biomedical Image Segmentation: A Survey

SAM3D: zero-shot semi-automatic segmentation in 3D medical images with the segment anything model

Towards an automated Segment Anything Model (SAM) for lesion segmentation in oncological PET/CT images

A Comprehensive Survey on Segment Anything Model for Vision and Beyond

Segment Anything Model for medical image segmentation: A review.

The Segment Anything Model (SAM) is the first foundational model in general image segmentation, exhibiting outstanding generalization capability across a wide range of natural image tasks. However, medical images differ fundamentally from natural images in modality characteristics, semantic structure, and clinical objectives, resulting in limited systematic research on SAM adaptation to medical imaging. To bridge this gap and clarify the key challenges and developmental pathways for transferring general segmentation models to the medical domain, this review provides a comprehensive overview of recent advances and optimization strategies of SAM and its variants in medical image segmentation. Specifically, we first introduce the core principles of SAM and its research background in medical imaging, outlining the major technical challenges encountered in clinical contexts. Through an in-depth analysis and comparison of existing studies, we identify five key challenges, including the data
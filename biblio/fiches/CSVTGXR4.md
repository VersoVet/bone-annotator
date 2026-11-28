# Brain Tumor MRI Segmentation Method Based on Segment Anything Model



## Resume


Brain Tumor MRI Segmentation Method Based on Segment Anything Model

Zero-Click Brain Tumor Segmentation Using Segment Anything Model 2

PDF - MedCLIP-SAM: Bridging Text and Image Towards Unive...

Medical image segmentation of anatomical structures and pathology is crucial in modern clinical diagnosis, disease study, and treatment planning. To date, great progress has been made in deep learning-based segmentation techniques, but most methods still lack data efficiency, generalizability, and interactability. Consequently, the development of new, precise segmentation methods that demand fewer labeled datasets is of utmost importance in medical image analysis. Recently, the emergence of foundation models, such as CLIP and Segment-Anything-Model (SAM), with comprehensive cross-domain representation opened the door for interactive and universal image segmentation. However, exploration of these models for data-efficient medical image segmentation is still limited, but is highly necessary. In this paper, we propose a novel framework, called MedCLIP-SAM that combines CLIP and SAM models to generate segmentation of clinical scans using text prompts in both zero-shot and weakly supervised settings. To achieve this, we employed a new Decoupled Hard Negative Noise Contrastive Estimation (DHN-NCE) loss to fine-tune the BiomedCLIP model and the recent gScoreCAM to generate prompts to obtain segmentation masks from SAM in a zero-shot setting. Additionally, we explored the use of zero-shot segmentation labels in a weakly supervised paradigm to improve the segmentation quality further. By extensively testing three diverse segmentation tasks and medical image modalities (breast tumor ultrasound, brain tumor MRI, and lung X-ray), our proposed framework has demonstrated excellent accuracy. Code is available at https: //github.com/HealthX-Lab/MedCLIP-SAM.

Segmentation of 3D brain tumor images using the segmentation anything model

Volumetric CT Segmentation with Mask Propagation Using Segment Anything

Towards an automated Segment Anything Model (SAM) for lesion segmentation in oncological PET/CT images

Segment Anything Model (SAM) for Medical Image Segmentation: A Preliminary Review

Volumetric medical image segmentation via fully 3D adaptation of Segment Anything Model

An Efficient Deep Learning Approach for Brain Tumor Segmentation using 3D Convolutional Neural Network

Tumor-SAM: segment anything model for semi-automatic lung tumor segmentation in CT

The Role of Segment Anything Model (SAM) In Medical Image Segmentation: A Comprehensive Review

Empirical Evaluation of the Segment Anything Model (SAM) for Brain Tumor Segmentation

Brain tumor segmentation presents a formidable challenge in the field of Medical Image Segmentation. While deep-learning models have been useful, human expert segmentation remains the most accurate method. The recently released Segment Anything Model (SAM) has opened up the opportunity to apply foundation models to this difficult task. However, SAM was primarily trained on diverse natural images. This makes applying SAM to biomedical segmentation, such as brain tumors with less defined boundaries, challenging. In this paper, we enhanced SAM's mask decoder using transfer learning with the Decathlon brain tumor dataset. We developed three methods to encapsulate the four-dimensional data into three dimensions for SAM. An on-the-fly data augmentation approach has been used with a combination of rotations and elastic deformations to increase the size of the training dataset. Two key metrics: the Dice Similarity Coefficient (DSC) and the Hausdorff Distance 95th Percentile (HD95), have been a

Deep Learning-Based Convolutional Neural Network with Random Forest Approach for MRI Brain Tumour Segmentation

Segment anything model for few-shot medical image segmentation with domain tuning

Segment Anything Model for Gastric Cancer.

ABSTRACT Background Gastric cancer is a biologically aggressive disease, accounting for a substantial proportion of cancer‐related deaths globally. Accurate localization of the lesion by artificial intelligence techniques helps timely and efficiently diagnose and treat. Segment Anything Model (SAM) has demonstrated considerable potential in medical image segmentation by displaying high performance in numerous image benchmark tests. However, its resource‐intensive nature limits feasibility in embedded medical contexts. Methods This study proposed GC‐SAM, a lightweight model for tumor segmentation. The architecture of GC‐SAM is innovatively proposed, including a knowledge distillation image encoder, prompt encoder, and mask decoder, which effectively replaces the conventional fixed and computationally intensive network components. Results Extensive experiments demonstrate that GC‐SAM significantly outperforms both classical segmentation models and recent state‐of‐the‐art networks. On the

Evaluating segment anything model (SAM) on MRI scans of brain tumors.

Addressing the challenge of automatically segmenting anatomical structures from brain images has been a long-standing problem, attributed to subject- and image-based variations and constraints in available data annotations. The Segment Anything Model (SAM), developed by Meta, is a foundational model trained to provide zero-shot segmentation outputs with or without interactive user inputs, demonstrating notable performance on various objects and image domains without explicit prior training. This study evaluated SAM's performance in brain tumor segmentation using two publicly available Magnetic Resonance Imaging (MRI) datasets. The study analyzed SAM's standalone segmentation as well as its performance when provided user interaction through point prompts and bounding box inputs. SAM exhibited versatility across configurations and datasets, with the bounding box consistently outperforming others in achieving superior localized precision, with average Dice scores of 0.68 for TCGA and 0.56

PSAM: Prompt-based Segment Anything Model Adaption for Medical Image Segmentation

The Multimodal Brain Tumor Image Segmentation Benchmark (BRATS)

How Segment Anything Model (Sam) Boost Medical Image Segmentation: A Survey


## Synthese


Cet article de Wei (2024) porte sur la segmentation automatique des tumeurs cérébrales en IRM à partir du Segment Anything Model (SAM), dont la précision est limitée par l'hétérogénéité des niveaux de gris des images médicales. Les auteurs proposent une méthode enrichissant l'architecture SAM par des couches de convolution et de mapping de caractéristiques, dont les sorties sont fusionnées avec les caractéristiques du Transformer au sein de l'encodeur d'image avant injection dans le mask decoder. Cette approche est évaluée sur le jeu de données BraTS2021 et comparée à SAM seul (avec 2 points d'invite, 10 points d'invite, et en mode automatique) ainsi qu'à des architectures de référence telles que U-net, Unet++, ResUnet et TransUnet. Les résultats montrent que la méthode proposée surpasse SAM seul, avec les meilleures performances obtenues sur la région tumorale WT, et que l'augmentation du nombre de points d'invite améliore les résultats de segmentation de SAM. L'étude conclut que la fusion des caractéristiques Transformer et CNN dans l'encodeur d'image permet une segmentation plus précise des tumeurs cérébrales que SAM original, tout en soulignant que seule la modalité T1 a été validée, sans exploitation du contexte inter-coupes, ouvrant la voie à des travaux futurs sur la segmentation multimodale 3D.

L'étude vise à évaluer la précision et l'efficacité du Segment Anything Model (SAM), un modèle de segmentation généraliste, pour l'extraction automatisée du cerveau et la suppression des artefacts crâniens dans des images IRM utilisées en neuroimagerie, sans recourir à un entraînement spécifique sur des données médicales.
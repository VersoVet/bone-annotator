# A Comprehensive Survey on Segment Anything Model for Vision and Beyond



## Resume


A Comprehensive Survey on Segment Anything Model for Vision and Beyond

PDF - A Comprehensive Survey on Segment Anything Model f...

Artificial intelligence (AI) is evolving towards artificial general intelligence, which refers to the ability of an AI system to perform a wide range of tasks and exhibit a level of intelligence similar to that of a human being. This is in contrast to narrow or specialized AI, which is designed to perform specific tasks with a high degree of efficiency. Therefore, it is urgent to design a general class of models, which we term foundation models, trained on broad data that can be adapted to various downstream tasks. The recently proposed segment anything model (SAM) has made significant progress in breaking the boundaries of segmentation, greatly promoting the development of foundation models for computer vision. To fully comprehend SAM, we conduct a survey study. As the first to comprehensively review the progress of segmenting anything task for vision and beyond based on the foundation model of SAM, this work focuses on its applications to various tasks and data types by discussing its historical development, recent progress, and profound impact on broad applications. We first introduce the background and terminology for foundation models including SAM, as well as state-of-the-art methods contemporaneous with SAM that are significant for segmenting anything task. Then, we analyze and summarize the advantages and limitations of SAM across various image processing applications, including software scenes, real-world scenes, and complex scenes. Importantly, many insights are drawn to guide future research to develop more versatile foundation models and improve the architecture of SAM. We also summarize massive other amazing applications of SAM in vision and beyond. Finally, we maintain a continuously updated paper list and an open-source project summary for foundation model SAM at here.

A review of the Segment Anything Model (SAM) for medical image analysis: Accomplishments and perspectives

A Survey on Segment Anything Model (SAM): Vision Foundation Model Meets Prompt Engineering

Medical Image Segmentation Methods: A Decision-Guided Survey Covering 2D/3D CNNs, Transformers, VLMs, SAM-Based Models and Diffusion Approaches.

Recent advances in medical image segmentation have introduced a wide spectrum of deep learning paradigms, including 2D/3D convolutional neural networks (CNNs), transformer-based architectures, vision-language models (VLMs), prompt-driven foundation models such as Segment Anything Model (SAM), and diffusion-based approaches. Although these methods have demonstrated remarkable performance across MRI, CT, PET, ultrasound, and endoscopic imaging, the rapid proliferation of architectures has created methodological uncertainty regarding optimal model selection under varying clinical and data constraints. Existing surveys primarily focus on architectural categorization, yet provide limited guidance for decision-oriented model selection. This study presents a comprehensive and decision-guided survey that systematically analyzes segmentation paradigms across imaging modalities, task types, dataset characteristics, and evaluation protocols. Beyond taxonomy, we propose a practical model selection

Segment Anything Model (SAM) for Medical Image Segmentation: A Preliminary Review

The Role of Segment Anything Model (SAM) In Medical Image Segmentation: A Comprehensive Review

Segment Anything for Microscopy

Accurate segmentation of objects in microscopy images remains a bottleneck for many researchers despite the number of tools developed for this purpose. Here, we present Segment Anything for Microscopy (μSAM), a tool for segmentation and tracking in multidimensional microscopy data. It is based on Segment Anything, a vision foundation model for image segmentation. We extend it by fine-tuning generalist models for light and electron microscopy that clearly improve segmentation quality for a wide range of imaging conditions. We also implement interactive and automatic segmentation in a napari plugin that can speed up diverse segmentation tasks and provides a unified solution for microscopy annotation across different microscopy modalities. Our work constitutes the application of vision foundation models in microscopy, laying the groundwork for solving image analysis tasks in this domain with a small set of powerful deep learning models.

A Temporal-Enhanced Segment Anything Model for Precise and Robust Shoreline Segmentation

Brain Tumor MRI Segmentation Method Based on Segment Anything Model

How Segment Anything Model (Sam) Boost Medical Image Segmentation: A Survey

Is Segment Anything Model Ready for X-Ray Object Segmentation?

Segment Anything Model for medical image segmentation: A review.

The Segment Anything Model (SAM) is the first foundational model in general image segmentation, exhibiting outstanding generalization capability across a wide range of natural image tasks. However, medical images differ fundamentally from natural images in modality characteristics, semantic structure, and clinical objectives, resulting in limited systematic research on SAM adaptation to medical imaging. To bridge this gap and clarify the key challenges and developmental pathways for transferring general segmentation models to the medical domain, this review provides a comprehensive overview of recent advances and optimization strategies of SAM and its variants in medical image segmentation. Specifically, we first introduce the core principles of SAM and its research background in medical imaging, outlining the major technical challenges encountered in clinical contexts. Through an in-depth analysis and comparison of existing studies, we identify five key challenges, including the data

Volumetric medical image segmentation via fully 3D adaptation of Segment Anything Model


## Discussion


Cette conclusion synthétise une revue de littérature exhaustive, présentée comme la première à couvrir de manière systématique le modèle fondation Segment Anything Model (SAM) pour la vision par ordinateur et au-delà. Les auteurs y retracent l'historique des modèles de fondation (modèles de langage, modèles visuels et multimodaux de grande taille), avant de comparer les travaux concurrents et les développements ultérieurs de SAM. L'étude examine le potentiel de SAM dans des applications variées, réparties entre scènes logicielles, scènes du monde réel et scènes complexes, tout en identifiant ses avantages et ses limites selon les domaines d'application. Enfin, un inventaire des projets open-source liés à SAM est fourni en annexe sous forme tabulaire, offrant une ressource pratique pour orienter les recherches futures visant à renforcer la robustesse et la capacité de généralisation de tels modèles de fondation.

Cette revue systématique constitue la première synthèse exhaustive des progrès récents concernant le modèle SAM (Segment Anything Model) dans le domaine de la vision par ordinateur et au-delà. L'article retrace l'évolution historique des modèles de base, en mettant en évidence les contributions de SAM dans la segmentation d'images, sa capacité à généraliser à des tâches non vues et ses applications variées. Les auteurs analysent également les forces et les limites de SAM, tout en explorant ses perspectives futures et ses applications émergentes dans des scènes complexes et réelles.


## Insight


methodology: Cette étude constitue la première revue exhaustive consacrée au modèle de fondation SAM (Segment Anything Model), couvrant son développement, ses travaux concurrents et ses applications en vision par ordinateur et au-delà.


## Synthese


L'article présente une revue systématique du modèle Segment Anything Model (SAM), un modèle de base conçu pour la segmentation d'images. L'objectif est de développer un modèle promptable capable de généraliser à travers diverses distributions de données grâce à un apprentissage préalable sur un ensemble de données large. SAM se distingue par sa capacité à générer des masques d'objets valides à partir de différents types de prompts, y compris des cas ambigus impliquant plusieurs objets. Cette revue systématique constitue la première synthèse exhaustive des progrès récents concernant le modèle SAM (Segment Anything Model) dans le domaine de la vision par ordinateur et au-delà. L'article retrace l'évolution historique des modèles de base, en mettant en évidence les contributions de SAM dans la segmentation d'images, sa capacité à généraliser à des tâches non vues et ses applications variées. Les auteurs analysent également les forces et les limites de SAM, tout en explorant ses perspectives futures et ses applications émergentes dans des scènes complexes et réelles.


## Raw_Introduction


"It is all about how effectively and efficiently we can utilize the Segment Anything Model (SAM) for downstream tasks."

"It is all about how effectively and efficiently we can utilize the Segment Anything Model (SAM) for downstream tasks."


## Raw_Segment_Anything_Model


The Segment Anything Model (SAM) is a computer vision foundation model for semantic segmentation based on ViTs [8,12]. It is comprised of an image encoder that extracts features from image to create embeddings, a prompt encoder that creates embeddings from "sparse" annotations (e.g., points, bounding boxes), and a mask decoder that uses image and prompt embeddings to generate "dense" segmentation masks for the objects of interest in the image. SAM is trained on a large-scale dataset comprising of over 11 million images with over 1 billion segmentation masks. This enables SAM to have exceptional zero-shot and few-shot generalizability for semantic segmentation tasks across various domains, including medical imaging [2, 5, 6, 15, 16].

The Segment Anything Model (SAM) is a computer vision foundation model for semantic segmentation based on ViTs [8,12]. It is comprised of an image encoder that extracts features from image to create embeddings, a prompt encoder that creates embeddings from "sparse" annotations (e.g., points, bounding boxes), and a mask decoder that uses image and prompt embeddings to generate "dense" segmentation masks for the objects of interest in the image. SAM is trained on a large-scale dataset comprising of over 11 million images with over 1 billion segmentation masks. This enables SAM to have exceptional zero-shot and few-shot generalizability for semantic segmentation tasks across various domains, including medical imaging [2, 5, 6, 15, 16].
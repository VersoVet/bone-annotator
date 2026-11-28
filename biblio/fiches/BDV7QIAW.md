# SAMJ: fast image annotation on ImageJ/Fiji via segment anything model.



## Resume


SAMJ: fast image annotation on ImageJ/Fiji via segment anything model.

Accurate image annotation is essential for training artificial intelligence (AI) systems in biomedical image analysis, enabling tasks such as cell detection, tissue quantification, and disease characterization. However, creating pixel-level annotations is a time-consuming and labor-intensive process that requires expert input, limiting the development and adoption of AI methods. Recent advances in foundation models, such as the Segment Anything Model (SAM), enable interactive object segmentation from simple user prompts, but their integration into widely used bioimage analysis platforms remains limited and often requires technical expertise. Here we show that SAMJ, a user-friendly plugin for ImageJ/Fiji, enables fast, interactive, and accurate image annotation on standard computers without requiring programming skills or specialized hardware. SAMJ integrates efficient SAM variants into a familiar graphical interface, allowing users to delineate objects in large scientific images in rea

RepViT-MedSAM: Efficient Segment Anything in the Medical Images

Trans-SAM: Transfer Segment Anything Model to medical image segmentation with Parameter-Efficient Fine-Tuning

An annotation tool for dermoscopic image segmentation

Segment Anything Model (SAM) for Medical Image Segmentation: A Preliminary Review

PDF - $\mathrm{SAM^{Med}}$: A medical image annotation f...

Recently, large vision model, Segment Anything Model (SAM), has revolutionized the computer vision field, especially for image segmentation. SAM presented a new promptable segmentation paradigm that exhibit its remarkable zero-shot generalization ability. An extensive researches have explore the potential and limits of SAM in various downstream tasks. In this study, we presents SAM Med , an enhanced framework for medical image annotation that leverages the capabilities of SAM.SAM Med framework consisted of two submodules, namely SAM assist and SAM auto . The SAM assist demonstrates the generalization ability of SAM to the downstream medical segmentation task using the prompt-learning approach. Results show a significant improvement in segmentation accuracy with only approximately 5 input points. The SAM auto model aims to further accelerate the annotation process by automatically generating input prompts. The proposed SAP-Net model achieves superior segmentation performance with only five annotated slices, achieving comparable segmentation performances with SAM assist . Overall, SAM Med demonstrates promising results in medical image annotation. These findings highlight the potential of leveraging large-scale vision models in medical image annotation tasks.

Reducing Reliance on Expensive Annotations in Medical Image Segmentation Via Diffusion Models and Segment Anything Model

PSAM: Prompt-based Segment Anything Model Adaption for Medical Image Segmentation

A Survey on Segment Anything Model (SAM): Vision Foundation Model Meets Prompt Engineering

$\mathrm{SAM^{Med}}$: A medical image annotation framework based on large vision model

Recently, large vision model, Segment Anything Model (SAM), has revolutionized the computer vision field, especially for image segmentation. SAM presented a new promptable segmentation paradigm that exhibit its remarkable zero-shot generalization ability. An extensive researches have explore the potential and limits of SAM in various downstream tasks. In this study, we presents $\mathrm{SAM^{Med}}$, an enhanced framework for medical image annotation that leverages the capabilities of SAM. $\mathrm{SAM^{Med}}$ framework consisted of two submodules, namely $\mathrm{SAM^{assist}}$ and $\mathrm{SAM^{auto}}$. The $\mathrm{SAM^{assist}}$ demonstrates the generalization ability of SAM to the downstream medical segmentation task using the prompt-learning approach. Results show a significant improvement in segmentation accuracy with only approximately 5 input points. The $\mathrm{SAM^{auto}}$ model aims to accelerate the annotation process by automatically generating input prompts. The proposed

Refsam: Efficiently Adapting Segmenting Anything Model for Referring Video Object Segmentation


## Quote


we present food image annotation tool that leverages a powerful prompt-based segmentation model (SAM) for seamless, user-friendly segmentation and categorisation, with optional weight/volume annotation of food items

De nombreux outils logiciels gratuits (ImageJ, Fiji, 3D Slicer, ITK-Snap) et outils d'annotation (VGG Image Annotator, MakeSense.AI, CVAT) existent pour faciliter le traitement, la segmentation et l'annotation d'images médicales


## Raw_Introduction


We acknowledge the labor-intensive nature of manually segmenting or annotating food items on a plate and, therefore, leverage AI's capabilities. Previous research has developed AI tools for imagebased automatic segmentation, focusing primarily on medical images, as described in [19]. It has also been seen that past works have ventured into semi-automatic food segmentation tools [21], but none, Figure 2: MealSAM vs SAM-variants on FoodSeg103 test set in terms of IoU (>=0.5) as a function of the number of clicks -average of three runs to our best knowledge, have been made publicly accessible. Therefore, this work presents a practical food annotation tool to simplify the food annotation tasks, covering segmentation, classification of food items, and, optionally, volume/weight annotation. To promote effective user interaction, we leverage the capabilities of an opensource prompt-driven segmentation model known as the Segment Anything Model (SAM) [15]. SAM receives image inputs alongside pr

In this paper we will investigate how well we can do segmentation and classification of general images, given that we have some form of semantic annotation of the image. This annotation is given as a free-form description of the image made by a person that has no other information about the image. The goal would be to match entities, in the description, to segments in the image. An example of the typical input is given in figure 1. In this example we have entities such as people, beach and cloud. In order to match such words to segments we need to use methods both from computer vision and natural language processing. To be able to do this we have focused our work on the system part, and used state-of-the-art methods from image segmentation, classification and language parsing.


## Methodologie


L'article présente SAM Med, un outil d'annotation d'images médicales basé sur le modèle Segment-Anything Model (SAM), conçu pour améliorer l'efficacité et l'automatisation de la segmentation d'images. SAM Med se compose de deux modules : SAM assist, qui facilite l'annotation manuelle en utilisant des prompts, et SAM auto, qui génère automatiquement des annotations. L'approche intégrée de SAM Med vise à répondre aux défis spécifiques de la segmentation médicale tout en conservant la flexibilité et la généralisation de SAM.

L'article présente une revue systématique du modèle Segment Anything Model (SAM), un modèle de base conçu pour la segmentation d'images. L'objectif est de développer un modèle promptable capable de généraliser à travers diverses distributions de données grâce à un apprentissage préalable sur un ensemble de données large. SAM se distingue par sa capacité à générer des masques d'objets valides à partir de différents types de prompts, y compris des cas ambigus impliquant plusieurs objets.


## Synthese


L'article présente SAM Med, un outil d'annotation d'images médicales basé sur le modèle Segment-Anything Model (SAM), conçu pour améliorer l'efficacité et l'automatisation de la segmentation d'images. SAM Med se compose de deux modules : SAM assist, qui facilite l'annotation manuelle en utilisant des prompts, et SAM auto, qui génère automatiquement des annotations. L'approche intégrée de SAM Med vise à répondre aux défis spécifiques de la segmentation médicale tout en conservant la flexibilité et la généralisation de SAM.

L'article présente une revue systématique du modèle Segment Anything Model (SAM), un modèle de base conçu pour la segmentation d'images. L'objectif est de développer un modèle promptable capable de généraliser à travers diverses distributions de données grâce à un apprentissage préalable sur un ensemble de données large. SAM se distingue par sa capacité à générer des masques d'objets valides à partir de différents types de prompts, y compris des cas ambigus impliquant plusieurs objets.
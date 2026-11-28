# DGPDT: Detection-Guided and Prompt-Driven Transformers for Automated and Generalizable Cobb Angle Estimation.



## Resume


DGPDT: Detection-Guided and Prompt-Driven Transformers for Automated and Generalizable Cobb Angle Estimation.

Accurate Cobb angle measurement is essential for scoliosis assessment but remains labor-intensive and observer-dependent. We introduce DGPDT (Detection-Guided Prompt-driven Transformer), a unified transformer-based framework that integrates vertebra detection and foundation-model segmentation for generalizable spinal analysis. A Roboflow Detection Transformer (RF-DETR) with a DINOv2 backbone localizes vertebrae, followed by post-processing to ensure anatomical continuity. The resulting bounding boxes serve as automatic prompts for a fine-tuned Segment Anything Model 2.1 (SAM 2.1), which generates high-resolution vertebral masks. Cobb angles are then computed from vertebral masks, enabling estimation of both main and compensatory curves. Evaluations on the in-house (TVGH-SpineXR) and external (SpineWeb-16) datasets demonstrate encouraging performance on both internal and external datasets, achieving mean Dice coefficients of 0.944 and 0.781, respectively, and mean absolute Cobb angle er

Real-time 3D motion estimation from undersampled MRI using multi-resolution neural networks.

To enable real-time adaptive magnetic resonance imaging-guided radiotherapy (MRIgRT) by obtaining time-resolved three-dimensional (3D) deformation vector fields (DVFs) with high spatiotemporal resolution and low latency (

LmPT: Conditional Point Transformer for Anatomical Landmark Detection on 3D Point Clouds

Accurate identification of anatomical landmarks is crucial for various medical applications. Traditional manual landmarking is time-consuming and prone to inter-observer variability, while rule-based methods are often tailored to specific geometries or limited sets of landmarks. In recent years, anatomical surfaces have been effectively represented as point clouds, which are lightweight structures composed of spatial coordinates. Following this strategy and to overcome the limitations of existing landmarking techniques, we propose Landmark Point Transformer (LmPT), a method for automatic anatomical landmark detection on point clouds that can leverage homologous bones from different species for translational research. The LmPT model incorporates a conditioning mechanism that enables adaptability to different input types to conduct cross-species learning. We focus the evaluation of our approach on femoral landmarking using both human and newly annotated dog femurs, demonstrating its gene

Fully Automated Femoral Neck-Shaft Angle Measurement Based on Keypoint Detection

Spatio-Temporal Multi-Task Learning Transformer for Joint Moving Object Detection and Segmentation

Projection-based dynamic tomography.

Segmentation-guided coordinate regression for robust landmark detection on X-rays: application to automated assessment of lower limb alignment_supp1-3394895.pdf

DATR: Domain-adaptive transformer for multi-domain landmark detection

AGMB-Transformer: Anatomy-Guided Multi-Branch Transformer Network for Automated Evaluation of Root Canal Therapy.

Accurate evaluation of the treatment result on X-ray images is a significant and challenging step in root canal therapy since the incorrect interpretation of the therapy results will hamper timely follow-up which is crucial to the patients' treatment outcome. Nowadays, the evaluation is performed in a manual manner, which is time-consuming, subjective, and error-prone. In this article, we aim to automate this process by leveraging the advances in computer vision and artificial intelligence, to provide an objective and accurate method for root canal therapy result assessment. A novel anatomy-guided multi-branch Transformer (AGMB-Transformer) network is proposed, which first extracts a set of anatomy features and then uses them to guide a multi-branch Transformer network for evaluation. Specifically, we design a polynomial curve fitting segmentation strategy with the help of landmark detection to extract the anatomy features. Moreover, a branch fusion module and a multi-branch structure


## Raw_Related_Work


re outlier-robust line fitting methods, e.g., the Hough transform, to reliably detect bone axes in DDH [3]. Rather than explicitly estimating axes in the context of Cobb angle assessment, alternative approaches first localize individual vertebrae and subsequently infer their orientation by sampling from a densely predicted vector field that encodes local tilt directions [38,15].

re outlier-robust line fitting methods, e.g., the Hough transform, to reliably detect bone axes in DDH [3]. Rather than explicitly estimating axes in the context of Cobb angle assessment, alternative approaches first localize individual vertebrae and subsequently infer their orientation by sampling from a densely predicted vector field that encodes local tilt directions [38,15].


## Quote


Shoulder and elbow joint angles were measured with rotary variable inductance transducers... Data acquisition and control software d were used to control stepper motor function.

Propose LmPT, a landmark detection method for 3D point clouds that leverages a transformer architecture with conditioning mechanism to adapt to different input types.; Integrate cross-species learning and introduce a new annotated dataset of dog femoral bones to enable translational research settings.

Our computer-assisted system, W-Transformer, achieves a low SMAPE of 8.26% in Cobb angle detection.

We have proposed DirGeo-DTI for enhancing the angular resolution of DTI from DWI data with a minimal number of gradient directions. By leveraging directional information and geometric learning, DirGeo-DTI effectively improves DTI predictions, as demonstrated by the experimental results on both the HPC and PPMI datasets.


## Raw_Contributions


• a 3D extension of DTV using a more accurate estimation of the directional gradients; and


## Conclusion


Le framework de deep learning proposé, combinant modélisation duale des plateaux vertébraux, HRNet, Swin-Transformer et détection de courbure par SVD, permet une estimation de l'angle de Cobb plus précise et plus interprétable cliniquement que les méthodes existantes Le Vertebral Wedging Index (VWI) constitue une métrique complémentaire à l'angle de Cobb, capturant des déformations structurelles pronostiques que l'angle de Cobb traditionnel ne détecte pas Cette approche soutient la détection précoce de l'AIS, la planification de traitements personnalisés et le suivi de la progression de la maladie

DirGeo-DTI enhances angular resolution of DTI from DWI with a minimal number (6) of gradient directions by leveraging directional information (DGE/b-vec) and geometric learning. Experimental results on HCP and PPMI support improved DTI predictions vs existing enhancement methods, with potential value as a post-processing tool when few diffusion directions are available. Authors caution that further evaluation on real-world clinical data with fewer directions and artifacts is needed before claiming full clinical robustness.


## Raw_Introduction


Our main contributions are summarized: 1)We propose a novel domainadaptive prompt generator using prototype-based memory bank learned from source domain images. This generates domain-weakly-correlated but instancestrongly-correlated prompt, making use of the rich prior knowledge from pretrained large model for generalization. 2)We propose to redesign the adapters in each transformer block by integrating low-level features into intermediate features, followed by a channel attention filter to improve the robustness of image embeddings. 3) Extensive experiments show that our DAPSAM outperforms previous state-of-the-art methods on two different types of SDG medical image segmentation tasks.

Our main contributions are summarized: 1)We propose a novel domainadaptive prompt generator using prototype-based memory bank learned from source domain images. This generates domain-weakly-correlated but instancestrongly-correlated prompt, making use of the rich prior knowledge from pretrained large model for generalization. 2)We propose to redesign the adapters in each transformer block by integrating low-level features into intermediate features, followed by a channel attention filter to improve the robustness of image embeddings. 3) Extensive experiments show that our DAPSAM outperforms previous state-of-the-art methods on two different types of SDG medical image segmentation tasks.


## Raw_Framework'S_Architecture


, where (•) ⊺ denotes the transpose operator. Next, D t is estimated using the reparameterisation trick, given µ Dt and C Dt . The explicit parametric modelling of DVF covariances derived from Bayesian modelling provides direct, voxel-resolved access to DVF uncertainties.


## Insight


methodology: DirGeo-DTI intègre des informations directionnelles et des contraintes géométriques pour améliorer la précision des estimations DTI à partir d’un sous-échantillonnage de six directions de gradient.

efficacy: Le modèle W-Transformer, conçu pour dépasser les limites des méthodes existantes basées sur les landmarks ou la segmentation, atteint un SMAPE global de 8,26% pour l'estimation de l'angle de Cobb à partir de radiographies.
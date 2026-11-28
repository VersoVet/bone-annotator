# Progressive medical image annotation with convolutional neural network-based interactive segmentation method



## Resume


Progressive medical image annotation with convolutional neural network-based interactive segmentation method

An improved algorithm for interactive medical image segmentation based on Intelligent scissors

A survey of recent interactive image segmentation methods

Medical Image Segmentation with Efficient Use of Annotations and Resources

HAL-IA: A Hybrid Active Learning framework using Interactive Annotation for medical image segmentation

Interactive image segmentation

A shortest path approach to interactive medical image segmentation

Volumetric memory network for interactive medical image segmentation

Robust interactive image segmentation via iterative refinement

Suggestive Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

VR-based annotation assistance system for volumetric medical image segmentation

Deep learning medical image segmentation

Visual and structural feature combination in an interactive machine learning system for medical image segmentation

An annotation tool for dermoscopic image segmentation

PyMIC: A deep learning toolkit for annotation-efficient medical image segmentation

Medical image denoising using convolutional neural networks

Active learning with noise modeling for medical image annotation

Large-vocabulary segmentation for medical images with text prompts

Attention, Suggestion and Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Learning normalized inputs for iterative estimation in medical image segmentation


## Raw_B._Segmentation_With_Partially_Annotated_Regions


Since medical images usually suffer from low tissue contrast, fuzzy boundaries, and image artifacts such as noise and intensity bias, an interactive strategy is also valuable for medical image segmentation. Zhang et al. [237] considered interactive medical image segmentation via a point-based interaction, where the physician should click on rough central points of the objects for each testing image. For MR image segmentation, Wang et al. [238] employed scribbles as user interaction to fine-tune coarse segmentation in the context of deep learning. Zhou et al. [239] introduced an interactive editing network trained using simulated user interactions to refine the existing segmentation. Liao et al. [240] proposed to solve the dynamic process of iteratively interactive image segmentation of 3D medical images with multi-agent reinforcement learning, where they treated each voxel as an agent with shared behaviors.


## Raw_Introduction


The purpose of this work is to establish methods that enable expert users to generate high-quality segmentations of medical image data with only a small number of input annotations. The interactive segmentation technique we base our work on trains a classifier on a small number of labeled pixels and predicts labels for all remaining pixels. The user can see intermediate results and the underlying data to perform additional interactions in order to improve the resulting segmentation in an iterative fashion. The question of what would be the optimal next annotation pertains to the domain of active learning, 2 where the premise is that the algorithm can query an oracle (the user in this case) for the correct label of some data point to improve its prediction, but only at great cost, hence the need to keep the number of queries minimal. Semantic segmentation is nontrivial in this context, because the instances are strongly correlated and users will rarely perceive them as separate entities
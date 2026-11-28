# Assisted annotation in Deep LOGISMOS: Simultaneous multi-compartment 3D MRI segmentation of calf muscles.



## Resume


Assisted annotation in Deep LOGISMOS: Simultaneous multi-compartment 3D MRI segmentation of calf muscles.

<h4>Background</h4>Automated segmentation of individual calf muscle compartments in 3D MR images is gaining importance in diagnosing muscle disease, monitoring its progression, and prediction of the disease course. Although deep convolutional neural networks have ushered in a revolution in medical image segmentation, achieving clinically acceptable results is a challenging task and the availability of sufficiently large annotated datasets still limits their applicability.<h4>Purpose</h4>In this paper, we present a novel approach combing deep learning and graph optimization in the paradigm of assisted annotation for solving general segmentation problems in 3D, 4D, and generally n-D with limited annotation cost.<h4>Methods</h4>Deep LOGISMOS combines deep-learning-based pre-segmentation of objects of interest provided by our convolutional neural network, FilterNet+, and our 3D multi-objects LOGISMOS framework (layered optimal graph image segmentation of multiple objects and surfaces) that

Artificial Intelligence System for Automatic Quantitative Analysis and Radiology Reporting of Leg Length Radiographs

MMAN: Multi-Task and Multi-Scale Attention Network for Concurrently Lower Limbs Segmentation and Landmark Detection

Suggestive Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

MRSegmentator: Multi-Modality Segmentation of 40 Classes in MRI and CT

Purpose: To develop and evaluate a deep learning model for multi-organ segmentation of MRI scans.   Materials and Methods: The model was trained on 1,200 manually annotated 3D axial MRI scans from the UK Biobank, 221 in-house MRI scans, and 1228 CT scans from the TotalSegmentator dataset. A human-in-the-loop annotation workflow was employed, leveraging cross-modality transfer learning from an existing CT segmentation model to segment 40 anatomical structures. The annotation process began with a model based on transfer learning between CT and MR, which was iteratively refined based on manual corrections to predicted segmentations. The model's performance was evaluated on MRI examinations obtained from the German National Cohort (NAKO) study (n=900) from the AMOS22 dataset (n=60) and from the TotalSegmentator-MRI test data (n=29). The Dice Similarity Coefficient (DSC) and Hausdorff Distance (HD) were used to assess segmentation quality, stratified by organ and scan type. The model and it

SliceInsightNet: Advanced Hybrid Image Segmentation for Spine Annotation in MRI

Adaptive Annotation Correlation Based Multi-Annotation Learning for Calibrated Medical Image Segmentation

Invited 2 - Annotation-Efficient Deep Learning for Medical Image Segmentation

Learning with Limited Annotations: A Survey on Deep Semi-Supervised Learning for Medical Image Segmentation

Efficient Deep-Learning-Assisted Annotation for Medical Image Segmentation

Image segmentation is a fundamental problem in medical image analysis.
Deep learning (DL) methods have achieved state-of-the-art (SOTA) results
in various medical image segmentation tasks. This success is largely
attributable to the use of large annotated datasets for training.
However, due to anatomical variations and complexity of medical image
data, annotations of large medical image datasets are not only
labor-intensive and time-consuming but also demand specialty-oriented
skills. In this paper, we report a novel segmentation quality assessment
(SQA) framework that combines active learning and assisted annotation to
dramatically reduce annotation effort both in image selection and
annotation querying from human experts. We propose a two-branch network
that integrates a spatial and channel-wise probability attention module
into the segmentation network to perform segmentation and predict
potential segmentation errors simultaneously. By directly assessing the
segmentation quality of

SAM & SAM 2 in 3D Slicer: SegmentWithSAM Extension for Annotating Medical Images


## Raw_Introduction


CT also supports anatomical assessment and fat ratio quantification, particularly when MRI is unavailable (8,11). However, current LPM analysis remains constrained by labor-intensive manual annotation, highlighting the need for automated segmentation. Supervised deep learning can automate segmentation, but it requires training on large datasets with task-specific manual annotations, which are costly and time-consuming to generate (12)(13)(14)(15). Few-shot medical image segmentation (FSMIS) alleviates this burden by learning from only a few labeled examples, yet most approaches remain tied to source-domain training and are generally limited to a single imaging modality. Cross-domain FSMIS (CD-FSMIS) extends this concept by adapting models from one modality (e.g., MRI) to another (e.g., CT), but it still relies on pretraining with a well-annotated source dataset before adaptation to a sparsely labeled target (16).

Several automated algorithms for knee segmentation have been proposed in the literature such as approximate binary k-NN classifiers [4], deformable active shape models [6], local image patch optimization using Markov random fields [10], hierarchical two stage cartilage classifiers optimized by graph cuts [15], and multi-atlas labeling with locally weighted voting [9]. Many of these methods make use of locally (not globally) optimal techniques to solve the segmentation problem. For example, Wang et al. [15] used multi-label graph cuts to optimize the background combining bone regions with true background and the cartilage classifier outputs. LOGISMOS algorithm [16] can simultaneously segment multiple surfaces in different objects taking contextual information between them to make the segmentation robust with guaranteed global optimality.

In order to show the performance of DeepEdit, we present applications for single and multiple label segmentation for annotating the datasets: prostate, prostatic lesion, and abdominal organ segmentation.


## Conclusion


L'annotation assistée par SAM 2 peut réduire substantiellement la charge de travail manuelle associée à l'annotation de grands ensembles de données d'imagerie 3D pour l'entraînement de modèles de segmentation en aval, tout en maintenant la performance de ces modèles L'intégration de SAM 2 dans les outils d'annotation existants (par ex. via le plug-in disponible pour 3D Slicer) présente un potentiel prometteur pour réduire la charge de travail manuelle dans les workflows de segmentation humaine, réduisant les coûts et favorisant la recherche et le développement de dispositifs médicaux
# Automatic segmentation and landmark detection of 3D CBCT images using semi supervised learning for assisting orthognathic surgery planning



## Resume


Automatic segmentation and landmark detection of 3D CBCT images using semi supervised learning for assisting orthognathic surgery planning

A semi-supervised learning approach for automated 3D cephalometric landmark identification using computed tomography.

Identification of 3D cephalometric landmarks that serve as proxy to the shape of human skull is the fundamental step in cephalometric analysis. Since manual landmarking from 3D computed tomography (CT) images is a cumbersome task even for the trained experts, automatic 3D landmark detection system is in a great need. Recently, automatic landmarking of 2D cephalograms using deep learning (DL) has achieved great success, but 3D landmarking for more than 80 landmarks has not yet reached a satisfactory level, because of the factors hindering machine learning such as the high dimensionality of the input data and limited amount of training data due to the ethical restrictions on the use of medical data. This paper presents a semi-supervised DL method for 3D landmarking that takes advantage of anonymized landmark dataset with paired CT data being removed. The proposed method first detects a small number of easy-to-find reference landmarks, then uses them to provide a rough estimation of the a

Anatomical landmark segmentation in orthopantomogram radiographs using deep learning

A deep learning-based multi-view approach to automatic 3D landmarking and deformity assessment of lower limb.

Anatomical Landmark detection in CT-Scan images is widely used in the identification of skeletal disorders. However, the traditional process of manually detecting anatomical landmarks, especially in three dimensions, is both time-consuming and prone to human errors. We propose a novel, deep-learning-based approach to automatic detection of 3D landmarks in CT images of the lower limb. We generate multiple view renderings of the scanned limb and then integrate them, using a pyramid-style convolutional neural network, to build a 3D model of the bone and to determine the spatial coordinates of the landmarks. Those landmarks are then used to calculate key anatomical indicators that would enable the reliable diagnosis of skeletal disorders. To evaluate the performance of the proposed approach we compare its predicted landmark coordinates and resulting anatomical indicators (both 2D and 3D) with those determined by human experts. The average coordinate error (difference between automatically

Evaluation of an artificial intelligence-based algorithm for automated localization of craniofacial landmarks.

Due to advancing digitalisation, it is of interest to develop standardised and reproducible fully automated analysis methods of cranial structures in order to reduce the workload in diagnosis and treatment planning and to generate objectifiable data. The aim of this study was to train and evaluate an algorithm based on deep learning methods for fully automated detection of craniofacial landmarks in cone-beam computed tomography (CBCT) in terms of accuracy, speed, and reproducibility.

Learning with Limited Annotations: A Survey on Deep Semi-Supervised Learning for Medical Image Segmentation

Multi-task deep learning for segmentation and landmark detection in obstetric sonography

Automated localization of mandibular landmarks in the construction of mandibular median sagittal plane.

To use deep learning to segment the mandible and identify three-dimensional (3D) anatomical landmarks from cone-beam computed tomography (CBCT) images, the planes constructed from the mandibular midline landmarks were compared and analyzed to find the best mandibular midsagittal plane (MMSP).

Anatomical landmark segmentation in uterine cervix images using deep learning

Deep learning for 3D cephalometric landmarking with heterogeneous multi-center CBCT dataset.

Cephalometric analysis is critically important and common procedure prior to orthodontic treatment and orthognathic surgery. Recently, deep learning approaches have been proposed for automatic 3D cephalometric analysis based on landmarking from CBCT scans. However, these approaches have relied on uniform datasets from a single center or imaging device but without considering patient ethnicity. In addition, previous works have considered a limited number of clinically relevant cephalometric landmarks and the approaches were computationally infeasible, both impairing integration into clinical workflow. Here our aim is to analyze the clinical applicability of a light-weight deep learning neural network for fast localization of 46 clinically significant cephalometric landmarks with multi-center, multi-ethnic, and multi-device data consisting of 309 CBCT scans from Finnish and Thai patients. The localization performance of our approach resulted in the mean distance of 1.99 ± 1.55 mm for the

Context-guided fully convolutional networks for joint craniomaxillofacial bone segmentation and landmark digitization.

Cone-beam computed tomography (CBCT) scans are commonly used in diagnosing and planning surgical or orthodontic treatment to correct craniomaxillofacial (CMF) deformities. Based on CBCT images, it is clinically essential to generate an accurate 3D model of CMF structures (e.g., midface, and mandible) and digitize anatomical landmarks. This process often involves two tasks, i.e., bone segmentation and anatomical landmark digitization. Because landmarks usually lie on the boundaries of segmented bone regions, the tasks of bone segmentation and landmark digitization could be highly associated. Also, the spatial context information (e.g., displacements from voxels to landmarks) in CBCT images is intuitively important for accurately indicating the spatial association between voxels and landmarks. However, most of the existing studies simply treat bone segmentation and landmark digitization as two standalone tasks without considering their inherent relationship, and rarely take advantage of


## Quote


The purpose of this study was to automatically determine the mandibular midsagittal plane by segmenting it from CBCT images and accurately identifying its 3D landmarks using a deep learning algorithm (Fig. 1), thus providing a simple and accurate method for the clinical judgment of mandibular symmetry.


## Raw_Introduction


Unlike conventional 2D imaging, 3D imaging via CT scans overcomes the issue of image superimposition and offers a broad range of anatomical landmarks. Automated 2D craniometric landmark localization methods have achieved high accuracy, but training 3D landmark detection models faces greater challenges. Learning-based methods improve the detection accuracy by increasing the scale of model parameters and computational complexity. However, these methods also require substantial training data to ensure effective generalization and performance. This requirement is challenging to meet due to the scarcity of large public databases and the arduous, unreliable process of manual annotation [11]. A systematic review examining studies on automated landmark detection in 3D CT imaging [12] found significant methodological heterogeneity across research, with notable risks of bias in data selection and reference standards. Reported mean errors ranging from 1.0 to 5.8 mm may critically compromise the p

Unlike conventional 2D imaging, 3D imaging via CT scans overcomes the issue of image superimposition and offers a broad range of anatomical landmarks. Automated 2D craniometric landmark localization methods have achieved high accuracy, but training 3D landmark detection models faces greater challenges. Learning-based methods improve the detection accuracy by increasing the scale of model parameters and computational complexity. However, these methods also require substantial training data to ensure effective generalization and performance. This requirement is challenging to meet due to the scarcity of large public databases and the arduous, unreliable process of manual annotation [11]. A systematic review examining studies on automated landmark detection in 3D CT imaging [12] found significant methodological heterogeneity across research, with notable risks of bias in data selection and reference standards. Reported mean errors ranging from 1.0 to 5.8 mm may critically compromise the p
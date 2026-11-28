# Anatomical Landmark Localization for Knee X-ray Images via Heatmap Regression Refined with Graph Convolutional Network



## Resume


Anatomical Landmark Localization for Knee X-ray Images via Heatmap Regression Refined with Graph Convolutional Network

Multi-Scale Heatmap Regression with Structural Prior and Graph-Aware Refinement for Robust Cephalometric Landmark Localization

Optimization and Benchmarking of Image Segmentation for Improved Landmark Detection in Lower Limb X-Rays and Accurate Coronal Plane Alignment of the Knee Classification

Subpixel Heatmap Regression for Facial Landmark Localization

Bone anatomical landmark localization with cascaded spatial configuration network

<jats:title>Abstract</jats:title>
                  Accurate localization of bone anatomical landmarks in medical images is of great significance for decision-making in surgical plans and orthopedic surgery visual navigation systems development. However, due to the high dimensionality and large size of medical images, current automatic anatomical landmarks detection methods still have issues in terms of accuracy, robustness, and efficiency. To improve the accuracy of bone anatomical landmark detection in medical images, a new network model with a two-step strategy (coarse localizing and fine localizing) was proposed in this study. By combining fully convolutional neural networks and the heatmap regression model, a cascaded spatial configuration network was designed to combine the global and local features of 3D image features and localize anatomical landmarks stepwise. The model was evaluated with a collected knee CT image dataset and a published spine CT image dataset. The results wer

A Light-Weighted Network for Facial Landmark Detection via Combined Heatmap and Coordinate Regression

Enhanced Cephalometric Landmark Detection Using Multi-scale Feature Learning and Heatmap Regression

Heatmap-Based Active Shape Model for Landmark Detection in Lumbar X-ray Images.

Medical staff inspect lumbar X-ray images to diagnose lumbar spine diseases, and the analysis process is currently automated using deep-learning techniques. The detection of landmarks is necessary in the automatic process of localizing the position and identifying the morphological features of the vertebrae. However, detection errors may occur owing to the noise and ambiguity of images, as well as individual variations in the shape of the lumbar vertebrae. This study proposes a method to improve the robustness of landmark detection results. This method assumes that landmarks are detected by a convolutional neural network-based two-step model consisting of Pose-Net and M-Net. The model generates a heatmap response to indicate the probable landmark positions. The proposed method then corrects the landmark positions using the heatmap response and active shape model, which employs statistical information on the landmark distribution. Experiments were conducted using 3600 lumbar X-ray image

Optimization and benchmarking of image segmentation for improved landmark detection in lower limb X-rays and accurate coronal plane alignment of the knee classification_supp1-3572342.pdf

Integrating spatial configuration into heatmap regression based CNNs for landmark localization

Segmentation-Guided Coordinate Regression for Robust Landmark Detection on X-Rays: Application to Automated Assessment of Lower Limb Alignment

Segmentation-guided coordinate regression for robust landmark detection on X-rays: application to automated assessment of lower limb alignment_supp1-3394895.pdf

Automatic assessment of lower limb deformities using high-resolution X-ray images.

<h4>Background</h4>Planning an osteotomy or arthroplasty surgery on a lower limb requires prior classification/identification of its deformities. The detection of skeletal landmarks and the calculation of angles required to identify the deformities are traditionally done manually, with measurement accuracy relying considerably on the experience of the individual doing the measurements. We propose a novel, image pyramid-based approach to skeletal landmark detection.<h4>Methods</h4>The proposed approach uses a Convolutional Neural Network (CNN) that receives the raw X-ray image as input and produces the coordinates of the landmarks. The landmark estimations are modified iteratively via the error feedback method to come closer to the target. Our clinically produced full-leg X-Rays dataset is made publically available and used to train and test the network. Angular quantities are calculated based on detected landmarks. Angles are then classified as lower than normal, normal or higher than

Vision Multi-Hop Integration Graph Convolutional Network for X-Ray Landmark Detection

Feature Aggregation and Refinement Network for 2D Anatomical Landmark Detection

Segmentation of Bone Structure in X-ray Images using Convolutional Neural Network

Automated anatomical landmark detection ondistal femur surface using convolutional neural network


## Raw_Methods


Regression-based approaches [7]- [13] directly predict landmark coordinates. These methods are simple and computationally efficient, but often lack precision, especially in complex poses. Heatmap-based methods overcome this by generating heatmaps where the intensity represents the likelihood of a landmark's location, achieving better spatial accuracy. Numerous studies have leveraged Convolutional Neural Networks (CNNs) for this purpose [14]- [25]. Among these, U-Net [24] and its extensions are widely used in localization tasks of medical images. The architecture utilizes skip connections to copy the feature maps from each stage of the encoder and directly pass them to the decoder's corresponding stage. HRNet [25] maintains high-resolution representations throughout the whole process, allowing for accurate localization with multi-resolution features. Recently, Transformerbased heatmap models [26]- [29] have been introduced, leveraging self-attention to model long-range dependencies. ViT


## Raw_Introduction


s are potentially clinically valuable for reducing the cost and improving the efficiency of the knee OA treatment pathway. Knee anatomical landmark positions (Fig. 1a and1b) are often used for automatically generating KA measurements [17,18]. Recently, machine learning and deep learning have been widely used for localizing knee anatomical landmarks in radiographs. One of the state-of-the-art methods of knee landmark localization is based on a combination of random forest regression voting (RFRV) with constrained local model (CLM) fitting [6,7]. State-of-the-art deep learning-based methods include the study by Tiulpin et al. [8], which used hourglass networks [10] to regress the knee landmark positions from AP knee radiographs. Several other methods used U-Nets [14] to localize pelvis and hand landmarks [15,16]. Our method is based on the hourglass network architecture in [8] and combines the network with an attention gate (AG) structure [9] to better focus on target joint shapes in kne

Xue et al. [13] proposed an automated learning-based model that can be used to locate anatomical landmarks on the knee joint using three-dimensional MR image. In training, a Difference of Gaussian (DoG) detector was used for landmark detection, followed by a Scale Invariant Feature Transform (SIFT) descriptor for landmark characterizing and finally a multi-classifier boosting system was deployed for high localization accuracy. This model, based on measuring the distance between manual landmarks and detected landmarks, achieved landmark detection with an accuracy of 70%.


## Raw_Point_Candidates_Prediction


Landmark Detection As described in Sec. 2.2, we adopt a heatmap regression approach [4] for landmark detection, aiming to localize the start and end points of a bone axis. For each landmark k = [h k , w k ] ⊤ , we generate a ground truth heatmap H k ∈ R H×W by sampling from a Gaussian distribution:

Landmark Detection As described in Sec. 2.2, we adopt a heatmap regression approach [4] for landmark detection, aiming to localize the start and end points of a bone axis. For each landmark k = [h k , w k ] ⊤ , we generate a ground truth heatmap H k ∈ R H×W by sampling from a Gaussian distribution:


## Raw_Automatic_Cephalometric_Landmark_Localization


Automatic cephalometric landmark localization was performed using a Vision Transformer (ViT)-based heatmap regression model [5]. Given an input image I ∈ R H×W ×3 , the network f θ produced a set of output landmark heatmaps, denoted by Ĥ:


## Raw_Related_Work


Landmark-based Approaches To implement landmark regression, several approaches for DDH [20,6] and Cobb angle estimation [5] adopt heatmap regression [4]. For Cobb angle estimation, landmark-based methods have been further extended to improve robustness. This includes techniques for radiograph denoising [37], modelling interdependencies between vertebrae [36], and fusing angle predictions from anteroposterior and lateral radiographs in a learningbased manner [34]. In contrast to heatmap-based approaches, some methods directly regress landmark coordinates and have shown promising performance for Cobb angle estimation [21] as well as for the critical shoulder angle [24]. Other works enhance landmark detection by incorporating additional representations such as segmentation maps [10,13], or by integrating classification tasks [35].

Landmark-based Approaches To implement landmark regression, several approaches for DDH [20,6] and Cobb angle estimation [5] adopt heatmap regression [4]. For Cobb angle estimation, landmark-based methods have been further extended to improve robustness. This includes techniques for radiograph denoising [37], modelling interdependencies between vertebrae [36], and fusing angle predictions from anteroposterior and lateral radiographs in a learningbased manner [34]. In contrast to heatmap-based approaches, some methods directly regress landmark coordinates and have shown promising performance for Cobb angle estimation [21] as well as for the critical shoulder angle [24]. Other works enhance landmark detection by incorporating additional representations such as segmentation maps [10,13], or by integrating classification tasks [35].

In the literature, multiple approaches have been used to localize ROIs within radiographs: manual [12,26], semi-automatic [8] and in a fully automatic manner [1,19,22]. To the best of our knowledge, only the studies by Anthony et al. [1] and Shamir et al. [22] focused on knee joint area localization. While the problem of knee joint area localization can be implicitly solved by annotating the anatomical bone landmarks using deformable models [21,15], it would be unfeasible to perform large-scale studies since the use of these algorithms is computationally costly. Currently, despite the presence of multiple approaches, no studies have reported so far their applicability among different datasets. This cross-dataset validation is crucial for the development of clinically applicable solutions.
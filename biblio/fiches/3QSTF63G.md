# Bone suppression on pediatric chest radiographs via deep learning cascade



## Resume


Bone suppression on pediatric chest radiographs via deep learning cascade

When does Bone Suppression and Lung Field Segmentation Improve Chest X-Ray Disease Classification?

Chest radiography is the most common clinical examination type. To improve the quality of patient care and to reduce workload, methods for automatic pathology classification have been developed. In this contribution we investigate the usefulness of two advanced image pre-processing techniques, initially developed for image reading by radiologists, for the performance of Deep Learning methods. First, we use bone suppression, an algorithm to artificially remove the rib cage. Secondly, we employ an automatic lung field detection to crop the image to the lung area. Furthermore, we consider the combination of both in the context of an ensemble approach. In a five-times re-sampling scheme, we use Receiver Operating Characteristic (ROC) statistics to evaluate the effect of the pre-processing approaches. Using a Convolutional Neural Network (CNN), optimized for X-ray analysis, we achieve a good performance with respect to all pathologies on average. Superior results are obtained for selected p

Super-resolution deep learning reconstruction achieves low-dose high-resolution imaging in pediatric cardiac computed tomography

Deep Learning with Lung Segmentation and Bone Shadow Exclusion Techniques for Chest X-Ray Analysis of Lung Cancer

The recent progress of computing, machine learning, and especially deep learning, for image recognition brings a meaningful effect for automatic detection of various diseases from chest X-ray images (CXRs). Here efficiency of lung segmentation and bone shadow exclusion techniques is demonstrated for analysis of 2D CXRs by deep learning approach to help radiologists identify suspicious lesions and nodules in lung cancer patients. Training and validation was performed on the original JSRT dataset (dataset #01), BSE-JSRT dataset, i.e. the same JSRT dataset, but without clavicle and rib shadows (dataset #02), original JSRT dataset after segmentation (dataset #03), and BSE-JSRT dataset after segmentation (dataset #04). The results demonstrate the high efficiency and usefulness of the considered pre-processing techniques in the simplified configuration even. The pre-processed dataset without bones (dataset #02) demonstrates the much better accuracy and loss results in comparison to the other

Deep Learning for the Radiographic Detection of Periodontal Bone Loss

Novel bone suppression method improving lung nodule detection

GAN-based bone suppression using a combined loss function.

<h4>Introduction</h4>Accurate analysis of chest radiographs (X-rays) is essential for diagnosing diseases such as pneumonia and lung cancer, yet bone structures often obscure critical soft tissues and lesions. From an artificial intelligence perspective, bone suppression can be formulated using different modeling paradigms that reflect distinct assumptions about the task.<h4>Methods</h4>In this study, the problem is addressed as a comparative methodological investigation, and three conceptually different approaches are systematically evaluated within a unified experimental framework: denoising-based regression using autoencoders, structured image-to-image transformation using U-Net architectures, and distribution-based generative modeling using adversarial learning. In addition, the impact of different loss configurations and training regimes on reconstruction quality is examined. An enhanced generative adversarial network (GAN) with improved generator and discriminator components and

Bone Suppression on Chest Radiographs With Adversarial Learning

Dual-energy (DE) chest radiography provides the capability of selectively imaging two clinically relevant materials, namely soft tissues, and osseous structures, to better characterize a wide variety of thoracic pathology and potentially improve diagnosis in posteroanterior (PA) chest radiographs. However, DE imaging requires specialized hardware and a higher radiation dose than conventional radiography, and motion artifacts sometimes happen due to involuntary patient motion. In this work, we learn the mapping between conventional radiographs and bone suppressed radiographs. Specifically, we propose to utilize two variations of generative adversarial networks (GANs) for image-to-image translation between conventional and bone suppressed radiographs obtained by DE imaging technique. We compare the effectiveness of training with patient-wisely paired and unpaired radiographs. Experiments show both training strategies yield "radio-realistic'' radiographs with suppressed bony structures an

Deep learning-based metal artifact reduction in CT for head and neck radiotherapy

Bone Fracture Detection Based on Deep Learning Techniques

Bone Fracture Classification Using Skeletal Radiographs and Deep Learning

Lossless medical image compression and noise removal using deep learning models

Deep learning medical image segmentation

Using Teaching Learning-Based Optimization with Convolutional Neural Network to Detect Pneumonia Based On Chest X-Ray Images

Research on low-dose CT image enhancement algorithm based on deep learning

Lower Leg Bone Fracture Detection Using Deep Learning

Performance and Usability of Code-Free Deep Learning for Chest Radiograph Classification, Object Detection, and Segmentation

Deep-Learning Based Super-Resolution for Low-Dose CT

Lightweight Deep Learning for Sports-Related Bone Injuries Detection

Automated Segmentation of Vertebrae on Lateral Chest Radiography Using Deep Learning

The purpose of this study is to develop an automated algorithm for thoracic vertebral segmentation on chest radiography using deep learning. 124 de-identified lateral chest radiographs on unique patients were obtained. Segmentations of visible vertebrae were manually performed by a medical student and verified by a board-certified radiologist. 74 images were used for training, 10 for validation, and 40 were held out for testing. A U-Net deep convolutional neural network was employed for segmentation, using the sum of dice coefficient and binary cross-entropy as the loss function. On the test set, the algorithm demonstrated an average dice coefficient value of 90.5 and an average intersection-over-union (IoU) of 81.75. Deep learning demonstrates promise in the segmentation of vertebrae on lateral chest radiography.

Bone Structures Extraction and Enhancement in Chest Radiographs via CNN Trained on Synthetic Data

In this paper, we present a deep learning-based image processing technique for extraction of bone structures in chest radiographs using a U-Net FCNN. The U-Net was trained to accomplish the task in a fully supervised setting. To create the training image pairs, we employed simulated X-Ray or Digitally Reconstructed Radiographs (DRR), derived from 664 CT scans belonging to the LIDC-IDRI dataset. Using HU based segmentation of bone structures in the CT domain, a synthetic 2D "Bone x-ray" DRR is produced and used for training the network. For the reconstruction loss, we utilize two loss functions- L1 Loss and perceptual loss. Once the bone structures are extracted, the original image can be enhanced by fusing the original input x-ray and the synthesized "Bone X-ray". We show that our enhancement technique is applicable to real x-ray data, and display our results on the NIH Chest X-Ray-14 dataset.

Breast cancer detection in pathological imaging using deep learning methods

Enhanced Pneumonia Detection Through Transfer Learning on Chest Radiograph Images

Application of deep learning ultrasound imaging in monitoring bone healing after fracture surgery


## Raw_Introduction


then, use vertical intensity profiles to refine the final bone shadows. 6 As deep learning is further developed for chest radiograph analysis, [7][8][9][10] the deep learning based bone suppression [11][12][13] also gradually gains more popularity since its greater power and flexibility to represent characteristics of different structures in the chest X-rays. One of the earlier deep learning approaches 6 from single energy chest X-ray. Then the bone image is subtracted from the single energy chest X-ray to obtain the virtual soft-tissue image.

According to the Centers for Disease Control and Prevention, 50,000 people die from pneumonia in the United States every year * . Previous studies [1][2][3][4] suggested that dual-energy chest radiographs (chest X-ray or CXR) can improve diagnostic accuracy for finding abnormalities, especially focal pneumonia over standard chest radiography. Dual-energy (DE) chest X-rays separate images of bones and soft tissues by making use of the differential reduction of low-energy X-ray photons by calcium. However, the acquisition of dual-energy chest X-rays increases the radiation dose to the patients and requires special, expensive equipment. As a result, researchers have been exploring methods to obtain bone suppressed chest X-rays from standard chest X-rays, and substantial progress has been made. 5 The bone suppression techniques could generally be categorized into deep learning and non-deep learning approaches. Non-deep learning approaches usually first locate the lung and ribs border and,

One of the motivations for extraction of the rib bones is to allow their suppression [2]. This allows obtaining softtissue-like images for better soft lung structure analysis. By using Dual Energy acquisition it is possible to achieve comparable results, but since it requires a dedicated scanner it is not commonly performed. In 2006 Suzuki et al. [3] introduced a method for suppression of ribs in chest radiographs by means of Massive Training Artificial Neural Networks (MTANN). Their work relied on Dual energy X-ray in the creation of training images. They named the resulting images bone-image-like and by subtracting them they were able to produce soft-tissue-image-like images where ribs and clavicles were substantially suppressed. The bone images created in the process were limited to clavicles and ribs, and were relatively noisy compared to the dual-energy bone image.


## Raw_Table_3


Overview of papers using deep learning techniques for chest x-ray image analysis.


## Raw_Literature_Review


Deep learning has rapidly advanced recent research on improving chest X-ray (CXR) images, outperforming traditional methods that frequently oversmooth important anatomical details. The limitations of conventional methods such as adaptive contrast enhancement, median or bilateral filtering, and histogram equalization in handling low-dose noise and various illness patterns reduce the visibility of tiny features [11]. Deep learning methods like transformer-based architectures, Generative Adversarial Networks (GANs), and Convolutional Neural Networks (CNNs) enable the modeling of complex mappings between high-quality and degraded images using large datasets, enabling better noise reduction, super-resolution, and contrast enhancement [12]. A major strategy to lessen clavicle and rib blockage and enhance soft-tissue visibility has been bone suppression. GL-LCM and other diffusion-based models improve suppression while maintaining structural detail, but they are challenging to use in clinical


## Raw_Conclusion


We proposed to use generative adversarial networks to learn to suppress bone structures on chest radiographs. Experimental evaluations on two different NIH chest X-ray datasets validate the effectiveness of the framework on suppressing bones. The framework trained with unpaired posteroanterior radiographs generalized better to unseen anteroposterior radiographs, showing great potential to facilitate image interpretation in clinical scenarios where both PA and AP radiographs exist. As proof of concept, we focused our evaluations on bone suppression. But this framework can be readily extended to a wider range of applications such as bone fracture or lesion detection on bone images generated using the adversarial learning method.
# Automatic annotation of hip anatomy in fluoroscopy for robust and efficient 2D/3D registration.



## Resume


Automatic annotation of hip anatomy in fluoroscopy for robust and efficient 2D/3D registration.

Fluoroscopy is the standard imaging modality used to guide hip surgery and is therefore a natural sensor for computer-assisted navigation. In order to efficiently solve the complex registration problems presented during navigation, human-assisted annotations of the intraoperative image are typically required. This manual initialization interferes with the surgical workflow and diminishes any advantages gained from navigation. In this paper, we propose a method for fully automatic registration using anatomical annotations produced by a neural network.

Patch-Based Image Similarity for Intraoperative 2D/3D Pelvis Registration During Periacetabular Osteotomy

Periacetabular osteotomy is a challenging surgical procedure for treating developmental hip dysplasia, providing greater coverage of the femoral head via relocation of a patient's acetabulum. Since fluoroscopic imaging is frequently used in the surgical workflow, computer-assisted X-Ray navigation of osteotomes and the relocated acetabular fragment should be feasible. We use intensity-based 2D/3D registration to estimate the pelvis pose with respect to fluoroscopic images, recover relative poses of multiple views, and triangulate landmarks which may be used for navigation. Existing similarity metrics are unable to consistently account for the inherent mismatch between the preoperative intact pelvis, and the intraoperative reality of a fractured pelvis. To mitigate the effect of this mismatch, we continuously estimate the relevance of each pixel to solving the registration and use these values as weightings in a patch-based similarity metric. Limiting computation to randomly selected su

Fast 2D-3D marker-based registration of CT and X-ray fluoroscopy images for image-guided surgery

Machine learning for automated and real-time two-dimensional to three-dimensional registration of the spine using a single radiograph.

The goal of this work was to methodically evaluate, optimize, and validate a self-supervised machine learning algorithm capable of real-time automatic registration and fluoroscopic localization of the spine using a single radiograph or fluoroscopic frame.

Automatic hip fracture detection using deep learning

Automated measurement of diagnostic angles for hip dysplasia

Deep Learning and Computer Vision Techniques for Automated Total Hip Arthroplasty Planning on 2-D Radiographs

End-to-end 2D/3D registration from pre-operative MRI to intra-operative fluoroscopy for orthopedic procedures.

Soft tissue pathologies and bone defects are not easily visible in intra-operative fluoroscopic images; therefore, we develop an end-to-end MRI-to-fluoroscopic image registration framework, aiming to enhance intra-operative visualization for surgeons during orthopedic procedures.

Using 2D U-Net convolutional neural networks for automatic acetabular and proximal femur segmentation of hip MRI images and morphological quantification: a preliminary study in DDH


## Insight


efficacy: La méthode de registration 2D/3D est efficace pour mesurer la cinématique du genou intact.
Les auteurs ont démontré que la registration 2D/3D, combinant fluoroscopie mobile et analyse gait, permet une estimation précise de la cinématique du genou lors d’une marche normale. Les résultats expérimentaux et numériques montrent une concordance élevée, avec des écarts minimaux dans les angles de flexion-extension, de rotation interne/externe et de rotation médio-latérale. Cette précision méthodologique est essentielle pour l’étude des pathologies comme l’arthrose ou les lésions ligamentaires. Ainsi, cette approche offre une alternative fiable à la méthode de référence, tout en réduisant les biais liés aux méthodes purement optiques.


## Raw_Imaging_Techniques_For_Gait_Assessment


Various researchers investigated the use of DF for clinical applications. In-vivo dual fluoroscopy was used to quantify the hip joint kinematics of patients with Femoroactabular impingement syndrome (FAIS) relative to asymptomatic, morphologically normal control participants during standing, level walking, incline walking and an unweighted functional activity. The kinematic position of the hip joint was obtained by registering projections of 3D computed Tomography models with DF images (58). Knee kinematic profiles were also obtained using 3D video-fluoroscopy and compared to actual and nominal flexion-extension, internal-external rotations, and antero-posterior translations profiles with optical mocap during stair climbing (59). Joint function for total talonavicular replacement after a complex articular fracture was evaluated using a full body gait analysis and 3D joint kinematics based on single-plane fluoroscopy (60). The 3D video fluoroscopic analysis was performed to assess joint


## Conclusion


La méthode proposée permet une registration 2D-3D non rigide en temps réel à partir d'une seule image fluoroscopique. La méthode est robuste aux variations de pose et peut être appliquée à des scénarios cliniques réels tels que la chirurgie pulmonaire. La précision moyenne obtenue est de 4.45 mm, ce qui est suffisant pour la navigation 3D en temps réel.

we showed the clinical applicability of our method for femoral tracking using a biplane fluoroscopy and based on SSM, thus reducing costs and lowering the patient's radiation dose Our approach shows the applicability of a semiautomatic algorithm for 2D/3D registration using SSM our method has been applied to pathological patients resulting in accuracy comparable to the current state of the art we managed to achieve limited decrease in performance with a lower angle (up to 10 °) between the fluoroscopic projections


## Quote


The 2D/3D registration method successfully captured knee kinematics with high accuracy, showing a strong correlation between experimental and numerical results (R² > 0.95).

The results are consistent with previous literature on healthy knee kinematics, validating the accuracy of the 2D/3D registration method.

This is the first description of software being used to annotate video frames for endoscopy, removing the need to have each frame labelled manually, and it showed a dramatic improvement in efficiency and task completion.

The goal of this study is to develop a highly accurate and robust algorithm for automatic annotation of medical radiographs based on the image data, correcting potential errors or missing tags in the DICOM header. Such an algorithm would improve the efficiency and effectiveness of image management, and expedite workflow in hospitals.


## Methodologie


L'article présente une méthode rigoureuse de registration 2D–3D appliquée à un système d'imagerie biplan haute vitesse, validée à la fois par des expériences simulées utilisant des modèles osseux imprimés en 3D et des données in vivo issues d'un participant sain. Les résultats montrent une précision submillimétrique lors de la marche, avec des améliorations notables grâce à la transformation non rigide. Les auteurs soulignent toutefois les limites des modèles imprimés et proposent l'utilisation de genoux cadavériques pour une validation plus réaliste. Des perspectives incluent l'extension à d'autres mouvements, charges et articulations, ainsi que l'exploration de méthodes d'apprentissage automatique pour une registration en temps réel.

L'article présente une méthode rigoureuse de registration 2D–3D appliquée à un système d'imagerie biplan haute vitesse, validée à la fois par des expériences simulées utilisant des modèles osseux imprimés en 3D et des données in vivo issues d'un participant sain. Les résultats montrent une précision submillimétrique lors de la marche, avec des améliorations notables grâce à la transformation non rigide. Les auteurs soulignent toutefois les limites des modèles imprimés et proposent l'utilisation de genoux cadavériques pour une validation plus réaliste. Des perspectives incluent l'extension à d'autres mouvements, charges et articulations, ainsi que l'exploration de méthodes d'apprentissage automatique pour une registration en temps réel.

Cet article présente une méthode innovante de registration déformable 2D-3D en temps réel, utilisant un réseau de neurones convolutifs (CNN) entraîné à partir d’un seul cliché fluoroscopique. L’approche vise à corriger à la fois les variations de pose et les déformations non rigides, tout en évitant l’utilisation de séries temporelles de CT préopératoires ou de multiples images fluoroscopiques. Elle est validée sur des données cliniques réalistes issues de CT 4D pulmonaires, avec une précision moyenne de 2,26 mm et une fréquence de 20 Hz.


## Synthese


L'article présente une méthode rigoureuse de registration 2D–3D appliquée à un système d'imagerie biplan haute vitesse, validée à la fois par des expériences simulées utilisant des modèles osseux imprimés en 3D et des données in vivo issues d'un participant sain. Les résultats montrent une précision submillimétrique lors de la marche, avec des améliorations notables grâce à la transformation non rigide. Les auteurs soulignent toutefois les limites des modèles imprimés et proposent l'utilisation de genoux cadavériques pour une validation plus réaliste. Des perspectives incluent l'extension à d'autres mouvements, charges et articulations, ainsi que l'exploration de méthodes d'apprentissage automatique pour une registration en temps réel.

L'article présente une méthode rigoureuse de registration 2D–3D appliquée à un système d'imagerie biplan haute vitesse, validée à la fois par des expériences simulées utilisant des modèles osseux imprimés en 3D et des données in vivo issues d'un participant sain. Les résultats montrent une précision submillimétrique lors de la marche, avec des améliorations notables grâce à la transformation non rigide. Les auteurs soulignent toutefois les limites des modèles imprimés et proposent l'utilisation de genoux cadavériques pour une validation plus réaliste. Des perspectives incluent l'extension à d'autres mouvements, charges et articulations, ainsi que l'exploration de méthodes d'apprentissage automatique pour une registration en temps réel.

Cet article présente une méthode innovante de registration déformable 2D-3D en temps réel, utilisant un réseau de neurones convolutifs (CNN) entraîné à partir d’un seul cliché fluoroscopique. L’approche vise à corriger à la fois les variations de pose et les déformations non rigides, tout en évitant l’utilisation de séries temporelles de CT préopératoires ou de multiples images fluoroscopiques. Elle est validée sur des données cliniques réalistes issues de CT 4D pulmonaires, avec une précision moyenne de 2,26 mm et une fréquence de 20 Hz.

L'article présente une méthode rigoureuse de registration 2D–3D appliquée à un système d'imagerie biplan haute vitesse, validée à la fois par des expériences simulées utilisant des modèles osseux imprimés en 3D et des données in vivo issues d'un participant sain. Les résultats montrent une précision submillimétrique lors de la marche, avec des améliorations notables grâce à la transformation non rigide. Les auteurs soulignent toutefois les limites des modèles imprimés et proposent l'utilisation de genoux cadavériques pour une validation plus réaliste. Des perspectives incluent l'extension à d'autres mouvements, charges et articulations, ainsi que l'exploration de méthodes d'apprentissage automatique pour une registration en temps réel. Les résultats montrent que l'application d'une transformation non rigide permet une amélioration significative de la précision de la reconstruction 3D des os, comparée à une transformation rigide. Les erreurs de reconstruction sont réduites de 27 % pour le tibia et de 32 % pour le fémur. Ces améliorations sont supérieures à celles obtenues dans une étude antérieure, démontrant l'efficacité accrue de la méthode proposée. Les facteurs d'échelle estimés, légèrement inférieurs à ceux obtenus avec un modèle 3D imprimé, suggèrent une influence possible des propriétés matérielles des modèles osseux. Cette étude propose une méthode rigoureuse de registration 2D-3D en un seul pas, applicable aux systèmes d'imagerie bi-planar haute vitesse (HSBV), et évalue sa précision sur des modèles osseux dérivés de l’imagerie par résonance magnétique (IRM). Elle compare les performances de cette méthode avec les approches existantes, en mettant en évidence des améliorations significatives en termes d’efficacité et de précision, tant pour le registration basé sur des marqueurs que pour celui basé sur des modèles. Les résultats obtenus sur des données simulées et in vivo montrent une réduction notable de l’erreur de reconstruction 3D des os.

L'article présente une méthode rigoureuse de registration 2D–3D appliquée à un système d'imagerie biplan haute vitesse, validée à la fois par des expériences simulées utilisant des modèles osseux imprimés en 3D et des données in vivo issues d'un participant sain. Les résultats montrent une précision submillimétrique lors de la marche, avec des améliorations notables grâce à la transformation non rigide. Les auteurs soulignent toutefois les limites des modèles imprimés et proposent l'utilisation de genoux cadavériques pour une validation plus réaliste. Des perspectives incluent l'extension à d'autres mouvements, charges et articulations, ainsi que l'exploration de méthodes d'apprentissage automatique pour une registration en temps réel. Les résultats montrent que l'application d'une transformation non rigide permet une amélioration significative de la précision de la reconstruction 3D des os, comparée à une transformation rigide. Les erreurs de reconstruction sont réduites de 27 % pour le tibia et de 32 % pour le fémur. Ces améliorations sont supérieures à celles obtenues dans une étude antérieure, démontrant l'efficacité accrue de la méthode proposée. Les facteurs d'échelle estimés, légèrement inférieurs à ceux obtenus avec un modèle 3D imprimé, suggèrent une influence possible des propriétés matérielles des modèles osseux. Cette étude propose une méthode rigoureuse de registration 2D-3D en un seul pas, applicable aux systèmes d'imagerie bi-planar haute vitesse (HSBV), et évalue sa précision sur des modèles osseux dérivés de l’imagerie par résonance magnétique (IRM). Elle compare les performances de cette méthode avec les approches existantes, en mettant en évidence des améliorations significatives en termes d’efficacité et de précision, tant pour le registration basé sur des marqueurs que pour celui basé sur des modèles. Les résultats obtenus sur des données simulées et in vivo montrent une réduction notable de l’erreur de reconstruction 3D des os.


## Raw_Limitations


For future work, integrating 2D-to-3D Point-and-Perspective (PnP) registration technique (Yu, 2024) could provide initial automated predictions that serve as starting points for the object pose annotation. Using PnP would allow annotators to have an alternative route to pose annotation that leverages from indicating, via clicking, the matching 3D points on the object and their corresponding 2D point on the scene image. By offering this additional functionality in the manual registration process, we can further reduce cognitive workload while maintaining user agency and control. Moreover, instead of annotating poses in individual images, the system can evolve toward a hybrid workflow to assist video pose annotation where initial human input is propagated automatically across a video using geometric tracking and camera localization, such as SLAM-based approaches (Alsadik, 2021;Khairuddin, 2015). In such scenarios, users would only refine and adjust propagated annotations, thereby improvi


## Raw_Network_Architecture


In order to use this network for 2D-3D registration, the output of the network is now a 3D displacement field representing the total non-rigid + rigid transform of the preoperative CT to the intra-operative anatomy visible in the fluoroscopic image.
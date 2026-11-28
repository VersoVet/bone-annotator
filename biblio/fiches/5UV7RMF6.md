# iDet3D: Towards Efficient Interactive Object Detection for LiDAR Point Clouds



## Resume


iDet3D: Towards Efficient Interactive Object Detection for LiDAR Point Clouds

Accurately annotating multiple 3D objects in LiDAR scenes is laborious and challenging. While a few previous studies have attempted to leverage semi-automatic methods for cost-effective bounding box annotation, such methods have limitations in efficiently handling numerous multi-class objects. To effectively accelerate 3D annotation pipelines, we propose iDet3D, an efficient interactive 3D object detector. Supporting a user-friendly 2D interface, which can ease the cognitive burden of exploring 3D space to provide click interactions, iDet3D enables users to annotate the entire objects in each scene with minimal interactions. Taking the sparse nature of 3D point clouds into account, we design a negative click simulation (NCS) to improve accuracy by reducing false-positive predictions. In addition, iDet3D incorporates two click propagation techniques to take full advantage of user interactions: (1) dense click guidance (DCG) for keeping user-provided information throughout the network an

LATTE: Accelerating LiDAR Point Cloud Annotation via Sensor Fusion, One-Click Annotation, and Tracking

LiDAR (Light Detection And Ranging) is an essential and widely adopted sensor for autonomous vehicles, particularly for those vehicles operating at higher levels (L4-L5) of autonomy. Recent work has demonstrated the promise of deep-learning approaches for LiDAR-based detection. However, deep-learning algorithms are extremely data hungry, requiring large amounts of labeled point-cloud data for training and evaluation. Annotating LiDAR point cloud data is challenging due to the following issues: 1) A LiDAR point cloud is usually sparse and has low resolution, making it difficult for human annotators to recognize objects. 2) Compared to annotation on 2D images, the operation of drawing 3D bounding boxes or even point-wise labels on LiDAR point clouds is more complex and time-consuming. 3) LiDAR data are usually collected in sequences, so consecutive frames are highly correlated, leading to repeated annotations. To tackle these challenges, we propose LATTE, an open-sourced annotation tool

Rethinking of learning-based 3D keypoints detection for large-scale point clouds registration


## Conclusion


iDet3D améliore significativement l'efficacité de l'annotation interactive d'objets 3D dans les nuages de points LiDAR grâce à ses trois composants complémentaires (NCS, DCG, SCP) L'approche many-to-many d'iDet3D, permettant de détecter plusieurs objets de classes différentes avec peu de clics, est plus performante et plus efficace que les approches semi-automatiques existantes comme LATTE (one-to-one) Les composants proposés sont généralisables à différentes architectures de backbone de détection à un seul étage basées sur les points

DDFH est un nouveau framework d'apprentissage actif pour la détection d'objets 3D basée sur LiDAR intégrant les caractéristiques du modèle et les caractéristiques géométriques L'exploration des données de nuages de points via la distribution discrepancy au niveau instance et la feature heterogeneity au niveau frame, combinée à la confidence balance, améliore l'annotation pour les classes déséquilibrées Comparé à l'état de l'art, DDFH réduit les coûts d'annotation de 56% et améliore les performances de 1.8%, tout en extrayant plus efficacement une information plus riche


## Methodologie


Cet article introduit iDet3D, un détecteur 3D interactif conçu pour réduire le coût et les erreurs liés à l'annotation manuelle des nuages de points LiDAR, dont la nature éparse et non ordonnée complique l'identification des objets d'intérêt. Le système intègre des clics utilisateur via trois composants originaux : la simulation de clics négatifs (NCS), qui cible les points d'arrière-plan susceptibles d'être faussement détectés comme instances d'avant-plan; le guidage dense par clics (DCG), qui propage l'information de clic à travers les couches profondes du réseau; et la propagation spatiale de clics basée sur la corrélation (SCP), qui diffuse cette information dans les embeddings spatiaux de points. Les auteurs présentent iDet3D comme le premier framework interactif capable de détecter simultanément de multiples instances 3D multi-classes à partir de quelques clics sur une interface visuelle 2D. L'évaluation expérimentale vise à démontrer, d'une part, le gain de performance apporté par l'approche interactive par rapport aux détecteurs automatiques de l'état de l'art, et d'autre part, la contribution individuelle de chacun des trois composants proposés via une étude d'ablation.


## Synthese


Cet article introduit iDet3D, un détecteur 3D interactif conçu pour réduire le coût et les erreurs liés à l'annotation manuelle des nuages de points LiDAR, dont la nature éparse et non ordonnée complique l'identification des objets d'intérêt. Le système intègre des clics utilisateur via trois composants originaux : la simulation de clics négatifs (NCS), qui cible les points d'arrière-plan susceptibles d'être faussement détectés comme instances d'avant-plan; le guidage dense par clics (DCG), qui propage l'information de clic à travers les couches profondes du réseau; et la propagation spatiale de clics basée sur la corrélation (SCP), qui diffuse cette information dans les embeddings spatiaux de points. Les auteurs présentent iDet3D comme le premier framework interactif capable de détecter simultanément de multiples instances 3D multi-classes à partir de quelques clics sur une interface visuelle 2D. L'évaluation expérimentale vise à démontrer, d'une part, le gain de performance apporté par l'approche interactive par rapport aux détecteurs automatiques de l'état de l'art, et d'autre part, la contribution individuelle de chacun des trois composants proposés via une étude d'ablation.

Cet article introduit iDet3D, un détecteur 3D interactif conçu pour réduire le coût et les erreurs liés à l'annotation manuelle des nuages de points LiDAR, dont la nature éparse et non ordonnée complique l'identification des objets d'intérêt. Le système intègre des clics utilisateur via trois composants originaux : la simulation de clics négatifs (NCS), qui cible les points d'arrière-plan susceptibles d'être faussement détectés comme instances d'avant-plan; le guidage dense par clics (DCG), qui propage l'information de clic à travers les couches profondes du réseau; et la propagation spatiale de clics basée sur la corrélation (SCP), qui diffuse cette information dans les embeddings spatiaux de points. Les auteurs présentent iDet3D comme le premier framework interactif capable de détecter simultanément de multiples instances 3D multi-classes à partir de quelques clics sur une interface visuelle 2D. L'évaluation expérimentale vise à démontrer, d'une part, le gain de performance apporté par l'approche interactive par rapport aux détecteurs automatiques de l'état de l'art, et d'autre part, la contribution individuelle de chacun des trois composants proposés via une étude d'ablation. L'étude d'ablation menée sur l'ensemble de validation KITTI démontre que chacun des composants d'iDet3D contribue positivement à la précision de détection : la préservation de l'information des clics tout au long de l'extraction de caractéristiques dans l'encodeur (DCG) s'avère critique, tandis que le module NCS améliore significativement la performance globale en exploitant les clics négatifs simulés. La combinaison de l'ensemble des composants, incluant le module SCP qui propage efficacement les clics positifs et négatifs à l'ensemble de la scène 3D, produit les meilleurs résultats et confirme le gain d'efficacité en termes de clics. Les auteurs valident également la généralisabilité de leur approche en substituant le backbone par 3DSSD, adaptant les valeurs de centerness comme scores de premier plan pour NCS, ce qui confirme que les composants proposés s'intègrent à d'autres architectures point-based à un seul étage. Enfin, une comparaison avec le framework d'annotation semi-automatique LATTE montre qu'iDet3D, capable de détecter plusieurs objets multi-classes à partir de quelques clics (many-to-many), surpasse LATTE en précision et en efficacité de clics, à la fois en simulation et lors d'une étude utilisateur menée avec des annotateurs expérimentés mesurant le nombre de clics et le temps requis par scène.


## Insight


methodology: iDet3D est présenté comme le premier détecteur 3D interactif capable de détecter de multiples objets multi-classes dans des nuages de points LiDAR à partir de quelques clics utilisateur, en s'appuyant sur trois composants dédiés : la simulation de clics négatifs (NCS), le guidage dense par clics (DCG) et la propagation spatiale de clics par corrélation (SCP).

methodology: Une comparaison expérimentale de quatre méthodes de détection de points-clés 3D (LM-Detector, FDN-Detector, L2-Detector, MLP-Detector), toutes intégrées au réseau D3Feat, a été menée sur les jeux de données 3DMatch et KITTI Odometry afin d'évaluer leur performance respective pour le recalage de nuages de points.

efficacy: Comparé au framework LATTE opérant en mode un-à-un, iDet3D détecte plusieurs objets multi-classes à partir de quelques clics (many-to-many) et surpasse LATTE en précision et en efficacité, résultat confirmé à la fois par simulation et par une étude utilisateur mesurant le nombre de clics et le temps d'annotation par scène.


## Raw_Related_Work


LiDAR-based detection and datasets: LiDAR-based detection aims to identify and locate objects of interest from a LiDAR point cloud. Two main problem formulations for these point clouds are bounding box object detection [4] of which the goal is to draw a tight bounding box that covers the target object; and semantic segmentation [1], of which the goal is to predict labels for each point in the cloud and therefore find the cluster corresponding to target objects. Earlier works mainly rely on handcrafted geometrical features for segmentation and classification [7], [8], [9]. More recent works adopt deep learning to solve this problem [1], [2], [10], [11], [3], [4] and achieve significant improvements in accuracy and efficiency.

LiDAR-based detection and datasets: LiDAR-based detection aims to identify and locate objects of interest from a LiDAR point cloud. Two main problem formulations for these point clouds are bounding box object detection [4] of which the goal is to draw a tight bounding box that covers the target object; and semantic segmentation [1], of which the goal is to predict labels for each point in the cloud and therefore find the cluster corresponding to target objects. Earlier works mainly rely on handcrafted geometrical features for segmentation and classification [7], [8], [9]. More recent works adopt deep learning to solve this problem [1], [2], [10], [11], [3], [4] and achieve significant improvements in accuracy and efficiency.


## Quote


To the best of our knowledge, iDet3D, which is supported by the proposed components, is the first interactive 3D framework capable of detecting numerous 3D multi-class objects.

Our work focused on designing a multi-layer structure with various DNN classifiers to detect humans and dynamic objects using 3D point clouds. The action sequences can be classified and tracked very easily by using deep learning models for skeleton-based human activity recognition.

our main interest is two-fold: (1) demonstrating the effectiveness of the interactive approach compared to state-of-the-art automatic (non-interactive) detectors, i.e., the performance can be significantly improved by using a few user clicks, and (2) validating the effectiveness of the proposed components of iDet3D (NCS, DCG, and SCP) by comparing iDet3D to the vanilla model.

three features of LATTE that aim to accelerate LiDAR point cloud annotation: sensor fusion, one-click annotation, and tracking.

three features of LATTE that aim to accelerate LiDAR point cloud annotation: sensor fusion, one-click annotation, and tracking.


## Discussion


Les auteurs concluent en présentant DDFH, un cadre d'apprentissage actif pour la détection d'objets 3D à partir de données LiDAR, qui articule les caractéristiques du modèle et les propriétés géométriques du nuage de points. Ce cadre combine une discordance de distribution au niveau des instances, une hétérogénéité des caractéristiques au niveau des trames, ainsi qu'un mécanisme d'équilibrage de la confiance destiné à améliorer l'annotation des classes sous-représentées. Les expérimentations menées démontrent que DDFH surpasse les méthodes de l'état de l'art en réduisant le coût d'annotation de 56 % tout en améliorant la performance de 1,8 %. Les auteurs soulignent également la capacité du cadre à extraire une information plus riche à partir des données, confirmant son efficacité comparée aux approches existantes.


## Raw_Introduction


inding all the points that belong to a target object. In both scenarios, annotating 3D point cloud is significantly more complex than annotating a 2D image. In bounding box detection, for example, a 2D bounding box can be determined by drawing two corners. For 3D bounding boxes, however, annotators have to determine not only the center position, the length, width, and height of the target, but also 3D rotations. As a result, correctly annotating a 3D bounding Without addressing these challenges, it is difficult to annotate LiDAR data efficiently over a large dataset. This limits the progress of research for LiDAR-based detection. Furthermore, although several efforts are trying to create more open-sourced datasets ( [5], [6]) for LiDAR-based detection, the annotation tools behind these datasets are not publicly accessible. Moreover, there are obvious advantages to enabling groups to efficiently annotate LiDAR datasets for their own LiDAR sensors, configurations, and so on.

inding all the points that belong to a target object. In both scenarios, annotating 3D point cloud is significantly more complex than annotating a 2D image. In bounding box detection, for example, a 2D bounding box can be determined by drawing two corners. For 3D bounding boxes, however, annotators have to determine not only the center position, the length, width, and height of the target, but also 3D rotations. As a result, correctly annotating a 3D bounding Without addressing these challenges, it is difficult to annotate LiDAR data efficiently over a large dataset. This limits the progress of research for LiDAR-based detection. Furthermore, although several efforts are trying to create more open-sourced datasets ( [5], [6]) for LiDAR-based detection, the annotation tools behind these datasets are not publicly accessible. Moreover, there are obvious advantages to enabling groups to efficiently annotate LiDAR datasets for their own LiDAR sensors, configurations, and so on.

Many existing work aims for a simultaneous recognition of objects and their pose. To this end, image features are matched to a database of known objects. Various feature extraction methods were proposed, including 3D-augmented SIFT features [1], [7] and point-cloud features like viewpoint feature histogram [3], depth-encoded hough voting [4], point pair features [14], or iterative clustering-estimation [15]. Integrating RGB-stereo, time-of-flight, and thermal cameras, also shiny and translucent objects can be segmented [17], which is a challenging task otherwise. Although these approaches robustly recognize partially occluded objects, they are restricted to a predefined set of models.

To understand the environment through LiDAR, autonomous vehicles need to extract semantic meaning from the point cloud and accurately identify and locate objects such as cars, pedestrians, cyclists, and so on. Such problems are called LiDAR-based detection, and they have long been studied by the research community. An increasing number interning at UC Berkeley. Email: wbc0310@gmail.com of works [1], [2], [3], [4] have demonstrated the promise of using Deep Learning to solve this problem. Compared with previous approaches, deep learning solutions obtain superior accuracy and faster speed, but they are also extremely data hungry, requiring large amounts of data for training.


## Raw_A._Sensor_Fusion


As shown in Fig. 2 LiDAR sensors are paired with cameras, and the two sensors are calibrated such that for each point p i with a 3D coordinate (x i , y i , z i ) in the point cloud, we can project it to a pixel q i with a 2D coordinate (u i , v i ) in the corresponding image. The projection can be mathematically described as

As shown in Fig. 2 LiDAR sensors are paired with cameras, and the two sensors are calibrated such that for each point p i with a 3D coordinate (x i , y i , z i ) in the point cloud, we can project it to a pixel q i with a 2D coordinate (u i , v i ) in the corresponding image. The projection can be mathematically described as

We highlight the pre-labeled points in the original point cloud such that human annotators can quickly identify objects of interest. After an annotator draws a bounding box over the target object, we again project all the points in the cluster back to the image, find the patch of the image that contains the target object, crop the patch and show it to human annotators for confirmation, as illustrated in Fig. 4. Fig. 4. We use sensor fusion to help annotators confirm the category of a selected object. Once a 3D bounding box is chosen, we project all the points within the bounding box to the image and show the corresponding crop of the image to human annotators for visual confirmation.

We highlight the pre-labeled points in the original point cloud such that human annotators can quickly identify objects of interest. After an annotator draws a bounding box over the target object, we again project all the points in the cluster back to the image, find the patch of the image that contains the target object, crop the patch and show it to human annotators for confirmation, as illustrated in Fig. 4. Fig. 4. We use sensor fusion to help annotators confirm the category of a selected object. Once a 3D bounding box is chosen, we project all the points within the bounding box to the image and show the corresponding crop of the image to human annotators for visual confirmation.


## Raw_B._One-Click_Annotation


LiDAR-based perception can be formulated as a bounding box detection problem or a semantic segmentation problem. The former requires annotating 3D bounding boxes as shown in Fig. 2(b), while the latter requires annotating point-wise labels. Naively annotating each point to obtain point-wise categorical labels is not feasible. Fortunately for 3D point cloud, point-wise labels can be obtained from 3D bounding boxes, as explained in [1]. For most of the road-objects we care about, their bounding boxes do not overlap in 3D space. As a result, point-wise labels can be converted from 3D bounding boxes, simply by treating each point inside a bounding box as part of the target object and therefore with the same the same categorical label.

LiDAR-based perception can be formulated as a bounding box detection problem or a semantic segmentation problem. The former requires annotating 3D bounding boxes as shown in Fig. 2(b), while the latter requires annotating point-wise labels. Naively annotating each point to obtain point-wise categorical labels is not feasible. Fortunately for 3D point cloud, point-wise labels can be obtained from 3D bounding boxes, as explained in [1]. For most of the road-objects we care about, their bounding boxes do not overlap in 3D space. As a result, point-wise labels can be converted from 3D bounding boxes, simply by treating each point inside a bounding box as part of the target object and therefore with the same the same categorical label.


## Raw_Supplementary


An example video demonstrating robust and efficient registration of a 3D object to a 2D scene is available: https://github.com/InteractiveGL/vision6D? tab=readme-ov-file#3d-to-2d-visualization-and-annotation-desktop-appfor-6d-pose-estimation-related-tasks
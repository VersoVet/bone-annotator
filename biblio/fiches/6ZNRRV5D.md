# Skeleton Ground Truth Extraction: Methodology, Annotation Tool and Benchmarks



## Resume


Skeleton Ground Truth Extraction: Methodology, Annotation Tool and Benchmarks

Skeleton Ground Truth (GT) is critical to the success of supervised skeleton extraction methods, especially with the popularity of deep learning techniques. Furthermore, we see skeleton GTs used not only for training skeleton detectors with Convolutional Neural Networks (CNN) but also for evaluating skeleton-related pruning and matching algorithms. However, most existing shape and image datasets suffer from the lack of skeleton GT and inconsistency of GT standards. As a result, it is difficult to evaluate and reproduce CNN-based skeleton detectors and algorithms on a fair basis. In this paper, we present a heuristic strategy for object skeleton GT extraction in binary shapes and natural images. Our strategy is built on an extended theory of diagnosticity hypothesis, which enables encoding human-in-the-loop GT extraction based on clues from the target's context, simplicity, and completeness. Using this strategy, we developed a tool, SkeView, to generate skeleton GT of 17 existing shape

Semi-automatic ground truth annotation in videos

Ground Truth Annotation, Analysis and Release of Data set of Radiographic Images of Bone Fractures

Bone is the tough, locomotive tissue of the body which is subjected to fractures very often. Advancements in Computer Aided Diagnosis (CAD) have leaded the researchers to develop robust algorithms to reduce human error in assessing different types of pathologies. This paper focuses on the data set release of the plain radiographic images of bone fractures which include both “Ground Truth Annotated” and “Non-Annotated Images”. The data was collected from the Radiology Department of Pakistan Institute of Medical Sciences, Islamabad, Pakistan in the form of digital images which were 8,345 in number, out of them 735 images were of bone fracture. The bone fractures were annotated manually to provide “truth” for the spatial location of bone fracture. The type of bone affected, area affected of the bone fractured, type of fracture, potential laterality of the affected bone and x-ray projection had also been identified and reported in the form of a data sheet. These features are expected to he

Pixel-wise Ground Truth Annotation in Videos - An Semi-automatic Approach for Pixel-wise and Semantic Object Annotation

An annotation tool for dermoscopic image segmentation


## Quote


In this paper we propose an annotation tool for setting up a ground truth database of manually segmented dermoscopic images.

Each ground truth assignment was made by one or more subspecialized orthopedic surgeons using an annotation software tool. The tool allowed the surgeons to label the presence and location of any fractures visible within each radiograph.

Precision for issue extraction is 94.9% under both definitions due to full agreement between annotators; Recall varies significantly between the union (75.5%) and intersection (84.1%) ground truth definitions.

Recordings from each step are automatically processed by exploiting spatial shifts in the depth data to generate the ground truth annotation. The methods requires no object models, only a single depth sensor, to reduce human time for labeling to simple recording and qualitative inspection.

In total, 57 three-dimensional vertebral surface models were augmented with manual annotations of the ligament attachment sites to use as ground truth. The annotations were derived based on anatomical knowledge and relevant literature and were acquired in collaboration with medical professionals.


## Raw_Annotation_Tool_Description


(vi) Multi-user ground truth annotation and segmentation comparison;


## Insight


methodology: L'outil d'annotation présenté a été conçu à partir des exigences et suggestions de dermatologues et exploité par ceux-ci pour construire une base de données de référence (ground truth) sur 150 images dermoscopiques, destinée à l'évaluation des méthodes automatiques de segmentation et de classification.

methodology: Les annotations ont été obtenues par conversion de segmentations sémantiques, annotation manuelle assistée par SAM et traitement semi-automatique assorti d’une validation humaine.

ground_truth_validation: Les données de référence (ground truth) ont été établies par un chirurgien du rachis possédant 18 années d'expérience, puis vérifiées par un second chirurgien expérimenté de 20 ans, avec correction proposée pour 123 des 4546 radiographies afin d'assurer la fiabilité de l'étalon de comparaison.


## Raw_Conclusion


An annotation tool that can support the manual segmentation of dermoscopic images was presented in this paper. This tool allows building up, in a very simple and fast way, a ground truth database to be used in the assessment of automatic segmentation and classification methods.


## Raw_Introduction


In this paper we propose an annotation tool for setting up a ground truth database of manually segmented dermoscopic images. This is a customized tool for dermoscopy, but can easily be adapted to other medical imaging applications. The presented tool allows segmenting a pigmented skin lesion from the image, and also performing the segmentation of other regions of interest, such as regions with different colors, typical or atypical vascular networks, dots, globules, star burst patterns, etc.


## Raw_Dataset_And_Ground_Truth_Segmentation


For the purpose of this paper we have made additional ground truth segmentations, where the observers have annotated objects in accordance with a particular annotation. An example of this is shown in Figure 4. Notice that in this example there is no segment for 'sky', since this word is not used in the annotation. There are, however, annotations for waterfall, jungle, pool and water in accordance with the annotation. Three words in the annotation, middle, view and background, have no correspondence in the image according to the annotator. The annotation is useful for segmenting the image, but the problem stated here is challenging in that it requires understanding of context and of relations in the visual and semantic processing. As an example, in Figure 3, the ground truth for the key-word man is the man on the right. To solve this correctly the system needs to understand the keyword in its context. The whole annotation is a rock hole in the ground surrounded by sand; one man in a whi


## Raw_Intersection_Over_Union_(Iou)


Measures overlap between prediction and ground truth:


## Raw_Results


Issue extraction. Table 15 reports the results under both definitions. Precision is identical (94.9%) because both annotators agree on which LLM issues are present in every shared judgment. The difference appears in recall: the union ground truth includes more annotator issues (lowering recall to 75.5%), while the intersection ground truth is smaller (recall rises to 84.1%).

Groundtruth and estimated delineations are in red and green respectively. In the first comparison, UNet under-segments the bone area, whereas other approaches achieve more accurate scapula delineations. In the second example, the proposed method captures more complex bone shape and subtle contours compared to other architectures.

Groundtruth and estimated delineations are in red and green respectively. In the first comparison, UNet under-segments the bone area, whereas other approaches achieve more accurate scapula delineations. In the second example, the proposed method captures more complex bone shape and subtle contours compared to other architectures.

Template for language model evaluator (judging whether ground truth and model answer are equivalent):


## Raw_Radiologist_Report_Label:_Negative


Image Ground Truth: Positive


## Raw_Pleural_Effusion_Radiologist_Report_Label:_Positive


Image Ground Truth: Negative


## Raw_Edema_Radiologist_Report_Label:_Positive


Image Ground Truth: Negative


## Synthese


Cet article aborde le problème de l'annotation de vérité terrain (ground truth) pour le développement de systèmes de reconnaissance d'images, une tâche qui demeure un obstacle majeur malgré la facilité croissante de collecte de données visuelles. Les auteurs rappellent avoir précédemment proposé une interface utilisateur zoomable pour l'annotation de jeux de données personnalisés, validée sur des données relativement simples comme COIL-100, mais insuffisante pour des images complexes et encombrées telles que celles issues de webcams. Le présent travail étend cet outil afin de simplifier l'annotation de données plus complexes et introduit des concepts avancés de navigation au sein de grands jeux de données. L'accent est mis sur l'utilisabilité instantanée de l'outil, c'est-à-dire l'élimination du besoin de formation ou de tutoriel préalable, afin de lever les réticences initiales à son adoption. Les auteurs concluent leur présentation d'un outil d'annotation d'images fondé sur l'organisation par similarité via une carte auto-organisatrice (SOM), qui permet à l'utilisateur de sélectionner et d'annoter simultanément de grands ensembles d'images grâce à une interface de navigation précise adaptée à des jeux de données de plusieurs milliers d'images. Conçu pour des utilisateurs non experts, l'outil signale les nœuds regroupant un grand nombre d'images afin d'orienter l'attention vers les sources probables d'erreurs de clustering, tout en restant utilisable par des experts capables d'y intégrer tout type de caractéristique visuelle usuelle sans modification du système. Les auteurs soulignent que l'outil réduit considérablement le temps et l'effort d'annotation, en particulier pour des données peu variables comme les flux de webcams, mais aussi pour des jeux de données hétérogènes. Ils identifient toutefois deux limites actuelles ouvrant sur des travaux futurs : l'absence de recalcul du clustering en cours d'annotation, écartée pour ne pas désorienter l'utilisateur, et l'extension de l'approche à l'annotation d'événements dynamiques, qui nécessitera de nouveaux concepts de visualisation au-delà du principe de regroupement par similarité déjà établi.

Cet article aborde le problème de l'annotation de vérité terrain (ground truth) pour le développement de systèmes de reconnaissance d'images, une tâche qui demeure un obstacle majeur malgré la facilité croissante de collecte de données visuelles. Les auteurs rappellent avoir précédemment proposé une interface utilisateur zoomable pour l'annotation de jeux de données personnalisés, validée sur des données relativement simples comme COIL-100, mais insuffisante pour des images complexes et encombrées telles que celles issues de webcams. Le présent travail étend cet outil afin de simplifier l'annotation de données plus complexes et introduit des concepts avancés de navigation au sein de grands jeux de données. L'accent est mis sur l'utilisabilité instantanée de l'outil, c'est-à-dire l'élimination du besoin de formation ou de tutoriel préalable, afin de lever les réticences initiales à son adoption.


## Raw_System2


The method has been tested on a database of 20 000 images with annotations. For a sub-set of these images, ground truth segmentations corresponding to the extracted key-nouns have been obtained using human segmentations. Despite the fact that there are approximately 3000 unique words in the database of annotations and despite the fact that limited information in terms of a few visual categories is used, the system provides promising results. There are several interesting extensions here. One is to use the relation between words to increase the performance. Another possibility for improvement is to experiment with the feature set and with the number of visual categories.


## Table


Tableau: Pairwise agreement on issue extraction (N =20 shared judgments). Each row treats the second item as ground truth. In brackets: 95% judgment-level bootstrap confidence intervals.
| Comparison |  |  |  |
| --- | --- | --- | --- |
| (ref. system | ground truth) | P | R | F1 |
| A 1 | A 2 | 78.7 [65.6, 95.7] | 100.0 | 88.1 [79.2, 97.8] |
| A 2 | A 1 | 100.0 | 78.7 [65.6, 95.7] | 88.1 [79.2, 97.8] |
| LLM | A 1 | 93.3 [83.9, 100.0] 59.6 [42.0, 84.8] | 72.7 [56.4, 91.2] |
| LLM | A 2 | 93.3 [83.9, 100.0] 75.7 [55.8, 100.0] 83.6 [67.5, 100.0] |
| Table 3: LLM issue extraction evaluated against each annotator's full set (N =35). In brackets: 95% judgment-level |
| bootstrap confidence intervals. |  |  |  |
|  | LLM | A1 | LLM | A2 |  |
| Precision 94.4 [87.9, 100.0] 94.4 [88.0, 100.0] |  |
| Recall | 69.9 [54.2, 87.5] | 82.3 [67.9, 96.2] |  |
| F1 | 80.3 [67.6, 92.2] | 87.9 [77.1, 97.1] |  |


## Methodologie


Cet article aborde le problème de l'annotation de vérité terrain (ground truth) pour le développement de systèmes de reconnaissance d'images, une tâche qui demeure un obstacle majeur malgré la facilité croissante de collecte de données visuelles. Les auteurs rappellent avoir précédemment proposé une interface utilisateur zoomable pour l'annotation de jeux de données personnalisés, validée sur des données relativement simples comme COIL-100, mais insuffisante pour des images complexes et encombrées telles que celles issues de webcams. Le présent travail étend cet outil afin de simplifier l'annotation de données plus complexes et introduit des concepts avancés de navigation au sein de grands jeux de données. L'accent est mis sur l'utilisabilité instantanée de l'outil, c'est-à-dire l'élimination du besoin de formation ou de tutoriel préalable, afin de lever les réticences initiales à son adoption.
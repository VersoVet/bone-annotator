# An annotated dataset of images of Chinese giant salamanders.



## Resume


An annotated dataset of images of Chinese giant salamanders.

The Chinese giant salamander is classified as a Class II protected species in China and is recognized as critically endangered by the International Union for Conservation of Nature (IUCN). Due to their unique behavioral patterns, wild Chinese giant salamanders are primarily nocturnal and inhabit areas characterized by complex terrain, which results in limited detection coverage and significant challenges in observation. Consequently, images of wild Chinese giant salamanders are exceedingly rare, and the scarcity of existing data impedes the advancement and application of deep learning-based object detection models. This study constructs and releases a specialized dataset for Chinese giant salamanders, comprising 1386 images and a total of 1397 annotated bounding boxes. All images represent diverse field scenarios and are meticulously annotated in accordance with YOLO (You Only Look Once) labeling specifications. Annotation files are provided in both PASCAL VOC (Visual Object Classes) a

An annotated image dataset of urban insects for the development of computer vision and deep learning models with detection tasks.


## Quote


Construire et publier un jeu de données spécialisé d'images annotées de salamandres géantes de Chine pour pallier la rareté des données disponibles

Un jeu de données de 1386 images annotées (1397 boîtes englobantes) de salamandres géantes de Chine a été construit et publié, couvrant des scénarios de terrain divers (intérieur/extérieur, jour/faible luminosité).

Annotation manuelle des images à l'aide de l'outil open-source X-AnyLabeling, avec des boîtes englobantes ajustées précisément à chaque salamandre géante de Chine, minimisant les pixels d'arrière-plan inutiles.

Les images proviennent de vidéos capturées par deux caméras de surveillance et un appareil photo, dans la réserve naturelle nationale de la salamandre géante de Chine de Zhongjianhe, comté de Xianfeng, province du Hubei, Chine.

The dataset consists of 500 manually annotated images in the domain of athletics.

Our experiments were conducted on the ImageNet dataset, which includes 1.28 million annotated images across 1000 classes.


## Synthese


Cet article de type Data Descriptor, publié dans Data in Brief, présente la construction et la mise à disposition d'un jeu de données annoté d'images de la salamandre géante de Chine (Andrias davidianus), espèce classée protégée de catégorie II en Chine et considérée en danger critique d'extinction par l'UICN, pour laquelle les données visuelles exploitables en vision par ordinateur restent extrêmement rares. L'objectif principal était de constituer une ressource d'images annotées de haute qualité, couvrant des scénarios de terrain variés, afin de faciliter l'entraînement et l'évaluation de modèles de détection automatique destinés à la surveillance intelligente et à la conservation de l'espèce. Les images source ont été acquises entre mars et décembre 2025 dans la réserve naturelle nationale de la salamandre géante de Chine de Zhongjianhe, dans le comté de Xianfeng (province du Hubei, Chine), à l'aide de deux caméras de surveillance TL-IPC642-A et d'un appareil photo EOS RP, capturant des conditions diurnes et de faible luminosité, en intérieur comme en extérieur. Le jeu de données final comprend 1386 images annotées totalisant 1397 boîtes englobantes, chaque boîte étant ajustée précisément aux contours de l'animal afin de minimiser les pixels d'arrière-plan parasites, à l'aide de l'outil open-source X-AnyLabeling. La validation des annotations a suivi un protocole rigoureux en cinq étapes : double annotation indépendante, revue croisée, détection automatisée des désaccords par script Python, arbitrage par des experts, puis contrôle qualité final par échantillonnage sur l'ensemble vérifié. Les données sont fournies simultanément dans trois formats standards — PASCAL VOC/XML, COCO/JSON et YOLO/TXT — assurant une compatibilité directe avec les frameworks de détection les plus utilisés, notamment YOLO v8 et YOLO v11, et réduisant ainsi la barrière technique à l'adoption du jeu de données par la communauté. Les 1386 images ont été réparties en ensembles d'entraînement, de test et de validation selon un ratio 7:2:1, une configuration standard facilitant la reproductibilité des expérimentations en apprentissage automatique. Aucune donnée de performance de modèle (précision, rappel, mAP) n'est rapportée dans cette description de jeu de données, l'article se concentrant exclusivement sur la description, la structuration et la validation qualité du corpus plutôt que sur son exploitation applicative. Les auteurs soulignent que ce jeu de données constitue une ressource précieuse et potentiellement mobilisable au-delà de la simple détection d'espèce, avec des applications envisagées en sylviculture de précision, en robotique et plus largement dans la recherche en conservation de la faune. Les principales limites tiennent à l'origine géographique unique du corpus (une seule réserve naturelle du Hubei) et à la taille relativement modeste de l'échantillon (1386 images), ce qui pourrait limiter la généralisabilité des modèles entraînés à d'autres habitats ou populations de l'espèce.

L'objectif central de cet article est de constituer et de publier un jeu de données spécialisé d'images annotées de la salamandre géante de Chine (Andrias davidianus), espèce en danger critique d'extinction selon l'UICN, afin de pallier la rareté chronique de ressources visuelles exploitables pour cette espèce. Ce travail répond à un besoin méthodologique précis en vision par ordinateur appliquée à la biologie de la conservation, à savoir la disponibilité de données annotées de haute qualité et multi-scénarios pour entraîner et évaluer des modèles de détection destinés à la surveillance intelligente de l'espèce. Les auteurs formulent également un objectif d'accessibilité technique explicite, en visant la compatibilité native du jeu de données avec les principaux frameworks de détection d'objets (YOLO v8, YOLO v11, COCO, PASCAL VOC), afin de maximiser son adoption par la communauté de recherche en conservation de la faune et en technologies de reconnaissance visuelle des espèces menacées.


## Methodologie


L'étude adopte un design de constitution de jeu de données, sans intervention expérimentale au sens clinique, reposant sur la collecte d'images de terrain suivie d'un processus d'annotation manuelle rigoureux. La population source comprend N=1386 images de la salamandre géante de Chine, acquises entre mars et décembre 2025 dans la réserve naturelle nationale de Zhongjianhe (comté de Xianfeng, province du Hubei, Chine), à partir de vidéos captées par deux caméras de surveillance modèle TL-IPC642-A et un appareil photo EOS RP, couvrant des scénarios intérieur/extérieur et diurne/faible luminosité. L'intervention méthodologique consiste en une annotation manuelle par boîtes englobantes réalisée avec l'outil open-source X-AnyLabeling, chaque boîte étant ajustée précisément aux contours de l'animal pour minimiser les pixels d'arrière-plan parasites. Le processus de validation qualité suit cinq étapes séquentielles : double annotation indépendante par deux annotateurs, revue croisée mutuelle, détection automatisée des désaccords via un script Python dédié, arbitrage des cas litigieux par des experts, puis génération de l'ensemble final vérifié et contrôle qualité complémentaire par échantillonnage. Les outcomes de l'étude ne sont pas des critères cliniques mais des livrables de jeu de données : le nombre total d'images et de boîtes annotées, la disponibilité en trois formats standards (PASCAL VOC/XML, COCO/JSON, YOLO/TXT), et la répartition des données en ensembles d'entraînement, de test et de validation selon un ratio 7:2:1. Aucune méthode statistique inférentielle n'est appliquée, l'article relevant du genre Data Descriptor typique de la revue Data in Brief, centré sur la documentation transparente et reproductible du processus de constitution du corpus plutôt que sur l'analyse de résultats expérimentaux.


## Table


Tableau: Characteristics of the image dataset.

Tableau: Examples of datasets with medical images.

Tableau: The statistics of datasets in this paper.

Tableau: Distribution of dataset images by skeletal maturity levels.

Tableau: Overview of various medical image segmentation datasets.

Tableau: Detailed comparison of dataset statistics and characteristics.

Tableau: Detailed comparison of dataset statistics and characteristics.

Tableau: Dataset details of different types.


## Conclusion


Ce jeu de données constitue une ressource précieuse pour les chercheurs développant des modèles d'apprentissage automatique performants pour la détection intelligente des salamandres géantes de Chine. Au-delà des applications directes, le jeu de données présente un potentiel d'exploration dans plusieurs domaines, notamment la vision par ordinateur, la sylviculture de précision, la robotique et la recherche plus large sur la conservation de la faune. Ce projet peut contribuer de manière significative à l'avancement de la recherche et de la technologie liées à la salamandre géante de Chine.


## Insight


novelty: L'article comble une lacune critique en proposant le premier jeu de données annoté à grande échelle dédié spécifiquement à la salamandre géante de Chine, une espèce pour laquelle les ressources visuelles exploitables en apprentissage automatique étaient jusqu'ici quasiment inexistantes.
La rareté des jeux de données annotés portant sur Andrias davidianus constitue un frein majeur au développement de systèmes de surveillance automatisée pour cette espèce en danger critique d'extinction selon l'UICN et classée protégée de catégorie II en Chine. En réponse, les auteurs ont constitué un corpus original de 1386 images comportant 1397 boîtes englobantes, directement issu d'un site de conservation actif (réserve de Zhongjianhe, Hubei), plutôt que d'images génériques ou de zoo. Cette spécificité renforce la pertinence écologique et opérationnelle du jeu de données pour des applications de terrain réelles, telles que le comptage automatisé d'individus ou la détection d'intrusions dans les habitats protégés.


## Resultats


Le résultat principal de l'étude est la constitution d'un jeu de données comprenant 1386 images annotées et 1397 boîtes englobantes de salamandres géantes de Chine, couvrant des scénarios de terrain variés incluant des prises de vue en intérieur et en extérieur ainsi que de jour et en faible luminosité. Ces données sont mises à disposition dans trois formats d'annotation standards — PASCAL VOC/XML, COCO/JSON et YOLO/TXT — assurant une compatibilité directe avec les architectures de détection YOLO v8 et YOLO v11, largement utilisées dans la communauté de vision par ordinateur. Les 1386 images ont été structurées selon une répartition standard 7:2:1 entre ensembles d'entraînement, de test et de validation, facilitant l'usage immédiat du corpus pour l'entraînement de modèles supervisés. La collecte des données de terrain s'est déroulée sur une période de dix mois, de mars à décembre 2025, dans la réserve naturelle nationale de Zhongjianhe (comté de Xianfeng, Hubei, Chine), à l'aide de deux caméras de surveillance TL-IPC642-A et d'un appareil photo EOS RP. Aucune métrique quantitative de performance de modèle (précision, rappel, mAP, F1-score) n'est rapportée dans cet article, celui-ci se limitant à la description, à la validation et à la mise à disposition du jeu de données brut plutôt qu'à son exploitation applicative par un modèle de détection entraîné en interne.


## Discussion


Les auteurs interprètent ce jeu de données comme une ressource précieuse comblant un manque documenté de données visuelles exploitables pour la recherche en apprentissage automatique appliquée à la conservation de la salamandre géante de Chine, une espèce en danger critique d'extinction. La disponibilité simultanée de trois formats d'annotation standards et la compatibilité explicite avec YOLO v8/v11 positionnent ce travail comme directement actionnable par la communauté de recherche, contrairement à des corpus fauniques antérieurs souvent limités par un format unique ou une documentation moins rigoureuse du processus d'annotation. Sur le plan pratique, les auteurs envisagent des retombées dépassant la seule détection d'espèce, avec des applications potentielles en sylviculture de précision, en robotique et dans la recherche plus large sur la conservation de la faune sauvage, bien que ces extensions restent à ce stade des perspectives non démontrées empiriquement. Les principales limites de l'étude tiennent à la concentration géographique du corpus sur un site unique de collecte (réserve de Zhongjianhe) et à l'absence de validation externe ou de benchmark de performance de modèles entraînés sur ces données, ce qui laisse en suspens la question de la généralisabilité du jeu de données à d'autres populations ou habitats de l'espèce.


## Raw_Figure_27._Architectures_Of_The_U-Net_Variant_And_The_Ms-D_Cnn._(A)_The_U-Net_Variant_Architecture_Incorporates_Depth-Wise_Separable_Convolution_Blocks_(Light_Yellow)_In_The_Encoders,_Followed_By_Relu_Activation_(Dark_Yellow)_In_Both_The_Encoder_And_Decoder_Pathways._Downsampling_Is_Performed_Through_Pooling_Layers_(Dark_Orange_Blocks_In_The_Encoders)._Transposed_Convolutions_(Light_Blue)_Are_Used_For_Upsampling,_While_Hybrid_Attention_Gates_(Green_Circles_With_A_Plus_Sign)_Refine_Feature_Selection_By_Focusing_On_Relevant_Spatial_And_Channel-Wise_Features._Arrows_Indicate_Connections_And_Flow_Of_Operations_Between_Blocks,_And_The_Network_Maintains_The_Same_Output_Dimensions_As_The_Input.


with large dataset/file sizes.

with large dataset/file sizes.


## Raw_Human_Chemist_Human-Ai_Collaboration_Chemcrow


Here is some chromophore data.


## Raw_Related_Work_A._Automatic_Image_Annotation


and large-scale image datasets for training process.


## Raw_A_B_S_T_R_A_C_T


of 1611 annotated images and 87 background images. This dataset can be used as a resource for researchers and developers working on digital systems for plant disease monitoring.


## Raw_Datasets


Table 1 Summary statistics of the annotation datasets before pre-processing.

Table 1 Summary statistics of the annotation datasets before pre-processing.
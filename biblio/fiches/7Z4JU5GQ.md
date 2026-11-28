# ByLabel: A Boundary Based Semi-Automatic Image Annotation Tool



## Resume


PDF - ByLabel: A Boundary Based Semi-Automatic Image Ann...

This paper presents a novel boundary based semiautomatic tool, ByLabel, for accurate image annotation. Given an image, ByLabel first detects its edge features and computes high quality boundary fragments. Current labeling tools require the human to accurately click on numerous boundary points. ByLabel simplifies this to just selecting among the boundary fragment proposals that ByLabel automatically generates. To evaluate the performance of By-Label, 10 volunteers, with no experiences of annotation, labeled both synthetic and real images. Compared to the commonly used tool LabelMe, ByLabel reduces image-clicks and time by 73% and 56% respectively, while improving the accuracy by 73% (from 1.1 pixel average boundary error to 0.3 pixel). The results show that our ByLabel outperforms the state-of-the-art annotation tool in terms of efficiency, accuracy and user experience.

ByLabel: A Boundary Based Semi-Automatic Image Annotation Tool

LabelMe: A Database and Web-Based Tool for Image Annotation

LabelMe: Online Image Annotation and Applications

Human-machine collaboration on data annotation of images by semi-automatic labeling

An interactive tool for manual, semi-automatic and automatic video annotation

An interactive tool for semi-automated leaf annotation

An annotation tool for dermoscopic image segmentation

Pseudo Label-based Multi-View Annotation for Semi-Supervised Medical Image Segmentation

FreeLabel: A Publicly Available Annotation Tool Based on Freehand Traces

Image annotation via learning the image-label interrelations

Speeding up scientific imaging workflows: Design of automated image annotation tool

EasyLabel: A Semi-Automatic Pixel-wise Object Annotation Tool for Creating Robotic RGB-D Datasets

Developing robot perception systems for recognizing objects in the real-world requires computer vision algorithms to be carefully scrutinized with respect to the expected operating domain. This demands large quantities of ground truth data to rigorously evaluate the performance of algorithms. This paper presents the EasyLabel tool for easily acquiring high quality ground truth annotation of objects at the pixel-level in densely cluttered scenes. In a semi-automatic process, complex scenes are incrementally built and EasyLabel exploits depth change to extract precise object masks at each step. We use this tool to generate the Object Cluttered Indoor Dataset (OCID) that captures diverse settings of objects, background, context, sensor to scene distance, viewpoint angle and lighting conditions. OCID is used to perform a systematic comparison of existing object segmentation methods. The baseline comparison supports the need for pixel- and object-wise annotation to progress robot vision tow


## Raw_Conclusion


In this paper, we develop a novel semi-automatic boundary based image annotation tool, ByLabel. Instead of annotating images directly, ByLabel introduces edge detection and splitting algorithms to assist annotation, which greatly improves the annotation efficiency and accuracy. The results of user tests show that ByLabel outperforms the stateof-the-art annotation tool LabelMe in terms of time costs, accuracy and user experience. Additionally, ByLabel can also be used to annotation video streams frame by frame.


## Raw_Related_Work


architectures. It also supports MS COCO [8] JSON format, and includes Python scripts to embed the data as an MS COCO single annotation file format. Labelme by Wada [5] has drawn inspiration from LabelMe by Russell [4]. Ilastik is a stand-alone "easy-to-use interactive tool that brings machine-learning-based (bio) image analysis to end users without substantial computational expertise" developed and proposed by Sommer et al. [12] and Berg et al. [13]. Ciocca et al. [1] developed IAT as a stand-alone annotation tool. Qin et al. [14] propose ByLabel as a new semi-automatic boundary-based image annotation tool, which is also presented as an improved alternative to LabelMe by Russell et al. [4]. Bernal et al. [3] presented GTCreator -a stand-alone "flexible annotation tool for providing image and text annotations to image-based datasets." Finally, for more complete and comprehensive surveys of the major tools and techniques for image annotation, we refer interested readers to Hanbury [15] a


## Conclusion


ByLabel, un nouvel outil d'annotation d'image semi-automatique basé sur les frontières, utilise la détection de contours et des algorithmes de découpage (splitting) pour assister l'annotation, ce qui améliore considérablement l'efficacité et la précision de l'annotation par rapport à l'annotation manuelle directe Les tests utilisateurs montrent que ByLabel surpasse l'outil état de l'art LabelMe en termes de coût en temps, de précision et d'expérience utilisateur ByLabel peut également être utilisé pour annoter des flux vidéo image par image, élargissant son champ d'application au-delà des images statiques


## Raw_Introduction


To achieve highly accurate annotations while minimizing user interventions, we present an edge fragment based annotation tool called ByLabel. Given an image, edges The remainder of this paper is organized as follows. In section 2, we describe the workflow and basic functionalities of our semi-automatic annotation tool, ByLabel. Section 3 shows the experimental results and evaluations. The conclusion is presented in section 4.


## Methodologie


L'article présente ByLabel, un outil d'annotation semi-automatique basé sur les contours, conçu pour améliorer l'efficacité et la précision de l'annotation d'images par rapport aux méthodes existantes. L'introduction contextualise les limites des outils d'annotation actuels (boîtes englobantes, annotations pixel-wise, et contours fermés) et souligne l'importance d'une annotation rapide et précise dans les domaines de la vision par ordinateur. Les méthodes comprennent une étude comparative expérimentale entre ByLabel et LabelMe, mettant en évidence les performances supérieures du nouvel outil.

L'article situe ByLabel parmi les outils d'annotation d'image en le distinguant des approches par boîte englobante/quadrilatère et des méthodes d'étiquetage pixel par pixel, pour le positionner dans la catégorie des outils basés sur les frontières (boundary based labeling). Les auteurs soulignent que les outils existants dans cette dernière catégorie, tels que LabelMe, reposent sur un tracé manuel de polygones dont la précision dépend fortement du nombre de points de contrôle échantillonnés et de la précision de leur localisation par l'utilisateur, ce qui limite l'efficacité de l'annotation. Pour pallier ces limites, ByLabel propose une approche fondée sur des fragments de contours (edge fragments) visant à maximiser la précision de l'annotation tout en minimisant l'intervention humaine. Sur le plan méthodologique, les auteurs ont conduit une étude comparative utilisateur avec ByLabel et LabelMe, portant sur des images synthétiques et réelles, afin d'évaluer quantitativement le nombre de clics, le temps d'annotation et la précision de frontière, complétée par une évaluation qualitative sur des cas d'annotation typiques. Cette étude, menée auprès de 10 participants, a montré que ByLabel réduit le nombre de clics de 73 % et le temps d'annotation de 56 % par rapport à LabelMe, tout en améliorant la précision de frontière de 73 %, faisant passer l'erreur moyenne de 1,1 pixel à 0,3 pixel.


## Synthese


L'article présente ByLabel, un outil d'annotation semi-automatique basé sur les contours, conçu pour améliorer l'efficacité et la précision de l'annotation d'images par rapport aux méthodes existantes. L'introduction contextualise les limites des outils d'annotation actuels (boîtes englobantes, annotations pixel-wise, et contours fermés) et souligne l'importance d'une annotation rapide et précise dans les domaines de la vision par ordinateur. Les méthodes comprennent une étude comparative expérimentale entre ByLabel et LabelMe, mettant en évidence les performances supérieures du nouvel outil.

L'article présente ByLabel, un outil d'annotation semi-automatique basé sur les contours, conçu pour améliorer l'efficacité et la précision de l'annotation d'images par rapport aux méthodes existantes. L'introduction contextualise les limites des outils d'annotation actuels (boîtes englobantes, annotations pixel-wise, et contours fermés) et souligne l'importance d'une annotation rapide et précise dans les domaines de la vision par ordinateur. Les méthodes comprennent une étude comparative expérimentale entre ByLabel et LabelMe, mettant en évidence les performances supérieures du nouvel outil. L'article présente une synthèse des résultats obtenus avec ByLabel, un outil d'annotation semi-automatique basé sur la détection des contours. Les tests menés montrent que ByLabel améliore significativement l'efficacité et la précision de l'annotation par rapport à l'outil LabelMe, tout en offrant une meilleure expérience utilisateur. L'outil s'avère également applicable à l'annotation de flux vidéo, ce qui élargit son champ d'application. Ces résultats soulignent le potentiel de ByLabel dans le domaine de l'annotation d'images complexes.

L'article situe ByLabel parmi les outils d'annotation d'image en le distinguant des approches par boîte englobante/quadrilatère et des méthodes d'étiquetage pixel par pixel, pour le positionner dans la catégorie des outils basés sur les frontières (boundary based labeling). Les auteurs soulignent que les outils existants dans cette dernière catégorie, tels que LabelMe, reposent sur un tracé manuel de polygones dont la précision dépend fortement du nombre de points de contrôle échantillonnés et de la précision de leur localisation par l'utilisateur, ce qui limite l'efficacité de l'annotation. Pour pallier ces limites, ByLabel propose une approche fondée sur des fragments de contours (edge fragments) visant à maximiser la précision de l'annotation tout en minimisant l'intervention humaine. Sur le plan méthodologique, les auteurs ont conduit une étude comparative utilisateur avec ByLabel et LabelMe, portant sur des images synthétiques et réelles, afin d'évaluer quantitativement le nombre de clics, le temps d'annotation et la précision de frontière, complétée par une évaluation qualitative sur des cas d'annotation typiques. Cette étude, menée auprès de 10 participants, a montré que ByLabel réduit le nombre de clics de 73 % et le temps d'annotation de 56 % par rapport à LabelMe, tout en améliorant la précision de frontière de 73 %, faisant passer l'erreur moyenne de 1,1 pixel à 0,3 pixel.

L'article situe ByLabel parmi les outils d'annotation d'image en le distinguant des approches par boîte englobante/quadrilatère et des méthodes d'étiquetage pixel par pixel, pour le positionner dans la catégorie des outils basés sur les frontières (boundary based labeling). Les auteurs soulignent que les outils existants dans cette dernière catégorie, tels que LabelMe, reposent sur un tracé manuel de polygones dont la précision dépend fortement du nombre de points de contrôle échantillonnés et de la précision de leur localisation par l'utilisateur, ce qui limite l'efficacité de l'annotation. Pour pallier ces limites, ByLabel propose une approche fondée sur des fragments de contours (edge fragments) visant à maximiser la précision de l'annotation tout en minimisant l'intervention humaine. Sur le plan méthodologique, les auteurs ont conduit une étude comparative utilisateur avec ByLabel et LabelMe, portant sur des images synthétiques et réelles, afin d'évaluer quantitativement le nombre de clics, le temps d'annotation et la précision de frontière, complétée par une évaluation qualitative sur des cas d'annotation typiques. Cette étude, menée auprès de 10 participants, a montré que ByLabel réduit le nombre de clics de 73 % et le temps d'annotation de 56 % par rapport à LabelMe, tout en améliorant la précision de frontière de 73 %, faisant passer l'erreur moyenne de 1,1 pixel à 0,3 pixel. Cette étude introduit ByLabel, un outil semi-automatique d'annotation d'images fondé sur la détection de contours et des algorithmes de segmentation, conçu pour remplacer l'annotation manuelle directe employée par des outils comme LabelMe. Une évaluation utilisateur comparative (N=10), menée sur des images synthétiques et réelles, montre que ByLabel réduit de 73% le nombre de clics nécessaires et de 56% le temps d'annotation par rapport à LabelMe. La précision de l'annotation est également améliorée de 73%, l'erreur moyenne de frontière passant de 1,1 pixel avec LabelMe à 0,3 pixel avec ByLabel. Les auteurs concluent que ByLabel surpasse LabelMe sur les plans du temps, de la précision et de l'expérience utilisateur, et que l'outil peut en outre être appliqué à l'annotation image par image de flux vidéo.


## Discussion


Cette étude introduit ByLabel, un outil semi-automatique d'annotation d'images fondé sur la détection de contours et des algorithmes de segmentation, conçu pour remplacer l'annotation manuelle directe employée par des outils comme LabelMe. Une évaluation utilisateur comparative (N=10), menée sur des images synthétiques et réelles, montre que ByLabel réduit de 73% le nombre de clics nécessaires et de 56% le temps d'annotation par rapport à LabelMe. La précision de l'annotation est également améliorée de 73%, l'erreur moyenne de frontière passant de 1,1 pixel avec LabelMe à 0,3 pixel avec ByLabel. Les auteurs concluent que ByLabel surpasse LabelMe sur les plans du temps, de la précision et de l'expérience utilisateur, et que l'outil peut en outre être appliqué à l'annotation image par image de flux vidéo.

L'article présente une synthèse des résultats obtenus avec ByLabel, un outil d'annotation semi-automatique basé sur la détection des contours. Les tests menés montrent que ByLabel améliore significativement l'efficacité et la précision de l'annotation par rapport à l'outil LabelMe, tout en offrant une meilleure expérience utilisateur. L'outil s'avère également applicable à l'annotation de flux vidéo, ce qui élargit son champ d'application. Ces résultats soulignent le potentiel de ByLabel dans le domaine de l'annotation d'images complexes.


## Insight


méthodologie: ByLabel est un outil d'annotation semi-automatique basé sur les fragments de contours, visant à minimiser l'intervention humaine tout en maximisant la précision des annotations.


## Raw_Bylabel


As we can see in Figure 1 and Figure 2, holes and occlusions often exist. Multiple boundaries or regions are necessary to describe these kinds of complicated targets. We take closed boundaries and the regions enclosed by them as "dual" representations of targets, since they can be determined by each other. Hence, we can label either boundaries or regions and generate the other one automatically. ByLabel is designed to label boundaries. Region masks are generated from the labeled boundaries. To achieve high annotation accuracy and efficiency, we propose to use automatically detected edge fragments instead of the manually sampled control points to describe object boundaries. Given an image, annotating a new object involves three steps, as illustrated in Figure 3. First, the edge features of the image are detected and split properly. Then, users are allowed to annotate boundaries interactively with well-designed keyboard and mouse interface. Finally, grouped boundaries, generated region m


## Quote


Instead of annotating images directly, ByLabel introduces edge detection and splitting algorithms to assist annotation, which greatly improves the annotation efficiency and accuracy.

In this paper we introduced a labeling tool multiple manual, semi-automatic, and fully automatic annotation techniques


## Raw_Interactive_Annotation


In ByLabel, one or multiple closed boundaries are employed to describe an object of arbitrary shape. Closed boundaries are defined by sequentially connected multiple edge fragments. In the annotation process, detected edge fragments are superimposed on the original image, and users sequentially select a subset of them to form the object boundaries. If there is a small gap, two successively selected edge fragments are connected with their two closest endpoints by a short straight line segment that is automatically added. Sometimes, not all of the object boundaries can be detected successfully. To address this problem, By-Label provides a "drawing" mode. Users can switch the labeling mode between "selecting" and "drawing" by press key "a". Similar to LabelMe, the "drawing" mode allows users to manually enter multiple control points to fit those missing arcs. After selecting all necessary fragments, users can click the middle button of the mouse (mouse wheel) to finish the labeling and cl
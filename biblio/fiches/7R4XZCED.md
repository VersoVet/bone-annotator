# Automated measurement of leg length discrepancy from infancy to adolescence based on cascaded LLDNet and comprehensive assessment.



## Resume


Automated measurement of leg length discrepancy from infancy to adolescence based on cascaded LLDNet and comprehensive assessment.

<h4>Background</h4>Deep learning (DL) has been suggested for the automated measurement of leg length discrepancy (LLD) on radiographs, which could free up time for pediatric radiologists to focus on value-adding duties. The purpose of our study was to develop a unified solution using DL for both automated LLD measurements and comprehensive assessments in a large and comprehensive radiographic dataset covering children at all stages, from infancy to adolescence, and with a wide range of diagnoses.<h4>Methods</h4>The bilateral femurs and tibias were segmented by a cascaded convolutional neural network (CNN), referred to as LLDNet. Each LLDNet was conducted through use of residual blocks to learn more abundant features, a residual convolutional block attention module (Res-CBAM) to integrate both spatial and channel attention mechanisms, and an attention gate structure to alleviate the semantic gap. The leg length was calculated by localizing anatomical landmarks and computing the distance

Automated diagnosis of flatfoot using cascaded convolutional neural network for angle measurements in weight-bearing lateral radiographs.

Diagnosis of flatfoot using a radiograph is subject to intra- and inter-observer variabilities. Here, we developed a cascade convolutional neural network (CNN)-based deep learning model (DLM) for an automated angle measurement for flatfoot diagnosis using landmark detection.

Anatomical landmark localization via convolutional neural networks for limb-length discrepancy measurements

Measurement of limb-length discrepancy (LLD) from a radiograph is a cognitively simple but time-consuming task.

Accuracy of artificial intelligence-assisted growth prediction in skeletal Class I preadolescent patients using serial lateral cephalograms for a 2-year growth interval.

To investigate the accuracy of artificial intelligence-assisted growth prediction using a convolutional neural network (CNN) algorithm and longitudinal lateral cephalograms (Lat-cephs).

SMANet: multi-region ensemble of convolutional neural network model for skeletal maturity assessment

Automated landmark identification for diagnosis of the deformity using a cascade convolutional neural network (FlatNet) on weight-bearing lateral radiographs of the foot.

Landmark detection in flatfoot radiographs is crucial in analyzing foot deformity. Here, we evaluated the accuracy and efficiency of the automated identification of flatfoot landmarks using a newly developed cascade convolutional neural network (CNN) algorithm, Flatfoot Landmarks AnnoTating Network (FlatNet). A total of 1200 consecutive weight-bearing lateral radiographs of the foot were acquired. The first 1050 radiographs were used as the training and tuning, and the following 150 radiographs were used as the test sets, respectively. An expert orthopedic surgeon (A) manually labeled ground truths for twenty-five anatomical landmarks. Two orthopedic surgeons (A and B, each with eight years of clinical experience) and a general physician (GP) independently identified the landmarks of the test sets using the same method. After two weeks, observers B and GP independently identified the landmarks once again using the developed deep learning CNN model (DLm). The X- and Y-coordinates and th

A Deep-Learning Aided Diagnostic System in Assessing Developmental Dysplasia of the Hip on Pediatric Pelvic Radiographs

<h4>Background</h4>Developmental dysplasia of the hip (DDH) is a common orthopedic disease in children. In clinical surgery, it is essential to quickly and accurately locate the exact position of the lesion, and there are still some controversies relating to DDH status. We adopt artificial intelligence (AI) to solve the above problems.<h4>Methods</h4>In this paper, automatic DDH measurements and classifications were achieved using a three-stage pipeline. In the first stage, we used Mask-RCNN to detect the local features of the image and segment the bony pelvis, including the ilium, pubis, ischium, and femoral heads. For the second stage, local image patches focused on semantically related areas for DDH landmarks were extracted by high-resolution network (HRNet). In the third stage, some radiographic results are obtained. In the above process, we used 1,265 patient x-ray samples as the training set and 133 samples from two other medical institutions as the verification set. The results

Deep learning-based automated measurement of hip key angles and auxiliary diagnosis of developmental dysplasia of the hip

Microwave Tomography with phaseless data on the calcaneus by means of artificial neural networks

The aim of this study is to use a Multilayer Perceptron (MLP) Artificial Neural Network (ANN) for phaseless imaging the human heel (modeled as a bilayer dielectric media: bone and surrounding tissue) and the calcaneus cross-section size and location using a two dimensional (2D) microwave tomographic array. Computer simulations were performed over 2D dielectric maps inspired by Computed Tomography (CT) images of human heels for training and testing the MLP. A morphometric analysis was performed to account for the scatterer shape influence on the results. A robustness analysis was also conducted in order to study the MLP performance in noisy conditions. The standard deviations of the relative percentage errors on estimating the dielectric properties of the calcaneus bone were relatively high. Regarding the calcaneus surrounding tissue, the dielectric parameters estimations are better, with relative percentage error standard deviations up to $\approx$ 15 %. The location and size of the ca

Accuracy and clinical validity of automated cephalometric analysis using convolutional neural networks.

This study aimed to assess the error range of cephalometric measurements based on the landmarks detected using cascaded CNNs and determine how horizontal and vertical positional errors of individual landmarks affect lateral cephalometric measurements.

Bone Lengthening with a Motorized Intramedullary Nail in 34 Patients with Posttraumatic Limb Length Discrepancies.

The Fitbone<sup>®</sup> motorized nail system has been used to correct limb length discrepancies (LLD) for several years. This study focuses on its application in posttraumatic limb lengthening surgery, its outcome and challenges.<h4>Materials and methods</h4>A prospective, single center study was conducted between 2010 and 2019 in patients treated with motorized lengthening nails. The inclusion criteria were symptomatic LLD of 20 mm or more. An imaging analysis was done using TraumaCad<sup>®</sup> software (Brainlab AG, Munich, Germany) to compare frontal alignment angles and limb length discrepancy (LLD) on preoperative and latest follow-up radiographs of the lower limbs.<h4>Results</h4>Thirty-four patients were included with a mean age of 28.8 ± 9.7 years, a mean follow-up of 27.8 ± 13 months and a mean hospital stay of 4.4 ± 1.7 days. The mean LLD was 44 ± 18 mm in 29 femoral and 32 ± 8 mm in 4 tibial cases, which was reduced to less than 10 mm in 25/34 (74%) patients. The mean hea

Automated measurement of diagnostic angles for hip dysplasia

LiDSCUNet++: A lightweight depth separable convolutional UNet++ for vertebral column segmentation and spondylosis detection.

Accurate computer-aided diagnosis systems rely on precise segmentation of the vertebral column to assist physicians in diagnosing various disorders. However, segmenting spinal disks and bones becomes challenging in the presence of abnormalities and complex anatomical structures. While Deep Convolutional Neural Networks (DCNNs) achieve remarkable results in medical image segmentation, their performance is limited by data insufficiency and the high computational complexity of existing solutions. This paper introduces LiDSCUNet++, a lightweight deep learning framework based on depthwise-separable and pointwise convolutions integrated with UNet++ for vertebral column segmentation. The model segments vertebral anomalies from dog radiographs, and the results are further processed by YOLOv8 for automated detection of Spondylosis Deformans. LiDSCUNet++ delivers comparable segmentation performance while significantly reducing trainable parameters, memory usage, energy consumption, and computati

Joint Landmark and Structure Learning for Automatic Evaluation of Developmental Dysplasia of the Hip


## Insight


methodology: Comparativement à l'algorithme de segmentation automatique proposé par Zheng et al., limité par un petit jeu de données et l'exclusion des patients avec matériel orthopédique ou dysplasie squelettique, l'approche par localisation de repères anatomiques a atteint une précision légèrement supérieure pour la longueur du membre (0,30 cm contre 0,50 cm) et la LLD (0,36 cm contre 0,49 cm).

methodology: FlatNet est un réseau de neurones convolutifs en cascade développé pour l'identification entièrement automatisée de repères anatomiques sur des radiographies latérales du pied en charge, dans un contexte où aucune méthode de deep learning n'avait été appliquée à la détection de repères pour le diagnostic du pied plat.


## Quote


SMANet: multi-region ensemble of convolutional neural network model for skeletal maturity assessment


## Synthese


Cette étude rétrospective monocentrique, approuvée par le comité d'éthique institutionnel et menée sans recueil de consentement éclairé, porte sur le développement et l'évaluation systématique d'un réseau de neurones convolutionnel (CNN) destiné à la localisation de repères anatomiques pour la mesure automatisée de la discrépance de longueur des membres (LLD) à partir de radiographies EOS des membres inférieurs. Les auteurs justifient cette approche par le caractère chronophage mais méthodologiquement simple de la mesure manuelle de la LLD, une tâche jugée particulièrement adaptée à l'automatisation par apprentissage profond. Le modèle proposé s'appuie sur une régression de heatmaps 2D pour identifier six repères anatomiques bilatéraux (sommet de la tête fémorale, condyle fémoral médial, centre du plafond tibial) permettant d'en dériver les longueurs osseuses et la LLD. Appliqué à une cohorte de 504 patients, le CNN a produit des longueurs osseuses fortement corrélées à la vérité-terrain, avec une concordance supérieure à celle observée entre la vérité-terrain et les mesures issues des comptes-rendus radiologiques standards. Cette approche par localisation de repères, déjà validée dans d'autres contextes d'imagerie musculosquelettique tels que l'évaluation de la scoliose, n'avait jusqu'alors jamais été appliquée à la prédiction de la LLD à partir de radiographies.

Cet article présente SMANet, un modèle d'apprentissage profond fondé sur un ensemble de réseaux de neurones convolutifs multi-régions destiné à l'évaluation automatisée de la maturité squelettique chez l'enfant. Les données d'entraînement proviennent de radiographies postéro-antérieures de la main et du poignet non dominants acquises chez des enfants sains âgés de 3 à 18 ans, recrutés en maternelle, école primaire, collège et lycée. L'acquisition a été réalisée à l'aide d'une unité mobile de radiographie X équipée d'un blindage, selon un protocole standardisé centré sur la tête de l'os métacarpien III, avec une distance de projection de 70 cm et des paramètres techniques fixes (60–70 kV, 0,20 mAs, 300 mm × 300 mm, 500 ms). Cette standardisation du protocole d'imagerie vise à garantir la reproductibilité et la comparabilité des clichés utilisés pour l'entraînement et la validation du modèle. L'extrait disponible met l'accent sur la constitution de la cohorte et le protocole d'acquisition radiographique plutôt que sur les performances chiffrées du modèle SMANet.

L'évaluation de la déformation du pied plat repose classiquement sur la mesure d'angles radiographiques (talo-premier métatarsien, talo-calcanéen, pitch calcanéen) tracés à partir de repères anatomiques sur des radiographies latérales du pied en charge, examen considéré comme la référence diagnostique. La fiabilité de ces angles dépend directement de la précision d'identification des repères tarsiens et métatarsiens, un processus manuel sujet à variabilité. Les auteurs ont développé FlatNet, un réseau de neurones convolutifs en cascade destiné à automatiser entièrement la détection de ces repères, alors qu'aucune approche de deep learning n'avait auparavant été appliquée à cette tâche pour les radiographies orthopédiques du pied plat. L'étude, menée sur 1200 sujets, visait à évaluer la précision et l'efficience de FlatNet, ainsi que ses fiabilités intra- et inter-observateur, en comparaison avec des observateurs humains, complétées par des études d'ablation. Cette étude démontre que le modèle FlatNet, un CNN en cascade, identifie automatiquement 25 repères anatomiques sur des radiographies latérales du pied en charge avec une précision et une fiabilité supérieures à celles d'observateurs humains, y compris un chirurgien expérimenté. L'ajout du module d'attention SCSE au U-Net de seconde étape a permis une amélioration statistiquement significative de la performance (0,12 mm en moyenne), tandis que la modification du backbone de l'encodeur n'a apporté qu'un gain marginal (0,04 mm) par rapport au modèle Ceph de référence. Comparé à l'algorithme FPAM, FlatNet présente une variance nettement plus faible, ce qui s'explique par sa capacité à traiter indifféremment les images de pied gauche et droit, contrairement aux architectures optimisées pour des radiographies orientées de façon constante comme les céphalométries. Surtout, l'utilisation du guidage par repères automatisés (DLm) a permis d'améliorer la fiabilité inter-observateur humaine dans 38 des 46 mesures évaluées (ICC), suggérant un bénéfice clinique direct au-delà de la seule performance autonome de l'algorithme. Les auteurs concluent que ce modèle en cascade constitue une méthode entièrement automatisée applicable au dépistage du pied plat, notamment dans le contexte du système de conscription coréen où l'homogénéité diagnostique entre observateurs est cruciale.

L'étude vise à constituer une base de données radiographiques standardisée de la main et du poignet chez l'enfant sain, destinée à l'entraînement et à l'évaluation d'un modèle d'ensemble de réseaux de neurones convolutifs multi-régions (SMANet) pour l'évaluation automatisée de la maturité squelettique.


## Methodologie


Cette étude rétrospective monocentrique, approuvée par le comité d'éthique institutionnel et menée sans recueil de consentement éclairé, porte sur le développement et l'évaluation systématique d'un réseau de neurones convolutionnel (CNN) destiné à la localisation de repères anatomiques pour la mesure automatisée de la discrépance de longueur des membres (LLD) à partir de radiographies EOS des membres inférieurs. Les auteurs justifient cette approche par le caractère chronophage mais méthodologiquement simple de la mesure manuelle de la LLD, une tâche jugée particulièrement adaptée à l'automatisation par apprentissage profond. Le modèle proposé s'appuie sur une régression de heatmaps 2D pour identifier six repères anatomiques bilatéraux (sommet de la tête fémorale, condyle fémoral médial, centre du plafond tibial) permettant d'en dériver les longueurs osseuses et la LLD. Appliqué à une cohorte de 504 patients, le CNN a produit des longueurs osseuses fortement corrélées à la vérité-terrain, avec une concordance supérieure à celle observée entre la vérité-terrain et les mesures issues des comptes-rendus radiologiques standards. Cette approche par localisation de repères, déjà validée dans d'autres contextes d'imagerie musculosquelettique tels que l'évaluation de la scoliose, n'avait jusqu'alors jamais été appliquée à la prédiction de la LLD à partir de radiographies.


## Conclusion


Un modèle de régression de heatmaps basé sur un CNN a été proposé pour prédire la LLD à partir de radiographies complètes des membres inférieurs L'algorithme a démontré sa capacité à évaluer des radiographies d'enfants et d'adolescents présentant un large éventail de diagnostics, de déformations squelettiques complexes et de matériel orthopédique en place L'évaluation systématique du CNN prototype a montré des performances prometteuses Ces résultats encourageants offrent la possibilité d'utiliser un algorithme informatique pour prédire automatiquement la LLD à partir de radiographies complètes des membres inférieurs


## Raw_Consistency_Across_A_Large_Discovery_Cohort


approaches for all skeletal measures. No significant difference was detected for the tibia length measurement, and only a slight but significant difference was observed for femur length (Figure 4g,h). In contrast, the automated approach significantly reduced the variance in pelvic length residual measures compared to the manual approach (Figure 4i). These results highlight the added precision for which the automated method reliably segments skeletal features and reduces variability introduced by manual measurements.

nsights into skeletal development. (d-f) Plot of (d) tibia, (e) femur, and (f) pelvic length residuals following adjustment for age and gender. Smoothing lines demonstrate that the automated method (solid line) results are similar to the manual method (dashed line) for tibia and femur lengths but are systematically reduced for pelvic length. Male (M) and female (F) are shown separately. (g-i) Density plots of (g) tibia, (h) femur, and (i) pelvic length residuals using the automated (solid line) and manual (dashed line) methods. Statistically significant differences in the variances between both methods were evaluated using the F-test. (j) Plot showing statistical significance following linkage analysis of nine alleles in eight genes associated with variations in the tibia (circle), femur (triangle), or pelvic (square) length using either the manual (left) or automated (right) method. Phenotypes with improved statistical significance using the automated method are shown in green.


## Raw_Region_Proposal


, where p is a displacement step, which can be estimated using a validation set (see, section 4.2). The procedure described above is repeated for each leg.
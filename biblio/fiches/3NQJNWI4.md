# Labelling instructions matter in biomedical image analysis



## Resume


Labelling instructions matter in biomedical image analysis

AbstractBiomedical image analysis algorithm validation depends on high-quality annotation of reference datasets, for which labelling instructions are key. Despite their importance, their optimization remains largely unexplored. Here we present a systematic study of labelling instructions and their impact on annotation quality in the field. Through comprehensive examination of professional practice and international competitions registered at the Medical Image Computing and Computer Assisted Intervention Society, the largest international society in the biomedical imaging field, we uncovered a discrepancy between annotators’ needs for labelling instructions and their current quality and availability. On the basis of an analysis of 14,040 images annotated by 156 annotators from four professional annotation companies and 708 Amazon Mechanical Turk crowdworkers using instructions with different information density levels, we further found that including exemplary images substantially boosts annotation performance compared with text-only descriptions, while solely extending text descriptions does not. Finally, professional annotators constantly outperform Amazon Mechanical Turk crowdworkers. Our study raises awareness for the need of quality standards in biomedical image analysis labelling instructions.

Labeling instructions matter in biomedical image analysis

PDF - Labeling instructions matter in biomedical image a...

Biomedical image analysis algorithm validation depends on high-quality annotation of reference datasets, for which labeling instructions are key. Despite their importance, their optimization remains largely unexplored. Here, we present the first systematic study of labeling instructions and their impact on annotation quality in the field. Through comprehensive examination of professional practice and international competitions registered at the MICCAI Society, we uncovered a discrepancy between annotators' needs for labeling instructions and their current quality and availability. Based on an analysis of 14,040 images annotated by 156 annotators from four professional companies and 708 Amazon Mechanical Turk (MTurk) crowdworkers using instructions with different information density levels, we further found that including exemplary images significantly boosts annotation performance compared to text-only descriptions, while solely extending text descriptions does not. Finally, professional annotators constantly outperform MTurk crowdworkers. Our study raises awareness for the need of quality standards in biomedical image analysis labeling instructions.

PDF - Labelling instructions matter in biomedical image ...

Biomedical image analysis algorithm validation depends on high-quality annotation of reference datasets, for which labelling instructions are key. Despite their importance, their optimization remains largely unexplored.Here we present a systematic study of labelling instructions and their impact on annotation quality in the field. Through comprehensive examination of professional practice and international competitions registered at the Medical Image Computing and Computer Assisted Intervention Society, the largest international society in the biomedical imaging field, we uncovered a discrepancy between annotators' needs for labelling instructions and their current quality and availability. On the basis of an analysis of 14,040 images annotated by 156 annotators from four professional annotation companies and 708 Amazon Mechanical Turk crowdworkers using instructions with different information density levels, we further found that including exemplary images substantially boosts annotation performance compared with text-only descriptions, while solely extending text descriptions does not. Finally, professional annotators constantly outperform Amazon Mechanical Turk crowdworkers. Our study raises awareness for the need of quality standards in biomedical image analysis labelling instructions.Machine learning (ML) is in the process of revolutionizing medicine, with deep learning (DL) as a key enabling technology 1 . High-quality annotated datasets are a critical bottleneck for supervised DL, and the quality of the annotated data is crucial for algorithm performance 2-5 . Recent work reflects an increasing awareness of widespread problems in commonly used image benchmarks, which are subject to errors 6,7 and biases 8,9 , and calls for a fundamental change in dataset culture 10 . Annotation-related problems may be particularly relevant in the field of biomedical image analysis, where data are typically sparse 11 , inter-rater variability is naturally high 12,13 , labelling ambiguities occur 14 and medical experts have their individual style of annotations 13,15 .In addition to these limitations, domain expert resources are typically limited and costly 13 . As a result, an increasingly popular approach to generating image annotations involves outsourcing the labelling task to crowdsourcing platforms 16,17 or professional annotation companies 11 . Historically, outsourcing was first performed on general labour markets such as Amazon Mechanical Turk (MTurk) 18 , which is still the predominant choice in health research 17 . With rising demand

Medical Image Annotation

A survey of image labelling for computer vision applications

Annotating Medical Image Data

Reliable Label-Efficient Learning for Biomedical Image Recognition.

The use of deep neural networks for biomedical image analysis requires a sufficient number of labeled datasets. To acquire accurate labels as the gold standard, multiple observers with specific expertise are required for both annotation and proofreading. This process can be time-consuming and labor-intensive, making high-quality, and large-annotated biomedical datasets difficult. To address this problem, we propose a deep active learning framework that enables the active selection of both informative queries and reliable experts. To measure the uncertainty of the unlabeled data, a dropout-based strategy is integrated with a similarity criterion for both data selection and random error elimination. To select the reliable labelers, we adopt an expertise estimator to learn the expertise levels of labelers via offline-testing and online consistency evaluation. The proposed method is applied to classification tasks on two types of medical images including confocal endomicroscopy images and

Labeling confidence for uncertainty-aware histology image classification


## Raw_Professional_Annotators_Request_Better_Labeling_Instructions


In current biomedical image analysis practice, labeling instructions are thus often neither of sufficient quality, nor are they appropriately reported and valued in the scientific community. Both issues negatively impact scientific quality in the field.

Despite their apparent importance, earlier research revealed that labeling instructions are typically not provided and/or reported in the field of biomedical image analysis [28]. This even holds true for international image analysis competitions although these can be expected to provide particularly high quality with respect to validation standards. To address this issue, the Medical Image Computing and Computer Assisted Intervention Society (MICCAI), the largest international society in the field, took action and developed a comprehensive reporting guideline [31] for biomedical image analysis competitions. The guideline comprises an entire paragraph on reporting the annotation process, including the labeling instructions. Prior to conducting a competition in the scope of a MICCAI conference, researchers must put the report for their competition online [50] to foster transparency and reproducibility, and to prevent cheating [44]. To capture the state of the art regarding labeling instr


## Raw_The_Importance_Of_Labelling_Instructions_May_Be_Underrated


In current biomedical image analysis practice, labelling instructions are thus often neither of sufficient quality, nor are they appropriately reported and valued in the scientific community. Both issues negatively impact scientific quality in the field.

Despite their apparent importance, earlier research revealed that labelling instructions are typically not provided and/or reported in the field of biomedical image analysis 40 . This even holds true for international image analysis competitions, although these can be expected to provide particularly high quality with respect to validation standards. To address this issue, the Medical Image Computing and Computer Assisted Intervention Society (MICCAI), the largest international society in the field, took action and developed a comprehensive reporting guideline 39 for biomedical image analysis competitions. The guideline comprises an entire paragraph on reporting the annotation process, including the labelling instructions. Before conducting a competition in the scope of a MICCAI conference, researchers must put the report for their competition online 41 to foster transparency and reproducibility, and to prevent cheating 42 . To capture the state of the art regarding labelling instructi


## Raw_Discussion


Even though this paper focuses on labelling instructions associated with biomedical image analysis, we believe that the findings can be translated to other research fields, and to crowdsourced data annotation in general. We expect the impact to go beyond academia because industrial production ML projects by nature depend on a pre-defined level of annotation quality to obtain the required algorithm performance level. Consequently, it stands to reason that more effort and monetary resources should especially be invested in developing labelling instructions in industry 13 .

Even though this paper focuses on labeling instructions associated with biomedical image analysis, we believe that the findings can be translated to other research fields, and to crowdsourced data annotation in general. We expect the impact to go beyond academia because industrial production ML projects by nature depend on a predefined level of annotation quality in order to obtain the required algorithm performance level. Consequently, it stands to reason that more effort and monetary resources should especially be invested in developing labeling instructions in industry [13].

To our knowledge, this study is the first to quantitatively and critically examine the role of labeling instructions in professional and crowdsourced annotation work. We were able to uncover a major discrepancy between their importance and quality/availability, and determine which type of labeling instructions is the most effective. While labeling instructions play a crucial role in the creation of biomedical image analysis datasets, current common practice is insufficient and neither meets the requirements of industry (e.g. in creating large-scale datasets), nor those of academia (e.g. in hosting competitions) (cf. Fig. 1a). Notably, professional annotators demand a higher time and resource commitment from the creators of labeling instructions. Furthermore, they identify current labeling instructions as a main cause for annotation delay and rework (cf. Fig. 2a). Interestingly, we found that extended text descriptions do not necessarily boost annotation performance compared to minimal

To our knowledge, this study is the first to quantitatively and critically examine the role of labelling instructions in professional and crowdsourced annotation work. We were able to uncover a major discrepancy between their importance and quality/availability, and determine which type of labelling instructions is the most effective. While labelling instructions play a crucial role in the creation of biomedical image analysis datasets, current common practice is insufficient and neither meets the requirements of industry (for example, in creating large-scale datasets) nor those of academia (for example, in hosting competitions) (Fig. 2c). Notably, professional annotators demand a higher time and resource commitment from the creators of labelling instructions. Furthermore, they identify current labelling instructions as a main cause for annotation delay and rework (Fig. 2a). Interestingly, we found that extended text descriptions do not necessarily boost annotation performance compared

One of the key implications of our findings is that there is a huge discrepancy between the potential impact of labeling instructions on generating the desired annotations and their role in current (research) practice. Our study shows that scope and specific design choices of labeling instructions play a major role in generating the desired annotations. Among other contributing factors such as prior annotation expertise or training, labeling instructions may thus determine the attention to detail that annotators pay to annotating challenging images. The importance of this is amplified in cases of datasets becoming increasingly complex and diversified over time, where more and more challenging data points are added due to initial prediction difficulties of the ML model. Consequently, researchers and practitioners alike should ensure proper representation of the necessary information in their labeling instructions, extend them if needed, and invest the necessary time to produce informati

One of the key implications of our findings is that there is a huge discrepancy between the potential impact of labelling instructions on generating the desired annotations and their role in current (research) practice. Our study shows that scope and specific design choices of labelling instructions play a major role in generating the desired annotations. Among other contributing factors such as prior annotation expertise or training, labelling instructions may thus determine the attention to detail that annotators pay to annotating challenging images. The importance of this is amplified in cases of datasets becoming increasingly complex and diversified over time, where more and more challenging data points are added due to initial prediction difficulties of the ML model. Consequently, researchers and practitioners alike should ensure proper representation of the necessary information in their labelling instructions, extend them if needed and invest the necessary time to produce inform


## Raw_Results


Given the lack of (1) awareness of the importance of labelling instructions and (2) quantitative research investigating how to best perform the labelling, we initiated our study by systematically analysing the perspective and work characteristics of professional annotators, and common practice of labelling instructions in leading biomedical imaging competitions. Subsequently, we investigated the impact of labelling instructions with varying levels of information density on the annotation quality, and the effect of different annotator types on biomedical imaging data.

Given the lack of (1) awareness of the importance of labeling instructions and (2) quantitative research investigating how to best perform the labeling, we initiated our study by systematically analyzing the perspective and work characteristics of professional annotators, and common practice of labeling instructions in leading biomedical imaging competitions. Subsequently, we investigated the impact of labeling instructions with varying levels of information density on the annotation quality, and the effect of different annotator types on biomedical imaging data.


## Quote


Given the lack of (1) awareness of the importance of labeling instructions and (2) quantitative research investigating how to best perform the labeling, we initiated our study by systematically analyzing the perspective and work characteristics of professional annotators, and common practice of labeling instructions in leading biomedical imaging competitions.

Subsequently, we investigated the impact of labeling instructions with varying levels of information density on the annotation quality, and the effect of different annotator types on biomedical imaging data.

Subsequently, we investigated the impact of labelling instructions with varying levels of information density on the annotation quality, and the effect of different annotator types on biomedical imaging data.

Both random and expertise errors are inevitable during the labeling of medical images, leading to the difficulties on designing the active selection methods for model training.


## Conclusion


Les instructions d'annotation (labelling instructions) jouent un rôle crucial dans la qualité des jeux de données d'analyse d'images biomédicales, mais leur qualité et leur disponibilité dans la pratique courante sont très insuffisantes (76 % des compétitions MICCAI récentes ne les ont pas rapportées). L'ajout d'images (exemples visuels) aux instructions améliore nettement la performance d'annotation chez tous les prestataires, surtout sur les images ambiguës ou difficiles, alors que des descriptions textuelles étendues ne sont pas nécessairement meilleures que des descriptions textuelles minimales. Les annotateurs d'entreprises professionnelles fournissent des annotations de bien meilleure qualité que ceux de MTurk, quel que soit le type d'instructions. Les annotateurs professionnels identifient les instructions d'annotation actuelles comme une cause principale de retards et de reprises, et demandent davantage de temps et de ressources de la part de leurs créateurs. Les créateurs de jeux de données et organisateurs de compétitions devraient publier leurs instructions d'annotation (condition de vérification et de reproductibilité) et les élaborer de manière itérative, en partageant plutôt plus que moins d'informations. Les erreurs d'annotation, notamment dans les jeux de test, ont des conséquences sur tout le cycle de vie d'un système de ML (sélection de modèle, validation, certification, déploiement) ; améliorer les instructions réduit ces erreurs. Les auteurs anticipent que les résultats sont transposables à d'autres domaines et à l'annotation par crowdsourcing en général, et prévoient l'établissement de standards de qualité pour les instructions d'annotation.


## Table


Tableau: | The field of biomedical image analysis suffers from a notable discrepancy between the needs of those annotating the data and the actual availability of labelling instructions (if any). a, Professional
|  |  |  |  |  |  | Needs | Availability |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a | Survey: Annotation-related statements |  | b |  | Survey: Problem causes in daily annotation work | c Analysis: Labelling instructions availability |
| 0% | 20% Pictures improve understanding? 40% 60% Extended text improves understanding? 80% Unclear instructions cause rework? Unclear instructions cause delay? | 100% | % of annotators mentioning specific | problem causes | 0% 10% 20% 30% 40% 50% |
|  | Always | Often | Sometimes | Rarely |  |  | Instructions | Data | Training | Labelling instructions are published |
|  | Never | Do not understand the statement |  |  |  | Concentration | Tooling | Infrastructure | Labelling instructions are not published |
| Fig. 2 annotators agree | for problems related to their daily annotation work, followed by concentration issues and poor input data. Answers for a and b were processed from 298 annotators from five annotation companies. c, Seventy-six per cent of the recent |
| that unclear instructions consistently cause delay and rework. Comprehensive | MICCAI conference competition tasks, matching the inclusion criteria, do not |
| text descriptions and images are perceived to improve annotation quality. | report any labelling instructions. The analysis includes all 96 registered MICCAI |
| b, Professional annotators attribute labelling instructions as the primary cause | competition tasks between 2020 and 2021. |


## Raw_Definitions


Labelling instruction: A document or tool that specifies how to correctly label (imaging) data. The different types of labelling instructions are defined below and presented in greater detail in Supplementary Notes 6-8.


## Raw_Competition_Analysis


Our goal was to capture the current handling of labeling instructions in biomedical image analysis. Thus, we included all MICCAI registered competitions 1 which were published until the end of 2021. This resulted in a list of 53 competitions with 96 competition tasks. Two engineers with a proven history in reviewing competitions rated all submitted standardized competition design documents of the individual competition tasks as to whether a labeling instruction was provided by the competition task. In addition, ambiguous cases were marked as such. This resulted in an inter-rater agreement of 90.6%. Contradictionary ratings were mainly cases where both raters marked the competition task as ambiguous and were solved by an independent third engineer with a proven history in reviewing competitions. 20 competition tasks were excluded as not applicable in the process, as they provided a valid reasoning why labeling instructions cannot be provided. An example is the Medical Out-of-Distributio


## Resultats


Face à un déficit de sensibilisation à l'importance des instructions d'étiquetage et à une absence de recherche quantitative sur leur conception optimale, les auteurs ont d'abord caractérisé les perspectives et pratiques de travail d'annotateurs professionnels, ainsi que les usages courants concernant les instructions d'étiquetage dans les compétitions majeures d'imagerie biomédicale. Ils ont ensuite évalué l'impact d'instructions présentant différents niveaux de densité informationnelle sur la qualité des annotations produites. Enfin, l'effet du type d'annotateur sur la qualité des annotations de données d'imagerie biomédicale a été examiné. Sur le plan méthodologique, chacun des cinq prestataires d'annotation a fait annoter les mêmes images de façon successive selon un ordre fixe d'instructions, en mobilisant des annotateurs distincts pour chaque condition: instructions textuelles minimales, instructions textuelles étendues, puis instructions textuelles étendues accompagnées d'images.
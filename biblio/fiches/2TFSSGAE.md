# A Comprehensive Systematic Review of YOLO for Medical Object Detection (2018 to 2023)



## Resume


A Comprehensive Systematic Review of YOLO for Medical Object Detection (2018 to 2023)

PDF - A Comprehensive Systematic Review of YOLO for Medi...

YOLO (You Only Look Once) is an extensively utilized object detection algorithm that has found applications in various medical object detection tasks. This has been accompanied by the emergence of numerous novel variants in recent years, such as YOLOv7 and YOLOv8. This study encompasses a systematic exploration of the PubMed database to identify peer-reviewed articles published between 2018 and 2023. The search procedure found 124 relevant studies that employed YOLO for diverse tasks including lesion detection, skin lesion classification, retinal abnormality identification, cardiac abnormality detection, brain tumor segmentation, and personal protective equipment detection. The findings demonstrated the effectiveness of YOLO in outperforming alternative existing methods for these tasks. However, the review also unveiled certain limitations, such as well-balanced and annotated datasets, and the high computational demands. To conclude, the review highlights the identified research gaps and proposes future directions for leveraging the potential of YOLO for medical object detection.


## Quote


This paper seeks to assemble a comprehensive compilation of relevant studies focusing on YOLO in the medical domain, covering the period from 2018 to 2023.

we focused on the YOLO architecture, its evolution, and applications for three key medical applications; medical images, personal protective equipment detection, and surgical procedures.


## Discussion


Cette revue systématique, basée sur 124 articles publiés entre 2018 et 2023, met en évidence l'application étendue de YOLO dans divers domaines médicaux tels que la détection de tumeurs, la radiologie ou la chirurgie. Bien que YOLO améliore l'efficacité et la précision des diagnostics, des défis liés à sa sensibilité aux échelles d'objets, à la détection des petits objets ou encore à l'utilisation des ressources computationnelles persistent. Des considérations éthiques, notamment la confidentialité des données et les biais algorithmiques, doivent également être prises en compte dans le développement futur de ces systèmes.

Cette revue systématique de la littérature, menée selon les recommandations PRISMA et portant sur 124 publications indexées dans PubMed entre 2018 et 2023, analyse l’usage de YOLO pour la détection d’objets dans diverses applications médicales, notamment la détection tumorale, la médecine transfusionnelle, la COVID-19, le cancer colorectal, la radiologie, le cancer du larynx, la chirurgie des parathyroïdes et la reconnaissance des veines du dos de la main. Les résultats indiquent que YOLO améliore l’efficacité et la précision des diagnostics et des procédures, en permettant une identification et une localisation rapides de pathologies, avec un impact rapporté sur les délais de diagnostic et de traitement. Les auteurs soulignent toutefois plusieurs limites méthodologiques (restriction à PubMed ; périmètre limité à la détection d’objets sur images médicales, équipements de protection individuelle et procédures chirurgicales) ainsi que des défis techniques (sensibilité à l’échelle des objets, détection d’objets petits ou occlus, exigences computationnelles) et éthiques (confidentialité des données, biais algorithmiques), justifiant la poursuite des travaux de recherche et de développement.

À l'occasion du dixième anniversaire de YOLO en 2025, cette revue technique retrace la trajectoire de ce framework de détection d'objets depuis sa formulation originale jusqu'à ses itérations les plus récentes (YOLOv1 à YOLOv13). L'analyse met en évidence une évolution marquée par la consolidation autour d'une conception efficace, un raffinement architectural continu et une adaptabilité croissante aux contraintes de déploiement, avec pour jalons majeurs la transition vers des mécanismes sans ancres et la standardisation de variantes modulables selon l'échelle. La tendance architecturale la plus constante demeure la priorisation de l'inférence en temps réel couplée à une optimisation tenant compte du matériel cible, un équilibre qui explique la pérennité de YOLO tant dans la recherche académique que dans les applications industrielles. Les développements futurs devraient s'orienter vers l'intégration de composants fondés sur l'attention, la transition vers des systèmes multimodaux combinant entrées visuelles et linguistiques, ainsi qu'une diversification des pratiques d'évaluation par benchmarks. Ces orientations suggèrent un dépassement progressif du cadre classique de la détection d'objets au profit d'une compréhension visuelle plus adaptative, sémantiquement enrichie et sensible au contexte.


## Raw_Full_Text


etecting vehicles, pedestrians,
traffic lights, and lane markings. While it acknowledges
architectural evolution, the treatment remains synthetic and
shifts quickly toward application scenarios. Similarly, [11]
provides a systematic review of YOLO in medical object
detection between 2018 and 2023, considering tasks such as
lesion or tumor detection and surgical instrument recognition.
Although the paper briefly mentions architectural aspects, the
discussion is cursory, limited to PubMed as the sole source,
and largely descriptive rather than critical. In the agricultural
domain, [17] presents a review of YOLO applications across
versions up to YOLO-NAS, but again, the architectural
overview is short and the focus rests primarily on agricultural
tasks. Moreover, its reliance on Scopus alone constrains the
breadth of coverage. These surveys demonstrate the relevance
of YOLO across domains, but they lack the depth, breadth,
and architectural analysis required for a unified technical
revie

nmental
monitoring, and industrial automation. This cross-domain
expansion is not merely a consequence of popularity, but
a reflection of YOLO’s ability to balance performance and
usability across heterogeneous contexts.
Rather than approaching saturation, YOLO appears to
continue evolving in response to increasingly specific oper-
ational demands. Its role has shifted from that of an object
detector to a foundational component within task-oriented
visual systems. Looking ahead, YOLO is expected to expand
into sectors where object detection has traditionally played
a minor role, and to adapt further to support more complex
pipelines that combine detection with reasoning, tracking,
or interaction. This trajectory suggests that YOLO will likely
remain a central element in the development of real-time,
domain-adaptive visual intelligence.
IX. CONCLUSION
The year 2025 marks a milestone in the field of object
detection, as it coincides with the tenth anniversary of
YOLO, one of the most inf

L. T. Ramos, A. D. Sappa: Decade of You Only Look Once (YOLO) for Object Detection: A Review
FIGURE 1. Evolution of the number of publications related to YOLO
from 2015 to 2025 (as of June). Data from Google Scholar using advanced
search: allintitle: ‘YOLO’ OR ‘You Only Look Once.’.
The introduction of YOLO marked a turning point in object
detection, offering a balance between accuracy and efficiency
that had not been previously achieved by existing approaches.
Its design principles resonated strongly across both academic
and industrial communities. As a result, YOLO has not
only remained relevant over time but has also evolved
through successive versions, each introducing architectural
modifications aimed at improving speed, accuracy, and
robustness across different deployment scenarios.
The first version of YOLO was introduced in 2015.
At the time of developing this work, in 2025, ten years
have passed since its initial release. During this period,
YOLO has steadily consolidated its

ystematic review of YOLO for medical object detection (2018 to 2023),’’
IEEE Access, vol. 12, pp. 57815–57836, 2024.
[12] I. Pacal, A. Karaman, D. Karaboga, B. Akay, A. Basturk, U. Nalbantoglu,
and S. Coskun, ‘‘An efficient real-time colonic polyp detection with
YOLO algorithms trained by using negative samples and large datasets,’’
Comput. Biol. Med., vol. 141, Feb. 2022, Art. no. 105031.
[13] W.-Y. Hsu and W.-Y. Lin, ‘‘Ratio-and-scale-aware YOLO for pedestrian
detection,’’ IEEE Trans. Image Process., vol. 30, pp. 934–947, 2021.
[14] M. Hussain, ‘‘YOLOv1 to v8: Unveiling each variant—A comprehensive
review of YOLO,’’ IEEE Access, vol. 12, pp. 42816–42833, 2024.
[15] G. H. Aly, M. Marey, S. A. El-Sayed, and M. F. Tolba, ‘‘YOLO based
breast masses detection and classification in full-field digital mammo-
grams,’’ Comput. Methods Programs Biomed., vol. 200, Mar. 2021,
Art. no. 105823.
[16] J. Wei, A. As’arry, K. A. Md Rezali, M. Z. M. Yusoff, H. Ma, and K.
Zhang, ‘‘A review of YOLO algor


## Synthese


Cette revue systématique, menée selon les recommandations PRISMA, a inclus 124 études publiées entre 2018 et 2023, portant sur l'application de l'algorithme YOLO dans six domaines médicaux distincts. L'objectif principal était d'analyser les performances, les limites et les applications spécifiques de YOLO dans le domaine médical, notamment en imagerie médicale, en détection d'équipements de protection personnelle et en chirurgie. Les auteurs soulignent que cette revue constitue la première synthèse approfondie couvrant trois applications clés de YOLO dans le domaine médical. Cette revue systématique, basée sur 124 articles publiés entre 2018 et 2023, met en évidence l'application étendue de YOLO dans divers domaines médicaux tels que la détection de tumeurs, la radiologie ou la chirurgie. Bien que YOLO améliore l'efficacité et la précision des diagnostics, des défis liés à sa sensibilité aux échelles d'objets, à la détection des petits objets ou encore à l'utilisation des ressources computationnelles persistent. Des considérations éthiques, notamment la confidentialité des données et les biais algorithmiques, doivent également être prises en compte dans le développement futur de ces systèmes.

Cette revue systématique, menée selon les recommandations PRISMA, a inclus 124 études publiées entre 2018 et 2023, portant sur l'application de l'algorithme YOLO dans six domaines médicaux distincts. L'objectif principal était d'analyser les performances, les limites et les applications spécifiques de YOLO dans le domaine médical, notamment en imagerie médicale, en détection d'équipements de protection personnelle et en chirurgie. Les auteurs soulignent que cette revue constitue la première synthèse approfondie couvrant trois applications clés de YOLO dans le domaine médical.

L'objectif de l'article est de fournir une revue systématique et critique de l'évolution du cadre YOLO sur une période de dix ans (2015-2025), en couvrant les aspects architecturaux, applicatifs, éthiques et futurs. Cette synthèse vise à combler un vide méthodologique identifié dans la littérature existante, qui manque de revues à la fois systématiques, décennales et critiques. Les auteurs souhaitent également identifier les tendances clés, les innovations majeures et les défis ouverts dans l'évolution de YOLO, en mettant l'accent sur son rôle dans la détection d'objets en vision par ordinateur.

La revue systématique de littérature de Ragab et al. examine l’application de l’algorithme You Only Look Once (YOLO) à la détection d’objets médicaux sur la période 2018–2023, en s’appuyant sur le protocole PRISMA. YOLO, détecteur mono-étage en temps réel, prédit en une seule passe avant les boîtes englobantes et les probabilités de classe, ce qui le rend adapté aux procédures médicales chronophages. Les auteurs centrent l’analyse sur trois domaines d’application — imagerie médicale, détection d’équipements de protection individuelle et procédures chirurgicales — et indiquent qu’il s’agit, à leur connaissance, du premier article traitant conjointement ces trois usages via la série YOLO. L’acquisition des preuves (objectif, stratégie de recherche, critères de sélection) et leur synthèse structurent la démarche méthodologique. Sur un corpus de 124 études, les résultats rapportés soulignent l’efficacité de YOLO pour améliorer la précision et l’efficacité des diagnostics et procédures médicaux. Cette revue systématique de la littérature, menée selon les recommandations PRISMA et portant sur 124 publications indexées dans PubMed entre 2018 et 2023, analyse l’usage de YOLO pour la détection d’objets dans diverses applications médicales, notamment la détection tumorale, la médecine transfusionnelle, la COVID-19, le cancer colorectal, la radiologie, le cancer du larynx, la chirurgie des parathyroïdes et la reconnaissance des veines du dos de la main. Les résultats indiquent que YOLO améliore l’efficacité et la précision des diagnostics et des procédures, en permettant une identification et une localisation rapides de pathologies, avec un impact rapporté sur les délais de diagnostic et de traitement. Les auteurs soulignent toutefois plusieurs limites méthodologiques (restriction à PubMed ; périmètre limité à la détection d’objets sur images médicales, équipements de protection individuelle et procédures chirurgicales) ainsi que des défis techniques (sensibilité à l’échelle des objets, détection d’objets petits ou occlus, exigences computationnelles) et éthiques (confidentialité des données, biais algorithmiques), justifiant la poursuite des travaux de recherche et de développement.


## Insight


methodology: Cette revue systématique, conduite selon le protocole PRISMA et limitée à la base PubMed, a synthétisé 124 articles (2018–2023) sur l’utilisation de YOLO pour la détection d’objets médicaux, en reconnaissant que d’autres bases pourraient contenir des travaux pertinents et que le périmètre excluait d’autres instruments médicaux au-delà des images, des EPI et des procédures chirurgicales.

scope: À la différence des revues antérieures sur YOLO ou la détection d’objets en imagerie médicale, les auteurs se concentrent sur l’architecture YOLO, son évolution et ses applications à trois domaines clés — images médicales, détection d’équipements de protection individuelle et procédures chirurgicales — et affirment qu’il s’agit, à leur connaissance, du premier article traitant conjointement ces trois applications via la série YOLO.


## Methodologie


Cette revue systématique, menée selon les recommandations PRISMA, a inclus 124 études publiées entre 2018 et 2023, portant sur l'application de l'algorithme YOLO dans six domaines médicaux distincts. L'objectif principal était d'analyser les performances, les limites et les applications spécifiques de YOLO dans le domaine médical, notamment en imagerie médicale, en détection d'équipements de protection personnelle et en chirurgie. Les auteurs soulignent que cette revue constitue la première synthèse approfondie couvrant trois applications clés de YOLO dans le domaine médical.


## Raw_Methods


This paper seeks to assemble a comprehensive compilation of relevant studies focusing on YOLO in the medical domain, covering the period from 2018 to 2023. The aims are to explore YOLO's potential capabilities in medical applications, diagnosis, and treatment planning. This paper was conducted using the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) statement [78]. The rest of this section has been thoroughly organized into two subsections. The first subsection (II-A) highlights the evidence acquisition, which explains the aim (II-A1), search strategy (II-A2), and study selection criteria (II-A3). Meanwhile, evidence synthesis of this SLR is presented in the second subsection (II-B).


## Raw_Conclusion


To conclude, this SLR offers a comprehensive analysis of the utilization of YOLO in various medical applications, encompassing tumor detection, blood transfusion medicine, COVID-19, colorectal cancer, radiology, laryngeal cancer, parathyroid surgery, and dorsal hand veins recognition, among others. The review incorporated a significant body of literature, aggregating insights from 124 papers published between 2018 and 2023. The findings reveal the pivotal role YOLO plays in enhancing the efficiency and accuracy of medical diagnoses and procedures.


## Raw_Introduction


• Identify and select relevant peer-reviewed articles published between 2018 and 2023 that focus on the application of YOLO in medical imaging. • Analyze and summarize the characteristics of the selected studies, including the medical domains, datasets, evaluation metrics, and findings. • Evaluate the performance of YOLO in medical applications by synthesizing its accuracy, precision, recall, and other relevant metrics as reported in the selected studies. • Identify common challenges, limitations, and gaps in the existing literature on the use of YOLO in medical imaging.

Survey Motivation: There are already existing review articles on YOLO, such as algorithmic developments in YOLO [25], challenges and architectural developments for object detection using YOLO in [23], and a review on object detection techniques in [42]. A survey on object detection for medical images using deep learning techniques was published in [43] and a comprehensive analysis of applying object detection methods for medical image analysis in [44]. In this paper, we focused on the YOLO architecture, its evolution, and applications for three key medical applications; medical images, personal protective equipment detection, and surgical procedures. To the best of our knowledge, it is the first article to discuss three key medical applications using the YOLO series architecture.

for assisting healthcare professionals in diagnosing and treating various medical conditions [16]- [18]. One such object detection algorithm is You Only Look Once (YOLO) [19]- [22], which has gained significant attention.


## Conclusion


YOLO a atteint en 2025 son dixième anniversaire, marquant une décennie de consolidation autour d'une conception efficace et d'une adaptabilité croissante Les développements futurs devraient inclure l'intégration de composants basés sur l'attention, la transition vers des systèmes multimodaux combinant entrées visuelles et linguistiques, et la diversification des pratiques de benchmarking Ces directions pointent vers une évolution continue de YOLO au-delà de la détection d'objets conventionnelle, vers une compréhension visuelle plus adaptative, sémantiquement enrichie et contextuelle

This SLR offers a comprehensive analysis of the utilization of YOLO in various medical applications, encompassing tumor detection, blood transfusion medicine, COVID-19, colorectal cancer, radiology, laryngeal cancer, parathyroid surgery, and dorsal hand veins recognition, among others The integration of YOLO into healthcare applications represents a significant stride towards a future where AI not only enhances the accuracy and speed of medical processes but also democratizes access to quality healthcare Continued research and development are essential for further improvements and for the optimal integration of YOLO into healthcare settings To harness the full potential of YOLO, issues such as sensitivity to object scale, difficulty detecting small or occluded objects, and computational requirements need to be addressed by ongoing and future research Ethical considerations like data privacy and algorithmic bias need to be considered in the development of YOLO-based systems, particularly in healthcare


## Raw_)_Aim


RQ1: What are the key medical domains in which YOLO has been applied for medical object detection? RQ2: What are the performance metrics used to evaluate the effectiveness of YOLO in medical applications, and how does YOLO perform in terms of accuracy, precision, recall, and other relevant metrics? RQ3: What are the specific tasks and objects of interest within the medical domain where YOLO has demonstrated strong performance? RQ4: What are the limitations and challenges encountered when using YOLO in medical applications, such as imbalanced datasets, small sample sizes, and computational requirements? RQ5: How does YOLO compare to other existing object detection algorithms in terms of performance, efficiency, and applicability to medical imaging?


## Raw_)_Study_Selection_Criteria


The selection criteria were carefully designed to ensure the identification of research articles that best align with the objectives of the systematic review while excluding those that are not relevant. The following inclusion criteria were applied to identify the studies to be included in this review: 1) Inclusion Criteria: ❐ Peer-reviewed articles published between 2018 and 2023 that focus on the application of YOLO in the medical domain.


## Raw_B._Evidence_Synthesis


The key medical domains and applications where YOLO has been applied for medical object detection, along with their performance metrics used to evaluate the YOLO's effectiveness in these applications, with a focus on accuracy, precision, recall, and other relevant metrics, are categorized from the 48 included studies into three main domains as shown in YOLO has exhibited strong performance in various tasks and objects of interest within medical imaging [5], including lesion detection [28], [79], anomaly detection [80], organ segmentation [31], [81], and instrument tracking [82]- [84]. These applications highlight YOLO's potential to enhance diagnostic accuracy, improve workflow efficiency, and ultimately advance patient care in the field of medical imaging. One of the primary applications of YOLO in medical imaging is the detection and localization of lesions [85]. Lesions can include tumors, nodules, masses, or any abnormality that may indicate disease [86]. YOLO has demonstrated stro
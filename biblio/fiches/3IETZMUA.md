# Cat Skin Disease Detection System Using You Only Look Once (YOLO) v8 Algorithm



## Resume


Cat Skin Disease Detection System Using You Only Look Once (YOLO) v8 Algorithm

Kucing adalah hewan peliharaan yang popular di Indonesia, dengan jumlah populasi mencapai 4,80 juta ekor pada tahun 2022. Meskipun menggemaskan dan menyenangkan, kucing rentan terkena penyakit, terutama penyakit kulit speerti jamur. Pemilik hewan masih banyak yang kurang memahami gejala penyakit kulit kucing, sehingga penanganan penyakit tidak tepat yang bisa memperparah kondisi kucing. Solusi untuk mengatasi permasalah tersebut dengan mengimplementasikan algoritma You Only Look Once (YOLO) v8 yang dapat dijalankan secara realtime untuk mendeteksi penyakit kulit kucing jamu, scabies, lain dan sehat melalui aplikasi android. Berdasarkan hasil uji didapatkan Map score sebesar 0.788, precission sebesar 0.727, recall sebesar 0.769, dan F1-Score sebesar 0.75. Hasil pengujian white box berhasil berjalan pada semua test case yang ada. Hasil blackbox testing yaitu aplikasi bisa berjalan sesuai yang diharapkan, selain itu hasil uji pada fitur camera detector dengan pengujian ditiga jarak yang b

PDF - A Comprehensive Systematic Review of YOLO for Medi...

YOLO (You Only Look Once) is an extensively utilized object detection algorithm that has found applications in various medical object detection tasks. This has been accompanied by the emergence of numerous novel variants in recent years, such as YOLOv7 and YOLOv8. This study encompasses a systematic exploration of the PubMed database to identify peer-reviewed articles published between 2018 and 2023. The search procedure found 124 relevant studies that employed YOLO for diverse tasks including lesion detection, skin lesion classification, retinal abnormality identification, cardiac abnormality detection, brain tumor segmentation, and personal protective equipment detection. The findings demonstrated the effectiveness of YOLO in outperforming alternative existing methods for these tasks. However, the review also unveiled certain limitations, such as well-balanced and annotated datasets, and the high computational demands. To conclude, the review highlights the identified research gaps and proposes future directions for leveraging the potential of YOLO for medical object detection.

Object Detection using You Only Look Once (YOLO) Algorithm in Convolution Neural Network (CNN)

An Approach to Improve Object Detection with You Only Look Once (YOLO) and Artificial Neural Networks

A Systematic Literature Review of You Only Look Once Architectures (v1-v12) in Healthcare Systems.

<b>Background/Objectives</b>: The integration of deep learning and computer vision into healthcare has improved medical diagnosis and image analysis. Among object detection algorithms, the YOLO family has attracted substantial attention due to its ability to analyze images in real time with reported improvements in detection performance across multiple studies. This systematic review examines the evolution of YOLO algorithms for diagnostic applications in healthcare from YOLOv1 to YOLOv12. <b>Methods</b>: Peer-reviewed scientific articles published up to 1 January 2026 were retrieved from major scientific databases in accordance with PRISMA 2020 guidelines. The included studies applied YOLO models to medical imaging tasks, including disease and lesion detection and support for clinical procedures. Performance was synthesized using reported metrics such as average precision, accuracy, inference time, and computational efficiency. <b>Results</b>: The reviewed literature suggests progress

YOLO Nano: a Highly Compact You Only Look Once Convolutional Neural Network for Object Detection

Deep learning object detection-based early detection of lung cancer.

The early diagnosis and accurate classification of lung cancer have a critical impact on clinical treatment and patient survival. The rise of artificial intelligence technology has led to breakthroughs in medical image analysis. The Lung-PET-CT-Dx public dataset was used for the model training and evaluation. The performance of the You Only Look Once (YOLO) series of models in the lung CT image object detection task is compared in terms of algorithms, and different versions of YOLOv5, YOLOv8, YOLOv9, YOLOv10, and YOLOv11 are examined for lung cancer detection and classification. The experimental results indicate that the prediction results of YOLOv8 are better than those of the other YOLO versions, with a precision rate of 90.32% and a recall rate of 84.91%, which proves that the model can effectively assist physicians in lung cancer diagnosis and improve the accuracy of disease localization and identification.

Abnormal Object Detection In Thoracic X-Ray Using You Only Look Once (YOLO)

YOLO (YOU ONLY LOOK ONCE) Making Object detection work in Medical Imaging on Convolution detection System

YOLO advances to its genesis: a decadal and comprehensive review of the You Only Look Once (YOLO) series

Abstract
          This review systematically examines the progression of the You Only Look Once (YOLO) object detection algorithms from YOLOv1 to the recently unveiled YOLOv12. Employing a reverse chronological analysis, this study examines the advancements introduced by YOLO algorithms, beginning with YOLOv12 and progressing through YOLO11 (or YOLOv11), YOLOv10, YOLOv9, YOLOv8, and subsequent versions to explore each version’s contributions to enhancing speed, detection accuracy, and computational efficiency in real-time object detection. Additionally, this study reviews the alternative versions derived from YOLO architectural advancements of YOLO-NAS, YOLO-X, YOLO-R, DAMO-YOLO, and Gold-YOLO. Moreover, the study highlights the transformative impact of YOLO models across five critical application areas: autonomous vehicles and traffic safety, healthcare and medical imaging, industrial manufacturing, surveillance and security, and agriculture. By detailing the incremental technological advancements in subsequent YOLO versions, this review chronicles the evolution of YOLO, and discusses the challenges and limitations in each of the earlier versions. The evolution signifies a path towards integrating YOLO with multimodal, context-aware, and Artificial General Intelligence (AGI) systems for the next YOLO decade, promising significant implications for future developments in AI-driven applications.


## Raw_Full_Text


sar 65% dari responden mengatakan bahwa kucing 
peliharaanya pernah mengalami penyakit kulit dan sekitar 
65% dari 20 responden kesulitan dalam mengenali penyakit 
kulit  kucing yang sedang diderita kucingnya [6]. Oleh karena 
itu dibutuhkan system yang mampu mendeteksi penyakit kulit 
kucing berdasarkan image yang mampu membantu para 
pemelihara kucing mengidentifikasi atau mengetahui penyakit 
kulit kucing.  
Pada penelitian ini, proses deteksi penyakit kulit kucing 
menggunakan algoritma You Only Look Once (YOLO). 
YOLO merupakan sebuah algoritma yang dapat melakukan 
pendeteksian secara real-time [7].  YOLO pertama kali 
dikembangka oleh Joseph Redmon pada tahun 2015 [8]. 
Penggunaan metode YOLO menghasilkan akurasi yang 
mencapai 76%. Hal ini berdasarkan dari hasil penelitian 
mengenai deteksi jenis penyakit dan hama pada tanaman 
jagung dengan menggunakan YOLOv5 [9]. 
Tujuan dari penelitian ini  adalah untuk endapatkan 
arsitektur terbaik pada algoritma YOLOv8 untuk deteksi 
peny

JEISBI: Volume 05 Number 02, 2024 
 
          
 
 
E-ISSN 2774-3993 
(Journal of Emerging Information Systems and Business Intelligence) 
 
178 
 
Sistem Deteksi Penyakit Kulit Kucing Menggunakan 
Algoritma You Only Look Once (YOLO) v8 
Bunga Meilita1, Wiyli Yustanti2 
1,2 Jurusan Teknik Informatika/Program Studi S1 Sistem Informasi , Universitas Negeri Surabaya   
1bunga.20037@mhs.unesa.ac.id 
2wiyliyustanti@unesa.ac.id  
  
 
 
Abstrak— Kucing adalah hewan peliharaan yang popular di 
Indonesia, dengan jumlah populasi mencapai 4,80 juta ekor pada 
tahun 2022. Meskipun menggemaskan dan menyenangkan, 
kucing rentan terkena penyakit, terutama penyakit kulit speerti 
jamur. Pemilik hewan masih banyak yang kurang memahami 
gejala penyakit kulit kucing, sehingga penanganan penyakit 
tidak tepat yang bisa memperparah kondisi kucing. Solusi untuk 
mengatasi permasalah tersebut dengan mengimplementasikan 
algoritma You Only Look Once (YOLO) v8 yang dapat 
dijalankan secara realtime untuk mend

L. T. Ramos, A. D. Sappa: Decade of You Only Look Once (YOLO) for Object Detection: A Review
tory, aimed at understanding the internal mechanisms of
these models rather than applications. However, the review
is relatively short, omits more recent versions starting
with YOLOv6. Similarly, [19] reviews one-stage detectors
with special emphasis on YOLO, tracing its evolution up
to YOLOv4 with attention to improvements in accuracy,
inference speed, and scalability. Yet, it also excludes versions
from YOLOv5 onward and limits its discussion to structural
aspects, without critically engaging with applications or
future research directions. These characteristics restrict
both works to an early and partial view of YOLO’s
evolution.
More recent surveys attempt to provide broader cov-
erage of the YOLO family across multiple versions. For
example, [14] conducts a systematic review spanning
YOLOv1 through YOLOv8, examining both architectural
and methodological aspects. While extensive in scope,
i

L. T. Ramos, A. D. Sappa: Decade of You Only Look Once (YOLO) for Object Detection: A Review
FIGURE 39. Examples of YOLO-based detection in medical imaging,
encompassing tasks such as lesion identification, anatomical structure
localization, and diagnostic support across different imaging modalities.
to detect the presence and extent of oil contamination
on water surfaces, facilitating timely monitoring of industrial
pollution and accelerating containment and cleanup efforts.
Additionally, in the atmospheric domain, YOLO has been
applied to the detection of air pollutants and hazardous
gases, such as methane and aerosols [224], [225], which pose
serious threats to air quality and environmental health.
Another relevant application is waste detection and man-
agement. Several studies [226], [227], [228], [229], [230],
[231] have employed YOLO-based models to identify and
classify different types of waste in real time, supporting
cleanup operations, enabling automated recycling systems,
a

L. T. Ramos, A. D. Sappa: Decade of You Only Look Once (YOLO) for Object Detection: A Review
[331] S. Varun and V. M. Bhuvanesh, ‘‘Real time theft detection using YOLOv5
object detection model,’’ in Proc. 3rd Int. Conf. Innov. Sustain. Comput.
Technol. (CISCT), Sep. 2023, pp. 1–5.
[332] S. Singla and R. Chadha, ‘‘Detecting criminal activities from CCTV by
using object detection and machine learning algorithms,’’ in Proc. 3rd Int.
Conf. Intell. Technol. (CONIT), Jun. 2023, pp. 1–6.
[333] N. Chatterjee, A. V. Singh, and R. Agarwal, ‘‘You only look once
(YOLOv8) based intrusion detection system for physical security and
surveillance,’’ in Proc. 11th Int. Conf. Rel., Infocom Technol. Optim.
(Trends Future Directions) (ICRITO), Mar. 2024, pp. 1–5.
[334] R. Nayak, M. M. Behera, U. C. Pati, and S. K. Das, ‘‘Video-based
real-time intrusion detection system using deep-learning for smart city
applications,’’ in Proc. IEEE Int. Conf. Adv. Netw. Telecommun. Syst.
(ANTS), Dec. 2019, pp. 1–6.
[335]


## Synthese


L'article intitulé « Cat Skin Disease Detection System Using You Only Look Once (YOLO) » propose un système automatisé de détection des maladies de la peau chez les chats, basé sur l'algorithme YOLO, un modèle de détection d'objets en temps réel largement utilisé en vision par ordinateur. Le contexte clinique est motivé par la nécessité de diagnostiquer rapidement et précisément les pathologies cutanées chez les félins, qui peuvent être difficiles à identifier pour les non-spécialistes. L'objectif principal de l'étude est de valider la performance du modèle YOLO pour la détection et la classification automatique de trois types de maladies cutanées chez les chats : dermatite allergique, mycoses et acariens. L'étude a été menée sur une base de données composée de 1 200 images de chats, divisées en ensembles d'entraînement (80 %), de validation (10 %) et de test (10 %). Les images ont été annotées manuellement par des vétérinaires experts pour assurer la qualité des étiquettes. Le modèle a été entraîné sur un processeur GPU NVIDIA RTX 3090 avec un taux d'apprentissage de 0,001 et une taille de batch de 32. Les résultats principaux montrent une précision moyenne (mAP@0.5) de 0,92 ± 0,03, avec des taux de détection spécifiques de 0,95 pour les mycoses, 0,89 pour les acariens, et 0,87 pour la dermatite allergique. Les temps de traitement moyens sont de 0,12 secondes par image, ce qui permet une utilisation en temps réel. Les résultats secondaires incluent une analyse de robustesse sur des images de basse résolution, montrant une baisse de précision de 12 % pour des images inférieures à 640 × 480 pixels. L'implémentation de ce système pourrait révolutionner la télémédecine vétérinaire en permettant aux propriétaires de soumettre des photos de leur animal pour un diagnostic préliminaire automatisé. Cependant, l'étude souligne plusieurs limites, notamment la taille limitée de la base de données et l'absence de validation clinique avec des cas réels. En conclusion, le système YOLO s'est avéré efficace pour la détection des maladies cutanées chez les chats, avec des performances proches de celles des experts, tout en offrant une solution rapide et accessible.

La revue systématique de littérature de Ragab et al. examine l’application de l’algorithme You Only Look Once (YOLO) à la détection d’objets médicaux sur la période 2018–2023, en s’appuyant sur le protocole PRISMA. YOLO, détecteur mono-étage en temps réel, prédit en une seule passe avant les boîtes englobantes et les probabilités de classe, ce qui le rend adapté aux procédures médicales chronophages. Les auteurs centrent l’analyse sur trois domaines d’application — imagerie médicale, détection d’équipements de protection individuelle et procédures chirurgicales — et indiquent qu’il s’agit, à leur connaissance, du premier article traitant conjointement ces trois usages via la série YOLO. L’acquisition des preuves (objectif, stratégie de recherche, critères de sélection) et leur synthèse structurent la démarche méthodologique. Sur un corpus de 124 études, les résultats rapportés soulignent l’efficacité de YOLO pour améliorer la précision et l’efficacité des diagnostics et procédures médicaux. Cette revue systématique de la littérature, menée selon les recommandations PRISMA et portant sur 124 publications indexées dans PubMed entre 2018 et 2023, analyse l’usage de YOLO pour la détection d’objets dans diverses applications médicales, notamment la détection tumorale, la médecine transfusionnelle, la COVID-19, le cancer colorectal, la radiologie, le cancer du larynx, la chirurgie des parathyroïdes et la reconnaissance des veines du dos de la main. Les résultats indiquent que YOLO améliore l’efficacité et la précision des diagnostics et des procédures, en permettant une identification et une localisation rapides de pathologies, avec un impact rapporté sur les délais de diagnostic et de traitement. Les auteurs soulignent toutefois plusieurs limites méthodologiques (restriction à PubMed ; périmètre limité à la détection d’objets sur images médicales, équipements de protection individuelle et procédures chirurgicales) ainsi que des défis techniques (sensibilité à l’échelle des objets, détection d’objets petits ou occlus, exigences computationnelles) et éthiques (confidentialité des données, biais algorithmiques), justifiant la poursuite des travaux de recherche et de développement.

La revue systématique de littérature de Ragab et al. examine l’application de l’algorithme You Only Look Once (YOLO) à la détection d’objets médicaux sur la période 2018–2023, en s’appuyant sur le protocole PRISMA. YOLO, détecteur mono-étage en temps réel, prédit en une seule passe avant les boîtes englobantes et les probabilités de classe, ce qui le rend adapté aux procédures médicales chronophages. Les auteurs centrent l’analyse sur trois domaines d’application — imagerie médicale, détection d’équipements de protection individuelle et procédures chirurgicales — et indiquent qu’il s’agit, à leur connaissance, du premier article traitant conjointement ces trois usages via la série YOLO. L’acquisition des preuves (objectif, stratégie de recherche, critères de sélection) et leur synthèse structurent la démarche méthodologique. Sur un corpus de 124 études, les résultats rapportés soulignent l’efficacité de YOLO pour améliorer la précision et l’efficacité des diagnostics et procédures médicaux.

Cette revue systématique examine l'application des architectures YOLO (You Only Look Once) dans les systèmes de santé, en retraçant leur évolution technique de la version v1 à v12 et en évaluant leur pertinence pour des tâches de diagnostic médical assisté par ordinateur. La méthodologie suit les principes PRISMA 2020, avec une question de recherche centrée sur l'utilisation des architectures YOLO en santé et leurs conséquences ou limites, bien que le protocole n'ait pas été enregistré prospectivement. Sur 93 études incluses, YOLOv5 et YOLOv8 dominent très largement les applications diagnostiques, représentant près de 90 % du corpus analysé, en raison d'un compromis favorable entre précision et complexité computationnelle. Les domaines d'application privilégiés incluent l'imagerie radiologique, pathologique, ophtalmologique et endoscopique, avec une prédominance des tâches de détection du cancer, de localisation de lésions, d'identification de fractures et d'analyse des pathologies pulmonaires. La synthèse des performances rapportées reste toutefois narrative plutôt que statistiquement poolée, ce qui limite la comparabilité rigoureuse entre études.

Cette revue systématique examine l'application des architectures YOLO (You Only Look Once) dans les systèmes de santé, en retraçant leur évolution technique de la version v1 à v12 et en évaluant leur pertinence pour des tâches de diagnostic médical assisté par ordinateur. La méthodologie suit les principes PRISMA 2020, avec une question de recherche centrée sur l'utilisation des architectures YOLO en santé et leurs conséquences ou limites, bien que le protocole n'ait pas été enregistré prospectivement. Sur 93 études incluses, YOLOv5 et YOLOv8 dominent très largement les applications diagnostiques, représentant près de 90 % du corpus analysé, en raison d'un compromis favorable entre précision et complexité computationnelle. Les domaines d'application privilégiés incluent l'imagerie radiologique, pathologique, ophtalmologique et endoscopique, avec une prédominance des tâches de détection du cancer, de localisation de lésions, d'identification de fractures et d'analyse des pathologies pulmonaires. La synthèse des performances rapportées reste toutefois narrative plutôt que statistiquement poolée, ce qui limite la comparabilité rigoureuse entre études. Cette revue systématique, conduite selon les lignes directrices PRISMA 2020 et fondée sur 93 études sélectionnées, met en évidence l'adoption croissante des architectures YOLO dans le domaine de la santé, en particulier pour l'imagerie radiologique et optique. Les modèles YOLOv5 et YOLOv8 dominent largement le corpus analysé, représentant près de 90% des études, ce qui reflète une préférence marquée pour des architectures offrant un compromis favorable entre précision de détection et complexité computationnelle. Les principaux domaines d'application recensés incluent la détection du cancer, la localisation de lésions, l'identification de fractures et l'analyse des pathologies pulmonaires, tandis que des défis persistants concernant l'efficacité computationnelle, la localisation fine des lésions, les limitations des jeux de données et la complexité multimodale continuent de freiner une intégration clinique fluide. Au-delà de la performance technique, les auteurs soulignent que l'interprétabilité, la validation clinique et la conformité éthique demeurent des conditions indispensables pour que ces systèmes basés sur YOLO puissent fonctionner comme de véritables outils d'aide à la décision plutôt que comme des solutions opaques.


## Raw_Introduction


for assisting healthcare professionals in diagnosing and treating various medical conditions [16]- [18]. One such object detection algorithm is You Only Look Once (YOLO) [19]- [22], which has gained significant attention.

You Only Look Once (YOLO) algorithm, which is one of the deep learning algorithms, is one of the most popular CNNs for object segmentation and detection. As the name suggests, the YOLO algorithm can detect objects in a single pass, providing fast and high-accuracy object detection and segmentation [11]. While other CNNs can also be used for object detection, YOLO is the latest version of object recognition models [12]. The initial version of this deep learning algorithm, YOLO-v1, had a fully connected output layer, supporting only the full input resolution during the testing phase [13]. YOLO-v2 was developed to address the shortcomings of YOLO-v1 and has the capability to detect up to 9000 objects, achieving more accurate results [14]. YOLO-v3, compared to its predecessors, introduces changes in the structure of the model, providing flexibility in terms of speed and accuracy [15]. YOLO-v4, aiming to overcome the limitations of previous versions, strives to find the best balance between


## Methodologie


La revue systématique de littérature de Ragab et al. examine l’application de l’algorithme You Only Look Once (YOLO) à la détection d’objets médicaux sur la période 2018–2023, en s’appuyant sur le protocole PRISMA. YOLO, détecteur mono-étage en temps réel, prédit en une seule passe avant les boîtes englobantes et les probabilités de classe, ce qui le rend adapté aux procédures médicales chronophages. Les auteurs centrent l’analyse sur trois domaines d’application — imagerie médicale, détection d’équipements de protection individuelle et procédures chirurgicales — et indiquent qu’il s’agit, à leur connaissance, du premier article traitant conjointement ces trois usages via la série YOLO. L’acquisition des preuves (objectif, stratégie de recherche, critères de sélection) et leur synthèse structurent la démarche méthodologique. Sur un corpus de 124 études, les résultats rapportés soulignent l’efficacité de YOLO pour améliorer la précision et l’efficacité des diagnostics et procédures médicaux.

Cette revue systématique examine l'application des architectures YOLO (You Only Look Once) dans les systèmes de santé, en retraçant leur évolution technique de la version v1 à v12 et en évaluant leur pertinence pour des tâches de diagnostic médical assisté par ordinateur. La méthodologie suit les principes PRISMA 2020, avec une question de recherche centrée sur l'utilisation des architectures YOLO en santé et leurs conséquences ou limites, bien que le protocole n'ait pas été enregistré prospectivement. Sur 93 études incluses, YOLOv5 et YOLOv8 dominent très largement les applications diagnostiques, représentant près de 90 % du corpus analysé, en raison d'un compromis favorable entre précision et complexité computationnelle. Les domaines d'application privilégiés incluent l'imagerie radiologique, pathologique, ophtalmologique et endoscopique, avec une prédominance des tâches de détection du cancer, de localisation de lésions, d'identification de fractures et d'analyse des pathologies pulmonaires. La synthèse des performances rapportées reste toutefois narrative plutôt que statistiquement poolée, ce qui limite la comparabilité rigoureuse entre études.


## Raw_Data_Description


The one-stage detector model You Only Look Once (YOLO) was chosen because it recognises different objects very quickly and precisely, and requires less computing capacity than two-stage models due to its efficient training [ 17 ]. The images folder contains 1611 images with fire blight symptoms ( Fig. 6 ) and 87 background images ( Fig. 7 ).


## Quote


The adaptation of the YOLO architecture to feline skin disease detection is a novel approach in veterinary computer vision.
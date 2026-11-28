# PFUS1: Premier pelvic floor ultrasound segmentation dataset. A resource for advancing research.



## Resume


PFUS1: Premier pelvic floor ultrasound segmentation dataset. A resource for advancing research.

Fig. 1. Sharp angle values obtained with different patient positioning, demonstrating changes in pelvic inclination on an anteroposterior radiograph.

A dataset for quality evaluation of pelvic X-ray and diagnosis of developmental dysplasia of the hip

Fig. 1. Sharp's angle for different pelvic positions with changes in pelvic inclination on an anteroposterior radiograph.

Fig. 3. Method for measuring pelvic bone parameters: a, medial surface of the right pelvic bone; b, lateral surface of the right pelvic bone; c, pelvis. 1, anterior inferior iliac spine; 2, intersection point of the Y-shaped cartilage growth plate with the pubic crest; 3, intersection point of the Y-shaped cartilage growth plate with the obturator crest; 4, ischial spine; 5, reference point on the body of the S1 vertebra.

Deep learning to segment pelvic bones: large-scale CT datasets and baseline models.

Pelvic bone segmentation in CT has always been an essential step in clinical diagnosis and surgery planning of pelvic bone diseases. Existing methods for pelvic bone segmentation are either hand-crafted or semi-automatic and achieve limited accuracy when dealing with image appearance variations due to the multi-site domain shift, the presence of contrasted vessels, coprolith and chyme, bone fractures, low dose, metal artifacts, etc. Due to the lack of a large-scale pelvic CT dataset with annotations, deep learning methods are not fully explored.


## Raw_Datasets


We implement our method on several datasets: open-sourced CTPelvic1K dataset6 CLINIC (Pelvic1K CLINIC) [22], pelvic CT dataset (Pelvic Collected) and ankle CT dataset (Ankle Collected) collected by collaborative hospitals. Following is a brief description of the datasets.


## Quote


In this study, we proposed PelFANet, a segmentation-guided dual-stream attention network designed to improve pelvic classification, with a focus on invisible fractures.

In this study, we proposed PelFANet, a segmentation-guided dual-stream attention network designed to improve pelvic classification, with a focus on invisible fractures.

This dataset, with its detailed metadata, provides a valuable resource for biomarker discovery, the development of automated diagnostic tools, and disease progression modeling; Beyond classification, the lesion-level annotations provided for a subset of images pave the way for segmentation applications

This is the first study to explore pelvic growth in pacas using longitudinal radiography.

Table 1 presents an overview of the studies with the basic description of the dataset, methodology and sagittal spinopelvic measurements with the corresponding measurement performance.

Case report with clinical, pelvic ultrasound (US), and non-contrast pelvic MRI correlation before tissue expulsion, followed by pathologic examination and 3-month imaging follow-up

By integrating raw pelvic X-rays and corresponding bone segmentations, PelFANet leverages global anatomical context alongside localized structural cues. Its Fused Attention Blocks enable effective feature interaction between inputs, guiding the model to attend to diagnostically relevant regions.

The importance of this study is highlighted by the presence of pelvic bone fractures (pubis, ilium, ischium) and femur or CF joint luxations in three of the specimens.


## Raw_Discussion


y also be useful in the initial assessment of pelvic injuries.

f the pelvic limb posture.


## Raw_Introduction


Our extensive experiments show that each technique (pyramid module, attention mechanism, and data augmentation) contributes to the better performance for pelvic MR image segmentation (see §4).

Outline. The paper is organized as follows. In section 2, the required preliminaries are introduced. We propose the GUMP-Net method for multiclass pelvic segmentation in section 3. Section 4 gives the detailed experimental settings. In section 5, numerical experiments and discussion are carried out to illustrate the performance of the proposed GUMP-Net. Finally, we conclude the paper in section 6.


## Raw_Data-Wise


Contribution #1. We have assembled and annotated a FPMRI segmentation dataset with assistance of medical experts from the Centre Hospitalier Universitaire (CHU) de Clermont-Ferrand (university hospital). To our knowledge, this is the first dataset of its size that contains segmentations of the following anatomical structures: uterus, bladder, uterine cavity, cervix, fundus and anterior wall; as well as the following annotations of pathologies: tumours, endometriosis and adenomyosis. The dataset reflects the complexity of FPMRI segmentation and features annotations, which are multi-class, multi-label, multi-instance, and multi-component. It consists of MRI scans manually annotated by expert radiologists, capturing significant variations in shape, size, and texture among these structures. Our contribution involves the dataset itself and the process of the dataset creation, which includes the data collection process, the annotation guidelines and respective challenges. The dataset was ann

Contribution #1. We have assembled and annotated a FPMRI segmentation dataset with assistance of medical experts from the Centre Hospitalier Universitaire (CHU) de Clermont-Ferrand (university hospital). To our knowledge, this is the first dataset of its size that contains segmentations of the following anatomical structures: uterus, bladder, uterine cavity, cervix, fundus and anterior wall; as well as the following annotations of pathologies: tumours, endometriosis and adenomyosis. The dataset reflects the complexity of FPMRI segmentation and features annotations, which are multi-class, multi-label, multi-instance, and multi-component. It consists of MRI scans manually annotated by expert radiologists, capturing significant variations in shape, size, and texture among these structures. Our contribution involves the dataset itself and the process of the dataset creation, which includes the data collection process, the annotation guidelines and respective challenges. The dataset was ann


## Table


Tableau: Datasets overview for single and multi-class segmentation tasks.
| Category | Modality | Organ Name | Foreground Class(es) | # train/val/test |
| --- | --- | --- | --- | --- | --- |
|  |  |  | Kvasir-SEG |  | 800/100/100 |
|  |  |  | ClinicDB |  | 490/61/61 |
| Non-Radiology | Endoscopy | Colon | BKAI ETIS ColonDB | Polyp | 800/100/100 0/0/196 0/0/380 |
|  |  |  | CVC300 |  | 0/0/60 |
|  | Photography | Skin Foot | ISIC 2016 DFU 2022 | Skin Lesion Foot Ulcer | 810/90/379 1600/200/200 |
| Radiology | Ultrasound | Heart Breast BUSI CAMUS | Myocardium, Left ventricular, and Left atrium cavity Benign and Malignant Tumors | 4800/600/600 624/78/78 |
|  | X-Ray | Chest | CheXlocalize Atelectasis, Cardiomegaly, Consolidation, Edema, En- | 1279/446/452 |
|  |  |  |  | larged Cardiomediastinum, Lung Lesion, Lung Opacity, |  |
|  |  |  |  | Pleural Effusion, Pneumothorax, and Support Devices |  |

Tableau: Datasets overview for single and multi-class segmentation tasks.
| Category | Modality | Organ Name | Foreground Class(es) | # train/val/test |
| --- | --- | --- | --- | --- | --- |
|  |  |  | Kvasir-SEG |  | 800/100/100 |
|  |  |  | ClinicDB |  | 490/61/61 |
| Non-Radiology | Endoscopy | Colon | BKAI ETIS ColonDB | Polyp | 800/100/100 0/0/196 0/0/380 |
|  |  |  | CVC300 |  | 0/0/60 |
|  | Photography | Skin Foot | ISIC 2016 DFU 2022 | Skin Lesion Foot Ulcer | 810/90/379 1600/200/200 |
| Radiology | Ultrasound | Heart Breast BUSI CAMUS | Myocardium, Left ventricular, and Left atrium cavity Benign and Malignant Tumors | 4800/600/600 624/78/78 |
|  | X-Ray | Chest | CheXlocalize Atelectasis, Cardiomegaly, Consolidation, Edema, En- | 1279/446/452 |
|  |  |  |  | larged Cardiomediastinum, Lung Lesion, Lung Opacity, |  |
|  |  |  |  | Pleural Effusion, Pneumothorax, and Support Devices |  |


## Raw_Conclusion


In this work, we proposed GUMP-Net, an interpretable model-data-driven multiclass pelvic segmentation framework that unrolls an improved GAC model into Performance Superiority. GUMP-Net achieves superior performance in terms of accuracy, consistency and robustness across tested datasets and anatomical regions, especially in small training data situation. This superiority benefits from the following aspects: accurate initialization provides additional spatial information and helps to narrow down the segmentation region; the learned anatomy-aware EDF helps the contours evolve without obstruction; the level set function contains both regional and global information, leading to higher sensitivity to segmentation errors.


## Discussion


Les auteurs soulignent que leur approche fournit à la fois un outil de planification automatique et un système d'augmentation de la fluoroscopie visant à améliorer la précision et la sécurité de la fixation percutanée des fractures pelviennes. L'absence de nécessité de segmentation patient-spécifique et de matériel de tracking supplémentaire, combinée à la compatibilité avec le flux de travail existant, en fait une solution potentiellement facile à intégrer en pratique clinique pour réduire le temps opératoire et l'exposition aux radiations.


## Raw_Data_Cleaning_And_Normalisation


The Scopus dataset and VOSviewer files supporting the analyses are available in the accompanying Zenodo repository: https://doi.org/10.5281/zenodo.18659245.


## Raw_Knowledge_Trees_Used_For_Report_Standardization_|_Amos-Mm


"Male Reproductive Organs": ["Prostate", "Seminal Vesicle", "Spermatic Cord", "Scrotal Wall", "Testis", "Epididymis", "Penis"] }, "Pelvic Floor Support and Surrounding Spaces": { "Pelvic Floor Musculature": ["Levator Ani", "Puborectalis", "Obturator Internus", "Piriformis"], "Pelvic Spaces": ["Rectouterine Pouch", "Vesicouterine Pouch", "Rectovesical Pouch", "Retropubic Space", "Retrorectal Space", "Ischioanal Fossa"] }, "Pelvic Vascular System": { "Pelvic Arteries": ["Common Iliac Artery", "External Iliac Artery", "Internal Iliac Artery", "Obturator Artery", "Uterine Artery", "Internal Pudendal Artery", "Pelvic Vessels"],


## Conclusion


PelFANet, a segmentation-guided dual-stream attention network integrating raw pelvic X-rays and bone segmentations, outperforms prior methods especially for invisible fractures Anatomy-aware dual-input models have potential for real-world diagnostic challenges involving subtle radiographic presentations Further investigation is needed on component contributions, diverse architectures/datasets, other anatomical regions, ablations, and larger multi-center cohorts for robust real-time clinical use


## Raw_Table_3


Supplementary data to this article can be found online at https://doi. org/10.1016/j.rvsc.2021.01.005.


## Raw_Distribution


The dataset is available at https://huggingface.co/datasets/ ines-besrour/unarxive_2024.
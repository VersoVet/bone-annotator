# VIBESegmentator: full body MRI segmentation for the NAKO and UK Biobank.



## Resume


VIBESegmentator: full body MRI segmentation for the NAKO and UK Biobank.

To present a publicly available deep learning-based torso segmentation model that provides comprehensive voxel-wise coverage, including delineations that extend to the boundaries of anatomical compartments.

SegmentAnyBone: A universal model that segments any bone at any location on MRI.

Magnetic Resonance Imaging (MRI) is pivotal in radiology, offering non-invasive and high-quality insights into the human body. Precise segmentation of the MRIs into different organs and tissues would be very beneficial as it would allow more accurate measurements, which are essential for accurate diagnosis and effective treatment planning. Specifically, segmenting bones in MRI would allow for more quantitative assessments of musculoskeletal conditions, while such assessments are largely absent in current radiological practice. The difficulty of bone MRI segmentation is illustrated by the fact that limited algorithms are publicly available, and those contained in the literature typically address a specific anatomic area. In our study, we propose a versatile, publicly available deep learning model for bone segmentation in MRI at multiple standard MRI locations. The proposed model can operate in two modes: fully automated segmentation and prompt-based segmentation. Our contributions inclu

MRSegmentator: Multi-Modality Segmentation of 40 Classes in MRI and CT

Purpose: To develop and evaluate a deep learning model for multi-organ segmentation of MRI scans.   Materials and Methods: The model was trained on 1,200 manually annotated 3D axial MRI scans from the UK Biobank, 221 in-house MRI scans, and 1228 CT scans from the TotalSegmentator dataset. A human-in-the-loop annotation workflow was employed, leveraging cross-modality transfer learning from an existing CT segmentation model to segment 40 anatomical structures. The annotation process began with a model based on transfer learning between CT and MR, which was iteratively refined based on manual corrections to predicted segmentations. The model's performance was evaluated on MRI examinations obtained from the German National Cohort (NAKO) study (n=900) from the AMOS22 dataset (n=60) and from the TotalSegmentator-MRI test data (n=29). The Dice Similarity Coefficient (DSC) and Hausdorff Distance (HD) were used to assess segmentation quality, stratified by organ and scan type. The model and it

VerSe: A Vertebrae labelling and segmentation benchmark for multi-detector CT images

RepViT-MedSAM: Efficient Segment Anything in the Medical Images

Deep learning medical image segmentation

Rep-MedSAM: Towards Real-Time and Universal Medical Image Segmentation


## Raw_Methods


TotalSegmentator. As a fully supervised multi-organ segmentation model,


## Raw_A._Dataset_And_Model


right kidney, spleen, pancreas, aorta, inferior vena cava (IVC), right adrenal gland (RAG), left adrenal gland (LAG), gallbladder (Gall), esophagus, stomach, duodenum, and left kidney. These two datasets are highly representative as they contain the vast majority of important organs in the human body, providing good coverage for organ structure segmentation tasks in common clinical scenarios. To validate the effectiveness of our proposed framework, we integrate two different segmentation models with ViT-B backbone for the experiments: the original SAM [9] and MedSAM [19], a specialized variant of SAM fine-tuned on medical image datasets. 4: Generate segmentation outputs {y 1 , y 2 , . . . , y n } based on multi-prompt inputs B. 5: Generate ensembled segmentation result ŷ, ensembled segmentation mask S ŷ and estimated uncertainty u(ŷ) as Eq.( 1) and Eq.( 2). 6: Generate high uncertainty mask M unc with class-specific threshold as Eq.( 3) and Eq.( 4). 7: Calculate the average intensity o

right kidney, spleen, pancreas, aorta, inferior vena cava (IVC), right adrenal gland (RAG), left adrenal gland (LAG), gallbladder (Gall), esophagus, stomach, duodenum, and left kidney. These two datasets are highly representative as they contain the vast majority of important organs in the human body, providing good coverage for organ structure segmentation tasks in common clinical scenarios. To validate the effectiveness of our proposed framework, we integrate two different segmentation models with ViT-B backbone for the experiments: the original SAM [9] and MedSAM [19], a specialized variant of SAM fine-tuned on medical image datasets. 4: Generate segmentation outputs {y 1 , y 2 , . . . , y n } based on multi-prompt inputs B. 5: Generate ensembled segmentation result ŷ, ensembled segmentation mask S ŷ and estimated uncertainty u(ŷ) as Eq.( 1) and Eq.( 2). 6: Generate high uncertainty mask M unc with class-specific threshold as Eq.( 3) and Eq.( 4). 7: Calculate the average intensity o


## Quote


MRSegmentator achieved mean Dice Similarity Coefficients (DSCs) of 0.91 ± 0.05 on NAKO Dixon in-phase sequences and 0.79 ± 0.11 on AMOS22 MRI, outperforming the only other available wholebody MRI model (TotalSegmentator-MRI DSC 0.83 ± 0.07 on NAKO and 0.75 ± 0.12 on AMOS22; FDR < 0.001)

Our segmentation method could be applicable to many other applications in medical imaging.

For example, Segment Anything Model (SAM) was fine-tuned for segmenting bone structures on MRI images using 300 MRI volumes covering various anatomical regions [22]. This represents a significantly smaller dataset than what was used to train the original foundation model, demonstrating the efficiency of finetuning techniques.


## Conclusion


MRSegmentator segmente avec précision 40 structures anatomiques sur l'IRM et se généralise au CT, surpassant les outils open-source existants. La capacité de MRSegmentator à traiter à la fois les images IRM et CT avec un seul modèle offre des avantages pratiques par rapport aux solutions spécifiques à une modalité, pouvant simplifier les workflows cliniques et de recherche, même si cela implique une performance légèrement inférieure aux modèles spécialisés. MRSegmentator excelle dans la segmentation abdominale tandis que TotalSegmentator-MRI offre une sélection plus large de classes musculaires; les deux modèles ont des forces distinctes selon l'application de recherche. La métrique de cohérence vasculaire (VC) apporte des informations complémentaires au DSC, en particulier pour les structures allongées comme les vaisseaux.

SegmentAnyBone est une méthode novatrice qui atteint des performances état de l'art pour la segmentation osseuse sur IRM à travers différentes localisations corporelles et différentes séquences Le modèle se généralise bien à des cas non vus et peut être facilement adapté à d'autres tâches En rendant ce modèle public, les auteurs espèrent qu'il pourra servir d'outil universel applicable à diverses applications en aval, réduire le travail et les coûts dans les mesures radiologiques, et potentiellement révéler de nouvelles perspectives dans les essais cliniques et la recherche


## Raw_Organ_Agnostic


• Nuclei segmentation of epithelial, inflammatory, fibroblast and miscellaneous tissues is performed across seven different organs in [284]. The method attempts to generalize across a large variety of datasets for increased usability and scalability in a clinical setting.


## Discussion


Dans cette étude rétrospective (n=139, approuvée par comité d'éthique, EA4/062/20), les auteurs ont développé MRSegmentator, un modèle basé sur nnU-Net entraîné par transfert d'apprentissage cross-modalité à partir d'un modèle de segmentation CT, permettant de segmenter 40 structures anatomiques à la fois en IRM et en CT. Évalué sur trois jeux de données externes, le modèle surpasse TotalSegmentator-MRI, l'unique autre outil de segmentation corps entier disponible pour l'IRM, avec des DSC moyens de 0,91 ± 0,05 sur NAKO Dixon et 0,79 ± 0,11 sur AMOS22 MRI (FDR < 0,001), tout en atteignant une qualité de segmentation en CT comparable à celle de TotalSegmentator-CT. Les performances varient selon le type de structure, avec des DSC élevés pour les organes bien définis (poumons : 0,81-0,96 ; cœur : 0,81-0,94) et les organes à forte variabilité anatomique (foie : 0,82-0,96 ; reins : 0,77-0,95), mais plus faibles pour les petites structures comme les veines porte/splénique (0,64-0,78) et les glandes surrénales (0,56-0,69). L'introduction de la métrique de cohérence vasculaire a révélé que les gros vaisseaux comme l'aorte sont segmentés de façon quasi parfaite (VC : 1,0), contrairement aux vaisseaux plus petits et fragmentés tels que la veine porte/splénique (VC : 0,40), une nuance non capturée par le DSC seul. Enfin, une différence de performance selon le sexe a été observée, en faveur des sujets masculins (ΔDSC = 0,02, FDR = 0,009), probablement liée à des différences anatomiques et à la composition des jeux de données d'entraînement plutôt qu'à une limitation technique du modèle.


## Table


Tableau: Overview of various medical image segmentation datasets.


## Raw_Consistency_Training


ervised segmentation in medical imaging.


## Raw_Introduction


Medical image segmentation, identifying the pixels/voxels of anatomical or pathological structures from background biomedical images, is of vital importance in many biomedical applications, such as computer-assisted diagnosis, radiotherapy planning, surgery simulation, treatment, and follow-up of many diseases. Typical medical image segmentation tasks include brain and tumor segmentation [1]- [3], cardiac segmentation [4], liver and tumor segmentation [5]- [8], cell and subcellular structures [9]- [11], multi-organ segmentation [12] and lung and pulmonary nodules [13], vessel segmentation [14], etc., and thus can deliver crucial information about the objects of interest. While semantic segmentation of medical images involves labeling each pixel/voxel with the semantic class, instance segmentation (such as cell segmentation) extends semantic segmentation to discriminate each instance within the same class. Recently, deep learning methods have achieved impressive performance improvements


## Raw_F_Extended_Text_Labeling_Instruction


Goal -Detect and segment all relevant medical instruments


## Raw_E_Minimal_Text_Labeling_Instruction


Goal -Detect and segment all relevant medical instruments


## Raw_Dataset


We aimed to evaluate the segmentation performance of major organs within the imaging range of abdominal CT, one of the most common medical imaging modalities. To conduct this performance evaluation, we utilized a subset of the TotalSegmentator CT dataset version 1.0 [12]. The TotalSegmentator dataset is a large-scale, multi-organ segmentation dataset collected from 8 institutions. We selected this dataset for its comprehensive organ segmentation masks and institutional metadata for each case. These segmentation masks have undergone expert verification to ensure high quality, making the dataset particularly suitable for our study. Our study included cases that encompassed the abdominal region, while CT angiography scans were excluded from the analysis. To ensure representation from all 8 institutions while managing the dataset size, we implemented a sampling strategy. We set a maximum of 20 cases per institution and randomly selected cases up to this limit. For institutions with fewer t


## Insight


efficacy: MRSegmentator, entraîné par transfert cross-modalité CT-vers-IRM sur une architecture nnU-Net, surpasse TotalSegmentator-MRI sur deux jeux de données externes indépendants (DSC 0,91 vs 0,83 sur NAKO ; 0,79 vs 0,75 sur AMOS22 MRI ; FDR < 0,001), tout en conservant une qualité de segmentation en CT comparable à l'état de l'art.

methodology: SegmentAnyBone est proposé comme un modèle universel de segmentation osseuse en IRM, applicable à toute localisation anatomique et à des séquences variées, en adaptant SAM par fine-tuning efficace en paramètres, prompting hybride et branche d’attention en profondeur.
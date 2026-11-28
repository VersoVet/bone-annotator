# Combined expert-in-the-loop—random forest multiclass segmentation U-net based artificial intelligence model: evaluation of non-small cell lung cancer in fibrotic and non-fibrotic microenvironments



## Resume


Combined expert-in-the-loop—random forest multiclass segmentation U-net based artificial intelligence model: evaluation of non-small cell lung cancer in fibrotic and non-fibrotic microenvironments

Abstract Background The tumor microenvironment (TME) plays a key role in lung cancer initiation, proliferation, invasion, and metastasis. Artificial intelligence (AI) methods could potentially accelerate TME analysis. The aims of this study were to (1) assess the feasibility of using hematoxylin and eosin (H&E)-stained whole slide images (WSI) to develop an AI model for evaluating the TME and (2) to characterize the TME of adenocarcinoma (ADCA) and squamous cell carcinoma (SCCA) in fibrotic and non-fibrotic lung. Methods The cohort was derived from chest CT scans of patients presenting with lung neoplasms, with and without background fibrosis. WSI images were generated from slides of all 76 available pathology cases with ADCA (n = 53) or SCCA (n = 23) in fibrotic (n = 47) or non-fibrotic (n = 29) lung. Detailed ground-truth annotations, including of stroma (i.e., fibrosis, vessels, inflammation), necrosis and background, were performed on WSI and optimized via an expert-in-the-loop (EI

Lung Cancer Classification Using Modified U-Net Based Lobe Segmentation and Nodule Detection

PDF - Lung Cancer Classification Using Modified U-Net Ba...

Lung cancer is the most common cause of cancer deaths worldwide. Early detection is crucial for successful treatment and increasing patient survival rates. Artificial intelligence techniques can play a significant role in the early detection of lung cancer. Various methods based on machine learning and deep learning approaches are used to detect lung cancer. This research works aims to develop automated methods to accurately identify and classify lung cancer in CT scans by using computational intelligence techniques. The process typically involves lobe segmentation, extracting candidate nodules, and classifying nodules as either cancer or non-cancer. The proposed lung cancer classification uses modified U-Net based lobe segmentation and nodule detection model consisting of three phases. The first phase segments lobe using CT slice and predicted mask using modified U-Net architecture and the second phase extracts candidate nodule using predicted mask and label employing modified U-Net architecture. Finally, the third phase is based on modified AlexNet, and a support vector machine is applied to classify candidate nodules into cancer and non-cancer. The experimental results of the proposed methodology for lobe segmentation, candidate nodule extraction, and classification of lung cancer have shown promising results on the publicly available LUAN16 dataset. The modified AlexNet-SVM classification model achieves 97.98% of accuracy, 98.84% of sensitivity, 97.47% of specificity, 97.53% of precision, and 97.70% of F1 for the classification of lung cancer.

Supervised machine learning and active learning in classification of radiology reports.

This paper presents an automated system for classifying the results of imaging examinations (CT, MRI, positron emission tomography) into reportable and non-reportable cancer cases. This system is part of an industrial-strength processing pipeline built to extract content from radiology reports for use in the Victorian Cancer Registry.


## Raw_Limitation_And_Future_Work


Lung cancer classification using modified U-Net based lobe segmentation and nodule detection model segments candidate nodules and classifies lung cancer into non-cancer and cancer. The model based on modified U-Net architecture to segment lobe and candidate nodule and modified AlexNet architecture with SVM is applied to classify the lung nodules. The current research has some limitations, for example, it used the LUNA16 dataset to train, validate, and test purposes. The other publicly available lung cancer datasets can be implemented to test the performance of the Lung cancer classification using modified U-Net based lobe segmentation and nodule detection model.


## Raw_Full_Text


orithms for 
Detection of Lymph Node Metastases in Women With Breast Cancer,” 
Journal of the American Medical Association 318, no. 22 (2017): 
2199–2210.
110. K. H. Yu, F. Wang, G. J. Berry, et al., “Classifying Non-­Small Cell 
Lung Cancer Types and Transcriptomic Subtypes Using Convolutional 
Neural Networks,” Journal of the American Medical Informatics 
Association 27, no. 5 (2020): 757–769.
111. N. Coudray, P. S. Ocampo, T. Sakellaropoulos, et al., “Classification 
and Mutation Prediction From Non-­Small Cell Lung Cancer 
Histopathology Images Using Deep Learning,” Nature Medicine 24, no. 
10 (2018): 1559–1567.
112. A. Shmatko, N. Ghaffari Laleh, M. Gerstung, and J. N. Kather, 
“Artificial Intelligence in Histopathology: Enhancing Cancer Research 
and Clinical Oncology,” Nature Cancer 3, no. 9 (2022): 1026–1038.
113. Y. Fu, A. W. Jung, R. V. Torne, et al., “Pan-­Cancer Computational 
Histopathology Reveals Mutations, Tumor Composition and Prognosis,” 
Nature Cancer 1, no. 8 (2020)

8 of 18
Cancer Medicine, 2026
3   |   AI-­Driven Integration of Multi-­Omics Data
3.1   |   Machine Learning for Biomarker Discovery
3.1.1   |   Cancer Biomarker Discovery Using 
Machine Learning
Lung adenocarcinoma (LUAD) and lung squamous cell carci­
noma (LUSC) constitute the two most prevalent histological 
subtypes. While conventional treatments overlap, profound 
molecular differences justify their classification as distinct enti­
ties [88]. Computationally, both early detection and histological 
subtyping represent classification tasks—a machine learning 
framework successfully applied across pan-­cancer datasets with 
significant diagnostic value. From a methodological perspective, 
machine learning approaches for lung cancer biomarker discov­
ery can be broadly categorised into supervised, unsupervised 
and multimodal learning frameworks, each addressing distinct 
analytical objectives. Supervised learning models, which rely 
on labelled outcomes such as LUAD versus LUSC or ma

11 of 18
Cancer Medicine, 2026
TABLE 2    |    AI applications in multi-­omics data integration for early lung cancer detection.
Application focus
AI methods used
Integrated data types
Reported benefits
References 
& section
Biomarker discovery
Random Forest, SVM, LASSO
Genomics+Epigenomics (e.g., 
methylation+mutation)
Improved feature selection 
and early detection sensitivity 
via combinatorial markers
[7, 95, 101, 124]
Molecular subtyping
Deep Neural Network (DNN), k-­NN
Transcriptome+Methylome
Accurate LUAD/LUSC classification; 
robust clustering of expression 
and epigenetic profiles
[95]
Early diagnosis 
modelling
CNN, Autoencoder, 
Logistic Regression
ctDNA+miRNA+Proteomics+Clinical features
AUC > 0.98 in some multi-­omics 
models (e.g., CNN integrating 4-­
omics in lung nodules classification)
[104, 106]
Risk stratification
Hierarchical Clustering+ML 
ensemble
Methylation+Gene expression+miRNA
Separation of high−/low-­
risk subgroups for early-­
stage NSCLC patients
[112, 125,

14 of 18
Cancer Medicine, 2026
prognosis and therapeutic development. Figure 3 schematically 
summarises the emerging AI-­driven multi-­omics frameworks 
for early lung cancer detection, integrating single-­cell and liquid 
biopsy multi-­omics, imaging–genomics fusion, federated learn­
ing, and dynamic patient monitoring.
5   |   Conclusion
This review synthesises recent advances in artificial intelli­
gence (AI) and multi-­omics integration for oncology, focusing 
on early lung cancer detection and personalised management. 
We evaluate biomarkers across genomic, epigenomic, tran­
scriptomic, proteomic, metabolomic and microbiomic do­
mains, assessing detection efficacy in liquid biopsies, tissue 
specimens and non-­invasive samples (e.g., sputum, exhaled 
breath). AI-­driven machine and deep learning models are 
shown to extract diagnostic and prognostic insights from high-­
dimensional omics data. The analysis examines AI integration 
into clinical decision support while addressing t

have created new opportunities for identifying biomarkers associated with early-­stage lung cancer, particularly in high-­risk 
populations under clinical surveillance.
Methods: This review systematically evaluates early diagnostic biomarkers across multiple omics layers, including genomics, 
epigenomics, transcriptomics, proteomics, metabolomics and microbiomics. It also summarises the application of artificial in­
telligence (AI), particularly machine learning and deep learning approaches, for integrating and analysing complex multi-­omics 
datasets to support biomarker discovery and clinical decision-­making.
Results: Multi-­omics strategies are accelerating the identification of molecular signatures relevant to early lung cancer detec­
tion. AI-­driven methods enable the extraction of latent patterns from high-­dimensional data, facilitating risk stratification, diag­
nostic refinement, histological subtyping and treatment planning. The review highlights the clinical utility of th

rs. Federated learning overcomes this challenge 
by facilitating collaborative artificial intelligence model training 
across institutions without exchanging raw patient data. Applied 
to multisite lung cancer cohorts, this approach accelerates bio­
marker validation while ensuring compliance with patient pri­
vacy requirements.
4.3.4   |   Radiogenomic-­Spatial Omics Fusion
Radiogenomics represents an integrative approach that links 
quantitative imaging features extracted from radiological mo­
dalities (e.g., CT or PET) with underlying genomic or transcrip­
tomic profiles, aiming to infer tumour molecular characteristics 
from imaging phenotypes. Advances in spatial transcriptomics 
and proteomics now enable molecular cartography of early le­
sions in situ. Computational integration of spatial multi-­omics 
with low-­dose CT enhances diagnostic subtyping and precise 
lesion Localisation.
4.3.5   |   Dynamic AI Monitoring and Digital Twins
­
­
2
­
­
         
­
­

journal.pone.0274416
20. Celeste C, Ming D, Broce J, Ojo DP, Drobina E, Louis-Jacques AF, et al. Ethnic
disparity in diagnosing asymptomatic bacterial vaginosis using machine learning. NPJ
Digit Med. (2023) 6:211. doi: 10.1038/s41746-023-00953-1
21. Handelman GS, Kok HK, Chandra RV, Razavi AH, Lee MJ, Asadi H. eDoctor:
machine learning and the future of medicine. J Intern Med. (2018) 284:603–19.
doi: 10.1111/joim.12822
22. Roy SS, Dey S, Chatterjee S. Autocorrelation-aided random forest classiﬁer-
based bearing fault detection framework. IEEE Sens J. (2020) 20:10792–800.
doi: 10.1109/JSEN.2020.2995109
23. Javed RA, Jalil Z, Moqurrab SA, Abbas S, Liu X. Ensemble AdaBoost classiﬁer
for accurate and fast detection of botnet attacks in connected vehicles. Trans Emerg
Telecommun Technol. (2022) 3:e4088. doi: 10.1002/ett.4088
24. Yu D, Liu Z, Su C, Han Y, Duan X, Zhang R, et al. Copy number variation
in plasma as a tool for lung cancer prediction using the Extreme Gradient Boosting
(XGBoost)

9 of 18
Cancer Medicine, 2026
for multi-­cancer classification using RNA-­seq data, combining 
synthetic minority oversampling with undersampling to ad­
dress class imbalance; their approach demonstrated robust gen­
eralisation across cancer types. The results showed that, with or 
without LASSO, the ensemble approach outperformed the other 
classifiers. In addition, multiple low-­sampling traditional meth­
ods (including various SVMs, ANN, KNN and bagged trees) 
performed better than their high-­sampling counterparts [104]. 
For early prediction, Liu and co-­authors designed a deep neural 
network leveraging Kullback–Leibler divergence and focal loss, 
achieving an AUC of 0.99—outperforming traditional methods 
[105]. Wang and colleagues further developed an unsupervised 
variational autoencoder using epigenetic methylation data to 
differentiate LUAD from LUSC, achieving near-­perfect discrim­
ination (AUC ≈1.0) and highlighting the diagnostic value of epi­
genetic features [106].
3.

gh 
false-­positive rates and a large proportion of indeterminate 
pulmonary nodules. In this context, multi-­omics AI systems 
are best positioned as clinical decision support tools that 
complement LDCT by refining malignancy risk rather than 
replacing radiologic assessment. Several clinically validated 
platforms illustrate this translational pathway. For example, 
airway-­based gene expression classifiers such as the Percepta 
Genomic Sequencing Classifier use machine learning to re-­
stratify cancer risk following nondiagnostic bronchoscopy, 
enabling both down-­classification of low-­risk nodules and 
escalation of high-­risk cases, thereby reducing unnecessary 
invasive procedures [121, 122]. Blood-­based multi-­omics ap­
proaches provide additional orthogonal information; the 
Galleri multi-­cancer early detection test integrates cell-­free 
DNA methylation patterns using machine learning and has

2   |   Clinical Decision Support Systems
Precision oncology advances have enabled extensive applica­
tion of multi-­omics technologies—including genomics, tran­
scriptomics, pathology and radiomics—to cancer diagnosis and 
subtyping. Artificial intelligence (AI) algorithms integrate these 
large-­scale datasets, enhancing diagnostic accuracy and cancer 
classification [107, 108].
Deep neural network (DNN) models achieve high accuracy in 
malignancy identification, particularly when analysing digitised 
histopathological slides to distinguish tumour tissue. For exam­
ple, an AI system (HMS and MITII) detecting breast cancer me­
tastases in haematoxylin and eosin (H&E)-­stained lymph nodes 
(n = 270) achieved an AUC of 0.994, outperforming pathologists 
(AUC 0.810) [109]. Using TCGA whole-­slide images from lung 
adenocarcinoma and squamous cell carcinoma cases (n = 884), 
Yu et al. trained convolutional neural networks to analyse his­
topathology and validated performance in an externa


## Raw_Methods


In this section, we propose lung cancer classification using modified U-Net based lobe segmentation and nodule detection model as demonstrated in Figure 1.

The model consists of three phases: Lobe segmentation, candidate nodule extraction, and lung cancer classification. In the lobe segmentation phase, modified U-Net architecture is used to segment the input CT scans, and lobes are derived as output. Whereas the next candidate nodule extraction phase uses predicted lobes as input and modified U-Net based model is applied for the extraction of the candidate nodule. Furthermore, modified AlexNet-SVM based model is applied on patches of candidate nodules in the third phase and classifies candidate nodules as non-cancer and cancer.


## Discussion


Cette étude propose un modèle automatisé en trois phases pour la classification du cancer du poumon, comprenant la segmentation des lobes pulmonaires, l’extraction des nodules candidats, et la classification des nodules. Les performances du modèle, basé sur une architecture modifiée de U-Net et d’AlexNet couplée à un classifieur SVM, dépassent celles des méthodes standard, notamment en termes de précision, de sensibilité et de spécificité. Les résultats expérimentaux montrent une amélioration significative par rapport à l’architecture U-Net classique, confirmant l’efficacité des modifications apportées.


## Raw_Conclusion


This research presents efficient and effective methods for lobe segmentation, candidate nodule extraction, and lung cancer classification which improved the accuracy. The model uses modified U-Net architecture for lobe segmentation and candidate nodule extraction. Furthermore, modified AlexNet-SVM applies to the classification of pulmonary nodules. The modified AlexNet-SVM based model comprises eight convolutional, three pooling, two fully connected layers, and an SVM algorithm that is used to classify lung cancer.


## Methodologie


L'article présente un modèle automatisé à trois phases pour la classification du cancer du poumon, basé sur une architecture modifiée de U-Net pour la segmentation des lobes pulmonaires, l'extraction des nodules candidats, et la classification des nodules à l’aide d’un modèle hybride AlexNet-SVM. Cet approche vise à améliorer l’automatisation, la précision et la réduction des faux positifs dans la détection précoce du cancer du poumon.


## Synthese


L'article présente un modèle automatisé à trois phases pour la classification du cancer du poumon, basé sur une architecture modifiée de U-Net pour la segmentation des lobes pulmonaires, l'extraction des nodules candidats, et la classification des nodules à l’aide d’un modèle hybride AlexNet-SVM. Cet approche vise à améliorer l’automatisation, la précision et la réduction des faux positifs dans la détection précoce du cancer du poumon.

L’étude visait à proposer une approche unifiée d’apprentissage non supervisé de représentations profondes et de clustering pour segmenter des images médicales 3D, en particulier pour distinguer automatiquement carcinome invasif, carcinome non invasif et tissu normal sur des images micro-CT de spécimens de cancer du poumon.


## Raw_A._Lobe_Segmentation_Phase


Lobe segmentation is the first phase of the lung cancer classification using modified U-Net based lobe segmentation and In the second step, the modified U-Net based model for lobe segmentation predicts the mask from the test CT scans dataset and by using the predicted mask, the lobe is extracted.


## Insight


methodology: Le modèle proposé structure la détection du cancer du poumon en trois phases séquentielles : segmentation des lobes pulmonaires par U-Net modifié, extraction des nodules candidats à partir des lobes prédits via un second U-Net modifié, puis classification cancer/non-cancer des nodules par un modèle hybride AlexNet-SVM modifié appliqué sur des patches.

méthodologie: Le modèle proposé intègre une architecture modifiée de U-Net pour la segmentation des lobes pulmonaires, suivi d'une extraction de nodules candidats, et d'une classification basée sur un modèle hybride AlexNet-SVM.


## Resultats


L'automatisation peut être appliquée à chaque étape du pipeline diagnostique, de l'acquisition/reconstruction à l'aide à la décision, avec des réseaux de neurones profonds surpassant les méthodes classiques en vitesse et qualité d'image. Les techniques de segmentation par deep learning comme U-Net égalent la performance manuelle en réduisant la variabilité inter-observateur, tandis que l'analyse radiomique et les systèmes de décision intégrés permettent d'identifier des biomarqueurs pronostiques complémentaires et de réduire la dépendance à l'expertise humaine.


## Raw_Literature_Review


The main objective of this research is to provide the lung cancer classification method using modified U-Net based lobe segmentation and nodule detection.


## Quote


The deep learning approaches especially U-Net has great potential to influence the clinical applications involving automated biomedical imaging segmentation. [...] it is believed that U-Net based models would be widely applied to address various challenging problems experienced in the biomedical image segmentation for developing real world computer-aided diagnosis systems.

The modified AlexNet-SVM based model comprises eight convolutional, three pooling, two fully connected layers, and an SVM algorithm that is used to classify lung cancer.


## Raw_Translational_Potential:_How_Veterinary_Patients_Serve_As_Spontaneous_Disease_Models_For_Human_Oncology_(Comparative_Oncology)


dify the tumor microenvironment to favor systemic immune responses, a synergy observed in both preclinical work and early clinical reports [116,117]. Artificial intelligence and knowledge-based planning tools can address critical bottlenecks by automating segmentation, predicting achievable dose distributions and standardizing plan quality across centers, which is especially important in settings with limited physics support [121][122][123]. Adoption of shared registries, common reporting checklists for stereotactic and brachytherapy series, and harmonized toxicity grading will increase data interoperability and enable pooled analyses that produce robust, evidence-based recommendations for species-specific practice [118,124]. Finally, global initiatives to expand access through tele-physics, regional training hubs and international guidelines can reduce inequities in care and support ethical, high-quality multicenter clinical research that advances both animal welfare and human oncolog
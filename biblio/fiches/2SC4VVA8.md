# Keypoint-Augmented Self-Supervised Learning for Medical Image Segmentation with Limited Annotation



## Resume


Keypoint-Augmented Self-Supervised Learning for Medical Image Segmentation with Limited Annotation

Learning with Limited Annotations: A Survey on Deep Semi-Supervised Learning for Medical Image Segmentation

PDF - Keypoint-Augmented Self-Supervised Learning for Me...

Pretraining CNN models (i.e., UNet) through self-supervision has become a powerful approach to facilitate medical image segmentation under low annotation regimes. Recent contrastive learning methods encourage similar global representations when the same image undergoes different transformations, or enforce invariance across different image/patch features that are intrinsically correlated. However, CNNextracted global and local features are limited in capturing long-range spatial dependencies that are essential in biological anatomy. To this end, we present a keypoint-augmented fusion layer that extracts representations preserving both short-and long-range self-attention. In particular, we augment the CNN feature map at multiple scales by incorporating an additional input that learns long-range spatial self-attention among localized keypoint features. Further, we introduce both global and local self-supervised pretraining for the framework. At the global scale, we obtain global representations from both the bottleneck of the UNet, and by aggregating multiscale keypoint features. These global features are subsequently regularized through image-level contrastive objectives. At the local scale, we define a distance-based criterion to first establish correspondences among keypoints and encourage similarity between their features. Through extensive experiments on both MRI and CT segmentation tasks, we demonstrate the architectural advantages of our proposed method in comparison to both CNN and Transformer-based UNets, when all architectures are trained with randomly initialized weights. With our proposed pretraining strategy, our method further outperforms existing SSL methods by producing more robust self-attention and achieving state-of-the-art segmentation results. The code is available at https://github.com/zshyang/kaf.git.

Self-learning and One-Shot Learning Based Single-Slice Annotation for 3D Medical Image Segmentation

Medical Image Segmentation with Efficient Use of Annotations and Resources

Self-Supervised Learning for Annotation-Efficient Endoscopic Instrument Segmentation

Few Slices Suffice: Multi-faceted Consistency Learning with Active Cross-Annotation for Barely-Supervised 3D Medical Image Segmentation

Pseudo Label-based Multi-View Annotation for Semi-Supervised Medical Image Segmentation

Adaptive Annotation Correlation Based Multi-Annotation Learning for Calibrated Medical Image Segmentation

Unsupervised Segmentation Evaluation for Image Annotation

Attention, Suggestion and Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Suggestive Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Invited 2 - Annotation-Efficient Deep Learning for Medical Image Segmentation

Dual Annotation Learning with Selective Uncertainty for Medical Image Segmentation with Noisy Labels

Affinity-Graph-Guided Contractive Learning for Pretext-Free Medical Image Segmentation with Minimal Annotation

Annotating Medical Image Data

SAM-guided Cross Pseudo Supervision Learning for Semi-supervised Medical Image Segmentation.

Precise identification of lesions in medical images is crucial for accurate diagnosis and successful treatment. Nevertheless, the limited availability of annotations, coupled with the intricate nature of lesion characteristics, imposes significant constraints on the model's representational capacity. The recently developed vision foundation model, Segment Anything Model (SAM), featuring its unique capability for prompt interaction, has demonstrated remarkable capabilities in natural image segmentation. However, it encounters performance degradation in medical scenarios due to the absence of domain-specific medical knowledge. To address the aforementioned issues, we propose a novel SAM-assisted semi-supervised framework for accurate lesion segmentation, even in scenarios with extremely limited annotations. Concretely, our approach adopts a dual-branch architecture, where each branch incorporates a SAM (ViT-Base) model fine-tuned with adapters. We further design a point prompts generator

Self-prompting Large Vision Models for Few-Shot Medical Image Segmentation

SAM-MPA: Applying SAM to Few-shot Medical Image Segmentation using Mask Propagation and Auto-prompting

Medical image segmentation often faces the challenge of prohibitively expensive annotation costs. While few-shot learning offers a promising solution to alleviate this burden, conventional approaches still rely heavily on pre-training with large volumes of labeled data from known categories. To address this issue, we propose leveraging the Segment Anything Model (SAM), pre-trained on over 1 billion masks, thus circumventing the need for extensive domain-specific annotated data. In light of this, we developed SAM-MPA, an innovative SAM-based framework for few-shot medical image segmentation using Mask Propagation-based Auto-prompting. Initially, we employ k-centroid clustering to select the most representative examples for labelling to construct the support set. These annotated examples are registered to other images yielding deformation fields that facilitate the propagation of the mask knowledge to obtain coarse masks across the dataset. Subsequently, we automatically generate visual

PyMIC: A deep learning toolkit for annotation-efficient medical image segmentation


## Quote


Annotation-Efficient Deep Learning for Medical Imaging

Annotation-Efficient Deep Learning for Medical Imaging


## Synthese


Cette revue examine la segmentation d'images médicales sous supervision limitée, un défi central compte tenu du coût élevé et de la complexité de l'annotation manuelle pixel par pixel par des experts cliniques, ainsi que des contraintes légales et éthiques liées à la confidentialité des données. La rareté des données annotées de haute qualité est aggravée par l'hétérogénéité des populations de patients, des protocoles d'acquisition et des centres d'imagerie, ce qui limite la généralisation des modèles profonds d'état de l'art. Les auteurs positionnent leur contribution par rapport aux revues existantes portant sur l'apprentissage profond en imagerie médicale ou sur des applications spécifiques (cardiaque, tumeurs cérébrales, COVID-19), en proposant une organisation systématique des méthodes de supervision limitée en trois catégories : semi-supervisée, partiellement supervisée et inexactement supervisée. Les auteurs soulignent que la segmentation sous supervision limitée demeure intrinsèquement difficile et nécessite des conceptions de modèles et des stratégies d'apprentissage spécifiques, avec des progrès plus lents que ceux observés en apprentissage entièrement supervisé. Cette revue narrative organise les solutions existantes de segmentation d'images médicales sous supervision limitée en trois catégories complémentaires : la segmentation semi-supervisée, exploitant conjointement données annotées, données non annotées et connaissances a priori ; la segmentation partiellement supervisée, couvrant les régions partiellement annotées, les annotations ponctuelles, l'annotation par tranches, la segmentation interactive et la segmentation multi-classes à partir de jeux de données partiellement étiquetés ; et la segmentation inexactement supervisée, traitant des étiquettes bruitées et des annotations par boîtes englobantes. Les auteurs constatent que la segmentation sous supervision limitée demeure intrinsèquement difficile, exigeant des architectures de modèles et des stratégies d'apprentissage spécifiquement conçues pour compenser le manque d'annotations denses et précises. Ils soulignent en outre que les progrès réalisés dans ce domaine restent plus lents que ceux observés en apprentissage entièrement supervisé, ce qui identifie un espace de recherche encore largement ouvert. La revue se conclut par une discussion des directions futures envisageables pour combler cet écart de performance et de maturité méthodologique.
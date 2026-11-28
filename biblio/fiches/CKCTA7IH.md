# Affinity-Graph-Guided Contractive Learning for Pretext-Free Medical Image Segmentation with Minimal Annotation



## Resume


Affinity-Graph-Guided Contractive Learning for Pretext-Free Medical Image Segmentation with Minimal Annotation

PDF - Affinity-Graph-Guided Contractive Learning for Pre...

The combination of semi-supervised learning (SemiSL) and contrastive learning (CL) has been successful in medical image segmentation with limited annotations. However, these works often rely on pretext tasks that lack the specificity required for pixel-level segmentation, and still face overfitting issues due to insufficient supervision signals resulting from too few annotations. Therefore, this paper proposes an affinitygraph-guided semi-supervised contrastive learning framework (Semi-AGCL) by establishing additional affinity-graph-based supervision signals between the student and teacher network, to achieve medical image segmentation with minimal annotations without pretext. The framework first designs an average-patchentropy-driven inter-patch sampling method, which can provide a robust initial feature space without relying on pretext tasks. Furthermore, the framework designs an affinity-graph-guided loss function, which can improve the quality of the learned representation and the model's generalization ability by exploiting the inherent structure of the data, thus mitigating overfitting. Our experiments indicate that with merely 10% of the complete annotation set, our model approaches the accuracy of the fully annotated baseline, manifesting a marginal deviation of only 2.52%. Under the stringent conditions where only 5% of the annotations are employed, our model exhibits a significant enhancement in performance-surpassing the second-best baseline by 23.09% on the dice metric and achieving an improvement of 26.57% on the notably arduous CRAG and ACDC datasets.

Keypoint-Augmented Self-Supervised Learning for Medical Image Segmentation with Limited Annotation

EviPrompt: A Training-Free Evidential Prompt Generation Method for Adapting Segment Anything Model in Medical Images

Learning with Limited Annotations: A Survey on Deep Semi-Supervised Learning for Medical Image Segmentation

Reducing Reliance on Expensive Annotations in Medical Image Segmentation Via Diffusion Models and Segment Anything Model

Adaptive Annotation Correlation Based Multi-Annotation Learning for Calibrated Medical Image Segmentation

PSAM: Prompt-based Segment Anything Model Adaption for Medical Image Segmentation

Few Slices Suffice: Multi-faceted Consistency Learning with Active Cross-Annotation for Barely-Supervised 3D Medical Image Segmentation

Few-Shot Adaptation of Training-Free Foundation Model for 3D Medical Image Segmentation

Dual Annotation Learning with Selective Uncertainty for Medical Image Segmentation with Noisy Labels

Learning With Context Feedback Loop for Robust Medical Image Segmentation

Medical Image Segmentation with Efficient Use of Annotations and Resources

SAM-guided Cross Pseudo Supervision Learning for Semi-supervised Medical Image Segmentation.

Precise identification of lesions in medical images is crucial for accurate diagnosis and successful treatment. Nevertheless, the limited availability of annotations, coupled with the intricate nature of lesion characteristics, imposes significant constraints on the model's representational capacity. The recently developed vision foundation model, Segment Anything Model (SAM), featuring its unique capability for prompt interaction, has demonstrated remarkable capabilities in natural image segmentation. However, it encounters performance degradation in medical scenarios due to the absence of domain-specific medical knowledge. To address the aforementioned issues, we propose a novel SAM-assisted semi-supervised framework for accurate lesion segmentation, even in scenarios with extremely limited annotations. Concretely, our approach adopts a dual-branch architecture, where each branch incorporates a SAM (ViT-Base) model fine-tuned with adapters. We further design a point prompts generator

Gaze-Guided Medical Image Segmentation: A Training-Free Approach using SAM Foundation Model.

Medical image segmentation is essential but time-consuming, driving the need for automation. While deep learning models have shown success, their dependence on large labeled datasets and costly training limits accessibility. Foundation models like SAM enable zero-shot segmentation via user-provided prompts, eliminating task-specific training. However, adapting SAM to medical imaging often requires training task-specific adapters on labeled data. Training-free approaches provide a viable alternative, allowing resource-limited clinical centers to use foundation models without additional labeled data or fine-tuning. Identifying effective prompts is key to optimizing foundation models in a training-free setting. Studies suggest bounding boxes offer the best segmentation guidance, yet they still require significant manual input.To overcome this, we investigate eye-gaze data as an implicit, efficient prompt for SAM-based segmentation, providing a natural, low-cost alternative to manual bound


## Conclusion


To alleviate the problem that methods combining semisupervised learning and contrastive learning rely on pretext tasks and insufficient supervision signals, we propose an affinity-graph-guided semi-supervised contrastive learning framework (Semi-AGCL) to achieve medical image segmentation without pretext under extremely few annotations. Evaluation on three medical segmentation datasets spanning multiple domains, our framework outperforms SOTA methods with minimal annotations, confirming its effectiveness and generalizability.

Les méthodes d'apprentissage à faible coût d'annotation, notamment l'apprentissage faiblement supervisé, l'adaptation de domaine sans source et l'apprentissage semi-supervisé, sont prometteuses pour la segmentation d'images médicales. Des recherches futures visent à atteindre une segmentation d'images médicales entièrement sans annotation.


## Raw_Conclusion


To alleviate the problem that methods combining semisupervised learning and contrastive learning rely on pretext tasks and insufficient supervision signals, we propose an affinity-graph-guided semi-supervised contrastive learning framework (Semi-AGCL) to achieve medical image segmentation without pretext under extremely few annotations. Semi-AGCL first designs an average-patch-entropy-driven interpatch sampling method, which can provide a powerful initial feature space without pretext tacks; and then it designs a new affinity-graph-based loss function between the student and teacher networks to improve the model's generalization ability. Evaluation on three medical segmentation datasets spanning multiple domains, our framework outperforms SOTA methods with minimal annotations, confirming its effectiveness and generalizability.


## Raw_Introduction


• To alleviate the problem of the reliance on pretext and the overfitting problem caused by the lack of supervision signals, we propose an affinity-graph-guided semisupervised contrastive learning framework (Semi-AGCL) to achieve high-precision medical image segmentation with extremely few annotations. • We use an affinity graph as an external constraint on the generated pseudo labels with our affinity mass loss to minify class-discriminative features without any explicit training on pretext tasks, thereby demonstrating generalizability across multiple domains. Furthermore, we utilize a patch-based CL framework, wherein the selection of positive and negative patches is steered by an entropybased metric, informed by the pseudo-labels garnered in the SemiSL setting. This approach averts class collision, i.e., the forceful and unguided contrasting of semantically akin instances within the CL framework. • Following evaluation across three datasets from diverse domains, our method has demon

• We developed a prompt-free SAM2-based model for medical image segmentation. The proposed SAM2-SGP framework incorporated in-context learning with SAM2 and could achieve superior performance compared to other reference methods.

• We developed a prompt-free SAM2-based model for medical image segmentation. The proposed SAM2-SGP framework incorporated in-context learning with SAM2 and could achieve superior performance compared to other reference methods.


## Quote


Discuter des orientations de recherche vers une segmentation d’images médicales sans annotations

Des recherches futures visent à atteindre une segmentation d'images médicales entièrement sans annotation.
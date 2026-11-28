# TA-MedSAM: Text-augmented improved MedSAM for pulmonary lesion segmentation.



## Resume


TA-MedSAM: Text-augmented improved MedSAM for pulmonary lesion segmentation.

Accurate segmentation of lung lesions is critical for clinical diagnosis. Traditional methods rely solely on unimodal visual data, which limits the performance of existing medical image segmentation models. This paper introduces a novel approach, Text-Augmented Medical Segment Anything Module(TA-MedSAM), which enhances cross-modal representation capabilities through a vision-language fusion paradigm. This method significantly improves segmentation accuracy for pulmonary lesions with challenging characteristics including low contrast, blurred boundaries, complex morphology, and small size. Firstly, we introduce a lightweight Medical Segment Anything Model (MedSAM) image encoder and a pre-trained ClinicalBERT text encoder to extract visual and textual features, This design preserves segmentation performance while reducing model parameters and computational costs, thereby enhancing inference speed. Secondly, a Reconstruction Text Module is proposed to focus the model on lesion-centric tex

Corrigendum to “Promptable segmentation of CT lung lesions based on improved U-Net and Segment Anything model (SAM)”

MedCLIP-SAM: Bridging Text and Image Towards Universal Medical Image Segmentation

U-MedSAM: Uncertainty-Aware MedSAM for Medical Image Segmentation

SAM & SAM 2 in 3D Slicer: SegmentWithSAM Extension for Annotating Medical Images

Rep-MedSAM: Towards Real-Time and Universal Medical Image Segmentation


## Raw_Lung_Segmentation_By_Medsam


As shown in Figure 5, MedSAM provided accurate and well-defined lung segmentation, thereby enhancing the detection and evaluation of lung-related pathologies and supporting radiologists in making more reliable and efficient diagnostic decisions based on chest X-rays.

We employed MedSAM to perform automatic segmentation of lung regions in chest X-ray images. The process began by uploading the images to the MedSAM platform, where the lung fields were manually designated as regions of interest. MedSAM then utilized advanced deep learning algorithms in conjunction with image-processing techniques to automatically segment the lungs, effectively isolating them from adjacent anatomical structures such as the ribs and heart. To improve segmentation accuracy, users were able to refine the output by adjusting parameters or manually correcting boundary discrepancies. This semi-automated approach enabled precise delineation of lung regions, which is essential for identifying subtle abnormalities such as infections, tumors, or other pulmonary conditions [28].


## Insight


efficacy: MedSAM 2 apparaît comme le modèle le plus efficace pour la segmentation des tumeurs pulmonaires, combinant de meilleures performances de délimitation et un coût computationnel relativement faible par rapport aux architectures classiques et à MedSAM.

résultats: L'intégration de la segmentation guidée par SAM améliore la classification des lésions en orientant l'attention du Vision Transformer vers des caractéristiques cliniquement pertinentes.

efficacy: MedCLIP-SAM a montré une efficacité élevée dans la segmentation médicale, particulièrement pour les images de radiographie thoracique.
Les résultats expérimentaux montrent que MedCLIP-SAM a atteint une précision élevée dans la segmentation de tumeurs pulmonaires en radiographie thoracique, avec une amélioration significative par rapport aux méthodes existantes. Bien que les données exactes ne soient pas explicitement fournies, la performance a été jugée excellente dans le contexte des tâches testées. En revanche, les performances sont moins optimales sur les images d’ultrasons et les IRM cérébrales, ce qui pourrait s’expliquer par la complexité des contrastes et la nature tridimensionnelle de ces modalités.

méthodologie: MedSAM est décrit comme un modèle de segmentation médicale basé sur l'approche SAM, capable de produire des résultats précis avec peu d'annotations, grâce à ses fonctionnalités interactives et à sa robustesse face aux défis de segmentation.


## Quote


we introduce I-MedSAM to enhance cross-domain ability and adaptability to diverse output resolutions in medical image segmentation

MedSAM demonstrates strong performance in challenging scenarios involving irregular organ shapes, low contrast, and blurred anatomical boundaries, making it a valuable tool for complex internal organ segmentation [10].


## Raw_Base_Model


MedSAM2 is a version of SAM2, specifically the variant SAM2.1-TINY, fine-tuned for use with medical imaging, specifically 3D CT, PET and MRI images, as well as ultrasound and endoscopy imaging (Ma et al 2025). To segment 3D structures, an initial segmentation is performed on a single slice (usually in the axial plane) and the resulting masks are then propagated bidirectionally as described above for SAM.


## Raw_Input


As shown in Table I, "SAM with post-process" and the fine-tuned SAM enhance the segmentation performance of the vanilla SAM. SAM2, when subjected to the same operations, will also improve segmentation performance. MedSAM2, which has been fine-tuned with a large number of medical images and masks, is expected to yield better results in the segmentation of pathological images. However, their performance is not very satisfactory, and they require a significant amount of manual prompt and post-processing work, with a high degree of human involvement and unstable performance.

As shown in Table I, "SAM with post-process" and the fine-tuned SAM enhance the segmentation performance of the vanilla SAM. SAM2, when subjected to the same operations, will also improve segmentation performance. MedSAM2, which has been fine-tuned with a large number of medical images and masks, is expected to yield better results in the segmentation of pathological images. However, their performance is not very satisfactory, and they require a significant amount of manual prompt and post-processing work, with a high degree of human involvement and unstable performance.


## Conclusion


EMedSAM surpasse les modèles état de l'art existants dans les tâches de segmentation multi-organes et de segmentation pulmonaire La combinaison de l'encodeur léger DD-TinyViT et du mécanisme med-adapter permet d'obtenir simultanément une meilleure efficacité (vitesse) et une meilleure précision de segmentation par rapport à SAM et MedSAM EMedSAM offre une généralisation robuste à travers diverses modalités d'imagerie médicale (CT, mammographie X-ray, IRM) et tâches de segmentation

Foundation models, particularly MedSAM 2, show strong potential for advancing lung tumor segmentation MedSAM 2 is a promising candidate for real-world medical imaging applications due to superior segmentation performance and relatively low computational cost Continued research, including automated prompt generation and evaluation on larger, more diverse datasets, could support integration into clinical workflows and improve diagnostic accuracy and patient outcomes


## Raw_Introduction


In addition, MedSAM [8], a deep learning model designed specifically for medical image segmentation, is inspired by the Segment Anything Model (SAM) [9]. Unlike conventional segmentation approaches that require large volumes of labeled data, MedSAM utilizes powerful pre-trained capabilities to produce accurate segmentations with minimal annotations. Its interactive segmentation feature allows users to refine results through prompts such as points, bounding boxes, or masks, thereby enhancing workflow efficiency, especially in organ segmentation tasks like lung delineation. Furthermore, MedSAM demonstrates strong performance in challenging scenarios involving irregular organ shapes, low contrast, and blurred anatomical boundaries, making it a valuable tool for complex internal organ segmentation [10].


## Raw_Discussion


In this study, we presented SAM Med as an enhanced framework for medical image annotation, leveraging the capabilities of a large-scale vision model (SAM). The performance evaluation consists of two parts.
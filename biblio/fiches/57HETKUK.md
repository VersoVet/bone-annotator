# An Interactive Annotation Method Based on Incremental Learning



## Resume


An Interactive Annotation Method Based on Incremental Learning

An interactive tool for manual, semi-automatic and automatic video annotation

Active learning based image annotation

Effective image annotation via active learning

Deep learning based active learning technique for data annotation and improve the overall performance of classification models

A learning-based hybrid tagging and browsing approach for efficient manual image annotation

Image Annotation Based on Graph Learning

Semi-automatic video semantic annotation based on active learning

An interactive tool for semi-automated leaf annotation

An incremental learning framework combining sample confidence and discrimination with an application to automatic image annotation

Annotation cost-sensitive active learning by tree sampling

Active Learning With Sampling by Uncertainty and Density for Data Annotations

PDF - Toward Interactive Self-Annotation For Video Objec...

Amount and variety of training data drastically affect the performance of CNNs. Thus, annotation methods are becoming more and more critical to collect data efficiently. In this paper, we propose a simple yet efficient Interactive Self-Annotation framework to cut down both time and human labor cost for video object bounding box annotation. Our method is based on recurrent self-supervised learning and consists of two processes: automatic process and interactive process, where the automatic process aims to build a supported detector to speed up the interactive process. In the Automatic Recurrent Annotation, we let an off-the-shelf detector watch unlabeled videos repeatedly to reinforce itself automatically. At each iteration, we utilize the trained model from the previous iteration to generate better pseudo ground-truth bounding boxes than those at the previous iteration, recurrently improving self-supervised training the detector. In the Interactive Recurrent Annotation, we tackle the human-in-the-loop annotation scenario where the detector receives feedback from the human annotator. To this end, we propose a novel Hierarchical Correction module, where the annotated frame-distance binarizedly decreases at each time step, to utilize the strength of CNN for neighbor frames. Experimental results on various video datasets demonstrate the advantages of the proposed framework in generating high-quality annotations while reducing annotation time and human labor costs.

Automatic Image Annotation Using Convex Deep Learning Models


## Raw_Methods


es can boost the annotation performance.


## Quote


Interactive Recurrent Annotation, which smoothly incorporates interactive correction from a human annotator in the loop to gradually improve the detector

The integration of contextual information can improve annotation efficiency in active learning.

In this work, we present a set of methods that efficiently select promising examples to be labeled by a human annotator for active learning and continuous exploration.

ChamView combines iterative learning with human interaction to improve annotation.


## Raw_Introduction


In this paper, we propose an annotation process based on Active Learning (AL) [7,33] to make the data annotation process for learning deep pose estimation models faster and more cost-effective. Our AL based approach focus the annotation budget (time and cost) on the most valuable samples.

In this paper, we propose an annotation process based on Active Learning (AL) [7,33] to make the data annotation process for learning deep pose estimation models faster and more cost-effective. Our AL based approach focus the annotation budget (time and cost) on the most valuable samples.


## Raw_Domain_Expert_Knowledge_Annotation


optimize related annotation tasks.


## Synthese


L'article présente une méthode itérative d'apprentissage actif combinant des techniques de regroupement non supervisées pour améliorer la sélection des documents à annoter manuellement dans le contexte de la reconnaissance d'entités nommées (NER). Contrairement aux approches classiques basées sur l'incertitude ou la densité, la méthode proposée intègre à la fois la représentativité et l'informaticité des documents, en sélectionnant des exemples proches des centroïdes de cluster ainsi que des éléments situés à la frontière. Les résultats montrent une amélioration constante par rapport aux méthodes existantes, soulignant l'importance de la diversité et de la représentativité des échantillons sélectionnés. Les résultats de l'application des méthodes d'apprentissage actif sur le jeu de données BioCreative montrent que la méthode de clustering proposée (AL(proposed)) surpasse de manière constante les méthodes antérieures, notamment AL(Cluster+Density) et AL(Density), en termes d'amélioration progressive. Contrairement à ces dernières, qui nécessitent un plus grand nombre d'échantillons pour obtenir des performances stables, la méthode proposée démontre une efficacité accrue dès les premières itérations. De plus, les méthodes basées sur l'incertitude générale (comme l'entropie et l'erreur de Gibbs) ne présentent pas de gains significatifs par rapport à la sélection aléatoire. Enfin, la méthode proposée améliore la performance de 36,3 % par rapport à la baseline, ce qui souligne son avantage par rapport aux approches existantes. L'article présente une méthode itérative d'apprentissage actif appliquée à l'annotation de documents biomédicaux, visant à réduire le coût de l'étiquetage manuel. Les auteurs proposent un système de notation basé sur un score d'informativité, intégrant la structure prédicat-argument et la hiérarchie des ontologies, ainsi qu'une approche de regroupement prenant en compte à la fois l'informativité et la représentativité des documents sélectionnés. Ces stratégies permettent d'améliorer l'efficacité de l'apprentissage supervisé tout en réduisant le besoin d'annotations manuelles.

L'article présente une méthode d'annotation d'images efficace basée sur l'apprentissage actif, appliquée à un ensemble de 2000 images Corel et provenant d'Internet. L'étude compare trois scénarios d'annotation initiale (0 %, 10 %, 20 %) et trois stratégies de sélection des étiquettes (ordre séquentiel, aléatoire avec remise, aléatoire sans remise). L'apprentissage actif est utilisé pour itérativement sélectionner les images les plus ambiguës, améliorant ainsi la précision du modèle tout en réduisant l'effort d'annotation manuelle. Les résultats montrent que l'apprentissage actif améliore significativement la couverture d'annotation, indépendamment de la méthode de requête utilisée. L'annotation initiale, même faible (0 %), permet d'atteindre une couverture de 80 % après 200 itérations, tandis qu'une annotation initiale de 10 % conduit à 90 % de couverture. Ces résultats soulignent l'efficacité de la combinaison de la propagation d'étiquettes et de l'apprentissage actif pour réduire l'effort d'annotation manuelle. L'article conclut que l'approche en deux étapes, combinant l'apprentissage automatique (SVM-OPC) et l'apprentissage actif intégré au feedback de pertinence, améliore significativement la qualité des annotations d'images. Les résultats montrent que l'ordre d'annotation n'a pas d'impact sur la progression de l'amélioration, ce qui permet une collecte d'annotations efficace par le biais d'un système accessible au public. Les auteurs soulignent également la nécessité d'explorer les problèmes d'évolutivité pour appliquer ces techniques à des bases de données plus grandes.


## Raw_Prompt-Based_Semi-Automatic_Segmentation


e annotation process.


## Discussion


L'article présente une méthode itérative d'apprentissage actif appliquée à l'annotation de documents biomédicaux, visant à réduire le coût de l'étiquetage manuel. Les auteurs proposent un système de notation basé sur un score d'informativité, intégrant la structure prédicat-argument et la hiérarchie des ontologies, ainsi qu'une approche de regroupement prenant en compte à la fois l'informativité et la représentativité des documents sélectionnés. Ces stratégies permettent d'améliorer l'efficacité de l'apprentissage supervisé tout en réduisant le besoin d'annotations manuelles.


## Insight


implications: Selon les auteurs, l'approche interactive par apprentissage actif permet de réduire substantiellement l'annotation artificielle tout en obtenant un résultat souhaitable en peu d'itérations, ce qui en fait une alternative aux techniques nécessitant de nombreuses annotations.
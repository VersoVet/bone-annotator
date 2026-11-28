# Methods and frameworks of annotation cost optimization for deep learning algorithms applied to medical imaging



## Conclusion


There is a need for innovative methodologies that enable annotation-efficient deep learning for medical imaging


## Resume


Methods and frameworks of annotation cost optimization for deep learning algorithms applied to medical imaging

Méthodes et systèmes d'optimisation de la charge d'annotation en imagerie médicale pour les algorithmes d'apprentissage
                Ces dernières années, la quantité de données d'imagerie médicale n'a cessé de croître. En 1980, 30 minutes d'acquisition étaient nécessaires pour obtenir 40 images médicales.Aujourd'hui, 1000 images peuvent être acquises en 4 secondes. Cette croissance de la quantité de données est allée de pair avec le développement de techniques d'apprentissage profond qui ont besoin d'annotations de qualité pour être entraînées. En imagerie médicale, les annotations sont beaucoup plus coûteuses à obtenir car elles nécessitent l'expertise d'un radiologue dont le temps est limité.L'objectif de cette thèse est de proposer et de développer des méthodes permettant de limiter la charge d'annotation en imagerie médicale tout en maintenant une performance élevée des algorithmes d'apprentissage profond.Dans la première partie de cette thèse, nous étudions les méthodes d'apprentissage auto-supervisé. Ces méthodes introduisent des sous-tâches de différents types : approches génératives, contextuelle et basée sur l'auto-distillation. Ces tâches sont utilisées pour pré-entraîner un réseau de neurones sans annotations supplémentaires afin de tirer profit des données non annotées disponibles.La plupart de ces tâches utilisent des perturbations assez génériques, sans rapport avec la tâche supervisée sous-jacente et échantillonnées au hasard dans une liste avec des paramètres fixés. La meilleure façon de combiner et de choisir ces perturbations et leurs paramètres n'est pas encore claire. En outre, certaines perturbations peuvent être préjudiciables à la tâche supervisée objectif. Certains travaux atténuent ce problème en concevant des sous-tâches pour une tâche supervisée spécifique, en particulier dans le domaine de l'imagerie médicale. Mais ces tâches ne se généralisent pas bien à d'autres problèmes.Un équilibre doit donc être trouvé entre l'optimisation de la perturbation ou de la sous-tâche pour un problème supervisé donné et la capacité de généralisation de la méthode.Parmi les méthodes basées sur le contexte, les approches d'apprentissage contrastif proposent une tâche de discrimination par instance : l'espace latent est structuré suivant la similarité entre différentes instances. La définition de la similarité des instances est le principal défi de ces approches et a été largement explorée.Lorsque des perturbations sont utilisées pour définir la similarité entre les images, les mêmes questions d'optimisation des perturbations se posent.Nous introduisons un générateur de perturbations optimisé pour le pré-entraînement contrastif guidé par une petite quantité de supervision.Les annotations de classes et certaines métadonnées ont été utilisées pour conditionner la similarité des instances, mais ces données peuvent être sujettes à la variabilité des annotateurs, en particulier dans le domaine médical. Certaines méthodes ont été proposées pour utiliser la confiance dans l'apprentissage supervisé et auto-supervisé, mais elles sont principalement basées sur les valeurs de la fonction de perte. Cependant, la confiance dans les annotations et les métadonnées est souvent liée à des connaissances a priori du domaine, telles que l'acquisition des données, l'expérience et l'accord entre les annotateurs. Ceci est encore plus pertinent pour les données médicales.Dans la deuxième partie de cette thèse, nous proposons une fonction de perte contrastive prenant en compte la confiance des annotations pour le problème spécifique de la détection des lésions du cancer de la prostate.Enfin, nous explorons quelques approches pour appliquer l'apprentissage auto-supervisé et contrastif à la segmentation des lésions du cancer de la prostate.

A New Framework to Reduce Doctor&#x2019;s Workload for Medical Image Annotation

Accurate annotation of the medical image is the crucial step for image artificial intelligence (AI) clinical application. However, annotating medical image will incur a lot of annotation efforts and expense due to its high complexity and needing experienced doctors. In order to reduce the cost of annotation, several active learning methods have been proposed previously. However, the focus of these methods is to reduce the number of annotation candidates with little regard for doctor&#x2019;s workload, which is not enough for medical image annotation, since even annotating a small amount of data will take a lot of time for doctors. In order to effectively reduce the workload of doctors, we developed a new framework for medical image annotation. First, by combining active learning and U-shape network, we employed a suggestive annotation strategy to select the most effective annotation candidates. We then exploited a fine annotation platform to alleviate annotating efforts on each candida

Impact on Cost and Expert Time of Data-Efficient Deep Learning for Medical Image Segmentation.

A deep learning–based expert-guided annotation loop reduced annotation time and estimated cost while generating high-quality reference standard CT and MRI segmentations and was feasible to implement in a clinical environment without coding.

Annotating Medical Image Data

Attention, Suggestion and Annotation: A Deep Active Learning Framework for Biomedical Image Segmentation

Use of deep learning to automate the annotation of USG lung image data

PyMIC: A deep learning toolkit for annotation-efficient medical image segmentation

PDF - A New Framework to Reduce Doctor&#x2019;s Workload...

Accurate annotation of the medical image is the crucial step for image artificial intelligence (AI) clinical application. However, annotating medical image will incur a lot of annotation efforts and expense due to its high complexity and needing experienced doctors. In order to reduce the cost of annotation, several active learning methods have been proposed previously. However, the focus of these methods is to reduce the number of annotation candidates with little regard for doctor's workload, which is not enough for medical image annotation, since even annotating a small amount of data will take a lot of time for doctors. In order to effectively reduce the workload of doctors, we developed a new framework for medical image annotation. First, by combining active learning and U-shape network, we employed a suggestive annotation strategy to select the most effective annotation candidates. We then exploited a fine annotation platform to alleviate annotating efforts on each candidate and utilized a new criterion to quantitatively calculate the efforts of doctors. In this paper, we used MR brain tissue segmentation as an example to evaluate the proposed method. The extensive experiments with the IBSR18 and MRBrainS18 Challenge datasets showed that with the proposed strategy, only 60% of the annotation candidates were needed to achieve the most advanced segmentation performance, and the annotation workload of doctors can be alleviated by at least 44%, 44%, and 47% on cerebrospinal fluid (CSF), gray matter (GM), and white matter (WM), respectively. Meanwhile, our proposed method was proven to be effective for annotation of clinical data collected from our hospital, where the annotation workload of doctors was alleviated by at least 32% on WM and the time of annotating each clinical candidate is expected to be saved by at least 64%.


## Quote


There is a need for innovative methodologies that enable annotation-efficient deep learning for medical imaging

Annotation-Efficient Deep Learning for Medical Imaging

Annotation-Efficient Deep Learning for Medical Imaging

we introduce a deep active learning framework for the classification of BC histopathological images to reduce annotation costs

Address the challenge of annotation-efficient deep learning for medical imaging with a holistic approach


## Synthese


L'essor du deep learning en imagerie médicale a considérablement accru la demande en données annotées de haute qualité, ces annotations (Ground-Truth) étant indispensables à l'entraînement, aux tests et à l'évaluation des modèles de diagnostic assisté par ordinateur (CAD). Les outils d'annotation se répartissent en trois modalités - manuelle, semi-automatique et automatique - et prennent en charge diverses techniques graphiques telles que les polygones, points, lignes, polylignes ou masques dessinés à main levée, appliquées à des tâches allant de la classification d'image à la segmentation au niveau du pixel. Une revue comparative de 13 outils d'annotation d'images médicales, évalués selon sept critères (plateforme, zoom, coût, formats d'entrée/sortie, types d'annotation graphique et méthode d'annotation), montre que malgré leur caractère chronophage et leur coût en ressources humaines expertes, les outils d'annotation manuelle demeurent les plus répandus dans le domaine médical. Les approches semi-automatiques et automatiques, quant à elles, permettraient de réduire le temps et les efforts requis tout en offrant de meilleurs résultats comparativement à l'annotation strictement manuelle.


## Methodologie


L'essor du deep learning en imagerie médicale a considérablement accru la demande en données annotées de haute qualité, ces annotations (Ground-Truth) étant indispensables à l'entraînement, aux tests et à l'évaluation des modèles de diagnostic assisté par ordinateur (CAD). Les outils d'annotation se répartissent en trois modalités - manuelle, semi-automatique et automatique - et prennent en charge diverses techniques graphiques telles que les polygones, points, lignes, polylignes ou masques dessinés à main levée, appliquées à des tâches allant de la classification d'image à la segmentation au niveau du pixel. Une revue comparative de 13 outils d'annotation d'images médicales, évalués selon sept critères (plateforme, zoom, coût, formats d'entrée/sortie, types d'annotation graphique et méthode d'annotation), montre que malgré leur caractère chronophage et leur coût en ressources humaines expertes, les outils d'annotation manuelle demeurent les plus répandus dans le domaine médical. Les approches semi-automatiques et automatiques, quant à elles, permettraient de réduire le temps et les efforts requis tout en offrant de meilleurs résultats comparativement à l'annotation strictement manuelle.
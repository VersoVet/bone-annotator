# LabelBOT: A Human-in-the-Loop Classification Assistance in the BIIGLE Image Annotation Tool



## Resume


LabelBOT: A Human-in-the-Loop Classification Assistance in the BIIGLE Image Annotation Tool

In marine science and engineering, growing volumes of imaging data are used in exploration and monitoring. The process of manual annotation of this data (i.e. marking and describing objects of interest with labels), to extract quantitative data or to collect many examples for AI applications, is a very time-consuming task and requires a high level of expert experience to achieve annotations of sufficient quality and consistency. To address this challenge, we introduce LabelBOT, a human-in-the-loop classification annotation assistant that supports and accelerates the annotation process by providing relevant, real-time label suggestions. Rather than replacing human annotators, LabelBOT functions as a collaborative tool to reduce repetitive work, benefiting both experts and non-experts. LabelBOT operates on 384-dimensional feature vectors extracted using the DINOv2 self-supervised model and performs classification through cosine similarity-based Approximate-Nearest Neighbors (ANN) using t

PDF - LabelBOT: A Human-in-the-Loop Classification Assis...

In marine science and engineering, growing volumes of imaging data are used in exploration and monitoring. The process of manual annotation of this data (i.e. marking and describing objects of interest with labels), to extract quantitative data or to collect many examples for AI applications, is a very time-consuming task and requires a high level of expert experience to achieve annotations of sufficient quality and consistency. To address this challenge, we introduce LabelBOT, a human-in-the-loop classification annotation assistant that supports and accelerates the annotation process by providing relevant, real-time label suggestions. Rather than replacing human annotators, LabelBOT functions as a collaborative tool to reduce repetitive work, benefiting both experts and non-experts. LabelBOT operates on 384-dimensional feature vectors extracted using the DINOv2 self-supervised model and performs classification through cosine similarity-based Approximate-Nearest Neighbors (ANN) using the Hierarchical Navigable Small World (HNSW) index for fast sub-second vector search. The system has been evaluated on two expert-annotated datasets: a marine fish imagery dataset (OBSEA) and an industrial dataset from visual marine inspections (Marine Infrastructure). It achieves 61% Top-1 and 90% Top-3 accuracy on OBSEA, and 71% Top-1 and 92% Top-3 accuracy on the Marine Infrastructure dataset. LabelBOT is fully integrated into the BIIGLE image annotation platform utilizing ONNX-runtime, for fast and efficient browser-based feature vector generation. Its responsive user interface offers immediate classification suggestions accelerating the workflow without disrupting the user's control.

LabelMe: Online Image Annotation and Applications

LabelMe: A Database and Web-Based Tool for Image Annotation

Impact of Human-in-the-Loop Paradigm in AI Labeling and Annotation

PyTAGIT: a scalable and interactive human-in-the-loop tool for fast image annotation

Human-in-the-loop image segmentation and annotation

A Study on Reducing Big Data Image Annotation Burden Through Iterative Expert-In-The-Loop Strategy

Toward Scalable Human-in-the-Loop Annotation Error Detection with Label Noise-Aware Training

ByLabel: A Boundary Based Semi-Automatic Image Annotation Tool


## Quote


Object classification, however, remains a challenge, especially for rare marine species or uncertain structural damage. This motivated the development of LabelBOT, a humanin-the-loop classification annotation assistant integrated into BIIGLE.

In such cases, fully automatic classification is challenging, making a human-in-the-loop approach more suitable, where LabelBOT enables users to incorporate domain knowledge into the final decision.


## Methodologie


L'article présente LabelBOT, un assistant d'annotation de classification intégré à la plateforme BIIGLE, conçu pour améliorer l'efficacité de l'annotation manuelle d'images marines et industrielles. Face à l'explosion des données visuelles, notamment dans les environnements marins, LabelBOT utilise un processus en deux étapes basé sur la recherche de similarité vectorielle pour proposer des étiquettes pertinentes. L'outil s'appuie sur l'index HNSW pour accélérer la recherche des voisins les plus proches, réduisant ainsi les contraintes de performance liées aux méthodes traditionnelles.

L’article présente LabelBOT, un assistant d’annotation de classification intégré à la plateforme collaborative BIIGLE, conçu pour faciliter l’interprétation de grands volumes d’images marines et d’infrastructures sous-marines acquises notamment par AUV, ROV et AAV. Face au coût, à la rareté de l’expertise et aux erreurs associées à l’annotation manuelle, les auteurs situent LabelBOT dans une approche human-in-the-loop visant à améliorer le processus manuel plutôt qu’à le remplacer entièrement. Sur le plan méthodologique, LabelBOT propose jusqu’à trois étiquettes pour une région d’intérêt (ROI) via une recherche de similarité vectorielle accélérée par l’index HNSW. Son fonctionnement s’articule en deux étapes : extraction d’un vecteur de caractéristiques à partir de la ROI, puis recherche des ROI annotées les plus similaires dans la base.


## Synthese


L'article présente LabelBOT, un assistant d'annotation de classification intégré à la plateforme BIIGLE, conçu pour améliorer l'efficacité de l'annotation manuelle d'images marines et industrielles. Face à l'explosion des données visuelles, notamment dans les environnements marins, LabelBOT utilise un processus en deux étapes basé sur la recherche de similarité vectorielle pour proposer des étiquettes pertinentes. L'outil s'appuie sur l'index HNSW pour accélérer la recherche des voisins les plus proches, réduisant ainsi les contraintes de performance liées aux méthodes traditionnelles.

L’article présente LabelBOT, un assistant d’annotation de classification intégré à la plateforme collaborative BIIGLE, conçu pour faciliter l’interprétation de grands volumes d’images marines et d’infrastructures sous-marines acquises notamment par AUV, ROV et AAV. Face au coût, à la rareté de l’expertise et aux erreurs associées à l’annotation manuelle, les auteurs situent LabelBOT dans une approche human-in-the-loop visant à améliorer le processus manuel plutôt qu’à le remplacer entièrement. Sur le plan méthodologique, LabelBOT propose jusqu’à trois étiquettes pour une région d’intérêt (ROI) via une recherche de similarité vectorielle accélérée par l’index HNSW. Son fonctionnement s’articule en deux étapes : extraction d’un vecteur de caractéristiques à partir de la ROI, puis recherche des ROI annotées les plus similaires dans la base.

L'article présente LabelBOT, un assistant d'annotation de classification intégré à la plateforme BIIGLE, conçu pour améliorer l'efficacité de l'annotation manuelle d'images marines et industrielles. Face à l'explosion des données visuelles, notamment dans les environnements marins, LabelBOT utilise un processus en deux étapes basé sur la recherche de similarité vectorielle pour proposer des étiquettes pertinentes. L'outil s'appuie sur l'index HNSW pour accélérer la recherche des voisins les plus proches, réduisant ainsi les contraintes de performance liées aux méthodes traditionnelles. Cette section présente le protocole d'évaluation de LabelBOT sur deux ensembles de données spécialisés, OBSEA et Marine Infrastructure, ainsi que les méthodes employées pour mesurer sa performance. Les auteurs décrivent l'utilisation de matrices de confusion pour l'évaluation Top-1, de la précision Top-3, d'un modèle de représentation BIOCLIP pour les vecteurs de caractéristiques, et d'une analyse de flux de travail simulée pour évaluer l'impact sur l'effort d'annotation. Cependant, les résultats numériques précis ne sont pas encore rapportés dans cette partie introductive des résultats. LabelBOT est un système d'assistance à l'annotation conçu pour accélérer et améliorer la précision de la classification d'objets d'intérêt (ROI) dans l'outil d'annotation BIIGLE. Il combine un traitement client en temps réel via ONNX-Web et WebGPU, avec une recherche d'indices HNSW côté serveur, permettant une latence inférieure à une seconde. Les résultats montrent un bon équilibre entre précision et performance, malgré des défis liés à l'insuffisance d'annotations pour certaines classes et à la complexité des données.

L’article présente LabelBOT, un assistant d’annotation de classification intégré à la plateforme collaborative BIIGLE, conçu pour faciliter l’interprétation de grands volumes d’images marines et d’infrastructures sous-marines acquises notamment par AUV, ROV et AAV. Face au coût, à la rareté de l’expertise et aux erreurs associées à l’annotation manuelle, les auteurs situent LabelBOT dans une approche human-in-the-loop visant à améliorer le processus manuel plutôt qu’à le remplacer entièrement. Sur le plan méthodologique, LabelBOT propose jusqu’à trois étiquettes pour une région d’intérêt (ROI) via une recherche de similarité vectorielle accélérée par l’index HNSW. Son fonctionnement s’articule en deux étapes : extraction d’un vecteur de caractéristiques à partir de la ROI, puis recherche des ROI annotées les plus similaires dans la base. La section Results présente l’évaluation de LabelBOT sur les deux jeux de données considérés, ainsi que l’interface utilisateur finale mise en œuvre. Les performances sont rapportées via une matrice de confusion pour l’évaluation Top-1 et via l’accuracy pour l’évaluation Top-3. Un experiment complémentaire sur OBSEA examine l’effet de la représentation par vecteurs de caractéristiques en utilisant des embeddings de 512 dimensions produits par BIOCLIP, un modèle de vision entraîné sur un large corpus d’images biologiques. L’index HNSW servant à la recherche approximative de plus proches voisins (ANN) est construit sur la partition d’entraînement de chaque jeu de données. Enfin, une analyse de workflow simulée est réalisée afin d’estimer la réduction de l’effort de sélection des labels lors de l’usage de LabelBOT. LabelBOT assiste l’annotation dans BIIGLE en proposant jusqu’à trois libellés pour une ROI, via une inférence de descripteurs dans le navigateur (ONNX-Web) puis une recherche approximative de plus proches voisins (ANN) indexée par HNSW. Avec WebGPU, la latence de bout en bout moyenne reste inférieure à une seconde, tandis que la stratégie ANN-Itr-FB traite sélectivement les requêtes sans candidat valide (~1 % sur OBSEA) et offre un compromis entre précision Top-3 et temps d’exécution. Sur OBSEA et Marine Infrastructure, les précisions Top-1 et Top-3 égalent celles du kNN exact, mais l’indexation sur l’ensemble de la base BIIGLE (~40 millions d’annotations) réduit d’environ 5 % la précision Top-3 sur OBSEA. L’exclusion de la classe « Unknown fish » élève la précision Top-1 de 61 % à 69 %, et les performances par classe dépendent aussi de la variabilité intra-classe et de la séparabilité des descripteurs, pas uniquement de l’abondance. L’interface assistive, avec confirmation explicite par défaut, vise à réduire le basculement manuel dans l’arbre de libellés tout en conservant le contrôle utilisateur.


## Raw_Conclusion


We presented LabelBOT as a tool to support image annotation within the BIIGLE platform. The results show that LabelBOT has the potential to assist users by providing relevant label suggestions. In particular, the Top-3 suggestions help reduce annotation effort and could support users in making informed decisions, especially in ambiguous cases.


## Raw_Introduction


Object classification, however, remains a challenge, especially for rare marine species or uncertain structural damage. This motivated the development of LabelBOT, a humanin-the-loop classification annotation assistant integrated into BIIGLE. LabelBOT supports users by suggesting up to three labels for a ROI. It relies on existing annotations to run a vector-based similarity search. To address the performance limits of traditional k-nearest neighbor (kNN) search, LabelBOT employs the Hierarchical Navigable Small World (HNSW) index [13] for fast approximate nearest neighbor (ANN) search.

Instead of attempting to develop fully automatic annotation, LabelBOT focuses on the improvement of the manual annotation process, which is still most widely used among researchers [14]. Thus, one key design goal was a seamless integration into the BIIGLE interface. Suggested labels appear in a compact, draggable popup that is intuitive and non-intrusive, supporting workflow efficiency without disrupting the annotation process. This user interface ensures that LabelBOT complements experts while also assisting non-experts, enabling a collaborative and effective web-based annotation workflow. LabelBOT is available and can be accessed through BIIGLE via a guest user account.foot_1


## Discussion


LabelBOT est un système d'assistance à l'annotation conçu pour accélérer et améliorer la précision de la classification d'objets d'intérêt (ROI) dans l'outil d'annotation BIIGLE. Il combine un traitement client en temps réel via ONNX-Web et WebGPU, avec une recherche d'indices HNSW côté serveur, permettant une latence inférieure à une seconde. Les résultats montrent un bon équilibre entre précision et performance, malgré des défis liés à l'insuffisance d'annotations pour certaines classes et à la complexité des données.


## Insight


methodology: LabelBOT assiste la classification manuelle dans BIIGLE en suggérant jusqu’à trois étiquettes pour une ROI, sur la base d’une recherche de similarité vectorielle parmi les annotations existantes, accélérée par l’index HNSW pour le voisinage approximatif.

context: Les auteurs motivent LabelBOT par le goulot d’étranglement de l’annotation experte face à l’abondance d’images marines, alors que BIIGLE propose déjà une annotation collaborative et une détection automatisée (MAIA), mais que la classification d’objets rares ou ambigus demeure difficile.


## Raw_Discussion


Future work could include integrating LabelBOT with MAIA, another BIIGLE tool for object detection, so that detection and classification form a complete workflow. Additional steps may involve integrating LabelBOT into the BIIGLE video annotation tool.

The results show that LabelBOT could be an effective assistive tool for annotation workflows, particularly in terms of efficiency. By providing relevant label suggestions in less than a second on average, it reduces interaction effort and supports a smoother annotation process. Rather than replacing human decision-making, LabelBOT is designed to complement it, which is especially important in domains such as marine science where data are complex and expert knowledge is limited. Beyond marine imaging, the underlying design principles of LabelBOT can be applied to other scientific and industrial domains where large-scale annotation remains a bottleneck.


## Raw_E._Web_Implementation


LabelBOT was integrated directly in the image annotation tool of BIIGLE. After activating LabelBOT, an indicator is shown on the bottom right corner of the image to monitor the state of LabelBOT with different colors, initializing (yellow), computing (blue) or ready (green) as shown in Fig. 14. This provides users an easy to read and monitor graphical icon display of LabelBOT's current state.


## Raw_D._User_Experience


For a seamless human-in-the-loop annotation experience, we integrated LabelBOT into BIIGLE in a way that enhances rather than disrupts the annotator's workflow. We identified four key principles to ensure a smooth integration:


## Conclusion


LabelBOT has the potential to assist users by providing relevant label suggestions. In particular, the Top-3 suggestions help reduce annotation effort and could support users in making informed decisions, especially in ambiguous cases. With in-browser ONNX inference, optional WebGPU acceleration, and fast nearest-neighbor search on the server side using the HNSW index, the system responds in less than a second on average. LabelBOT shows that combining existing methods and paying attention to system performance and interface design can create an efficient and user-friendly annotation assistance tool. Rather than replacing human decision-making, LabelBOT is designed to complement it, which is especially important in domains such as marine science where data are complex and expert knowledge is limited. Although this work focuses on marine imaging, the same approach can support many other fields where image annotation is still time-consuming. The results show that LabelBOT could be an effective assistive tool for annotation workflows, particularly in terms of efficiency.


## Raw_Image_Annotation_Tools


There are many free and commercial image annotation tools available [17]. Most of them support a range of annotation types and annotation formats. Some of these tools also provide advanced features, such as automated object detection and segmentation by means of integrated AI models and temporal propagation of annotations across several video frames. Examples of such tools are given below: LabelMe [22] is an annotation tool for images and videos, supporting line, rectangle, circle, and polygon annotation types and various export formats. This tool also has-as part of its commercialized version-a feature for AI-assisted automated annotation.
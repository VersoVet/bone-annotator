# LivePyxel: Accelerating image annotations with a Python-integrated webcam live streaming



## Resume


LivePyxel: Accelerating image annotations with a Python-integrated webcam live streaming

The lack of flexible annotation tools has hindered the deployment of AI models in some scientific areas. Most existing image annotation software requires users to upload a precollected dataset, which limits support for on-demand pipelines and introduces unnecessary steps to acquire images. This constraint is particularly problematic in laboratory environments, where on-site data acquisition from instruments such as microscopes is increasingly common. In this work, we introduce \texttt{LivePixel}, a Python-based graphical user interface that integrates with imaging systems, such as webcams, microscopes, and others, to enable on-site image annotation. LivePyxel is designed to be easy to use through a simple interface that allows users to precisely delimit areas for annotation using tools commonly found in commercial graphics editing software. Of particular interest is the availability of Bézier splines and binary masks, and the software's capacity to work with non-destructive layers that

PyTAGIT: a scalable and interactive human-in-the-loop tool for fast image annotation

An interactive tool for manual, semi-automatic and automatic video annotation

Speeding up scientific imaging workflows: Design of automated image annotation tool

LabelMe: Online Image Annotation and Applications

Effective image annotation via active learning

LabelMe: A Database and Web-Based Tool for Image Annotation

Automatic Image Annotation Using Convex Deep Learning Models

Efficient annotation of image data sets for computer vision applications

3D Image Annotation using Deep Learning and View-based Image Features


## Discussion


LivePyxel se présente comme une bibliothèque open-source d'annotation pixel par pixel, développée sur OpenCV, capable de traiter aussi bien des flux d'acquisition en direct que des jeux d'images pré-enregistrées. Son apport principal réside dans l'intégration de splines de Bézier pour la délinéation des masques, ce qui la distingue des outils existants tels que LabelMe, VIA, COCO Annotator, CVAT, Labelbox, Supervisely ou RectLabel. Deux cas d'usage expérimentaux, fondés sur des images capturées via une caméra Go-Pro montée sur microscope, démontrent la capacité de l'outil à produire des données d'entraînement exploitables pour des modèles de vision comme U-Net, bouclant ainsi le cycle annotation-inférence. Les auteurs signalent des développements futurs prévus, notamment l'intégration d'un zoom et d'outils d'assistance par IA (à l'image de SAM dans CVAT), tout en soulignant que la version actuelle répond déjà à un besoin non satisfait d'outils d'édition plus fluides pour accélérer la génération de données annotées.


## Methodologie


L'annotation d'images de haute qualité demeure un goulot d'étranglement majeur limitant le déploiement des modèles de vision dans des domaines scientifiques spécialisés tels que l'imagerie cellulaire, la microscopie environnementale ou la conservation marine, en raison du temps et du coût associés à l'expertise humaine requise. Les outils d'annotation existants (LabelMe, VIA, COCO Annotator, CVAT, Label Studio, Labelbox, Supervisely, RectLabel) présentent des limites structurelles : absence d'intégration de capture vidéo en direct, restriction aux médias pré-enregistrés, ou recours quasi exclusif à des primitives polygonales mal adaptées aux structures organiques et courbes. Face à ces lacunes, les auteurs présentent LivePyxel, un logiciel Python open-source combinant la capture d'images en direct via tout dispositif compatible OpenCV avec une segmentation par splines de Bézier, permettant une annotation pixel par pixel précise de structures courbes directement au moment de l'acquisition. Cette approche vise à réduire les interruptions de flux de travail typiques des contextes où l'expert du domaine agit aussi comme annotateur, par exemple lors de la navigation sur lame de microscope ou du traitement de collections biologiques.


## Synthese


L'annotation d'images de haute qualité demeure un goulot d'étranglement majeur limitant le déploiement des modèles de vision dans des domaines scientifiques spécialisés tels que l'imagerie cellulaire, la microscopie environnementale ou la conservation marine, en raison du temps et du coût associés à l'expertise humaine requise. Les outils d'annotation existants (LabelMe, VIA, COCO Annotator, CVAT, Label Studio, Labelbox, Supervisely, RectLabel) présentent des limites structurelles : absence d'intégration de capture vidéo en direct, restriction aux médias pré-enregistrés, ou recours quasi exclusif à des primitives polygonales mal adaptées aux structures organiques et courbes. Face à ces lacunes, les auteurs présentent LivePyxel, un logiciel Python open-source combinant la capture d'images en direct via tout dispositif compatible OpenCV avec une segmentation par splines de Bézier, permettant une annotation pixel par pixel précise de structures courbes directement au moment de l'acquisition. Cette approche vise à réduire les interruptions de flux de travail typiques des contextes où l'expert du domaine agit aussi comme annotateur, par exemple lors de la navigation sur lame de microscope ou du traitement de collections biologiques.

L'annotation d'images de haute qualité demeure un goulot d'étranglement majeur limitant le déploiement des modèles de vision dans des domaines scientifiques spécialisés tels que l'imagerie cellulaire, la microscopie environnementale ou la conservation marine, en raison du temps et du coût associés à l'expertise humaine requise. Les outils d'annotation existants (LabelMe, VIA, COCO Annotator, CVAT, Label Studio, Labelbox, Supervisely, RectLabel) présentent des limites structurelles : absence d'intégration de capture vidéo en direct, restriction aux médias pré-enregistrés, ou recours quasi exclusif à des primitives polygonales mal adaptées aux structures organiques et courbes. Face à ces lacunes, les auteurs présentent LivePyxel, un logiciel Python open-source combinant la capture d'images en direct via tout dispositif compatible OpenCV avec une segmentation par splines de Bézier, permettant une annotation pixel par pixel précise de structures courbes directement au moment de l'acquisition. Cette approche vise à réduire les interruptions de flux de travail typiques des contextes où l'expert du domaine agit aussi comme annotateur, par exemple lors de la navigation sur lame de microscope ou du traitement de collections biologiques. LivePyxel se présente comme une bibliothèque open-source d'annotation pixel par pixel, développée sur OpenCV, capable de traiter aussi bien des flux d'acquisition en direct que des jeux d'images pré-enregistrées. Son apport principal réside dans l'intégration de splines de Bézier pour la délinéation des masques, ce qui la distingue des outils existants tels que LabelMe, VIA, COCO Annotator, CVAT, Labelbox, Supervisely ou RectLabel. Deux cas d'usage expérimentaux, fondés sur des images capturées via une caméra Go-Pro montée sur microscope, démontrent la capacité de l'outil à produire des données d'entraînement exploitables pour des modèles de vision comme U-Net, bouclant ainsi le cycle annotation-inférence. Les auteurs signalent des développements futurs prévus, notamment l'intégration d'un zoom et d'outils d'assistance par IA (à l'image de SAM dans CVAT), tout en soulignant que la version actuelle répond déjà à un besoin non satisfait d'outils d'édition plus fluides pour accélérer la génération de données annotées.


## Quote


La plateforme développée permet d'annoter plus rapidement (52 images/heure) que d'autres outils existants (31 images/heure)

Additionally, ByLabel can also be used to annotation video streams frame by frame.

Additionally, ByLabel can also be used to annotation video streams frame by frame.

L'outil est particulièrement bien adapté aux sources de données comme les webcams, où les images consécutives diffèrent peu les unes des autres, permettant l'annotation en une fois de nombreux clusters (3000 images webcam).

We extended the functionality of the annotation tool to simplify the annotation process for more complex and cluttered image data, for example, retrieved from webcams. Additionally, advanced concepts for enhancing the navigation inside large data sets were introduced.

Easy image browsing and the inclusion of image editing capabilities play a key role in the generation of fast and precise annotations.

The system allows for faster and more accurate annotation of points of interest in scientific images.


## Conclusion


LivePyxel constitue une innovation significative pour l'étiquetage d'images en comblant un besoin non satisfait d'outils d'édition plus fluides capables d'accélérer la génération de données, en particulier pour les workflows scientifiques nécessitant une acquisition et annotation sur site (microscopie, biologie environnementale) Les splines de Bézier offrent une alternative plus naturelle et précise que les polygones pour délimiter des structures organiques ou courbes, améliorant la vitesse d'annotation, réduisant la fatigue de l'utilisateur et le biais d'annotation L'utilisation de masques binaires dans des environnements contrôlés permet une semi-automatisation efficace de la génération de jeux de données, réduisant considérablement le temps d'annotation et permettant l'ingénierie de données pour démultiplier la taille des jeux de données Les résultats sur le jeu de données de microorganismes soulignent l'importance de capturer la variabilité morphologique et d'utiliser des stratégies d'entraînement robustes à la rareté des classes et aux frontières ambiguës LivePyxel est comparable en précision aux outils d'annotation existants tout en offrant une compatibilité plus large avec les dispositifs vidéo et une intégration unique de splines de Bézier, avec des perspectives d'amélioration futures (zoom, intégration de modèles IA comme SAM)


## Raw_B._Video_Annotation


depicted in the scene. Our system consists of estimating camera motion as a homographic transformation between each pair of consecutive frames during an offline preprocessing stage. The camera motion parameters are encoded, saved in our servers, and downloaded by the web client when the user loads a video to annotate. When the user finishes outlining an object, the web client software propagates the location of the polygon across the video by taking into account the camera parameters. Therefore, if the object is static, the annotation will move together with the camera and not require further correction from the user. In this setup, even with camera tracking failures, we observe that the user can correct the annotation of the polygon and continue annotating without generating uncorrectable artifacts in the video or in the final annotation.


## Insight


fonctionnalités: L'outil permet une synchronisation précise des annotations avec le contenu vidéo, en reproduisant exactement les moments et les vues choisies par l'annotateur.

application scope: L'outil se révèle particulièrement adapté aux sources de données présentant une faible variabilité entre images consécutives, telles que les flux webcams, permettant l'annotation simultanée de nombreux clusters, comme démontré sur un ensemble de 3000 images webcam.


## Raw_D._Tapis_À_Capteurs_De_Pression_1._Description_Et_Fonctionnement_Des_Tapis


Une ou plusieurs caméras peuvent être associées et synchronisées au système pour une visualisation en direct et une relecture précise des passages enregistrés. Les quatre membres sont alors visuellement différenciés pour permettre davantage de précision pour l'analyse.

Une ou plusieurs caméras peuvent être associées et synchronisées au système pour une visualisation en direct et une relecture précise des passages enregistrés. Les quatre membres sont alors visuellement différenciés pour permettre davantage de précision pour l'analyse.


## Raw_Procedure


FEVA: Fast Event Video Annotation Tool

FEVA: Fast Event Video Annotation Tool


## Raw_Data_Display


The display of expedition metadata and annotation data allows annotators to have a better understanding of the environment and the "behavior" of the camera platform recording the imagery. While a camera location can vary considerably, real-time annotation often occurs near the platform control room where all sensors are displayed. Alternatively, video and sensor displays can be streamed to other rooms where annotation takes place.
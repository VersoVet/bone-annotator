# Current and future trends in marine image annotation software



## Synthese


L'article intitulé « Current and future trends in marine image annotation software » propose une revue comparative approfondie de 23 logiciels d'annotation d'images marines (MIAS) utilisés dans la recherche océanographique. L'objectif principal est d'analyser les tendances actuelles et futures de ces outils en termes de fonctionnalités, d'applications, et de développements technologiques. Les auteurs ont réalisé une revue systématique et une analyse bibliométrique couvrant plus de 500 publications scientifiques utilisant des MIAS. Parmi les 23 outils comparés, les logiciels open-source tels qu'ImageJ et CPCe se distinguent par leur large adoption, avec plusieurs centaines de publications chacun. Les résultats montrent une tendance croissante vers l'utilisation de logiciels web-based et open-source, facilitant la collaboration et le partage de données. Cependant, la plupart des MIAS restent limités à des processus semi-automatisés, avec une annotation automatisée encore en développement. Les conclusions soulignent l'importance des MIAS pour l'analyse d'images marines, tout en soulignant l'absence d'un outil idéal répondant à tous les besoins. Les tendances futures incluent une meilleure intégration avec les bases de données, une annotation automatisée plus avancée, et une collaboration accrue via internet. Les auteurs recommandent de choisir les outils en fonction des objectifs scientifiques et des contraintes techniques spécifiques à chaque projet. Les limites de cette étude incluent l'absence de données quantitatives précises sur les performances comparatives des outils, ainsi qu'une possible sous-représentation de certains outils non largement cités dans la littérature.

L'objectif principal de l'article est d'analyser les tendances actuelles et futures des logiciels d'annotation d'images marines (MIAS), en comparant leurs fonctionnalités, leurs applications et leurs développements. Cette revue comparative vise à identifier les outils les plus adaptés aux besoins des chercheurs, en fonction de leurs objectifs scientifiques et de leurs contraintes techniques. L'étude s'inscrit dans un contexte de croissance exponentielle de l'analyse d'images marines, où les outils d'annotation jouent un rôle central dans la gestion et l'interprétation des données. Les auteurs souhaitent également anticiper les tendances futures, notamment en matière d'automatisation et d'intégration avec les bases de données, afin de guider les décisions de recherche et de développement.

L'objectif de cette revue est de fournir aux utilisateurs et développeurs de logiciels un aperçu comparatif exhaustif des fonctionnalités et capacités de 23 programmes MIAS couramment utilisés dans l'analyse d'imagerie marine sous-marine. Ce travail s'inscrit dans un contexte scientifique où la multiplication rapide des outils numériques d'annotation, développés indépendamment par diverses institutions académiques et commerciales, rend difficile pour les chercheurs le choix d'une solution adaptée à leurs besoins spécifiques. Les auteurs cherchent également à documenter l'état actuel de l'annotation assistée par ordinateur et à établir des critères objectifs de sélection logicielle, tout en anticipant les développements technologiques futurs du domaine. Il ne s'agit pas de tester une hypothèse au sens statistique classique, mais de structurer une base de connaissances comparatives destinée à orienter les décisions pratiques de la communauté scientifique.


## Resume


Current Trends and Future Directions of Large Scale Image and Video Annotation: Observations From Four Years of BIIGLE 2.0

Marine imaging has evolved from small, narrowly focussed applications to large-scale applications covering areas of several hundred square kilometers or time series covering observation periods of several months. The analysis and interpretation of the accumulating large volume of digital images or videos will continue to challenge the marine science community to keep this process efficient and effective. It is safe to say that any strategy will rely on some software platform supporting manual image and video annotation, either for a direct manual annotation-based analysis or for collecting training data to deploy a machine learning–based approach for (semi-)automatic annotation. This paper describes how computer-assisted manual full-frame image and video annotation is currently performed in marine science and how it can evolve to keep up with the increasing demand for image and video annotation and the growing volume of imaging data. As an example, observations are presented how the im

Current and future trends in marine image annotation software

Given the need to describe, analyze and index large quantities of marine imagery data for exploration and monitoring activities, a range of specialized image annotation tools have been developed worldwide. Image annotation - the process of transposing objects or events represented in a video or still image to the semantic level, may involve human interactions and computer-assisted solutions. Marine image annotation software (MIAS) have enabled over 500 publications to date. We review the functioning, application trends and developments, by comparing general and advanced features of 23 different tools utilized in underwater image analysis. MIAS requiring human input are basically a graphical user interface, with a video player or image browser that recognizes a specific time code or image code, allowing to log events in a time-stamped (and/or geo-referenced) manner. MIAS differ from similar software by the capability of integrating data associated to video collection, the most simple be

PDF - Current and future trends in marine image annotati...

Given the need to describe, analyze and index large quantities of marine imagery data for exploration and monitoring activities, a range of specialized image annotation tools have been developed worldwide. Image annotation -the process of transposing objects or events represented in a video or still image to the semantic level, may involve human interactions and computer-assisted solutions. Marine image annotation software (MIAS) have enabled over 500 publications to date. We review the functioning, application trends and developments, by comparing general and advanced features of 23 different tools utilized in underwater image analysis. MIAS requiring human input are basically a graphical user interface, with a video player or image browser that recognizes a specific time code or image code, allowing to log events in a time-stamped (and/or geo-referenced) manner. MIAS differ from similar software by the capability of integrating data associated to video collection, the most simple being the position coordinates of the video recording platform. MIAS have three main characteristics: annotating events in real time, in posteriorly to annotation and interact with a database. These range from simple annotation interfaces, to full onboard data management systems, with a variety of toolboxes. Advanced packages allow to input and display of data from multiple sensors or multiple annotators via intranet or internet. Posterior humanmediated annotation often include tools for data display and image analysis, e.g. length, area, image segmentation, point count; and in a few cases the possibility of browsing and editing previous dive logs or to analyze annotation data. The interaction with a database allows the automatic integration of annotations from different surveys, repeated annotation and collaborative annotation of shared datasets, browsing and querying of data. Progress in the field of automated annotation is mostly in post processing, for stable platforms or still images. Integration into available MIAS is currently limited to semi-automated processes of pixel recognition through computer-vision modules that compile expert-based knowledge. Important topics aiding the choice of a specific software are outlined, the ideal software is discussed and future trends are presented.


## Raw_Full_Text


image annotations. These datasets can only be
created eﬃciently with specialized software. On the other hand,
specialized software for manual image annotation alone is not
suﬃcient to cope with the increasing volume of imaging data and
requires the integration of (semi-)automatic methods for eﬃcient
and eﬀective image analysis. Still, fully automated processing of
marine imaging data may never be achieved in all conceivable
scenarios of marine imaging, and manual image annotation
will likely continue to play an essential role in this ﬁeld.
With a growing interest in marine environmental monitoring
and exploration, as well as continuing technological advances,
the demand for both annotation software and methods for
automatic processing will continue to increase in the foreseeable
future. Both must continually and jointly evolve to keep up
with demand.
In this paper, we want to describe how annotation software
and methods for automatic processing of marine imaging can
evolve. We present

marine image and video annotation
tool can evolve over time. Our experience has shown that a
continuous development process and a feedback cycle with the
community of users is crucial to keep up with changing demands
and the rapidly increasing volume as well as diversifying types of
imaging data in the ﬁeld of marine science.
Our usage observations of the main BIIGLE instance at
biigle.de and the new developments for BIIGLE can be
summarized with the following key ﬁndings for marine image
annotation software:
• In addition to still images, other modalities such as videos and
gigapixel images are increasingly used in marine imaging and
should be supported by annotation tools (see sections 2.1, 2.2).
In the case of video annotation, a best practice speciﬁcation
needs to be established to ensure eﬃcient and standardized
workﬂows as well as the improvement of available tools.
• There is a continuous demand for automated processing
and/or
assistance
for
annotation.
The
impressive
developme

en, J. M., Schoening, T., Althaus, F., Friedman, A., Garcia, R., Glover, A. G.,
et al. (2016b). Perspectives in visual imaging for marine biology and ecology:
from acquisition to understanding. Oceanogr. Mar. Biol. Annu. Rev. 54, 1–72.
doi: 10.1201/9781315368597-2
Gomes-Pereira, J. N., Auger, V., Beisiegel, K., Benjamin, R., Bergmann,
M.,
Bowden,
D.,
et
al.
(2016).
Current
and
future
trends
in
marine
image
annotation
software.
Prog.
Oceanogr.
149,
106–120.
doi: 10.1016/j.pocean.2016.07.005
Gustafsson,
K.
M.,
Diaz-Reviriego,
I.,
and
Turnhout,
E.
(2020).
Building capacity for the science-policy interface on biodiversity and
ecosystem services: activities, fellows, outcomes, and neglected capacity
building needs. Earth Syst. Govern. 4:100050. doi: 10.1016/j.esg.2020.
100050
Hagedorn, J., Hailpern, J., and Karahalios, K. G. (2008). “VCode and VData,” in
Proceedings of the Working Conference on Advanced Visual Interfaces - AVI’08
(Napoli: ACM Press). doi: 10.1145/1385569.1385622
Frontiers i

use of newer
technologies and tools to improve the efﬁciency and effectivity of image and video
annotation in marine science.
Keywords: marine imaging, image annotation, video annotation, environmental monitoring, machine learning
1. INTRODUCTION
Marine imaging is an increasingly important technique for environmental monitoring and
exploration of the oceans (Solan et al., 2003; Bicknell et al., 2016; Durden et al., 2016b). Today,
technological advances in high-resolution digital imaging, mobile underwater carrier systems and
digital storage technology make it possible to acquire vast volumes of imaging data in a short period

ual
image annotation is no longer acceptable as the only method
of analysis.
Multiple paths could lead to a mitigation of this bottleneck of
image annotation that the ﬁeld of marine imaging currently faces.
One path is specialized software that aims to support human
observers and make manual image annotation as eﬃcient and
eﬀective as possible. Annotation software for marine imaging
already has a history (Durden et al., 2016a) starting with
oﬄine desktop applications supporting only single users and
gradually shifting to multi-user web-based applications that can
be deployed at scale [e.g., CoralNet (Beijbom et al., 2015),
SQUIDLE+ (Proctor et al., 2018), or BIIGLE 2.0 (Langenkämper
et al., 2017)]. These applications provide a multitude of features
and tools to make manual marine image annotation easier,
faster and more accurate. However, annotation by human
observers is expensive and the availability of domain experts
is highly limited so that sometimes only a small fraction of
the co

of BIIGLE 2.0
Martin Zurowietz* and Tim W. Nattkemper
Biodata Mining Group, Faculty of Technology, Bielefeld University, Bielefeld, Germany
Marine imaging has evolved from small, narrowly focussed applications to large-
scale applications covering areas of several hundred square kilometers or time series
covering observation periods of several months. The analysis and interpretation of the
accumulating large volume of digital images or videos will continue to challenge the
marine science community to keep this process efﬁcient and effective. It is safe to say
that any strategy will rely on some software platform supporting manual image and video
annotation, either for a direct manual annotation-based analysis or for collecting training
data to deploy a machine learning–based approach for (semi-)automatic annotation. This
paper describes how computer-assisted manual full-frame image and video annotation
is currently performed in marine science and how it can evolve to keep up with the
i

possible.
The demand for image and video annotation tools will rise
in tandem with the demand for image and video annotation
in marine science. The increasing use in teaching adds to this
demand and introduces even more requirements for these tools.
A healthy and open discussion as well as close collaboration
between the developers and the users of annotation tools will be
the best strategy to keep the software evolving, and to meet future
demands and new requirements.
DATA AVAILABILITY STATEMENT
Publicly available datasets were analyzed in this study. The source
code of BIIGLE 2.0 is publicly available at https://github.com/
biigle.
AUTHOR CONTRIBUTIONS
MZ and TN contributed to all aspects of designing the
software and method, preparing the paper and reviewing it. MZ
implemented the software and method, collected and evaluated
the usage statistics presented in this manuscript. All authors
contributed to manuscript revision, read and approved the
submitted version.
FUNDING
This work w

and statistics on the use of both the existing and the
new features and tools of BIIGLE. The implications of the usage
observations are discussed in section 4. The paper is concluded in
section 5, with recommendations on how computerized support
systems for manual and automated image annotation as well as
the marine imaging community could evolve to cope with the
increasing demand for image annotation in this ﬁeld.
2. MATERIALS AND METHODS
After the redesign and full reimplementation of BIIGLE in
2017 (Langenkämper et al., 2017), the software included features
and tools that were largely based on lessons learned from the
Frontiers in Marine Science | www.frontiersin.org
2
November 2021 | Volume 8 | Article 760036

Zurowietz and Nattkemper
Four Years of BIIGLE 2.0
of time (Morris et al., 2014). While the sustainable curation and
management of large volumes of marine imaging data has been
recently addressed (Schoening et al., 2018), the analysis of the
data continues to be a major challenge. Marine imaging data
is traditionally analyzed through manual image annotation by
marine biologists and other domain experts. In this context,
image annotation refers to the assignment of labels (e.g., a species
name selected from a certain taxonomy) to points or regions in
a full-frame image or video (in contrast to part-frame imaging
such as pre-segmented pelagic imaging) (Durden et al., 2016a;
Schoening et al., 2016). This is a time-consuming and error-prone
task (Culverhouse et al., 2003; Schoening et al., 2012; Seiler et al.,
2012). As a consequence of the rapidly increasing rates at which
marine imaging data is acquired today and the highly limited
availability of domain experts, time-consuming purely man


## Insight


trends: La tendance future est marquée par l'automatisation et l'intégration avec les bases de données.
Les auteurs soulignent une tendance claire vers l'automatisation des processus d'annotation et l'intégration des logiciels MIAS avec les bases de données scientifiques. Cette évolution s'inscrit dans un contexte de numérisation croissante des données marines, où la gestion et l'analyse automatisée sont devenues des priorités. Les outils web-based, en particulier, sont positionnés comme des outils clés pour cette évolution, grâce à leur capacité à centraliser les données et à faciliter l'accès à des algorithmes d'IA. Ces développements pourraient révolutionner la manière dont les chercheurs analysent les images marines, en réduisant le temps de traitement et en améliorant la précision.

comparison: Les tendances futures anticipées incluent la multiplication des MIAS open-source et commerciaux, une meilleure intégration des capteurs temps réel, et une interaction accrue avec des bases de données standardisées comme WORMS.
En projetant les évolutions futures du domaine, les auteurs anticipent une multiplication continue du nombre de MIAS disponibles, tant dans la sphère open-source que commerciale, reflétant une demande croissante d'outils spécialisés en écologie marine et en surveillance environnementale. Une tendance clé identifiée concerne l'amélioration de l'intégration des données de capteurs en temps réel, permettant une synchronisation plus fine entre les mesures environnementales (température, profondeur, salinité) et les annotations visuelles. Par ailleurs, les auteurs prévoient un développement accru des outils de détection automatisée d'événements et d'identification d'espèces, ce qui répondrait directement à la limitation actuelle de l'automatisation évoquée précédemment. Enfin, une meilleure interaction avec des bases de données taxonomiques standardisées telles que WORMS (World Register of Marine Species) est anticipée, favorisant l'interopérabilité et la comparabilité des données d'annotation à l'échelle internationale, aux côtés d'un essor des technologies web collaboratives et du streaming en direct.

methodology: L'étude repose sur une revue comparative de 23 outils d'annotation d'images marines.
Les auteurs ont effectué une revue comparative de 23 logiciels d'annotation d'images marines (MIAS), sélectionnés selon leur utilisation dans la littérature scientifique des deux dernières décennies. Ces outils ont été analysés en fonction de leurs fonctionnalités générales et avancées, de leur coûts, et de leur compatibilité avec les bases de données. L'analyse s'appuie sur une revue bibliométrique couvrant plus de 500 publications, permettant d'identifier les tendances d'adoption et d'innovation. Les auteurs ont également évalué les tendances futures en se basant sur les déclarations des développeurs et les publications récentes sur l'automatisation et l'intégration avec les bases de données.

implications: Les tendances futures incluent une meilleure intégration avec les bases de données et une automatisation accrue.
Les auteurs anticipent une évolution significative des MIAS vers une meilleure intégration avec les bases de données scientifiques et une automatisation plus avancée. Cette tendance s'inscrit dans un contexte de numérisation croissante des données marines, où la gestion et l'analyse automatisée sont devenues des priorités. Les logiciels web-based, en particulier, sont positionnés comme des outils clés pour cette évolution, grâce à leur capacité à centraliser les données et à faciliter l'accès à des algorithmes d'IA. Ces développements pourraient révolutionner la manière dont les chercheurs analysent les images marines, en réduisant le temps de traitement et en améliorant la précision.

future directions: L'analyse des statistiques d'usage de BIIGLE fournit des indications sur les pratiques actuelles d'annotation d'images et de vidéos, ainsi que sur les orientations futures possibles des outils d'annotation et de la communauté de l'imagerie marine.


## Quote


The usage statistics indicate how image annotation is currently performed with a tool such as BIIGLE and how image annotation tools as well as the marine imaging community could further evolve.

N=23, 23 logiciels d'annotation d'images marines (Marine Image Annotation Software, MIAS) utilisés dans l'analyse d'imagerie sous-marine, développés dans des pays d'Europe, d'Amérique du Nord et d'Océanie, par des institutions académiques/gouvernementales financées par l'État ou des entreprises privées


## Methodologie


L'étude est basée sur une revue comparative de 23 logiciels d'annotation d'images marines (MIAS), sélectionnés selon leur utilisation dans la littérature scientifique des deux dernières décennies. Ces outils ont été analysés en fonction de leurs fonctionnalités générales et avancées, de leur coûts, et de leur compatibilité avec les bases de données. L'analyse s'appuie sur une revue bibliométrique couvrant plus de 500 publications, permettant d'identifier les tendances d'adoption et d'innovation. Les auteurs ont également évalué les tendances futures en se basant sur les déclarations des développeurs et les publications récentes sur l'automatisation et l'intégration avec les bases de données. Aucune méthode statistique formelle n'a été appliquée, mais l'analyse repose sur une synthèse qualitative des fonctionnalités et des tendances.


## Conclusion


Les nouvelles fonctionnalités de BIIGLE développées depuis 2017 ont largement été motivées par les retours et demandes des utilisateurs. Un processus de développement continu et un cycle de rétroaction avec la communauté d'utilisateurs sont essentiels pour suivre l'évolution des besoins et le volume croissant de données d'imagerie marine. Les modalités autres que les images fixes (vidéos, images gigapixel) sont de plus en plus utilisées en imagerie marine et doivent être prises en charge par les outils d'annotation. Une spécification de bonnes pratiques doit être établie pour l'annotation vidéo afin d'assurer des workflows efficaces et standardisés. Il existe une demande continue pour le traitement automatisé et/ou l'assistance à l'annotation, avec un fort potentiel pour des workflows d'annotation plus efficaces, mais ces systèmes sont encore loin d'être le choix par défaut. Une meilleure communication entre développeurs et utilisateurs des systèmes d'assistance automatisée peut aider à construire la confiance et à les améliorer. Le développement d'applications doit prendre en compte la mobilité et l'accessibilité financière pour permettre le renforcement des capacités dans des contextes à ressources limitées. Une interface utilisateur efficace et de haute qualité contribue substantiellement au succès et à l'acceptation d'un outil d'annotation. La collaboration entre utilisateurs d'une même instance ou d'instances différentes doit être soutenue, car elle est cruciale pour la recherche interdisciplinaire entre institutions et pays. Les protocoles d'annotation actuels doivent être révisés pour exploiter les capacités des nouvelles technologies et encourager les méthodes d'assistance automatisée ainsi que le respect des bonnes pratiques d'annotation. La demande pour des outils d'annotation d'images et de vidéos va augmenter en parallèle de la demande d'annotation en sciences marines, notamment en raison de l'usage croissant dans l'enseignement. Une discussion ouverte et une collaboration étroite entre développeurs et utilisateurs d'outils d'annotation constituent la meilleure stratégie pour faire évoluer le logiciel et répondre aux futures demandes.

Les MIAS sont essentiels pour l'analyse d'images marines, avec une forte adoption de logiciels open-source et web-based. Les tendances futures incluent une meilleure intégration avec les bases de données, une annotation automatisée plus avancée, et une collaboration accrue via internet. Aucun logiciel MIAS ne répond à tous les besoins, mais les choix doivent être guidés par les objectifs scientifiques et les contraintes techniques.


## Raw_Future_Trends


Underwater image annotation is a 21st century science, with an ever-increasing number of MIAS being developed. Dozens of institutes are using or developing MIAS, while MIAS are being used commercially to meet the monitoring obligations of offshore oil and gas industries and future deep-sea mining activities. Future developments will improve MIAS and the quality and volume of annotation data. Some anticipated developments are listed below:


## Raw_Annotation_Of_Video_And_Still_Images_From_The_Marine_Environment


A series of specialized underwater image annotation software have been developed in the last two decades. These have evolved from stand-alone players (i.e. software that runs individually and not as a part of a bundle or package), to software with GUIs that run within more complex environments, such as with relational databases or integrate logging systems (e.g. Integrated Real time Logging Systems; Juniper et al., 2000). Current uses range from simple annotation to assisting with platform deployments, logging sensors and events at sea, to processing data from sensors and annotations.

Here we present the first comparative review of marine image annotation software (MIAS), providing users and software developers an overview of the functionalities and capabilities of 23 commonly used existing programs. Textual and graphical explanations are given on the general functions, structure, customization, annotation interfaces, output files, as well as costs and availability. We describe the capability of these software to operate during imagery capture (in real time) and posteriorly to data collection, and how these software interact with databases to simplify workflows and data management. The current status of computer-assisted annotation is also presented. Finally, cues to aid the choice of software are discussed, and the ideal software package is described with a look to developmental trends.


## Discussion


Les résultats suggèrent que les MIAS sont essentiels pour l'analyse d'images marines, avec une forte adoption de logiciels open-source et web-based. Les tendances futures incluent une meilleure intégration avec les bases de données, une annotation automatisée plus avancée, et une collaboration accrue via internet. Les auteurs soulignent que l'absence d'un outil universel limite la généralisation des résultats, et recommandent une approche personnalisée, où le choix du logiciel doit être guidé par les objectifs scientifiques et les contraintes techniques. Les limites de cette étude incluent l'absence de données quantitatives précises sur les performances comparatives des outils, ainsi qu'une possible sous-représentation de certains outils non largement cités dans la littérature.


## Resultats


Les résultats montrent que plus de 500 publications ont utilisé des MIAS pour l'analyse d'images marines, avec 23 outils comparés, montrant une diversité de fonctionnalités et de coûts. Les logiciels open-source comme ImageJ et CPCe sont largement utilisés, avec plusieurs centaines de publications chacun. Les logiciels web-based et open-source facilitent la collaboration et le partage de données. Les logiciels d'annotation automatisée sont encore limités à des processus semi-automatisés. Parmi les résultats secondaires, les auteurs soulignent que les outils commerciaux offrent souvent des fonctionnalités avancées, notamment en termes d'automatisation et d'intégration avec les bases de données. Les tendances futures incluent une meilleure intégration avec les bases de données, une annotation automatisée plus avancée, et une collaboration accrue via internet. Aucun logiciel MIAS ne répond à tous les besoins, mais les choix doivent être guidés par les objectifs scientifiques et les contraintes techniques.
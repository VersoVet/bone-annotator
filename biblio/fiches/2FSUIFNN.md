# Supervised Learning of Semantic Classes for Image Annotation and Retrieval



## Resume


Supervised Learning of Semantic Classes for Image Annotation and Retrieval

Unsupervised Segmentation Evaluation for Image Annotation

Image Annotation Based on Graph Learning

Semantic-Gap-Oriented Active Learning for Multilabel Image Annotation

Active learning based image annotation

Semantic Image Segmentation Annotation Refinement Using SAM

Learning with Limited Annotations: A Survey on Deep Semi-Supervised Learning for Medical Image Segmentation

Semi-Supervised Semantic Annotator (S3A): Toward Efficient Semantic Image Labeling

Semi-automatic video semantic annotation based on active learning

3D Image Annotation using Deep Learning and View-based Image Features


## Raw_Full_Text


BIBLIOGRAPHY
[Bruno et al., 2008] Bruno, E., Moenne-Loccoz, N., and Marchand-Maillet, S. (2008).
Design of multimodal dissimilarity spaces for retrieval of video documents.
IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI’08),
30(9):1520–1533.
[Budanitsky and Hirst, 2006] Budanitsky, A. and Hirst, G. (2006).
Evaluating
WordNet-based measures of lexical semantic relatedness. Computational Linguis-
tics, 32:13–47.
[Carbonetto et al., 2004] Carbonetto, P., de Freitas, N., and Barnard, K. (2004). A
statistical model for general contextual object recognition. In Proceedings of the
European Conference on Computer Vision (ECCV’04), Lecture Notes in Computer
Science, pages 350–362. Springer.
[Carneiro et al., 2007] Carneiro, G., Chan, A. B., Moreno, P. J., and Vasconcelos, N.
(2007). Supervised learning of semantic classes for image annotation and retrieval.
IEEE Transactions on Pattern Analysis and Machine Intelligence, 29(3).
[Carneiro and Vasconcelos, 2005] Carneiro, G.

BIBLIOGRAPHY
[Bruno et al., 2008] Bruno, E., Moenne-Loccoz, N., and Marchand-Maillet, S. (2008).
Design of multimodal dissimilarity spaces for retrieval of video documents.
IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI’08),
30(9):1520–1533.
[Budanitsky and Hirst, 2006] Budanitsky, A. and Hirst, G. (2006).
Evaluating
WordNet-based measures of lexical semantic relatedness. Computational Linguis-
tics, 32:13–47.
[Carbonetto et al., 2004] Carbonetto, P., de Freitas, N., and Barnard, K. (2004). A
statistical model for general contextual object recognition. In Proceedings of the
European Conference on Computer Vision (ECCV’04), Lecture Notes in Computer
Science, pages 350–362. Springer.
[Carneiro et al., 2007] Carneiro, G., Chan, A. B., Moreno, P. J., and Vasconcelos, N.
(2007). Supervised learning of semantic classes for image annotation and retrieval.
IEEE Transactions on Pattern Analysis and Machine Intelligence, 29(3).
[Carneiro and Vasconcelos, 2005] Carneiro, G.

Chapter 2. State of the Art on Image Annotation
Content-Based approaches 
Image Indexing and Retrieval 
Text-Based approaches 
Content-Based Visual 
information Retrieval 
Content-Based Image 
Annotation 
Traditional Text Based 
Approaches 
Semantic Based 
Approaches 
Knowledge 
Based 
NLP 
Supervised 
Learning 
Unsupervised 
Learning 
Web 
Based 
Relevance 
Feedback 
Iconography 
Semantic Image Annotation 
Automatic Image 
Annotation 
Ontology 
driven 
approaches 
Information 
fusion 
Semi-
Supervised 
Learning 
Figure 2.1: Proposed taxonomy of image indexing and retrieval approaches. The
scope of our work is in blue boxes.
2.2
The Image Annotation Problem
Automatic image annotation can be deﬁned as the process of automatically assigning
a text description (often reduced to a set of semantic keywords) to a digital image
through a computational model (or a computer system). Automatic image annota-
tion is usually used in image retrieval systems in order to index and retrieve images
of

Chapter 2. State of the Art on Image Annotation
Content-Based approaches 
Image Indexing and Retrieval 
Text-Based approaches 
Content-Based Visual 
information Retrieval 
Content-Based Image 
Annotation 
Traditional Text Based 
Approaches 
Semantic Based 
Approaches 
Knowledge 
Based 
NLP 
Supervised 
Learning 
Unsupervised 
Learning 
Web 
Based 
Relevance 
Feedback 
Iconography 
Semantic Image Annotation 
Automatic Image 
Annotation 
Ontology 
driven 
approaches 
Information 
fusion 
Semi-
Supervised 
Learning 
Figure 2.1: Proposed taxonomy of image indexing and retrieval approaches. The
scope of our work is in blue boxes.
2.2
The Image Annotation Problem
Automatic image annotation can be deﬁned as the process of automatically assigning
a text description (often reduced to a set of semantic keywords) to a digital image
through a computational model (or a computer system). Automatic image annota-
tion is usually used in image retrieval systems in order to index and retrieve images
of

Chapter 2. State of the Art on Image Annotation
alternative for automatically annotating large-scale image databases with semantic
concepts. In semi-supervised learning, a number of labeled examples are usually re-
quired for training an initial weakly useful predictor which is in turn used for exploiting
the unlabeled examples [Guillaumin et al., 2010]. Therefore, these approaches try to
tackle the image annotation problem by incorporating the information gathered from
labeled images in a large amount of unlabeled data. [Zhu, 2006] proposed a good
introduction to Semi-Supervised Learning (SSL).
Current semi-supervised learning based approaches can be categorized into three
main paradigms.
• In the ﬁrst, a generative model, such as Naive Bayes classiﬁers or a mixture of
Gaussians, is used to model the joint probability distribution over observations
and label sequences. The EM algorithm is then performed in order to model the
label estimation or the parameter estimation process [Guilla

Chapter 2. State of the Art on Image Annotation
alternative for automatically annotating large-scale image databases with semantic
concepts. In semi-supervised learning, a number of labeled examples are usually re-
quired for training an initial weakly useful predictor which is in turn used for exploiting
the unlabeled examples [Guillaumin et al., 2010]. Therefore, these approaches try to
tackle the image annotation problem by incorporating the information gathered from
labeled images in a large amount of unlabeled data. [Zhu, 2006] proposed a good
introduction to Semi-Supervised Learning (SSL).
Current semi-supervised learning based approaches can be categorized into three
main paradigms.
• In the ﬁrst, a generative model, such as Naive Bayes classiﬁers or a mixture of
Gaussians, is used to model the joint probability distribution over observations
and label sequences. The EM algorithm is then performed in order to model the
label estimation or the parameter estimation process [Guilla

of image content
(visual and semantic content) in order to index and retrieve images.
The scope of this dissertation is content-based image retrieval, and in particular
content based-image annotation. Thus, as illustrated in Figure 2.1, we focus in this
chapter on this family of approaches, and speciﬁcally on automatic image annotation
approaches and semantic image annotation approaches.
This chapter is structured as follows. Section 2.2 presents a brief introduction
to the image annotation problem. In Section 2.3, we introduce what is meant by
image semantics, and we put in evidence the diﬀerent challenges in order to achieve
eﬀective image annotation. In Section 2.4, we propose a review of classical image
annotation approaches and we discuss their limitations. Section 2.5 proposes, as a
ﬁrst contribution, a state of the art on the use of implicit/explicit knowledge-based
models to improve the annotation process. Section 2.6 proposes a general discussion
about existing approaches for

of image content
(visual and semantic content) in order to index and retrieve images.
The scope of this dissertation is content-based image retrieval, and in particular
content based-image annotation. Thus, as illustrated in Figure 2.1, we focus in this
chapter on this family of approaches, and speciﬁcally on automatic image annotation
approaches and semantic image annotation approaches.
This chapter is structured as follows. Section 2.2 presents a brief introduction
to the image annotation problem. In Section 2.3, we introduce what is meant by
image semantics, and we put in evidence the diﬀerent challenges in order to achieve
eﬀective image annotation. In Section 2.4, we propose a review of classical image
annotation approaches and we discuss their limitations. Section 2.5 proposes, as a
ﬁrst contribution, a state of the art on the use of implicit/explicit knowledge-based
models to improve the annotation process. Section 2.6 proposes a general discussion
about existing approaches for

Chapter 1. Introduction
Content-Based approaches 
Image Indexing and Retrieval 
Text-Based approaches 
Content-Based Visual 
information Retrieval 
Content-Based Image 
Annotation 
Traditional Text Based 
Approaches 
Semantic Based 
Approaches 
Knowledge 
Based 
NLP 
Supervised 
Learning 
Unsupervised 
Learning 
Web 
Based 
Relevance 
Feedback 
Iconography 
Semantic Image Annotation 
Automatic Image 
Annotation 
Ontology 
driven 
approaches 
Information 
fusion 
Semi-
Supervised 
Learning 
Figure 1.2: Proposed taxonomy of image retrieval approaches.
search engines (e.g. previous version of Google Image Search7, Bing Images 8, etc.),
it suﬀers from the following problems:
• As illustrated in Figure 1.3, the surrounding context is not always relevant with
the image content, or sometimes only a small part of it describes its content.
Consequently, the surrounding context is not always relevant for indexing im-
ages. Moreover, these methods do not consider the image content during the
inde

Chapter 1. Introduction
Content-Based approaches 
Image Indexing and Retrieval 
Text-Based approaches 
Content-Based Visual 
information Retrieval 
Content-Based Image 
Annotation 
Traditional Text Based 
Approaches 
Semantic Based 
Approaches 
Knowledge 
Based 
NLP 
Supervised 
Learning 
Unsupervised 
Learning 
Web 
Based 
Relevance 
Feedback 
Iconography 
Semantic Image Annotation 
Automatic Image 
Annotation 
Ontology 
driven 
approaches 
Information 
fusion 
Semi-
Supervised 
Learning 
Figure 1.2: Proposed taxonomy of image retrieval approaches.
search engines (e.g. previous version of Google Image Search7, Bing Images 8, etc.),
it suﬀers from the following problems:
• As illustrated in Figure 1.3, the surrounding context is not always relevant with
the image content, or sometimes only a small part of it describes its content.
Consequently, the surrounding context is not always relevant for indexing im-
ages. Moreover, these methods do not consider the image content during the
inde

tica-Perez, 2003, Monay and Gatica-Perez, 2004] pro-
posed to use Latent Semantic Analysis (LSA) and Probabilistic Latent Semantic
Analysis (PLSA) for image annotation.
2.4.2.3
Semi-Supervised Learning
Some recent work for image annotation have proposed to use semi-supervised learning
to draw beneﬁts from both, labeled and unlabeled (or weakly labeled) images. Indeed,
due to the lack of available labeled training data, semi-supervised learning is a good
33

tica-Perez, 2003, Monay and Gatica-Perez, 2004] pro-
posed to use Latent Semantic Analysis (LSA) and Probabilistic Latent Semantic
Analysis (PLSA) for image annotation.
2.4.2.3
Semi-Supervised Learning
Some recent work for image annotation have proposed to use semi-supervised learning
to draw beneﬁts from both, labeled and unlabeled (or weakly labeled) images. Indeed,
due to the lack of available labeled training data, semi-supervised learning is a good
33

6
Few Annotation Learning for
Semi-Supervised Object
Detection
Contents
6.1
Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
108
6.2
Related Work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
109
6.2.1
Fully Supervised Object Detection . . . . . . . . . . . . . . . . . . . .
109
6.2.2
Semi-supervised Object Detection for Few-Annotation Learning . . . .
110
6.3
A semi-supervised learning approach for transformer-based object detection . .
111
6.3.1
How do object detectors handle data scarcity ? . . . . . . . . . . . . .
111
6.3.2
Overview of our approach . . . . . . . . . . . . . . . . . . . . . . . .
112
6.3.3
Construction of the pseudo-labels . . . . . . . . . . . . . . . . . . . .
116
6.3.4
Updating the Teacher model
. . . . . . . . . . . . . . . . . . . . . .
116
6.4
Experimental Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
117
6.4.1
Datasets, evaluation and training details . . . . . . . . . . . .

Figure 3.20. A general taxonomy of semi-supervised methods with deep learning,
from [Yang et al., 2021c].
samples compared to supervised learning algorithms which can only use labeled data,
alleviating the need for numerous labels [Oliver et al., 2018]. One can easily extend
fully supervised or unsupervised algorithms to obtain semi-supervised ones. In this
section, we will focus on presenting few-annotation learning applications for image
classification and object detection, and limit the discussion to consistency regularization
and pseudo-labeling as they represent the most successful and promising approaches in
semi-supervised learning. We refer the reader to [van Engelen and Hoos, 2020, Yang
et al., 2021c] for a general overview of the semi-supervised learning paradigm, with a
taxonomy of deep learning-based methods given in Figure 3.20.
3.4.1
Few-Annotation Classification
In order to present and explain the key concepts in semi-supervised learning, we begin
by the image classifica

Part II
Application: Using Structured
Knowledge Models for Image
Annotation
105

Part II
Application: Using Structured
Knowledge Models for Image
Annotation
105

Chapter 2. State of the Art on Image Annotation
Semantic level (visual
vs. semantics)
Reasoning capabilities
(implicit vs.
explicit
Knowledge)
Scalability
(image
number)
Scalability
(concept
number)
Visual CBIR
-
-
++++
-
Concept Detector
++
+
++++
+
Supervised Learning
++
+
++
++
Unsupervised Learning
+
+
+++
+++
Semi-Supervised Lear.
+
+
+++
++
Hierarchical Classif.
++
++
++++
+++
Information Fusion
++
++
+++
+++
LWO
+++
+++
+++
+++
HWO
++++
+++
+
+
Formal Ontologies
++++
++++
++++
++
Table 2.3: Comparison of the diﬀerent categories of approaches for image annotation.
50

Chapter 2. State of the Art on Image Annotation
Semantic level (visual
vs. semantics)
Reasoning capabilities
(implicit vs.
explicit
Knowledge)
Scalability
(image
number)
Scalability
(concept
number)
Visual CBIR
-
-
++++
-
Concept Detector
++
+
++++
+
Supervised Learning
++
+
++
++
Unsupervised Learning
+
+
+++
+++
Semi-Supervised Lear.
+
+
+++
++
Hierarchical Classif.
++
++
++++
+++
Information Fusion
++
++
+++
+++
LWO
+++
+++
+++
+++
HWO
++++
+++
+
+
Formal Ontologies
++++
++++
++++
++
Table 2.3: Comparison of the diﬀerent categories of approaches for image annotation.
50


## Quote


Annotation-Efficient Deep Learning for Medical Imaging

Annotation-Efficient Deep Learning for Medical Imaging
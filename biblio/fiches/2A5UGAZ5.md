# Detection and Localization of Spine Disorders from Plain Radiography.



## Resume


Detection and Localization of Spine Disorders from Plain Radiography.

Spine disorders can cause severe functional limitations, including back pain, decreased pulmonary function, and increased mortality risk. Plain radiography is the first-line imaging modality to diagnose suspected spine disorders. Nevertheless, radiographical appearance is not always sufficient due to highly variable patient and imaging parameters, which can lead to misdiagnosis or delayed diagnosis. Employing an accurate automated detection model can alleviate the workload of clinical experts, thereby reducing human errors, facilitating earlier detection, and improving diagnostic accuracy. To this end, deep learning-based computer-aided diagnosis (CAD) tools have significantly outperformed the accuracy of traditional CAD software. Motivated by these observations, we proposed a deep learning-based approach for end-to-end detection and localization of spine disorders from plain radiographs. In doing so, we took the first steps in employing state-of-the-art transformer networks to differe

The role of radiography in the study of spinal disorders

Radiography, Myelography, Computed Tomography, and Magnetic Resonance Imaging of the Spine

Classification of Spine Abnormalities using Deep Learning

Diagnostics of Pathology in the Lumbar and Lumbosacral Spine of Dogs Using Plain Radiography, Myelography, and Computed Tomography, Edition 1

The lumbar and lumbosacral spine of dogs are regions frequently affected by pathological conditions, including spondylosis, lumbosacral stenosis, malformations, and intervertebral disc herniations, which have a prevalence rate of approximately 15-20% in older dogs. These conditions can manifest as clinical signs such as pain, paresis or paralysis of the hind limbs, and other neurological deficits. Accurate diagnosis is critical for effective treatment, making imaging techniques indispensable in veterinary practice. This book explores the diagnostic potential of three key imaging modalities: plain radiography, myelography, and computed tomography (CT), in evaluating spinal pathologies in dogs. Plain radiography is beneficial as a foundational diagnostic tool for assessing the bony structures of the spine, offering an accessible and cost-effective initial assessment. However, it has limitations in visualizing soft tissue structures and specific spinal abnormalities. Myelography, which in

Diagnostics of Pathology in the Lumbar and Lumbosacral Spine of Dogs Using Plain Radiography, Myelography, and Computed Tomography, Edition 1

The lumbar and lumbosacral spine of dogs are regions frequently affected by pathological conditions, including spondylosis, lumbosacral stenosis, malformations, and intervertebral disc herniations, which have a prevalence rate of approximately 15-20% in older dogs. These conditions can manifest as clinical signs such as pain, paresis or paralysis of the hind limbs, and other neurological deficits. Accurate diagnosis is critical for effective treatment, making imaging techniques indispensable in veterinary practice. This book explores the diagnostic potential of three key imaging modalities: plain radiography, myelography, and computed tomography (CT), in evaluating spinal pathologies in dogs. Plain radiography is beneficial as a foundational diagnostic tool for assessing the bony structures of the spine, offering an accessible and cost-effective initial assessment. However, it has limitations in visualizing soft tissue structures and specific spinal abnormalities. Myelography, which in

Automatic Vertebra Localization and Identification in CT by Spine Rectification and Anatomically-constrained Optimization

Accurate vertebra localization and identification are required in many clinical applications of spine disorder diagnosis and surgery planning. However, significant challenges are posed in this task by highly varying pathologies (such as vertebral compression fracture, scoliosis, and vertebral fixation) and imaging conditions (such as limited field of view and metal streak artifacts). This paper proposes a robust and accurate method that effectively exploits the anatomical knowledge of the spine to facilitate vertebra localization and identification. A key point localization model is trained to produce activation maps of vertebra centers. They are then re-sampled along the spine centerline to produce spine-rectified activation maps, which are further aggregated into 1-D activation signals. Following this, an anatomically-constrained optimization module is introduced to jointly search for the optimal vertebra centers under a soft constraint that regulates the distance between vertebrae a

Artificial Intelligence in Spine Imaging Interpretation.

Spinal disorders, one of the leading causes of disability worldwide, are routinely assessed on imaging studies. Recent advancements in artificial intelligence for spine imaging interpretation may significantly improve diagnostic accuracy and workflow efficiency, using deep learning and conventional machine learning methods. This narrative review focuses on the innovative artificial intelligence applications in spine imaging interpretation with a pathology-based approach: vertebral fractures, spinal deformities, degenerative disease, skeletal tumors, inflammatory disorders, and opportunistic screening. We provide musculoskeletal radiologists with an up-to-date overview of artificial intelligence applications in spine imaging, thus assisting them in an efficient use of these emerging technologies and promoting clinical adoption.

Roentgen signs of the spine.

Imaging Findings in Specific Disorders: Acute and Chronic Bone Infections

Anatomical prior-based vertebral landmark detection for spinal disorder diagnosis.

As one of fundamental ways to interpret spine images, detection of vertebral landmarks is an informative prerequisite for further diagnosis and management of spine disorders such as scoliosis and fractures. Most existing machine learning-based methods for automatic vertebral landmark detection suffer from overlapping landmarks or abnormally long distances between nearby landmarks against anatomical priors, and thus lack sufficient reliability and interpretability. To tackle the problem, this paper systematically utilizes anatomical prior knowledge in vertebral landmark detection. We explicitly formulate anatomical priors of the spine, related to distances among vertebrae and spatial order within the spine, and integrate these geometrical constraints within training loss, inference procedure, and evaluation metrics. First, we introduce an anatomy-constraint loss to regularize the training process with the aforementioned contextual priors explicitly. Second, we propose a simple-yet-effec

Machine learning for automated and real-time two-dimensional to three-dimensional registration of the spine using a single radiograph.

The goal of this work was to methodically evaluate, optimize, and validate a self-supervised machine learning algorithm capable of real-time automatic registration and fluoroscopic localization of the spine using a single radiograph or fluoroscopic frame.

Fully automated radiological analysis of spinal disorders and deformities: a deep learning approach.

We present an automated method for extracting anatomical parameters from biplanar radiographs of the spine, which is able to deal with a wide scenario of conditions, including sagittal and coronal deformities, degenerative phenomena as well as images acquired with different fields of view.

Radiology in the Study of Bone Physiology


## Quote


We believe this work will help stimulate further research on spine-related conditions, including vertebrae segmentation, labeling, and 3D spine reconstruction from biplanar radiographs.

several studies have focused on detecting and localizing spine disorders from radiographs, albeit requiring multiple cascaded models and steps, including vertebrae segmentation, keypoint detection, and vertebral height prediction [26][27][28][29][30][31][32]. Developing and evaluating such cascaded approaches is less computationally efficient than end-to-end one-stage detection and localization

A few recent works have proposed deep learning models for end-to-end detection and localization of spine disorders from radiographs via feature pyramid networks [33][34][35]. Nevertheless, most of these models were only assessed to differentiate types of spine disorders over cases that were known to include spine disorders.

Magnetic resonance imaging of the spine allows direct, non-invasive, multiplanar imaging, excellent soft tissue characterization and absence of ionizing radiation and beam-hardening artifact.

In clinical routine practice dealing with spinal abnormalities and pathologies, the localization and identification of the vertebral bodies is a crucial step for an appropriate clinical diagnosis, surgical planning and follow-up assessment. This task is time-consuming, hindering the radiologists' workflow.

CT scans provide useful information for the evaluation of dens dysplasia (DD) and other vertebral fractures, as well as treatment planning [...] MRI also provides important information regarding the spinal cord

It is also very important for radiologists while reporting x-ray, CT and MRI for correct clinical and radiological assessment and for physicians to rule out secondary spinal disorders like disc herniation, disc degeneration, facet arthritis and radicular pains.


## Raw_Introduction


Imaging of the spine is routinely performed to diagnose such disorders [6]. These disorders can be diagnosed by multiple imaging modalities, such as myelography, computed tomography (CT), and magnetic resonance imaging (MRI) [7,8]. In recent years, due to the advancement of diagnostic techniques, MRI has been considered the gold standard for neurologic problems [9][10][11][12][13].

Magnetic Resonance Imaging (MRI) is widely regarded as the gold standard in imaging modality for assessing the majority of spinal pathologies due to its ability to visualise soft tissue structures, including the spinal cord, nerve roots, and intervertebral discs, and its non-invasive nature [2]. MRI plays a crucial role in identifying and characterising anatomical abnormalities associated with patient pain (pain generators), thereby enabling the development of targeted treatments tailored to specific pathologies [3]. However, these findings must be interpreted in the context of the clinical presentation, as MRI identifies pathologies, but does not necessarily correlate to pain generators, given that many patients with spinal abnormalities are asymptomatic [4][5][6][7].

D ISORDERS OF the vertebral column and spinal cord can be diagnosed by conventional radiography, myelography, computed tomography (CT) or magnetic resonance imaging (MRI) or a combination of techniques. 1 CT and MRI are increasingly used for the diagnosis of neurologic disorders and have largely re-placed the use of more invasive techniques like myelography. These advanced medical imaging modalities have increased sensitivity, provide accurate anatomic detail, and generate cross sectional images that can be reconstructed in different planes. It is generally accepted that CT gives excellent bone detail whereas MRI is superior to evaluate soft tissue structures including bone marrow. [2][3][4] CT and MRI images have been used for morphometric linear and angular measurements of the vertebral column and spinal cord in different anatomic planes. [5][6][7][8][9] Study results provide information about the pathogenesis, diagnosis, clinical decision-making, presurgical planning, and prognosis

Accurate segmentation of lumbar spine structures in medical images is crucial for diagnosing and treating various spinal conditions, particularly those associated with low back pain [1,2]. Low back pain is a prevalent medical issue that affects a significant portion of the population, leading to disability and reduced quality of life [3]. With the advent of advanced imaging technologies such as Magnetic resonance imaging (MRI), it is now possible to acquire high-resolution 3D images of the spine [4]. MRI is particularly valuable in this context because it provides detailed images of soft tissues, bones, and nerves [5], making it an essential tool for identifying pathological changes in the lumbar spine that contribute to low back pain [6].

Plain radiography (X-ray imaging) is a cheap and widely available clinical modality to detect the presence and severity of OA 16 . Unfortunately, plain radiography has generally relatively low sensitivity for detecting early osteoarthritic changes 17 . Further, the status of SB is rarely assessed from plain radiographs in clinical practice, and instead, the overall severity of OA within a joint is visually evaluated or semi-quantitatively graded. However, it has been proposed that the quantification of SB structural changes with texture analysis from radiographs can lead to development of more sensitive OA biomarkers 9,15 .

spine, which may be further complicated by pathological alterations. Therefore, existing studies often target only the cervical spine [3] or the lumbar spine [1,4]. The identification of anatomical landmarks in medical data has been widely investigated, primarily using registrationbased techniques [5,6,7], while methods specific to spinal ligament landmark detection rely either on registration [3,8] or on direct geometric and shape analysis [1,4].


## Raw_Imaging_Of_The_Vertebral_Column_Radiography


Plain radiographs in lateral and dorsoventral projections (usually under general anaesthesia) can contribute mainly to rule out some possible diagnoses, e.g., trauma, osseous neoplasia, discospondylitis, vertebral osteomyelitis. Apparent vertebral tipping (tilting of the craniodorsal edge in a dorsal direction), malformation of the shape of the vertebrae (ranging from a flattened cranioventral epiphysis to triangular shaped vertebra), stenotic vertebral canal and spondylosis deformans are changes associated with bone. Loss of the joint space between facets and new bone formation in those joints are especially common in Great Danes (Sharp et al., 1992). Other associated findings, but still not definitive for diagnosis, include narrowing of the disc space and mineralisation of the disc.


## Raw_Plain_Radiography


Strengths: Nevertheless, plain radiographs are widely available and some additional software techniques for bone density estimation from radiographs are under development. Generally, radiography is the first assessment due to the wide availability of the equipment, and the low cost (64). Radiographs may also provide an initial differential diagnosis covering also scoliosis assessment and other diseases of the spine presenting with back pain.
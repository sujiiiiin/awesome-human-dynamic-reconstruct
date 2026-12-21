<div align="center">

# 🏃 Awesome Human Dynamic Reconstruction


[![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/sindresorhus/awesome) [![GitHub stars](https://img.shields.io/github/stars/sujiiiiin/awesome-human-dynamic-reconstruct?style=social)](https://github.com/sujiiiiin/awesome-human-dynamic-reconstruct/stargazers) [![License](https://img.shields.io/badge/License-CC0_1.0-blue.svg)](LICENSE.txt) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**📜 A Curated List of Amazing Works in Human Dynamic Reconstruction from Video: 4D pose and shape, contacts, forces, joint torques and muscles.** </br>
*Collected by backward citation snowballing: starting from the newest works and following the older works they cite.*
<p align="center">
  <img src="assets/main.svg" alt="Awesome Human Dynamic Reconstruction" width="100%" style="border-radius: 15px; box-shadow: 0 4px 24px rgba(0,0,0,.1); margin: 5px 0;">
</p>

*Figure: from kinematics to dynamics, the axis this list is organized along (numbers are papers per part).*
</div>

---

## 🚩 News & Updates
_Major updates and announcements are shown below. Scroll for full timeline._

🔥 **[2026-12] Repository Launch** — Awesome Human Dynamic Reconstruction is now live with 208 papers, from video human mesh recovery to contact, force and muscle estimation. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to contribute.

💡 **[Ongoing] Community Contributions Welcome** — Help us keep the list up to date! Submit papers via PR or open an issue.

⭐ **[Ongoing] Support This Project** — If you find this useful, please [cite](#citation) this list and give us a star. Share with your research community!


---
## Overview

  - 🎯 [Aim of the project](#aim-of-the-project)
  - 📚 [Definition of Human Dynamic Reconstruction](#definition-of-human-dynamic-reconstruction)
  - 🧭 [Tutorials & Starter Resources](#tutorials--starter-resources)
  - 📖 [Surveys of Human Dynamic Reconstruction](#surveys-of-human-dynamic-reconstruction)
  - 🧍 [4D Human Pose and Shape Reconstruction from Video](#4d-human-pose-and-shape-reconstruction-from-video)
  - 🤝 [Contact-Aware Human Reconstruction](#contact-aware-human-reconstruction)
  - ⚛️ [Physics-Based Human Reconstruction](#physics-based-human-reconstruction)
  - 💪 [Force, Torque and Musculoskeletal Estimation](#force-torque-and-musculoskeletal-estimation)
  - 📊 [Datasets and Benchmarks for Human Dynamic Reconstruction](#datasets-and-benchmarks-for-human-dynamic-reconstruction)
  - 🙏 [Acknowledgements](#acknowledgements)
  - 📝 [Citation](#citation)

---

## Aim of the Project

Reconstructing people from video has moved far beyond per-frame 3D pose. Recent methods recover **world-grounded 4D motion**, decide **when and where the body touches** the ground, objects or other people, and estimate the **forces, joint torques and muscle activity** that produce the motion. These outputs are scattered across computer vision, graphics, robotics and biomechanics, and are rarely compared side by side.

This repository aims to:

- 🔍 **Organize** video-based human reconstruction by *what* is reconstructed: kinematics, contacts, physics, forces and muscles
- 🗺️ **Provide** a minimalist map from classic temporal mesh recovery to the newest end-to-end pose, contact and force models
- 🤝 **Bridge** the vision, graphics, robotics and biomechanics communities working on human dynamics
- 📚 **Serve** as a one-stop resource for related work, datasets and benchmarks
- 🚀 **Track** the latest developments in this fast-moving field

---

## Definition of Human Dynamic Reconstruction

**Scope (extension).** Every task that reconstructs humans from **video**. Image-based works are included only when video methods are built on them (backbones, contact detectors) or when they define a reconstruction target that video methods later adopt.

**Content (intension).** What a method outputs, from kinematics to dynamics:

- **4D pose and shape**: per-frame body pose and shape, in the camera frame or in a gravity-aligned world frame, together with the global trajectory and, often, the camera motion.
- **Contacts**: which body parts touch the ground, the scene, objects or other people, and when.
- **Physical plausibility**: motion that obeys physics (no foot skating, floating or penetration), enforced by optimization, simulation or learned priors.
- **Forces and dynamics**: ground reaction forces, contact forces, joint torques, muscle forces and activations, and other physical quantities such as pressure or center of mass.

The list is ordered along this axis. Inside each subsection, newer works come first.

Moving from kinematics to dynamics in video is usually traced back to these works:
- [⭐️] **HMMR**, "Learning 3D Human Dynamics From Video". [![arXiv](https://img.shields.io/badge/arXiv-1812.01601-b31b1b.svg)](https://arxiv.org/abs/1812.01601) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://akanazawa.github.io/human_dynamics) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/akanazawa/human_dynamics)
- [⭐️] **Motion & Forces of Person-Object**, "Estimating 3D Motion and Forces of Person-Object Interactions From Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-1904.02683-b31b1b.svg)](https://arxiv.org/abs/1904.02683) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://www.di.ens.fr/willow/research/motionforcesfromvideo) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zongmianli/Estimating-3D-Motion-Forces)
- [⭐️] **Contact & Human Dynamics**, "Contact and Human Dynamics from Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-2007.11678-b31b1b.svg)](https://arxiv.org/abs/2007.11678) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://geometry.stanford.edu/projects/human-dynamics-eccv-2020) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/davrempe/contact-human-dynamics)

---
## Tutorials & Starter Resources

- [⭐️] **SMPL**, "SMPL: A Skinned Multi-Person Linear Model". [![Website](https://img.shields.io/badge/Website-Link-blue)](https://smpl.is.tue.mpg.de)
- [⭐️] **SMPL-X**, "Expressive Body Capture: 3D Hands, Face, and Body from a Single Image". [![arXiv](https://img.shields.io/badge/arXiv-1904.05866-b31b1b.svg)](https://arxiv.org/abs/1904.05866) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://smpl-x.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/vchoutas/smplx)
- **MMHuman3D**, "OpenMMLab 3D Human Parametric Model Toolbox and Benchmark". [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/open-mmlab/mmhuman3d)
- **EasyMocap**, "Make human motion capture easier: multi-view and monocular human motion capture toolbox". [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zju3dv/EasyMocap)
- [⭐️] **OpenSim**, "Open-source software for musculoskeletal modeling, inverse kinematics and inverse dynamics". [![Website](https://img.shields.io/badge/Website-Link-blue)](https://opensim.stanford.edu) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/opensim-org/opensim-core)
- **MuJoCo**, "MuJoCo: A physics engine for model-based control, widely used for physics-based human motion". [![Website](https://img.shields.io/badge/Website-Link-blue)](https://mujoco.org)

---

## Surveys of Human Dynamic Reconstruction

- **Monocular 3D HPE SoTA Survey**, "A Survey of the State of the Art in Monocular 3D Human Pose Estimation: Methods, Benchmarks, and Challenges". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.3390/s25082409)
- **Markerless MoCap for Gait**, "Applications and limitations of current markerless motion capture methods for clinical gait biomechanics". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.7717/peerj.12995)
- [⭐️] **HMR Survey**, "Recovering 3D Human Mesh From Monocular Images: A Survey". [![arXiv](https://img.shields.io/badge/arXiv-2203.01923-b31b1b.svg)](https://arxiv.org/abs/2203.01923) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/tinatiansjz/hmr-survey)
- **Deep 3D HPE Survey**, "Recent Advances in Monocular 2D and 3D Human Pose Estimation: A Deep Learning Perspective". [![arXiv](https://img.shields.io/badge/arXiv-2104.11536-b31b1b.svg)](https://arxiv.org/abs/2104.11536)
- **Monocular HPE Survey**, "Monocular human pose estimation: A survey of deep learning-based methods". [![arXiv](https://img.shields.io/badge/arXiv-2006.01423-b31b1b.svg)](https://arxiv.org/abs/2006.01423)

---

## 4D Human Pose and Shape Reconstruction from Video

### 1. Camera-Space Video Human Mesh Recovery and 3D Pose Lifting:
- **CADENCE**, "CADENCE:Temporally Coherent Whole-Body Human Mesh Recovery that Preserves Expressive Hand Motion". [![arXiv](https://img.shields.io/badge/arXiv-2611.26783-b31b1b.svg)](https://arxiv.org/abs/2611.26783) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/keniel123/cadence)
- **UT-HMR**, "UT-HMR: Uncertainty-Guided Temporal Modeling for Robust 3D Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2610.36203-b31b1b.svg)](https://arxiv.org/abs/2610.36203)
- **ExMR**, "ExMR: Extremity Motion Refinement for Monocular Human Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2610.26213-b31b1b.svg)](https://arxiv.org/abs/2610.26213) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://twehrbein.github.io/exmr-website) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/twehrbein/ExMR)
- **High-Order Temporal Dynamics**, "Natural Human Motion Recovery by Aligning High-Order Temporal Dynamics from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2605.26879-b31b1b.svg)](https://arxiv.org/abs/2605.26879) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://zju3dv.github.io/htd-refine) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/ant-research/HTD-Refine)
- **DanceHMR**, "DanceHMR: Hand-Aware Whole-Body Human Mesh Recovery from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2605.18102-b31b1b.svg)](https://arxiv.org/abs/2605.18102) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://shenwenhao01.github.io/dancehmr)
- **FactorizedHMR**, "FactorizedHMR: A Hybrid Framework for Video Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2605.14854-b31b1b.svg)](https://arxiv.org/abs/2605.14854) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yj7082126/FactorizedHMR)
- **Occlusion Masked Modeling**, "Masked Modeling for Human Motion Recovery Under Occlusions". [![arXiv](https://img.shields.io/badge/arXiv-2601.16079-b31b1b.svg)](https://arxiv.org/abs/2601.16079) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://mikeqzy.github.io/MoRo) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/mikeqzy/MoRo)
- **SAM-Body4D**, "SAM-Body4D: Training-Free 4D Human Body Mesh Recovery from Videos". [![arXiv](https://img.shields.io/badge/arXiv-2512.08406-b31b1b.svg)](https://arxiv.org/abs/2512.08406) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://mingqigao.com/projects/sam-body4d) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/gaomingqi/sam-body4d)
- **KTPFormer**, "KTPFormer: Kinematics and Trajectory Prior Knowledge-Enhanced Transformer for 3D Human Pose Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2404.00658-b31b1b.svg)](https://arxiv.org/abs/2404.00658) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/JihuaPeng/KTPFormer)
- **STAF**, "STAF: 3D Human Mesh Recovery From Video With Spatio-Temporal Alignment Fusion". [![arXiv](https://img.shields.io/badge/arXiv-2401.01730-b31b1b.svg)](https://arxiv.org/abs/2401.01730) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://yw0208.github.io/staf) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yw0208/STAF)
- **PMCE**, "Co-Evolution of Pose and Mesh for 3D Human Body Estimation from Video". [![arXiv](https://img.shields.io/badge/arXiv-2308.10305-b31b1b.svg)](https://arxiv.org/abs/2308.10305) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://kasvii.github.io/PMCE) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/kasvii/PMCE)
- **Cyclic TTA**, "Cyclic Test-Time Adaptation on Monocular Video for 3D Human Mesh Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2308.06554-b31b1b.svg)](https://arxiv.org/abs/2308.06554) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/hygenie1228/cycleadapt_release)
- [⭐️] **4DHumans**, "Humans in 4D: Reconstructing and Tracking Humans with Transformers". [![arXiv](https://img.shields.io/badge/arXiv-2305.20091-b31b1b.svg)](https://arxiv.org/abs/2305.20091) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://shubham-goel.github.io/4dhumans) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/shubham-goel/4D-Humans)
- **PoseFormerV2**, "PoseFormerV2: Exploring Frequency Domain for Efficient and Robust 3D Human Pose Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2303.17472-b31b1b.svg)](https://arxiv.org/abs/2303.17472) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://qitaozhao.github.io/PoseFormerV2) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/QitaoZhao/PoseFormerV2)
- **GLoT**, "Global-to-Local Modeling for Video-Based 3D Human Pose and Shape Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2303.14747-b31b1b.svg)](https://arxiv.org/abs/2303.14747) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/sxl142/GLoT)
- **PSVT**, "PSVT: End-to-End Multi-Person 3D Pose and Shape Estimation with Progressive Video Transformers". [![arXiv](https://img.shields.io/badge/arXiv-2303.09187-b31b1b.svg)](https://arxiv.org/abs/2303.09187)
- [⭐️] **MotionBERT**, "MotionBERT: A Unified Perspective on Learning Human Motion Representations". [![arXiv](https://img.shields.io/badge/arXiv-2210.06551-b31b1b.svg)](https://arxiv.org/abs/2210.06551) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://motionbert.github.io) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Walter0807/MotionBERT)
- **MPS-Net**, "Capturing Humans in Motion: Temporal-Attentive 3D Human Pose and Shape Estimation from Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-2203.08534-b31b1b.svg)](https://arxiv.org/abs/2203.08534) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://mps-net.github.io/MPS-Net) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/MPS-Net/MPS-Net_release)
- **MixSTE**, "MixSTE: Seq2seq Mixed Spatio-Temporal Encoder for 3D Human Pose Estimation in Video". [![arXiv](https://img.shields.io/badge/arXiv-2203.00859-b31b1b.svg)](https://arxiv.org/abs/2203.00859) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/JinluZhang1126/MixSTE)
- **PHALP**, "Tracking People by Predicting 3D Appearance, Location and Pose". [![arXiv](https://img.shields.io/badge/arXiv-2112.04477-b31b1b.svg)](https://arxiv.org/abs/2112.04477) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://brjathu.github.io/PHALP) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/brjathu/PHALP)
- **Part-based 3D Dynamics**, "Uncertainty-Aware Human Mesh Recovery from Video by Learning Part-Based 3D Dynamics". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1109/ICCV48922.2021.01215)
- **MAED**, "Encoder-decoder with Multi-level Attention for 3D Human Shape and Pose Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2109.02303-b31b1b.svg)](https://arxiv.org/abs/2109.02303) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/ziniuwan/maed)
- **PoseFormer**, "3D Human Pose Estimation with Spatial and Temporal Transformers". [![arXiv](https://img.shields.io/badge/arXiv-2103.10455-b31b1b.svg)](https://arxiv.org/abs/2103.10455) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zczcwh/PoseFormer)
- [⭐️] **TCMR**, "Beyond Static Features for Temporally Consistent 3D Human Pose and Shape from a Video". [![arXiv](https://img.shields.io/badge/arXiv-2011.08627-b31b1b.svg)](https://arxiv.org/abs/2011.08627) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/hongsukchoi/TCMR_RELEASE)
- [⭐️] **VIBE**, "VIBE: Video Inference for Human Body Pose and Shape Estimation". [![arXiv](https://img.shields.io/badge/arXiv-1912.05656-b31b1b.svg)](https://arxiv.org/abs/1912.05656) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/mkocabas/VIBE)
- **PHD**, "Predicting 3D Human Dynamics From Video". [![arXiv](https://img.shields.io/badge/arXiv-1908.04781-b31b1b.svg)](https://arxiv.org/abs/1908.04781) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/jasonyzhang/phd)
- **Temporal Bundle Adjustment**, "Exploiting Temporal Context for 3D Human Pose Estimation in the Wild". [![arXiv](https://img.shields.io/badge/arXiv-1905.04266-b31b1b.svg)](https://arxiv.org/abs/1905.04266)
- [⭐️] **HMMR**, "Learning 3D Human Dynamics From Video". [![arXiv](https://img.shields.io/badge/arXiv-1812.01601-b31b1b.svg)](https://arxiv.org/abs/1812.01601) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://akanazawa.github.io/human_dynamics) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/akanazawa/human_dynamics)
- [⭐️] **VideoPose3D**, "3D Human Pose Estimation in Video With Temporal Convolutions and Semi-Supervised Training". [![arXiv](https://img.shields.io/badge/arXiv-1811.11742-b31b1b.svg)](https://arxiv.org/abs/1811.11742) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/facebookresearch/VideoPose3D)

### 2. World-Grounded Human Motion Recovery:
- **TokCap**, "TokCap: All-in-Tokens Real-Time World-Grounded Video Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2612.19271-b31b1b.svg)](https://arxiv.org/abs/2612.19271) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/JunDong-dev/TokCap)
- **FootAnchor**, "FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2612.11369-b31b1b.svg)](https://arxiv.org/abs/2612.11369) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://adaptivemotorcontrollab.github.io/FootAnchor) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/AdaptiveMotorControlLab/FootAnchor)
- **MoVelo**, "MoVelo: World-Grounded Human Motion Recovery with Feedback from Conditional Velocity Field". [![arXiv](https://img.shields.io/badge/arXiv-2611.37331-b31b1b.svg)](https://arxiv.org/abs/2611.37331)
- **ScaleCurve**, "ScaleCurve: From Constant Scale to Consistent Motion for World-Space Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2611.34005-b31b1b.svg)](https://arxiv.org/abs/2611.34005)
- **GravHMR**, "GravHMR: Coupling SLAM and Human Mesh Recovery in a Shared Gravity Frame". [![arXiv](https://img.shields.io/badge/arXiv-2611.29614-b31b1b.svg)](https://arxiv.org/abs/2611.29614) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://jhl25-pixel.github.io/gravhmr) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/jhl25-pixel/gravhmr)
- **FAB**, "Fast and Accurate Body Estimation in Pixels, World Space and Scenes". [![arXiv](https://img.shields.io/badge/arXiv-2611.25801-b31b1b.svg)](https://arxiv.org/abs/2611.25801)
- **Multi-THuMBS**, "Multi-THuMBS: Multi-person Tracking of 3D Human Meshes Beyond Video Shots". [![arXiv](https://img.shields.io/badge/arXiv-2607.01626-b31b1b.svg)](https://arxiv.org/abs/2607.01626) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://on-jungwoan.github.io/projects/multi-thumbs)
- **AnyLift**, "AnyLift: Scaling Motion Reconstruction from Internet Videos via 2D Diffusion". [![arXiv](https://img.shields.io/badge/arXiv-2604.17818-b31b1b.svg)](https://arxiv.org/abs/2604.17818) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://awfuact.github.io/anylift) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/awfuact/anylift-release)
- **OnlineHMR**, "OnlineHMR: Video-based Online World-Grounded Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2603.17355-b31b1b.svg)](https://arxiv.org/abs/2603.17355) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://tsukasane.github.io/Video-OnlineHMR) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Tsukasane/Video-OnlineHMR)
- **DuoMo**, "DuoMo: Dual Motion Diffusion for World-Space Human Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2603.03265-b31b1b.svg)](https://arxiv.org/abs/2603.03265) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://yufu-wang.github.io/duomo) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/facebookresearch/DuoMo)
- **WATCH**, "WATCH: World-aware Allied Trajectory and pose reconstruction for Camera and Human". [![arXiv](https://img.shields.io/badge/arXiv-2509.04600-b31b1b.svg)](https://arxiv.org/abs/2509.04600)
- **GENMO**, "GENMO: A GENeralist Model for Human MOtion". [![arXiv](https://img.shields.io/badge/arXiv-2505.01425-b31b1b.svg)](https://arxiv.org/abs/2505.01425) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://research.nvidia.com/labs/dair/genmo)
- **HumanMM**, "HumanMM: Global Human Motion Recovery from Multi-shot Videos". [![arXiv](https://img.shields.io/badge/arXiv-2503.07597-b31b1b.svg)](https://arxiv.org/abs/2503.07597) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://zhangyuhong01.github.io/HumanMM) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zhangyuhong01/HumanMM-code)
- **Mocap-2-to-3**, "Mocap-2-to-3: Multi-view Lifting for Monocular Motion Recovery with 2D Pretraining". [![arXiv](https://img.shields.io/badge/arXiv-2503.03222-b31b1b.svg)](https://arxiv.org/abs/2503.03222) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://wangzhumei.github.io/mocap-2-to-3) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/WangZhumei/Mocap2to3)
- **MVLift**, "Lifting Motion to the 3D World via 2D Diffusion". [![arXiv](https://img.shields.io/badge/arXiv-2411.18808-b31b1b.svg)](https://arxiv.org/abs/2411.18808) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://lijiaman.github.io/projects/mvlift) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/lijiaman/mvlift_release)
- [⭐️] **GVHMR**, "World-Grounded Human Motion Recovery via Gravity-View Coordinates". [![arXiv](https://img.shields.io/badge/arXiv-2409.06662-b31b1b.svg)](https://arxiv.org/abs/2409.06662) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://zju3dv.github.io/gvhmr) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zju3dv/GVHMR)
- **COIN**, "COIN: Control-Inpainting Diffusion Prior for Human and Camera Motion Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2408.16426-b31b1b.svg)](https://arxiv.org/abs/2408.16426) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://nvlabs.github.io/COIN)
- **Humans as Checkerboards**, "Humans as Checkerboards: Calibrating Camera Motion Scale for World-Coordinate Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2407.00574-b31b1b.svg)](https://arxiv.org/abs/2407.00574) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://martayang.github.io/HAC) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/MartaYang/HumansAsCheckerboards)
- **SynCHMR**, "Synergistic Global-Space Camera and Human Reconstruction from Videos". [![arXiv](https://img.shields.io/badge/arXiv-2405.14855-b31b1b.svg)](https://arxiv.org/abs/2405.14855) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://paulchhuang.github.io/synchmr)
- [⭐️] **TRAM**, "TRAM: Global Trajectory and Motion of 3D Humans from in-the-wild Videos". [![arXiv](https://img.shields.io/badge/arXiv-2403.17346-b31b1b.svg)](https://arxiv.org/abs/2403.17346) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://yufu-wang.github.io/tram4d) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yufu-wang/tram)
- **WHAC**, "WHAC: World-grounded Humans and Cameras". [![arXiv](https://img.shields.io/badge/arXiv-2403.12959-b31b1b.svg)](https://arxiv.org/abs/2403.12959) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://wqyin.github.io/projects/WHAC) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/wqyin/WHAC)
- **RoHM**, "RoHM: Robust Human Motion Reconstruction via Diffusion". [![arXiv](https://img.shields.io/badge/arXiv-2401.08570-b31b1b.svg)](https://arxiv.org/abs/2401.08570) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://sanweiliti.github.io/ROHM/ROHM.html) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/sanweiliti/RoHM)
- [⭐️] **WHAM**, "WHAM: Reconstructing World-Grounded Humans with Accurate 3D Motion". [![arXiv](https://img.shields.io/badge/arXiv-2312.07531-b31b1b.svg)](https://arxiv.org/abs/2312.07531) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://wham.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yohanshin/WHAM)
- **PACE**, "PACE: Human and Camera Motion Estimation from in-the-wild Videos". [![arXiv](https://img.shields.io/badge/arXiv-2310.13768-b31b1b.svg)](https://arxiv.org/abs/2310.13768) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://nvlabs.github.io/PACE)
- **ProxyCap**, "ProxyCap: Real-Time Monocular Full-Body Capture in World Space via Human-Centric Proxy-to-Motion Learning". [![arXiv](https://img.shields.io/badge/arXiv-2307.01200-b31b1b.svg)](https://arxiv.org/abs/2307.01200) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://zhangyux15.github.io/ProxyCapV2) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zhangyux15/ProxyCapV2)
- **TRACE**, "TRACE: 5D Temporal Regression of Avatars with Dynamic Cameras in 3D Environments". [![arXiv](https://img.shields.io/badge/arXiv-2306.02850-b31b1b.svg)](https://arxiv.org/abs/2306.02850) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Arthur151/ROMP)
- [⭐️] **SLAHMR**, "Decoupling Human and Camera Motion from Videos in the Wild". [![arXiv](https://img.shields.io/badge/arXiv-2302.12827-b31b1b.svg)](https://arxiv.org/abs/2302.12827) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://vye16.github.io/slahmr) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/vye16/slahmr)
- **BodySLAM**, "BodySLAM: Joint Camera Localisation, Mapping, and Human Motion Tracking". [![arXiv](https://img.shields.io/badge/arXiv-2205.02301-b31b1b.svg)](https://arxiv.org/abs/2205.02301)
- [⭐️] **GLAMR**, "GLAMR: Global Occlusion-Aware Human Mesh Recovery with Dynamic Cameras". [![arXiv](https://img.shields.io/badge/arXiv-2112.01524-b31b1b.svg)](https://arxiv.org/abs/2112.01524) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://nvlabs.github.io/GLAMR) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/NVlabs/GLAMR)

### 3. Joint Human, Scene and Camera 4D Reconstruction:
- **CHASER**, "CHASER: Consistent Human-Anchored Metric Reconstruction of People, Scene and Camera with Motion Priors". [![arXiv](https://img.shields.io/badge/arXiv-2612.23448-b31b1b.svg)](https://arxiv.org/abs/2612.23448) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://mikeqzy.github.io/CHASER)
- **GHOST**, "GHOST: Geometric Human Out-of-sync Spatio-Temporal Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2612.17681-b31b1b.svg)](https://arxiv.org/abs/2612.17681)
- **Dwell3R**, "Dwell3R: Streaming 4D Human-Scene Reconstruction with Persistent Spatiotemporal Memory". [![arXiv](https://img.shields.io/badge/arXiv-2612.17158-b31b1b.svg)](https://arxiv.org/abs/2612.17158) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/pradyumnaym/dwell3r)
- **Recovering Humans in Context**, "Recovering Humans in Context: Joint 4D Scene and Human Body Reconstruction from Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-2612.02040-b31b1b.svg)](https://arxiv.org/abs/2612.02040)
- **Low-Overlap 4D HSR**, "4D Human-Scene Reconstruction from Low-Overlap Captures". [![arXiv](https://img.shields.io/badge/arXiv-2607.09125-b31b1b.svg)](https://arxiv.org/abs/2607.09125) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://sisyphm.github.io/studiorecon-page) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/sisyphm/StudioRecon)
- **Scene and Human in One World**, "Scene and Human in One World: Reconstruction in a Feedforward Pass". [![arXiv](https://img.shields.io/badge/arXiv-2606.27720-b31b1b.svg)](https://arxiv.org/abs/2606.27720)
- **Trophies**, "Trophies: Temporal Reconstruction of Places, Humans, and Cameras from Multi-view Videos". [![arXiv](https://img.shields.io/badge/arXiv-2606.02350-b31b1b.svg)](https://arxiv.org/abs/2606.02350)
- **HARMONI**, "HARMONI: Aligning Human and Scene Priors for Multi-View 4D Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2603.12789-b31b1b.svg)](https://arxiv.org/abs/2603.12789) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://nstar1125.github.io/chromm)
- **EmbodMocap**, "EmbodMocap: In-the-Wild 4D Human-Scene Reconstruction for Embodied Agents". [![arXiv](https://img.shields.io/badge/arXiv-2602.23205-b31b1b.svg)](https://arxiv.org/abs/2602.23205) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://wenjiawang0312.github.io/projects/embodmocap) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/WenjiaWang0312/EmbodMocap)
- **HuPrior3R**, "HuPrior3R: Incorporating Human Priors for Better 3D Dynamic Reconstruction from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2512.06368-b31b1b.svg)](https://arxiv.org/abs/2512.06368)
- **Human3R**, "Human3R: Everyone Everywhere All at Once". [![arXiv](https://img.shields.io/badge/arXiv-2510.06219-b31b1b.svg)](https://arxiv.org/abs/2510.06219) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://fanegg.github.io/Human3R) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/fanegg/Human3R)
- **ODHSR**, "ODHSR: Online Dense 3D Reconstruction of Humans and Scenes from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2504.13167-b31b1b.svg)](https://arxiv.org/abs/2504.13167) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://eth-ait.github.io/ODHSR) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/eth-ait/ODHSR)
- [⭐️] **JOSH**, "Joint Optimization for 4D Human-Scene Reconstruction in the Wild". [![arXiv](https://img.shields.io/badge/arXiv-2501.02158-b31b1b.svg)](https://arxiv.org/abs/2501.02158) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://vail-ucla.github.io/JOSH) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/genforce/JOSH)
- **HSR**, "HSR: Holistic 3D Human-Scene Reconstruction from Monocular Videos". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1007/978-3-031-73220-1_25)
- **Humans as Calibration Pattern**, "Humans as a Calibration Pattern: Dynamic 3D Scene Reconstruction from Unsynchronized and Uncalibrated Videos". [![arXiv](https://img.shields.io/badge/arXiv-2412.19089-b31b1b.svg)](https://arxiv.org/abs/2412.19089)

### 4. Image-Based Foundation Models Behind Video Methods:
- **Multi-HMR 2**, "Multi-HMR 2: Multi-Person Camera-Centric Human Detection, Mesh Recovery and Tracking". [![arXiv](https://img.shields.io/badge/arXiv-2606.14841-b31b1b.svg)](https://arxiv.org/abs/2606.14841) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/naver/multi-hmr2)
- **Fast SAM 3D Body**, "Fast SAM 3D Body: Accelerating SAM 3D Body for Real-Time Full-Body Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2603.15603-b31b1b.svg)](https://arxiv.org/abs/2603.15603) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yangtiming/Fast-SAM-3D-Body)
- [⭐️] **SAM 3D Body**, "SAM 3D Body: Robust Full-Body Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2602.15989-b31b1b.svg)](https://arxiv.org/abs/2602.15989) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://ai.meta.com/research/sam3d) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/facebookresearch/sam-3d-body)
- [⭐️] **PromptHMR**, "PromptHMR: Promptable Human Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2504.06397-b31b1b.svg)](https://arxiv.org/abs/2504.06397) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://yufu-wang.github.io/phmr-page) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yufu-wang/PromptHMR)
- **SAT-HMR**, "SAT-HMR: Real-Time Multi-Person 3D Mesh Estimation via Scale-Adaptive Tokens". [![arXiv](https://img.shields.io/badge/arXiv-2411.19824-b31b1b.svg)](https://arxiv.org/abs/2411.19824) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://chisu001.github.io/SAT-HMR) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/ChiSu001/SAT-HMR)
- **CameraHMR**, "CameraHMR: Aligning People with Perspective". [![arXiv](https://img.shields.io/badge/arXiv-2411.08128-b31b1b.svg)](https://arxiv.org/abs/2411.08128) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://camerahmr.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/pixelite1201/CameraHMR)
- **NLF**, "Neural Localizer Fields for Continuous 3D Human Pose and Shape Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2407.07532-b31b1b.svg)](https://arxiv.org/abs/2407.07532) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/isarandi/nlf)
- **TokenHMR**, "TokenHMR: Advancing Human Mesh Recovery with a Tokenized Pose Representation". [![arXiv](https://img.shields.io/badge/arXiv-2404.16752-b31b1b.svg)](https://arxiv.org/abs/2404.16752) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://tokenhmr.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/saidwivedi/TokenHMR)
- **AiOS**, "AiOS: All-in-One-Stage Expressive Human Pose and Shape Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2403.17934-b31b1b.svg)](https://arxiv.org/abs/2403.17934) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://ttxskk.github.io/AiOS) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/ttxskk/AiOS)
- **Multi-HMR**, "Multi-HMR: Multi-Person Whole-Body Human Mesh Recovery in a Single Shot". [![arXiv](https://img.shields.io/badge/arXiv-2402.14654-b31b1b.svg)](https://arxiv.org/abs/2402.14654) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/naver/multi-hmr)
- **SMPLer-X**, "SMPLer-X: Scaling Up Expressive Human Pose and Shape Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2309.17448-b31b1b.svg)](https://arxiv.org/abs/2309.17448) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://caizhongang.github.io/projects/SMPLer-X) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/caizhongang/SMPLer-X)
- **CLIFF**, "CLIFF: Carrying Location Information in Full Frames into Human Pose and Shape Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2208.00571-b31b1b.svg)](https://arxiv.org/abs/2208.00571) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/huawei-noah/noah-research)
- **HybrIK**, "HybrIK: A Hybrid Analytical-Neural Inverse Kinematics Solution for 3D Human Pose and Shape Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2011.14672-b31b1b.svg)](https://arxiv.org/abs/2011.14672) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Jeff-sjtu/HybrIK)

---

## Contact-Aware Human Reconstruction

### 1. Foot-Ground Contact and Motion Plausibility:
- **3D Foot Motion**, "Improving 3D Foot Motion Reconstruction in Markerless Monocular Human Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2603.09681-b31b1b.svg)](https://arxiv.org/abs/2603.09681)
- **Body Momentum**, "Improving Human Motion Plausibility with Body Momentum". [![arXiv](https://img.shields.io/badge/arXiv-2509.09496-b31b1b.svg)](https://arxiv.org/abs/2509.09496) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://hlinhn.github.io/momentum_bmvc)
- [⭐️] **HuMoR**, "HuMoR: 3D Human Motion Model for Robust Pose Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2105.04668-b31b1b.svg)](https://arxiv.org/abs/2105.04668) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://geometry.stanford.edu/projects/humor) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/davrempe/humor)
- **Footskate Reduction**, "Reducing Footskate in Human Motion Reconstruction with Ground Contact Constraints". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1109/WACV45572.2020.9093329)

### 2. Human-Scene Contact:
- **UniCon3R**, "UniCon3R: Unified Contact-aware 4D Human-Scene Reconstruction from Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-2604.19923-b31b1b.svg)](https://arxiv.org/abs/2604.19923) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://surtantheta.github.io/UniCon3R) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/surtantheta/UniCon3R)
- **PhySIC**, "PhySIC: Physically Plausible 3D Human-Scene Interaction and Contact from a Single Image". [![arXiv](https://img.shields.io/badge/arXiv-2510.11649-b31b1b.svg)](https://arxiv.org/abs/2510.11649)
- [⭐️] **DECO**, "DECO: Dense Estimation of 3D Human-Scene Contact In The Wild". [![arXiv](https://img.shields.io/badge/arXiv-2309.15273-b31b1b.svg)](https://arxiv.org/abs/2309.15273) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://deco.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/sha2nkt/deco)
- [⭐️] **IPMAN**, "3D Human Pose Estimation via Intuitive Physics". [![arXiv](https://img.shields.io/badge/arXiv-2303.18246-b31b1b.svg)](https://arxiv.org/abs/2303.18246) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://ipman.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/sha2nkt/ipman-r)
- **Scene-Aware Multi-Human MoCap**, "Scene‐Aware 3D Multi‐Human Motion Capture from a Single Camera". [![arXiv](https://img.shields.io/badge/arXiv-2301.05175-b31b1b.svg)](https://arxiv.org/abs/2301.05175) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://vcai.mpi-inf.mpg.de/projects/scene-aware-3d-multi-human) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/dluvizon/scene-aware-3d-multi-human)
- **MoCapDeform**, "MoCapDeform: Monocular 3D Human Motion Capture in Deformable Scenes". [![arXiv](https://img.shields.io/badge/arXiv-2208.08439-b31b1b.svg)](https://arxiv.org/abs/2208.08439) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Malefikus/MoCapDeform)
- [⭐️] **BSTRO / RICH**, "Capturing and Inferring Dense Full-Body Human-Scene Contact". [![arXiv](https://img.shields.io/badge/arXiv-2206.09553-b31b1b.svg)](https://arxiv.org/abs/2206.09553) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://rich.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/paulchhuang/bstro)
- **HULC**, "HULC: 3D Human Motion Capture with Pose Manifold Sampling and Dense Contact Guidance". [![arXiv](https://img.shields.io/badge/arXiv-2205.05677-b31b1b.svg)](https://arxiv.org/abs/2205.05677) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://vcai.mpi-inf.mpg.de/projects/HULC)
- **LEMO**, "Learning Motion Priors for 4D Human Body Capture in 3D Scenes". [![arXiv](https://img.shields.io/badge/arXiv-2108.10399-b31b1b.svg)](https://arxiv.org/abs/2108.10399) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://sanweiliti.github.io/LEMO/LEMO.html) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/sanweiliti/LEMO)
- [⭐️] **PROX**, "Resolving 3D Human Pose Ambiguities With 3D Scene Constraints". [![arXiv](https://img.shields.io/badge/arXiv-1908.06963-b31b1b.svg)](https://arxiv.org/abs/1908.06963) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://prox.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/mohamedhassanmus/prox)

### 3. Self-Contact and Human-Human Contact:
- **Proxemics & Physics**, "Closely Interactive Human Reconstruction with Proxemics and Physics-Guided Adaption". [![arXiv](https://img.shields.io/badge/arXiv-2404.11291-b31b1b.svg)](https://arxiv.org/abs/2404.11291) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/boycehbz/HumanInteraction)
- **BUDDI**, "Generative Proxemics: A Prior for 3D Social Interaction from Images". [![arXiv](https://img.shields.io/badge/arXiv-2306.09337-b31b1b.svg)](https://arxiv.org/abs/2306.09337) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/muelea/buddi)
- **REMIPS**, "REMIPS: Physically Consistent 3D Reconstruction of Multiple Interacting People under Weak Supervision". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://www.semanticscholar.org/paper/e7bfd811094ffd8c39f4a5fc6104efb8b6bcabc4)
- **TUCH**, "On Self-Contact and Human Pose". [![arXiv](https://img.shields.io/badge/arXiv-2104.03176-b31b1b.svg)](https://arxiv.org/abs/2104.03176) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://tuch.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/muelea/tuch)
- **Self-Contact (3DCB)**, "Learning Complex 3D Human Self-Contact". [![arXiv](https://img.shields.io/badge/arXiv-2012.10366-b31b1b.svg)](https://arxiv.org/abs/2012.10366)

### 4. Human-Object Contact and Interaction:
- **HARI4D**, "HARI4D: Hand-Articulation Aware 4D Reconstruction of Human-Object Interaction". [![arXiv](https://img.shields.io/badge/arXiv-2611.32932-b31b1b.svg)](https://arxiv.org/abs/2611.32932) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/xiexh20/HARI4D)
- **RHINO**, "RHINO: Reconstructing Human Interactions with Novel Objects from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2605.17014-b31b1b.svg)](https://arxiv.org/abs/2605.17014) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://lxxue.github.io/RHINO) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/lxxue/RHINO)
- **Scalable HOI Motion**, "Efficient and Scalable Monocular Human-Object Interaction Motion Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2512.00960-b31b1b.svg)](https://arxiv.org/abs/2512.00960) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/wenboran2002/open4dhoi_code)
- **ScoreHOI**, "ScoreHOI: Physically Plausible Reconstruction of Human-Object Interaction via Score-Guided Diffusion". [![arXiv](https://img.shields.io/badge/arXiv-2509.07920-b31b1b.svg)](https://arxiv.org/abs/2509.07920) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/RammusLeo/ScoreHOI)
- **PICO**, "PICO: Reconstructing 3D People In Contact with Objects". [![arXiv](https://img.shields.io/badge/arXiv-2504.17695-b31b1b.svg)](https://arxiv.org/abs/2504.17695) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://pico.is.tue.mpg.de)
- **Open-Vocabulary HOI**, "Reconstructing In-the-Wild Open-Vocabulary Human-Object Interactions". [![arXiv](https://img.shields.io/badge/arXiv-2503.15898-b31b1b.svg)](https://arxiv.org/abs/2503.15898) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://wenboran2002.github.io/3dhoi) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/wenboran2002/open-3dhoi)
- **InterTrack**, "InterTrack: Tracking Human Object Interaction Without Object Templates". [![arXiv](https://img.shields.io/badge/arXiv-2408.13953-b31b1b.svg)](https://arxiv.org/abs/2408.13953)
- **CONTHO**, "Joint Reconstruction of 3D Human and Object via Contact-Based Refinement Transformer". [![arXiv](https://img.shields.io/badge/arXiv-2404.04819-b31b1b.svg)](https://arxiv.org/abs/2404.04819) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/dqj5182/CONTHO_RELEASE)
- **VisTracker**, "Visibility Aware Human-Object Interaction Tracking from Single RGB Camera". [![arXiv](https://img.shields.io/badge/arXiv-2303.16479-b31b1b.svg)](https://arxiv.org/abs/2303.16479) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/xiexh20/VisTracker)
- **HOT**, "Detecting Human-Object Contact in Images". [![arXiv](https://img.shields.io/badge/arXiv-2303.03373-b31b1b.svg)](https://arxiv.org/abs/2303.03373) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yixchen/HOT)
- **Interaction Replica**, "Interaction Replica: Tracking Human–Object Interaction and Scene Changes From Human Motion". [![arXiv](https://img.shields.io/badge/arXiv-2205.02830-b31b1b.svg)](https://arxiv.org/abs/2205.02830)
- **CHORE**, "CHORE: Contact, Human and Object REconstruction from a single RGB image". [![arXiv](https://img.shields.io/badge/arXiv-2204.02445-b31b1b.svg)](https://arxiv.org/abs/2204.02445) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/xiexh20/CHORE)

---

## Physics-Based Human Reconstruction

### 1. Physics-Based Trajectory Optimization:
- **Physics Moving Camera**, "Physics-Based Human Pose Estimation from a Single Moving RGB Camera". [![arXiv](https://img.shields.io/badge/arXiv-2507.17406-b31b1b.svg)](https://arxiv.org/abs/2507.17406)
- **Combat Sports Physics**, "Multi-person Physics-based Pose Estimation for Combat Sports". [![arXiv](https://img.shields.io/badge/arXiv-2504.08175-b31b1b.svg)](https://arxiv.org/abs/2504.08175)
- **OSDCap**, "Optimal-state Dynamics Estimation for Physics-based Human Motion Capture from Videos". [![arXiv](https://img.shields.io/badge/arXiv-2410.07795-b31b1b.svg)](https://arxiv.org/abs/2410.07795) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/cuongle1206/OSDCap)
- **Physical Consistency Loss**, "Efficient Human Motion Reconstruction from Monocular Videos with Physical Consistency Loss". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1145/3610548.3618169)
- **Physics TrajOpt**, "Trajectory Optimization for Physics-Based Reconstruction of 3d Human Pose from Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-2205.12292-b31b1b.svg)](https://arxiv.org/abs/2205.12292)
- **DiffPhy**, "Differentiable Dynamics for Articulated 3d Human Motion Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2205.12256-b31b1b.svg)](https://arxiv.org/abs/2205.12256)
- **Physics-based MoEst**, "Physics-based Human Motion Estimation and Synthesis from Videos". [![arXiv](https://img.shields.io/badge/arXiv-2109.09913-b31b1b.svg)](https://arxiv.org/abs/2109.09913) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://nv-tlabs.github.io/publication/iccv_2021_physics)
- **Gravity-Aware HOR**, "Gravity-Aware Monocular 3D Human-Object Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2108.08844-b31b1b.svg)](https://arxiv.org/abs/2108.08844)
- [⭐️] **PhysCap**, "PhysCap: Physically Plausible Monocular 3D Motion Capture in Real Time". [![arXiv](https://img.shields.io/badge/arXiv-2008.08880-b31b1b.svg)](https://arxiv.org/abs/2008.08880) [![Website](https://img.shields.io/badge/Website-Link-blue)](http://gvv.mpi-inf.mpg.de/projects/PhysCap) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/soshishimada/PhysCap_demo_release)
- [⭐️] **Contact & Human Dynamics**, "Contact and Human Dynamics from Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-2007.11678-b31b1b.svg)](https://arxiv.org/abs/2007.11678) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://geometry.stanford.edu/projects/human-dynamics-eccv-2020) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/davrempe/contact-human-dynamics)
- **Physical Analysis MoCap**, "Joint 3D Human Motion Capture and Physical Analysis from Monocular Videos". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1109/CVPRW.2017.9)

### 2. Simulation in the Loop and Physics-Based Controllers:
- **MimicPhys**, "MimicPhys: Execution-Aware Video Motion Capture for Humanoids with a Differentiable World Model". [![arXiv](https://img.shields.io/badge/arXiv-2612.12622-b31b1b.svg)](https://arxiv.org/abs/2612.12622)
- **FlowHMR**, "FlowHMR: Physically Plausible Motion Capture from Video". [![arXiv](https://img.shields.io/badge/arXiv-2610.03691-b31b1b.svg)](https://arxiv.org/abs/2610.03691) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://flowhmr.github.io) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/flowhmr/flowhmr)
- **RePHO**, "Recovering Physically Plausible Human-Object Interactions from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2606.05359-b31b1b.svg)](https://arxiv.org/abs/2606.05359) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://dingbang777.github.io/RePHO) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/dingbang777/RePHO)
- **PhysHMR**, "PhysHMR: Learning Humanoid Control Policies from Vision for Physically Plausible Human Motion Reconstruction". [![arXiv](https://img.shields.io/badge/arXiv-2510.02566-b31b1b.svg)](https://arxiv.org/abs/2510.02566)
- **Physical Motion Restoration**, "A Plug-And-Play Physical Motion Restoration Approach for In-The-Wild High-Difficulty Motions". [![arXiv](https://img.shields.io/badge/arXiv-2412.17377-b31b1b.svg)](https://arxiv.org/abs/2412.17377) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://physicalmotionrestoration.github.io)
- **MultiPhys**, "MultiPhys: Multi-Person Physics-Aware 3D Motion Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2404.11987-b31b1b.svg)](https://arxiv.org/abs/2404.11987)
- [⭐️] **D&D**, "D&D: Learning Human Dynamics from Dynamic Camera". [![arXiv](https://img.shields.io/badge/arXiv-2209.08790-b31b1b.svg)](https://arxiv.org/abs/2209.08790) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Jeffsjtu/DnD)
- **PoseTriplet**, "PoseTriplet: Co-evolving 3D Human Pose Estimation, Imitation, and Hallucination under Self-supervision". [![arXiv](https://img.shields.io/badge/arXiv-2203.15625-b31b1b.svg)](https://arxiv.org/abs/2203.15625) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Garfield-kh/PoseTriplet)
- **Neural MoCon**, "Neural MoCon: Neural Motion Control for Physically Plausible Human Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2203.14065-b31b1b.svg)](https://arxiv.org/abs/2203.14065)
- **Dynamic-Camera Dynamics**, "Human dynamics from monocular video with dynamic camera movements". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1145/3478513.3480504)
- [⭐️] **SimPoE**, "SimPoE: Simulated Character Control for 3D Human Pose Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2104.00683-b31b1b.svg)](https://arxiv.org/abs/2104.00683)

### 3. Learned Physical Priors:
- [⭐️] **Neural PhysCap**, "Neural monocular 3D human motion capture with physical awareness". [![arXiv](https://img.shields.io/badge/arXiv-2105.01057-b31b1b.svg)](https://arxiv.org/abs/2105.01057) [![Website](https://img.shields.io/badge/Website-Link-blue)](http://gvv.mpi-inf.mpg.de/projects/PhysAware)
- **Image to Stability**, "From Image to Stability: Learning Dynamics from Human Pose". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1007/978-3-030-58592-1_32)
- **Weakly-Sup Dynamics**, "Weakly-supervised Learning of Human Dynamics". [![arXiv](https://img.shields.io/badge/arXiv-2007.08969-b31b1b.svg)](https://arxiv.org/abs/2007.08969)

---

## Force, Torque and Musculoskeletal Estimation

### 1. Contact Forces and Ground Reaction Forces:
- **ForceBody**, "ForceBody: Force-Paired Parametric Body Motion with Torque Uncertainty". [![arXiv](https://img.shields.io/badge/arXiv-2611.22769-b31b1b.svg)](https://arxiv.org/abs/2611.22769) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/DominoAI-Lab/ForceBody-NeurIPS-ED-2026)
- [⭐️] **PACT**, "PACT: End-to-End Learning of Human Pose, Contacts, and Forces from Video". [![arXiv](https://img.shields.io/badge/arXiv-2610.00451-b31b1b.svg)](https://arxiv.org/abs/2610.00451) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://rihat99.github.io/PACT) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/rihat99/PACT)
- **Gravity-guided Contact Dynamics**, "Gravity-guided Contact Dynamics Estimation from 3D Human Motions". [![arXiv](https://img.shields.io/badge/arXiv-2606.08133-b31b1b.svg)](https://arxiv.org/abs/2606.08133) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/cuongle1206/GraCE)
- **Forces for Motion Understanding**, "Beyond Motion Pattern: An Empirical Study of Physical Forces for Human Motion Understanding". [![arXiv](https://img.shields.io/badge/arXiv-2512.20451-b31b1b.svg)](https://arxiv.org/abs/2512.20451)
- **Physics-Informed GRF**, "Physics-Informed Ground Reaction Dynamics from Human Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2507.01340-b31b1b.svg)](https://arxiv.org/abs/2507.01340) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/cuongle1206/Phys-GRD)
- [⭐️] **PhysPT**, "PhysPT: Physics-aware Pretrained Transformer for Estimating Human Dynamics from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2404.04430-b31b1b.svg)](https://arxiv.org/abs/2404.04430)
- **GRF from 2D Pose**, "Estimating Ground Reaction Forces from Two-Dimensional Pose Data: A Biomechanics-Based Comparison of AlphaPose, BlazePose, and OpenPose". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.3390/s23010078)
- **UnderPressure**, "UnderPressure: Deep Learning for Foot Contact Detection, Ground Reaction Force Estimation and Footskate Cleanup". [![arXiv](https://img.shields.io/badge/arXiv-2208.04598-b31b1b.svg)](https://arxiv.org/abs/2208.04598) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/InterDigitalInc/UnderPressure)
- **Forces of HOI (IJCV)**, "Estimating 3D Motion and Forces of Human–Object Interactions from Internet Videos". [![arXiv](https://img.shields.io/badge/arXiv-2111.01591-b31b1b.svg)](https://arxiv.org/abs/2111.01591)
- **Athlete GRF (CNN)**, "Predicting Athlete Ground Reaction Forces and Moments From Spatio-Temporal Driven CNN Models". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1109/TBME.2018.2854632)
- [⭐️] **Motion & Forces of Person-Object**, "Estimating 3D Motion and Forces of Person-Object Interactions From Monocular Video". [![arXiv](https://img.shields.io/badge/arXiv-1904.02683-b31b1b.svg)](https://arxiv.org/abs/1904.02683) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://www.di.ens.fr/willow/research/motionforcesfromvideo) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zongmianli/Estimating-3D-Motion-Forces)
- **Human Utilities**, "Inferring Forces and Learning Human Utilities from Videos". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1109/CVPR.2016.415)

### 2. Joint Torques and Inverse Dynamics:
- **Noisy Poses & Inverse Dynamics**, "How Noisy Poses Break Inverse Dynamics: Analysis and Mitigation for Video-Based Joint Torque Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2605.24776-b31b1b.svg)](https://arxiv.org/abs/2605.24776)
- [⭐️] **OpenCap Monocular**, "OpenCap Monocular: 3D Human Kinematics and Musculoskeletal Dynamics from a Single Smartphone Video". [![arXiv](https://img.shields.io/badge/arXiv-2603.24733-b31b1b.svg)](https://arxiv.org/abs/2603.24733)
- **Joint Torque Benchmark**, "Towards Human Inverse Dynamics from Real Images: A Dataset and Benchmark for Joint Torque Estimation". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1101/2025.10.03.679772)
- **Portable Biomechanics Lab**, "Portable Biomechanics Laboratory: Clinically Accessible Movement Analysis from a Handheld Smartphone". [![arXiv](https://img.shields.io/badge/arXiv-2507.08268-b31b1b.svg)](https://arxiv.org/abs/2507.08268) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://IntelligentSensingAndRehabilitation.github.io/MonocularBiomechanics)
- [⭐️] **ImDy**, "ImDy: Human Inverse Dynamics from Imitated Observations". [![arXiv](https://img.shields.io/badge/arXiv-2410.17610-b31b1b.svg)](https://arxiv.org/abs/2410.17610) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://foruck.github.io/ImDy) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Foruck/ImDy)
- [⭐️] **OpenCap**, "OpenCap: Human movement dynamics from smartphone videos". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1371/journal.pcbi.1011462) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://www.opencap.ai) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/stanfordnmbl/opencap-core)
- **Learning Inverse Dynamics**, "Learning-Based Inverse Dynamics of Human Motion". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1109/ICCVW.2017.104)
- **Data-driven Inverse Dynamics**, "Data-driven inverse dynamics for human motion". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1145/2980179.2982440)

### 3. Musculoskeletal and Biomechanical Reconstruction:
- **Probabilistic Biomech Recon**, "Probabilistic Monocular Biomechanical Reconstruction via Guided Flow Matching". [![arXiv](https://img.shields.io/badge/arXiv-2611.33809-b31b1b.svg)](https://arxiv.org/abs/2611.33809)
- **Biomechanical 3D Body**, "Biomechanical 3D Body: Self-Supervised Distillation of Biomechanical Pose from a 3D Body Foundation Model". [![arXiv](https://img.shields.io/badge/arXiv-2608.29928-b31b1b.svg)](https://arxiv.org/abs/2608.29928)
- **BioHuman**, "BioHuman: Learning Biomechanical Human Representations from Video". [![arXiv](https://img.shields.io/badge/arXiv-2605.14772-b31b1b.svg)](https://arxiv.org/abs/2605.14772) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yujunhuo/BioHuman)
- **SKEL-CF**, "SKEL-CF: Coarse-to-Fine Biomechanical Skeleton and Surface Mesh Recovery". [![arXiv](https://img.shields.io/badge/arXiv-2511.20157-b31b1b.svg)](https://arxiv.org/abs/2511.20157) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://pokerman8.github.io/SKEL-CF) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Intellindust-AI-Lab/SKEL-CF)
- **MonoMSK**, "MonoMSK: Monocular 3D Musculoskeletal Dynamics Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2511.19326-b31b1b.svg)](https://arxiv.org/abs/2511.19326)
- [⭐️] **HSMR**, "Reconstructing Humans with a Biomechanically Accurate Skeleton". [![arXiv](https://img.shields.io/badge/arXiv-2503.21751-b31b1b.svg)](https://arxiv.org/abs/2503.21751) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://isshikihugh.github.io/HSMR) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/IsshikiHugh/HSMR)
- **Biomech Confidence Intervals**, "Biomechanical Reconstruction with Confidence Intervals from Multiview Markerless Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2502.06486-b31b1b.svg)](https://arxiv.org/abs/2502.06486)
- **BioPose**, "BioPose: Biomechanically-Accurate 3D Pose Estimation from Monocular Videos". [![arXiv](https://img.shields.io/badge/arXiv-2501.07800-b31b1b.svg)](https://arxiv.org/abs/2501.07800) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://m-usamasaleem.github.io/publication/BioPose/BioPose.html)
- **MANIKIN**, "MANIKIN: Biomechanically Accurate Neural Inverse Kinematics for Human Motion Estimation". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1007/978-3-031-72627-9_8)
- **Differentiable Biomechanics**, "Differentiable Biomechanics Unlocks Opportunities for Markerless Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2402.17192-b31b1b.svg)](https://arxiv.org/abs/2402.17192)
- **Biomechanical Video Kinematics**, "3D Kinematics Estimation from Video with a Biomechanical Model and Synthetic Training Data". [![arXiv](https://img.shields.io/badge/arXiv-2402.13172-b31b1b.svg)](https://arxiv.org/abs/2402.13172)
- [⭐️] **SKEL**, "From Skin to Skeleton: Towards Biomechanically Accurate 3D Digital Humans". [![arXiv](https://img.shields.io/badge/arXiv-2509.06607-b31b1b.svg)](https://arxiv.org/abs/2509.06607) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://skel.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/MarilynKeller/SKEL)
- **Muscles in Action**, "Muscles in Action". [![arXiv](https://img.shields.io/badge/arXiv-2212.02978-b31b1b.svg)](https://arxiv.org/abs/2212.02978) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://musclesinaction.cs.columbia.edu) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/mchiquier/musclesinaction)

---

## Datasets and Benchmarks for Human Dynamic Reconstruction

### 1. 4D Human Motion:
- **High Camera Dynamics**, "A Diagnostic Study of World-Space Human Recovery Under High Camera Dynamics". [![arXiv](https://img.shields.io/badge/arXiv-2610.19729-b31b1b.svg)](https://arxiv.org/abs/2610.19729) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://chien90190.github.io/worldhmr-fastcam-website) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/chien90190/worldhmr-fastcam)
- **Ego-Exo4D Meshes**, "Ego-Exo4D Human Meshes Dataset: 4D Human Motion Reconstruction for Ego-Exo Captures". [![arXiv](https://img.shields.io/badge/arXiv-2609.30187-b31b1b.svg)](https://arxiv.org/abs/2609.30187) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://abhiram824.github.io/egoexo4d_human_meshes) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/Abhiram824/egoexo4d_human_meshes)
- **XmoPipe**, "XmoPipe: A Pipeline for Large‐Scale In‐the‐Wild Human Motion Dataset Construction". [![arXiv](https://img.shields.io/badge/arXiv-2606.20731-b31b1b.svg)](https://arxiv.org/abs/2606.20731)
- **CalTennis**, "CalTennis: Large Multi-View Tennis Video Dataset and Benchmark of Monocular-to-3D Pose Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2606.20542-b31b1b.svg)](https://arxiv.org/abs/2606.20542)
- **Complex 4D MoCap**, "A Dataset and Evaluation for Complex 4D Markerless Human Motion Capture". [![arXiv](https://img.shields.io/badge/arXiv-2604.12765-b31b1b.svg)](https://arxiv.org/abs/2604.12765)
- **BEDLAM2.0**, "BEDLAM2.0: Synthetic Humans and Cameras in Motion". [![arXiv](https://img.shields.io/badge/arXiv-2511.14394-b31b1b.svg)](https://arxiv.org/abs/2511.14394) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://bedlam2.is.tue.mpg.de)
- **VOccl3D**, "VOccl3D: A Video Benchmark Dataset for 3D Human Pose and Shape Estimation Under Real Occlusions". [![arXiv](https://img.shields.io/badge/arXiv-2508.06757-b31b1b.svg)](https://arxiv.org/abs/2508.06757) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://yashgarg98.github.io/VOccl3D-dataset) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yashgarg98/VOccl3D-dataset)
- **AthletePose3D**, "AthletePose3D: A Benchmark Dataset for 3D Human Pose Estimation and Kinematic Validation in Athletic Movements". [![arXiv](https://img.shields.io/badge/arXiv-2503.07499-b31b1b.svg)](https://arxiv.org/abs/2503.07499) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/calvinyeungck/AthletePose3D)
- **WorldPose**, "WorldPose: A World Cup Dataset for Global 3D Human Pose Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2501.02771-b31b1b.svg)](https://arxiv.org/abs/2501.02771)
- [⭐️] **EMDB**, "EMDB: The Electromagnetic Database of Global 3D Human Pose and Shape in the Wild". [![arXiv](https://img.shields.io/badge/arXiv-2308.16894-b31b1b.svg)](https://arxiv.org/abs/2308.16894) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://eth-ait.github.io/emdb) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/eth-ait/emdb)
- [⭐️] **BEDLAM**, "BEDLAM: A Synthetic Dataset of Bodies Exhibiting Detailed Lifelike Animated Motion". [![arXiv](https://img.shields.io/badge/arXiv-2306.16940-b31b1b.svg)](https://arxiv.org/abs/2306.16940) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://bedlam.is.tuebingen.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/pixelite1201/BEDLAM)
- **SLOPER4D**, "SLOPER4D: A Scene-Aware Dataset for Global 4D Human Pose Estimation in Urban Environments". [![arXiv](https://img.shields.io/badge/arXiv-2303.09095-b31b1b.svg)](https://arxiv.org/abs/2303.09095) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/climbingdaily/SLOPER4D)
- **HuMMan**, "HuMMan: Multi-Modal 4D Human Dataset for Versatile Sensing and Modeling". [![arXiv](https://img.shields.io/badge/arXiv-2204.13686-b31b1b.svg)](https://arxiv.org/abs/2204.13686) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://caizhongang.github.io/projects/HuMMan)
- [⭐️] **AMASS**, "AMASS: Archive of Motion Capture As Surface Shapes". [![arXiv](https://img.shields.io/badge/arXiv-1904.03278-b31b1b.svg)](https://arxiv.org/abs/1904.03278) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://amass.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/nghorbani/amass)
- [⭐️] **3DPW**, "Recovering Accurate 3D Human Pose in the Wild Using IMUs and a Moving Camera". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1007/978-3-030-01249-6_37) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://virtualhumans.mpi-inf.mpg.de/3DPW)
- **MPI-INF-3DHP**, "Monocular 3D Human Pose Estimation in the Wild Using Improved CNN Supervision". [![arXiv](https://img.shields.io/badge/arXiv-1611.09813-b31b1b.svg)](https://arxiv.org/abs/1611.09813) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://vcai.mpi-inf.mpg.de/3dhp-dataset)
- [⭐️] **Human3.6M**, "Human3.6M: Large Scale Datasets and Predictive Methods for 3D Human Sensing in Natural Environments". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1109/TPAMI.2013.248) [![Website](https://img.shields.io/badge/Website-Link-blue)](http://vision.imar.ro/human3.6m/description.php)

### 2. Contact and Interaction:
- **HiPHI**, "HiPHI: A Large-Scale Benchmark for High-Precision Human Motion and Object-Interaction". [![arXiv](https://img.shields.io/badge/arXiv-2608.16222-b31b1b.svg)](https://arxiv.org/abs/2608.16222) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://noitom-robotics.github.io/hiphi) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/noitom-robotics/hiphi)
- **Hi4D**, "Hi4D: 4D Instance Segmentation of Close Human Interaction". [![arXiv](https://img.shields.io/badge/arXiv-2303.15380-b31b1b.svg)](https://arxiv.org/abs/2303.15380) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://yifeiyin04.github.io/Hi4D) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/yifeiyin04/Hi4D)
- **InterCap**, "InterCap: Joint Markerless 3D Tracking of Humans and Objects in Interaction from Multi-view RGB-D Images". [![arXiv](https://img.shields.io/badge/arXiv-2209.12354-b31b1b.svg)](https://arxiv.org/abs/2209.12354) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/YinghaoHuang91/InterCap)
- [⭐️] **BEHAVE**, "BEHAVE: Dataset and Method for Tracking Human Object Interactions". [![arXiv](https://img.shields.io/badge/arXiv-2204.06950-b31b1b.svg)](https://arxiv.org/abs/2204.06950) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/xiexh20/behave-dataset)

### 3. Force, Pressure and Biomechanics:
- **SynthGait-19K**, "SynthGait-19K: A Physically Grounded Synthetic Video Dataset for Gait Parameter Estimation". [![arXiv](https://img.shields.io/badge/arXiv-2609.08108-b31b1b.svg)](https://arxiv.org/abs/2609.08108) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://soroushmehraban.github.io/SynthGait-19k) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/TaatiTeam/SynthGait-19k)
- **CARE-PD**, "CARE-PD: A Multi-Site Anonymized Clinical Dataset for Parkinson's Disease Gait Assessment". [![arXiv](https://img.shields.io/badge/arXiv-2510.04312-b31b1b.svg)](https://arxiv.org/abs/2510.04312) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://neurips2025.care-pd.ca) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/TaatiTeam/CARE-PD)
- **MotionPRO**, "MotionPRO: Exploring the Role of Pressure in Human MoCap and Beyond". [![arXiv](https://img.shields.io/badge/arXiv-2504.05046-b31b1b.svg)](https://arxiv.org/abs/2504.05046) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://nju-cite-mocaphumanoid.github.io/MotionPRO) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/wjrzm/MotionPRO)
- [⭐️] **AddBiomechanics Dataset**, "AddBiomechanics Dataset: Capturing the Physics of Human Motion at Scale". [![arXiv](https://img.shields.io/badge/arXiv-2406.18537-b31b1b.svg)](https://arxiv.org/abs/2406.18537) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://addbiomechanics.org)
- **OpenCapBench**, "OpenCapBench: A Benchmark to Bridge Pose Estimation and Biomechanics". [![arXiv](https://img.shields.io/badge/arXiv-2406.09788-b31b1b.svg)](https://arxiv.org/abs/2406.09788) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/StanfordMIMI/OpenCapBench)
- **AddBiomechanics**, "AddBiomechanics: Automating model scaling, inverse kinematics, and inverse dynamics from human motion data through sequential optimization". [![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/10.1371/journal.pone.0295152) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/keenon/AddBiomechanics)
- [⭐️] **GroundLink**, "GroundLink: A Dataset Unifying Human Body Movement and Ground Reaction Dynamics". [![arXiv](https://img.shields.io/badge/arXiv-2310.03930-b31b1b.svg)](https://arxiv.org/abs/2310.03930) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://csr.bu.edu/groundlink) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/hanxingjian/GroundLink)

---

## Acknowledgements
This project follows the layout of:
- 🕶️ [Awesome-World-Models](https://github.com/knightnemo/Awesome-World-Models)

Citation data comes from the [Semantic Scholar Academic Graph API](https://www.semanticscholar.org/product/api); paper links come from [arXiv](https://arxiv.org/) and [Hugging Face Papers](https://huggingface.co/papers). The crawl scripts are in [`tools/`](tools/).

----
## Citation
If you find this repository useful, please consider citing this list:
```bash
@misc{awesomehumandynamicreconstruct,
    title = {Awesome-Human-Dynamic-Reconstruct},
    author = {{Awesome-Human-Dynamic-Reconstruct Contributors}},
    journal = {GitHub repository},
    url = {https://github.com/sujiiiiin/awesome-human-dynamic-reconstruct},
    year = {2026},
}
```
---
## All Thanks to Our Contributors
<a href="https://github.com/sujiiiiin/awesome-human-dynamic-reconstruct/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=sujiiiiin/awesome-human-dynamic-reconstruct" />
</a>

---
## Star History
[![Star History Chart](https://star-history.dera.page/svg?repos=sujiiiiin/awesome-human-dynamic-reconstruct&type=Date)](https://star-history.dera.page/#sujiiiiin/awesome-human-dynamic-reconstruct&Date)

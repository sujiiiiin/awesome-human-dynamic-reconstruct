#!/usr/bin/env python3
"""data/papers.json -> README.md (Awesome-World-Models layout)."""
import json, re
REPO = "sujiiiiin/awesome-human-dynamic-reconstruct"
R = json.load(open("data/papers.json"))
KEEP = {l.split("\t")[1] for l in open("tools/selection.tsv") if l.strip() and not l.startswith("#")}
R = [r for r in R if r["short"] in KEEP]

SECTIONS = [
    ("📖", "Surveys of Human Dynamic Reconstruction", [("survey", None)]),
    ("🧍", "4D Human Pose and Shape Reconstruction from Video", [
        ("cam", "Camera-Space Video Human Mesh Recovery and 3D Pose Lifting"),
        ("world", "World-Grounded Human Motion Recovery"),
        ("scene", "Joint Human, Scene and Camera 4D Reconstruction"),
        ("backbone", "Image-Based Foundation Models Behind Video Methods")]),
    ("🤝", "Contact-Aware Human Reconstruction", [
        ("foot", "Foot-Ground Contact and Motion Plausibility"),
        ("scenecontact", "Human-Scene Contact"),
        ("selfcontact", "Self-Contact and Human-Human Contact"),
        ("hoi", "Human-Object Contact and Interaction")]),
    ("⚛️", "Physics-Based Human Reconstruction", [
        ("physopt", "Physics-Based Trajectory Optimization"),
        ("physsim", "Simulation in the Loop and Physics-Based Controllers"),
        ("physlearn", "Learned Physical Priors")]),
    ("💪", "Force, Torque and Musculoskeletal Estimation", [
        ("force", "Contact Forces and Ground Reaction Forces"),
        ("torque", "Joint Torques and Inverse Dynamics"),
        ("muscle", "Musculoskeletal and Biomechanical Reconstruction")]),
    ("📊", "Datasets and Benchmarks for Human Dynamic Reconstruction", [
        ("data4d", "4D Human Motion"),
        ("datacontact", "Contact and Interaction"),
        ("dataforce", "Force, Pressure and Biomechanics")]),
]

def anchor(s):
    return "#" + re.sub(r"[^\w\- ]", "", s.lower()).strip().replace(" ", "-")

def entry(r):
    b = []
    if r.get("arxiv"):
        b.append(f"[![arXiv](https://img.shields.io/badge/arXiv-{r['arxiv']}-b31b1b.svg)](https://arxiv.org/abs/{r['arxiv']})")
    elif r.get("doi"):
        b.append(f"[![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](https://doi.org/{r['doi']})")
    elif r.get("url"):
        b.append(f"[![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)]({r['url']})")
    for w in r.get("web", []):
        b.append(f"[![Website](https://img.shields.io/badge/Website-Link-blue)]({w})")
    for c in r.get("code", []):
        b.append(f"[![Code](https://img.shields.io/badge/Code-GitHub-green)]({c})")
    star = "[⭐️] " if r.get("star") else ""
    return f"- {star}**{r['short']}**, \"{r['title']}\". " + " ".join(b)

def key(r):  # newest first
    a = r.get("arxiv") or ""
    return (-(r.get("year") or 0), "" if not a else "".join(chr(255 - ord(c)) for c in a))

out = []
w = out.append
w('<div align="center">\n')
w("# 🏃 Awesome Human Dynamic Reconstruction\n\n")
w(f"[![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/sindresorhus/awesome) "
  f"[![GitHub stars](https://img.shields.io/github/stars/{REPO}?style=social)](https://github.com/{REPO}/stargazers) "
  f"[![License](https://img.shields.io/badge/License-CC0_1.0-blue.svg)](LICENSE.txt) "
  f"[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)\n")
w("**📜 A Curated List of Amazing Works in Human Dynamic Reconstruction from Video: 4D pose and shape, contacts, forces, joint torques and muscles.** </br>")
w("*Collected by backward citation snowballing: starting from the newest works and following the older works they cite.*")
w('<p align="center">\n  <img src="assets/main.svg" alt="Awesome Human Dynamic Reconstruction" width="100%" style="border-radius: 15px; box-shadow: 0 4px 24px rgba(0,0,0,.1); margin: 5px 0;">\n</p>\n')
w("*Figure: from kinematics to dynamics, the axis this list is organized along (numbers are papers per part).*")
w("</div>\n\n---\n")
w("## 🚩 News & Updates\n_Major updates and announcements are shown below. Scroll for full timeline._\n")
w(f"🔥 **[2026-12] Repository Launch** — Awesome Human Dynamic Reconstruction is now live with {len(R)} papers, from video human mesh recovery to contact, force and muscle estimation. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to contribute.\n")
w("💡 **[Ongoing] Community Contributions Welcome** — Help us keep the list up to date! Submit papers via PR or open an issue.\n")
w("⭐ **[Ongoing] Support This Project** — If you find this useful, please [cite](#citation) this list and give us a star. Share with your research community!\n\n")
w("---\n## Overview\n")
w("  - 🎯 [Aim of the project](#aim-of-the-project)")
w("  - 📚 [Definition of Human Dynamic Reconstruction](#definition-of-human-dynamic-reconstruction)")
w("  - 🧭 [Tutorials & Starter Resources](#tutorials--starter-resources)")
for emo, title, _ in SECTIONS:
    w(f"  - {emo} [{title}]({anchor(title)})")
w("  - 🙏 [Acknowledgements](#acknowledgements)")
w("  - 📝 [Citation](#citation)\n\n---\n")
w("## Aim of the Project\n")
w("Reconstructing people from video has moved far beyond per-frame 3D pose. Recent methods recover **world-grounded 4D motion**, decide **when and where the body touches** the ground, objects or other people, and estimate the **forces, joint torques and muscle activity** that produce the motion. These outputs are scattered across computer vision, graphics, robotics and biomechanics, and are rarely compared side by side.\n")
w("This repository aims to:\n")
w("- 🔍 **Organize** video-based human reconstruction by *what* is reconstructed: kinematics, contacts, physics, forces and muscles")
w("- 🗺️ **Provide** a minimalist map from classic temporal mesh recovery to the newest end-to-end pose, contact and force models")
w("- 🤝 **Bridge** the vision, graphics, robotics and biomechanics communities working on human dynamics")
w("- 📚 **Serve** as a one-stop resource for related work, datasets and benchmarks")
w("- 🚀 **Track** the latest developments in this fast-moving field\n\n---\n")
w("## Definition of Human Dynamic Reconstruction\n")
w("**Scope (extension).** Every task that reconstructs humans from **video**. Image-based works are included only when video methods are built on them (backbones, contact detectors) or when they define a reconstruction target that video methods later adopt.\n")
w("**Content (intension).** What a method outputs, from kinematics to dynamics:\n")
w("- **4D pose and shape**: per-frame body pose and shape, in the camera frame or in a gravity-aligned world frame, together with the global trajectory and, often, the camera motion.")
w("- **Contacts**: which body parts touch the ground, the scene, objects or other people, and when.")
w("- **Physical plausibility**: motion that obeys physics (no foot skating, floating or penetration), enforced by optimization, simulation or learned priors.")
w("- **Forces and dynamics**: ground reaction forces, contact forces, joint torques, muscle forces and activations, and other physical quantities such as pressure or center of mass.\n")
w("The list is ordered along this axis. Inside each subsection, newer works come first.\n")
w("Moving from kinematics to dynamics in video is usually traced back to these works:")
by = {r["short"]: r for r in R}
for k in ["HMMR", "Motion & Forces of Person-Object", "Contact & Human Dynamics"]:
    w(entry(by[k]))
w("\n---\n## Tutorials & Starter Resources\n")
for line in [
    '- [⭐️] **SMPL**, "SMPL: A Skinned Multi-Person Linear Model". [![Website](https://img.shields.io/badge/Website-Link-blue)](https://smpl.is.tue.mpg.de)',
    '- [⭐️] **SMPL-X**, "Expressive Body Capture: 3D Hands, Face, and Body from a Single Image". [![arXiv](https://img.shields.io/badge/arXiv-1904.05866-b31b1b.svg)](https://arxiv.org/abs/1904.05866) [![Website](https://img.shields.io/badge/Website-Link-blue)](https://smpl-x.is.tue.mpg.de) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/vchoutas/smplx)',
    '- **MMHuman3D**, "OpenMMLab 3D Human Parametric Model Toolbox and Benchmark". [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/open-mmlab/mmhuman3d)',
    '- **EasyMocap**, "Make human motion capture easier: multi-view and monocular human motion capture toolbox". [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/zju3dv/EasyMocap)',
    '- [⭐️] **OpenSim**, "Open-source software for musculoskeletal modeling, inverse kinematics and inverse dynamics". [![Website](https://img.shields.io/badge/Website-Link-blue)](https://opensim.stanford.edu) [![Code](https://img.shields.io/badge/Code-GitHub-green)](https://github.com/opensim-org/opensim-core)',
    '- **MuJoCo**, "MuJoCo: A physics engine for model-based control, widely used for physics-based human motion". [![Website](https://img.shields.io/badge/Website-Link-blue)](https://mujoco.org)',
]: w(line)
w("\n---\n")

for emo, title, subs in SECTIONS:
    w(f"## {title}\n")
    for i, (sid, stitle) in enumerate(subs, 1):
        rs = sorted([r for r in R if r["section"] == sid], key=key)
        if stitle: w(f"### {i}. {stitle}:")
        for r in rs: w(entry(r))
        w("")
    w("---\n")

w("## Acknowledgements\nThis project follows the layout of:\n- 🕶️ [Awesome-World-Models](https://github.com/knightnemo/Awesome-World-Models)\n\nCitation data comes from the [Semantic Scholar Academic Graph API](https://www.semanticscholar.org/product/api); paper links come from [arXiv](https://arxiv.org/) and [Hugging Face Papers](https://huggingface.co/papers). The crawl scripts are in [`tools/`](tools/).\n\n----")
w("## Citation\nIf you find this repository useful, please consider citing this list:\n```bash")
w("@misc{awesomehumandynamicreconstruct,\n    title = {Awesome-Human-Dynamic-Reconstruct},\n    author = {{Awesome-Human-Dynamic-Reconstruct Contributors}},\n    journal = {GitHub repository},\n"
  f"    url = {{https://github.com/{REPO}}},\n    year = {{2026}},\n}}\n```\n---")
w(f"## All Thanks to Our Contributors\n<a href=\"https://github.com/{REPO}/graphs/contributors\">\n  <img src=\"https://contrib.rocks/image?repo={REPO}\" />\n</a>\n\n---")
w(f"## Star History\n[![Star History Chart](https://star-history.dera.page/svg?repos={REPO}&type=Date)](https://star-history.dera.page/#{REPO}&Date)")
def svg():
    parts = [("Video", "monocular / multi-view", None),
             ("4D Pose & Shape", "camera & world frame", "cam world scene backbone"),
             ("Contacts", "ground, scene, people, objects", "foot scenecontact selfcontact hoi"),
             ("Physics", "optimization, simulation", "physopt physsim physlearn"),
             ("Forces & Muscles", "GRF, torques, activations", "force torque muscle")]
    W, H, bw, gap = 1200, 300, 200, 45
    x0 = (W - (5 * bw + 4 * gap)) / 2
    fill = ["#eef2f7", "#dbe8f7", "#c6dcf3", "#b0cfee", "#99c1e9"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="{W/2}" y="48" text-anchor="middle" font-size="28" font-weight="700" fill="#1f2a37">Human Dynamic Reconstruction from Video</text>']
    for i, (t, sub, secs) in enumerate(parts):
        x = x0 + i * (bw + gap)
        o.append(f'<rect x="{x}" y="90" width="{bw}" height="110" rx="14" fill="{fill[i]}" stroke="#5b7fa6" stroke-width="1.5"/>')
        o.append(f'<text x="{x + bw/2}" y="135" text-anchor="middle" font-size="20" font-weight="700" fill="#1f2a37">{t.replace("&", "&amp;")}</text>')
        o.append(f'<text x="{x + bw/2}" y="162" text-anchor="middle" font-size="13" fill="#3d4a5c">{sub.replace("&", "&amp;")}</text>')
        if secs:
            n = sum(1 for r in R if r["section"] in secs.split())
            o.append(f'<text x="{x + bw/2}" y="188" text-anchor="middle" font-size="14" fill="#5b7fa6">{n} papers</text>')
        if i < 4:
            ax = x + bw + 6
            o.append(f'<path d="M{ax} 145 L{ax + gap - 14} 145" stroke="#5b7fa6" stroke-width="2.5"/><path d="M{ax + gap - 14} 138 L{ax + gap - 4} 145 L{ax + gap - 14} 152 Z" fill="#5b7fa6"/>')
    lx0, lx1 = x0 + bw + gap, x0 + 5 * bw + 4 * gap
    o.append(f'<path d="M{lx0} 240 L{lx1 - 12} 240" stroke="#9aa8b8" stroke-width="2"/><path d="M{lx1 - 12} 234 L{lx1} 240 L{lx1 - 12} 246 Z" fill="#9aa8b8"/>')
    o.append(f'<text x="{lx0}" y="268" font-size="15" fill="#5d6b7c">kinematics</text>')
    o.append(f'<text x="{lx1}" y="268" text-anchor="end" font-size="15" fill="#5d6b7c">dynamics</text>')
    n_data = sum(1 for r in R if r["section"].startswith("data"))
    o.append(f'<text x="{(lx0 + lx1) / 2}" y="268" text-anchor="middle" font-size="15" fill="#5d6b7c">+ {n_data} datasets and benchmarks</text>')
    o.append("</svg>")
    import os; os.makedirs("assets", exist_ok=True)
    open("assets/main.svg", "w").write("\n".join(o) + "\n")
svg()
open("README.md", "w").write("\n".join(out) + "\n")
print("README.md:", len(R), "papers")

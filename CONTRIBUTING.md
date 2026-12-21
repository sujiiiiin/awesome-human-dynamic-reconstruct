# Contributing

Thanks for helping keep **Awesome Human Dynamic Reconstruction** up to date!

## Scope

A paper belongs here when it **reconstructs humans from video** (see the *Definition* section of the README). Image-based works are welcome only when video methods build on them or adopt their reconstruction target (for example contact detectors or body-model backbones).

Place each paper by the richest physical quantity it outputs:

| It outputs ... | Section |
| --- | --- |
| 4D pose and shape only (camera or world frame) | 4D Human Pose and Shape Reconstruction from Video |
| contacts (foot-ground, scene, self, people, objects) | Contact-Aware Human Reconstruction |
| physically plausible motion via optimization, simulation or learned physics | Physics-Based Human Reconstruction |
| forces, joint torques, muscle activations | Force, Torque and Musculoskeletal Estimation |
| a dataset or benchmark | Datasets and Benchmarks |

## Entry format

One line per paper, newest first inside a subsection:

```markdown
- **ShortName**, "Full Paper Title". [![arXiv](https://img.shields.io/badge/arXiv-XXXX.XXXXX-b31b1b.svg)](https://arxiv.org/abs/XXXX.XXXXX) [![Website](https://img.shields.io/badge/Website-Link-blue)](PROJECT_URL) [![Code](https://img.shields.io/badge/Code-GitHub-green)](CODE_URL)
```

- Papers without arXiv use `[![Paper](https://img.shields.io/badge/Paper-Link-b31b1b.svg)](PAPER_URL)`.
- `[⭐️]` before the name marks landmark works.

## Regenerating the list

The README is generated from `data/papers.json`:

```bash
python3 tools/crawl_refs.py --seeds arXiv:2610.00451 ... --forward ... --depth 2   # backward citation crawl
python3 tools/resolve.py      # tools/selection.tsv -> data/papers.json
python3 tools/links.py        # arXiv ids, project pages, code (arXiv + Hugging Face Papers)
python3 tools/code_search.py  # remaining code links (project pages, GitHub search)
python3 tools/render.py       # data/papers.json -> README.md
```

To add a paper by hand, add a line to `tools/selection.tsv` (section, short name, `arXiv:ID` or a title regex, `*` for a star) and rerun the last four steps, or edit the README directly in a PR.

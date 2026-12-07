# Data and licenses

## Our code and text

All code in src/, scripts/, tests/, validate/ and website/ (excluding node_modules/) is ours, under the MIT license in LICENSE.

## Paper

Talukdar and Weiss (2025), Generalized, Dynamic Multi-Agent Torso Crowds, PACMCGIT 8(1), Article 4, https://doi.org/10.1145/3728303. Copyright 2025 ACM. The paper is not redistributed here; we quote equation numbers, Table 1 values and reported numbers only, and copy no figures.

## Data

No external dataset is used. Every row in results/ comes from our own simulation of two agents, seeded by the cohort in PROTOCOL.md. The real-world comparison data cited by the paper (Yamamoto et al. 2019) is not released, so it is not used.

## Authors' code

https://github.com/sagarbilas/Capsule_PBD at commit 245eb8de7b869954d88e5605a96ae7ff2e1aab2a has no license file. It was read privately to compare formulas. Nothing from it is copied into this release; the mechanism is reimplemented from the paper's equations.

## Dependencies

- Python: numpy 2.3.5 (BSD 3-Clause) and pytest 8.4.2 (MIT), pinned in environment/uv.lock.
- Site: Vite and TypeScript (MIT), dev dependencies in website/package.json, not bundled into the built pages.

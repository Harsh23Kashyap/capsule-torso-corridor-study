# Paper selection

Quick depth (speed first, 2026-12-02): two candidates shortlisted from the DigiPen faculty page's selected publications, the first that passes the feasibility gate is taken. The professor named or offered no paper.

## Candidate 1: Generalized, Dynamic Multi-Agent Torso Crowds

- Venue and year: Proceedings of the ACM on Computer Graphics and Interactive Techniques 8(1), Article 4, May 2025 (I3D 2025). DOI https://doi.org/10.1145/3728303
- Authors: Bilas Talukdar (first author, New Jersey Institute of Technology) and Tomer Weiss (New Jersey Institute of Technology). Verified on the author's version title block and on OpenAlex. Listed on the DigiPen faculty page.
- Access: author's version PDF, 15 pages, from the link on https://sagarbilas.github.io/portfolio-details_i3d2025.html (Google Drive file 1Aqhj_-NwR_-xikvlW_HzS_fDbsNCLW5n, sha256 483551487c7887d6adf54d1e96c53416c81381c31751db57f2dbae3581c33ce6). Copyright 2025 ACM, "Not for redistribution": quote numbers, never copy figures.
- Code: https://github.com/sagarbilas/Capsule_PBD at commit 245eb8de7b869954d88e5605a96ae7ff2e1aab2a (JavaScript and Three.js). No LICENSE file in the repository, so it stays in private/ for reading only and the mechanism is reimplemented from the paper's equations.
- Data: none needed for the simulation result. The real-world comparison data (Yamamoto et al. 2019) is not released with the paper, so that overlay is out of scope.
- Feasibility gate:
  - Authorship: pass (first author).
  - Access: pass (author's version).
  - Artifact: partial (code without a license; NumPy reimplementation from Section 3, Eq. 1 to 6, and Table 1 parameters).
  - Data: pass (simulated scenarios only).
  - Compute fit: pass. The reproduced result is the two-agent corridor sweep of Figure 12 bottom (80 samples of corridor width, travel time and rotation angle) plus the capsule versus disc pass or deadlock check of Figure 8 and Section 5.1. Two agents at timestep 0.03 s for about 15 s of simulated time is roughly 500 steps per sample; 80 samples is about 40,000 steps of a two-body update, seconds in NumPy on a CPU, and well under 15 minutes including the clean rerun.
  - Scale: the effect (rotation grows as corridor width falls; discs deadlock where capsules pass) needs two agents, so it shows at full paper scale.
  - Result: PASS.
- Substance scores: scientific value 20 of 30, centrality 22 of 25 (first-author full paper on his main topic), headroom 14 of 20 (the paper reports curves and an "up to 32%" travel time figure without per-scenario tables, so a measured sweep adds information), scale invariance 14 of 15, application and fit 8 of 10. Total 78 of 100.

## Candidate 2: Learning Crowd Motion Dynamics with Crowds

- Venue and year: Proceedings of the ACM on Computer Graphics and Interactive Techniques 7(1), Article 9, 2024 (I3D 2024). DOI https://doi.org/10.1145/3651302
- Authors: Bilas Talukdar (first author), Yunhao Zhang, Tomer Weiss, all New Jersey Institute of Technology (OpenAlex). Listed on the DigiPen faculty page.
- Access, code, data and gate: not assessed in depth because candidate 1 passed first (speed-first rule). From the author's GitHub listing only: a preferential Bayesian optimisation repository for selecting reinforcement learning hyperparameters for crowd simulation carries an MIT license. Reinforcement learning training of crowd policies is unlikely to fit the 15 minute per run budget on a CPU; recorded as a likely fail, not a measured one.
- Substance scores: not scored.

## Gate summary

| Candidate | Authorship | Access | Artifact | Data | Compute | Scale | Result |
|---|---|---|---|---|---|---|---|
| 1 Torso Crowds (2025) | pass | pass | partial, reimplement | pass | pass | pass | PASS |
| 2 Crowd Motion Dynamics (2024) | pass | not assessed | not assessed | not assessed | likely fail | not assessed | not assessed |

## Chosen paper

Chosen paper: Generalized, Dynamic Multi-Agent Torso Crowds (Talukdar and Weiss, 2025). It is the winner because it is his first-author full paper on his main research topic, its key result needs only two simulated agents, and the method is specified closely enough (Eq. 1 to 6, Table 1) to reimplement in NumPy and run in seconds on a CPU. The unlicensed author code is read only in private/ to check the reimplementation.

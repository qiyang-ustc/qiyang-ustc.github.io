---
title: Qi Yang
---

Postdoctoral researcher / University of Amsterdam

# Qi Yang

I build tensor-network methods that remove approximations long accepted in quantum many-body physics, and use the resulting precision to settle open physical questions. Transfer-matrix calculus keeps long-range interactions exact in infinite matrix product states; QR-accelerated iPEPS brings frustrated magnets and quantum spin liquids within reach of high-precision two-dimensional simulations.

**Research:** iMPS and iPEPS, long-range criticality, quantum spin liquids, and efficient tensor-network contractions.

[Google Scholar](https://t.ly/P9R_s)
[GitHub](https://github.com/qiyang-ustc)
[Email](mailto:q.yang2@uva.nl)
[ORCID](https://orcid.org/0000-0002-7325-3100) [CV](/cv/) [CV (PDF)](/files/Qi_Yang_CV.pdf)

## Recent

2026-12-16 · Talk

### [Transfer-matrix calculus at TNSAA 2026, RIKEN R-CCS, Kobe](/talks/)

Contributed talk at Tensor Network States: Algorithms and Applications.

2026-12-09 · Preprint

### [Long-range antiferromagnetic Ising chain: Ising criticality resolved for 1/4 ≤ σ ≤ 2](https://arxiv.org/abs/2612.14696)

With Hong-Hao Tu, Youjin Deng, and Philippe Corboz. arXiv:2612.14696.

2026-12-04 · Talk

### [Online seminar at the C. N. Yang Institute for Mathematics and Fundamental Physics](/talks/)

Resolving long-range antiferromagnetic Ising criticality via finite-size scaling in infinite systems.

2026-11 · Preprint

### [Transfer-matrix calculus for infinite matrix product states](https://arxiv.org/abs/2611.18427)

With Philippe Corboz. arXiv:2611.18427.

## Selected publications

[All publications](/research/publications/)

2026 · Preprint

### [Resolving the Criticality of the Long-Range Antiferromagnetic Ising Chain by Finite-Size Scaling with Infinite Boundary Conditions](https://arxiv.org/abs/2612.14696)

**Qi Yang**, Hong-Hao Tu, Youjin Deng, Philippe Corboz. *arXiv:2612.14696 (2026).*

Finite-size scaling with infinite boundary conditions, combined with transfer-matrix calculus, shows that the critical point is described by the Ising conformal field theory from σ = 2 down to σ = 1/4, with critical fields up to three orders of magnitude more precise than in previous studies.

[arXiv](https://arxiv.org/abs/2612.14696) [PDF](https://arxiv.org/pdf/2612.14696)

2026 · Preprint

### [Transfer-Matrix Calculus for Infinite Matrix Product States](https://arxiv.org/abs/2611.18427)

**Qi Yang**, Philippe Corboz. *arXiv:2611.18427 (2026).*

A framework for infinite-MPS ground states, excitations, and variances that treats long-range interactions directly through transfer matrices.

[arXiv](https://arxiv.org/abs/2611.18427) [PDF](https://arxiv.org/pdf/2611.18427)

2026 · Preprint

### [Transfer-matrix functions for algebraically decaying interactions in variational infinite matrix product states](https://arxiv.org/abs/2606.20522)

**Qi Yang**. *arXiv:2606.20522 (2026).*

Direct evaluation of algebraic interaction tails through iMPS transfer-matrix functions, without replacing the Hamiltonian by a finite sum of exponentials.

[arXiv](https://arxiv.org/abs/2606.20522) [PDF](https://arxiv.org/pdf/2606.20522)

2026 · PRL

### [Topological and Trivial Valence-Bond Orders in Higher-Spin Kitaev Models](https://doi.org/10.1103/7q31-xxsd)

Xing-Yu Zhang†, **Qi Yang**†, Philippe Corboz, Jutho Haegeman, Yuchi He. *Physical Review Letters 137, 176502 (2026).*

Cross-validated tensor-network calculations identify distinct plaquette, topological dimer, and nontopological dimer orders in higher-spin Kitaev models.

[DOI](https://doi.org/10.1103/7q31-xxsd) [arXiv](https://arxiv.org/abs/2511.07415) [PDF](https://arxiv.org/pdf/2511.07415)

2026 · PRB

### [Efficient iPEPS simulation on the honeycomb lattice via QR-based corner transfer matrix renormalization group](https://doi.org/10.1103/9gmp-byx8)

**Qi Yang**, Philippe Corboz. *Physical Review B 113, 085109 (2026).*

A QR-based CTMRG method tailored to the honeycomb lattice resolves the gapless Kitaev spin liquid and its algebraic dimer correlations.

[DOI](https://doi.org/10.1103/9gmp-byx8)

† Equal contribution.

## Research

iMPS

### Long-range systems

Transfer-matrix calculus writes a long-range interaction as a function of the iMPS transfer matrix, so that ground states, excitations, and energy variances are computed with the exact interaction directly in the thermodynamic limit; the standard MPO approach is a special case. Combined with finite-size scaling with infinite boundary conditions, it shows that the long-range antiferromagnetic Ising chain is described by the Ising conformal field theory from σ = 2 down to σ = 1/4.

iPEPS

### Two-dimensional quantum matter

QR-based CTMRG replaces costly decompositions in iPEPS contraction, with speedups of up to two orders of magnitude, and environment-based preconditioning stabilizes optimization. With these tools I study frustrated magnets and quantum spin liquids, including the coexistence of topological and valence-bond order in higher-spin Kitaev models.

## Open-source software

Personal projects and contributions to collaborative open-source software.

### [QRCTM](https://github.com/qiyang-ustc/QRCTM)

Reference implementation of QR-based CTMRG for efficient iPEPS contractions.

### [omeinsum](https://github.com/qiyang-ustc/omeinsum)

PyTorch tensor contractions with slicing, checkpointing, path optimization, and multi-GPU dispatch.

### [jaxctmrg](https://github.com/qiyang-ustc/jaxctmrg)

Pedagogical CTMRG implementation with automatic differentiation in JAX.

### [Gaussian-fPEPS](https://github.com/TensorBFS/Gaussian-fPEPS)

Tools for translating Gaussian fermionic PEPS into generic fPEPS.

### [varbench](https://github.com/varbench/varbench)

Collaborative benchmarks of variational methods for quantum many-body problems.

### [TeneT.jl](https://github.com/XingyuZhang2018/TeneT.jl)

Julia library for two-dimensional infinite tensor networks.

## Notes

[All notes](/blog/)

2026-06-30

### [C++ in Computational Physics in the Era of LLM Agentic Coding](/blog/llm-agentic-coding-cpp-computational-physics/)

Julia oracles, native C++ and CUDA kernels, and verification-driven optimization.

2024-11-22

### [LMSVD and Beyond](/blog/lmsvd/)

Low-rank approximations for nearby tensors in tensor-network calculations.

2024-11-16

### [Why I use MkDocs to build my blog](/blog/mkdocs/)

A short note on Markdown, mathematics, and documentation tooling.

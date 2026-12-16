---
title: Qi Yang
---

# How should we do tensor networks?

I’m **Qi Yang**, a postdoctoral researcher at the University of Amsterdam. I study strongly correlated quantum systems.

For me, the art is in the summation. I use transfer-matrix calculus to sum long-range interactions and QR decompositions to contract two-dimensional tensor networks.

[Email](mailto:q.yang2@uva.nl)
[Google Scholar](https://t.ly/P9R_s)
[GitHub](https://github.com/qiyang-ustc)
[ORCID](https://orcid.org/0000-0002-7325-3100)

## Recent work

16 Dec 2026

### [Transfer-Matrix Calculus at TNSAA 2026 in Kobe](/talks/#tnsaa-2026)

14 Dec 2026

### [Transfer-matrix calculus for the one-dimensional Schrödinger equation in the continuum](https://arxiv.org/abs/2612.22328)

9 Dec 2026

### [Resolving the criticality of the long-range antiferromagnetic Ising chain](https://arxiv.org/abs/2612.14696)

4 Dec 2026

### [Invited seminar at the C. N. Yang Institute for Mathematics and Fundamental Physics](/talks/#ising-2026)

13 Nov 2026

### [Transfer-matrix calculus for infinite matrix product states](https://arxiv.org/abs/2611.18427)

## Research

[All publications](/research/publications/)

### Long-range interactions

A spin can interact with every other spin in an infinite chain. I sum these interactions using a function of the transfer matrix, keeping the power law intact. For antiferromagnetic couplings that decay as 1/r^(1+σ), we found Ising criticality throughout the range we studied, from σ = 1/4 to σ = 2.

- [Criticality of the long-range Ising chain](https://arxiv.org/abs/2612.14696)

  arXiv:2612.14696 (2026)
- [Transfer-matrix calculus for iMPS](https://arxiv.org/abs/2611.18427)

  arXiv:2611.18427 (2026)
- [Transfer-matrix functions](https://arxiv.org/abs/2606.20522)

  arXiv:2606.20522 (2026)
- [transfer-matrix-imps](https://github.com/qiyang-ustc/transfer-matrix-imps)

  Source code

### Quantum particles in the continuum

The distance between any two particles on a line is the sum of the gaps between successive particles. We use those gaps as variables to represent a continuum wave function with an infinite matrix product state. A single Laplace transform of the transfer matrix gives us the energy, correlations and real-frequency spectra.

- [Continuum many-body Schrödinger equation](https://arxiv.org/abs/2612.22328)

  arXiv:2612.22328 (2026)

### Frustrated quantum magnets

QR decompositions speed up the contraction of two-dimensional tensor networks, while preconditioning improves their optimization. In higher-spin Kitaev models we found three distinct forms of bond order. For spin 3/2, dimer order coexists with topological order.

- [Higher-spin Kitaev models](https://doi.org/10.1103/7q31-xxsd)

  Physical Review Letters 137, 176502 (2026)
- [QR-based contraction](https://doi.org/10.1103/ptls-kr9z)

  Physical Review B 113, L201106 (2026)
- [Preconditioning](https://doi.org/10.1103/h396-yc28)

  Physical Review B 113, 125111 (2026)
- [Honeycomb iPEPS](https://doi.org/10.1103/9gmp-byx8)

  Physical Review B 113, 085109 (2026)
- [QRCTM](https://github.com/qiyang-ustc/QRCTM)

  Source code

## Software

Projects I maintain or contribute to.

[transfer-matrix-imps](https://github.com/qiyang-ustc/transfer-matrix-imps)

Julia implementation of transfer-matrix functions for long-range iMPS calculations.

[QRCTM](https://github.com/qiyang-ustc/QRCTM)

Reference implementation of QR-based CTMRG for efficient iPEPS contractions.

[omeinsum](https://github.com/qiyang-ustc/omeinsum)

PyTorch tensor contractions with checkpointing, slicing and multi-GPU execution.

[jaxctmrg](https://github.com/qiyang-ustc/jaxctmrg)

Pedagogical CTMRG implementation with automatic differentiation in JAX.

[Gaussian-fPEPS](https://github.com/TensorBFS/Gaussian-fPEPS)

Tools for translating Gaussian fermionic PEPS into generic fPEPS.

[varbench](https://github.com/varbench/varbench)

Collaborative benchmarks of variational methods for quantum many-body problems.

[TeneT.jl](https://github.com/XingyuZhang2018/TeneT.jl)

Julia library for two-dimensional infinite tensor networks.

## Notes

30 Jun 2026

### [C++ in Computational Physics in the Era of LLM Agentic Coding](/blog/llm-agentic-coding-cpp-computational-physics/)

How we checked optimized C++ and CUDA kernels against Julia reference implementations.

22 Nov 2024

### [LMSVD and Beyond](/blog/lmsvd/)

Reusing information from one matrix decomposition to accelerate the next.

16 Nov 2024

### [Why I use MkDocs to build my blog](/blog/mkdocs/)

Publishing technical writing with Markdown and typeset mathematics.

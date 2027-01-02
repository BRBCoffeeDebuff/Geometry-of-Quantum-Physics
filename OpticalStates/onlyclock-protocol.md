# 51T · What does exact optimality determine about the clock and its detector?

30 December 2026 UTC · [Source 57e9a5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/57e9a5b5f8ec23ff0e26fc39886377981e92d7fa) · [Plan](../RESEARCH_PLAN.md)

## Claim to try to break

At any finite positive mean, assume exact optimality for [51P](clockarc-proof.md). For one fixed apparatus and a pure orbit or purified mixed state, ask whether this fixes every occupied-order probability and the observed likelihood up to relabeling, including arbitrary record spaces. Test for residual nonuniform phase distributions with invisible Fourier differences, rotations depending on outcome, coarsening and hidden analytic phase. Determine carefully whether an implication concerns the occupied subspace, an actual device, or only its statistics. The near-optimal counterexample [51S](nearclock.md) must survive.

## Literature and missing step

* [Burchard and Hajaiej, Thm 2](https://arxiv.org/pdf/math/0506336#page=4) includes equality conditions for rearrangements. [Recent periodic variational work](https://arxiv.org/abs/2404.06462) studies symmetry and monotonicity of nonlocal minimizers. Seek a short argument for the strict part of this particular kernel. [51N](edgeclock-protocol.md) records outer factor minimality. Check strictness for vector amplitudes without assuming rank-one detection.
* [Carmeli et al., §3.2](https://doi.org/10.1088/1751-8113/42/14/145304) describe the canonical phase observable. [Heinosaari and Pellonpää, Thm 1](https://doi.org/10.1103/PhysRevA.80.040101) prove its purity. Neither fact alone forces this observable from a decision score. [51P](clockarc-protocol.md) and [Gérard and Kappeler, Appendix C](https://arxiv.org/abs/1905.01849) give adjacent spectral tools. An eigenvalue with a unique ground state does not itself settle the measurement problem.
* Look specifically for lost phases in the difference set of nonzero Fourier orders. A rectangular potential has jumps. Determine what its trace regularity implies, including a possible exceptional parity for two candidates. Screen restricted to the cited and indexed sources. No priority conclusion.

## Frozen checks

Use $m=2,3,7$, penalties 1 and 3.7637. Compute one-sided eigenfunctions with growing truncations. Check the asymptotic jump coefficient, reconstruction of the measured profile, the sparse-order obstruction in a nonoptimal example, and a nonconstant inner factor preserving all intensities. Compare alignment and shifts of the input coefficients. Check differences through order 50 as illustration only. For finite Fourier orthogonality target $10^{-8}$ absolute error. Analysis must treat all orders and continuous records.

## Queries

~~~text
1 Riesz inequality circle equality rigid strictly decreasing rearrangement cases sphere Burchard Hajaiej Baernstein Taylor equality common rotation spherical rearrangement
2 site:arxiv.org equality cases Riesz inequality rearrangement sphere S1 strictly monotone kernels supermodular Theorem Burchard Hajaiej
3 site:arxiv.org phase estimation optimal quantum clock rigidity unique measurement and probe state equals covariant self testing Fock amplitudes error cost optimization
4 site:arxiv.org optimal covariant measurement unique system of imprimitivity rank-one phase observable canonical equivalence post-processing phase measurement multiplicity equally spaced number basis
5 site:arxiv.org equality phase number probability concentrated canonical phase lower bound uncertainty optimal state unique shape canonical POVM phase arithmetic Bayes
6 site:arxiv.org Hardy space equality Carleson Dirichlet norm inner outer factoring zero difference equality Richter Sundberg strictly smaller
7 site:arxiv.org Hardy Toeplitz piecewise constant potential eigenfunction asymptotic Fourier coefficients jumps Benjamin-Ono Lax operator step periodic spectral gaps profile sparse spectrum
8 site:arxiv.org periodic Benjamin Ono inverse spectral solution step function rectangular well Toeplitz discontinuous symbol Fourier coefficient asymptotic Hardy projection 2026
9 site:arxiv.org Dirichlet space outer function inner strict monotonicity norm Carleson Dirichlet integral zeros inner factor formula D(fg) Richter Sundberg
10 site:arxiv.org covariance optimal approximate phase jointly measurable phase and number self-testing pure canonical phase measurement probe uniqueness Hardy circle 2026
11 site:arxiv.org Holevo phase estimation equality uniqueness optimal covariant measurement statistics rank one maximal phase non-degenerate number spectrum
~~~

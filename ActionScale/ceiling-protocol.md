# 33J · Before fixing the pulse and allowing phase error

28 December 2026 UTC · [Source 064ec54](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/064ec54f28c4a10e63afcea02551645142dbb369)

**Question.** On the full real unit action ball of 33I, what is the largest nonnegative causal assignment at a single deadline, bounded by the complete action, with absolute quarter-turn defect at most $\epsilon$ for every allowed input? Fix the target first. Can a finite list of physical comparisons rule out an overlarge assignment without a full fit?

## Prior methods

* [Gutev, p. 6, after Theorem 2.1](https://arxiv.org/pdf/2010.02955) recalls the Pasch–Hausdorff envelope, the largest Lipschitz minorant. It cites Hausdorff's 1919 p. 293 and credits Pasch. This is the relevant extremal construction once a distance has been specified. Standard [convex optimization, §§5.2.3 and 10.1](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) gives duality and equality-constrained quadratic minimization. [Finite-horizon conic duality, Theorem 14](https://arxiv.org/pdf/2401.01422) gives a related continuous-time Riccati approach. Use a direct argument for the discrete comparison constraints here.
* [33I](blind-protocol.md) records Yafaev's Eqs. (1.2)–(1.4), later unique continuation work and the broadband optics comparison. Recovering a past from a future by inverting a truncated transform is related. Here we can chain comparisons with a limited total action at **each** turn. Inverse recovery of the whole trace may be unnecessary.
* [Relativistic measurement inequality, Eq. (1)](https://arxiv.org/pdf/2509.11599) and [subsequent coherent-state study, Eq. (13)](https://arxiv.org/pdf/2601.10354) bound a local effect given vacuum response. [Detection times, Theorem 1 and Corollary 2](https://arxiv.org/pdf/2611.02135) use time covariance and vacuum separation. They do not posit this classical pointwise credit budget or absolute broadband phase error. These are preprint locations. Search used indexed results, cited work and selected text, with no complete citation index or claim of priority.

## Comparisons decided in advance

Use the unit-normalized log-time profiles of 33I as past coordinates, with **half** of the unit action in the past. Explore $k=0,.5,1$ and hold out $1.25,2,3$, at absolute errors .1, .05, .02 and .01. Use $k=.5$, $\epsilon=.05$ as the primary design. Include the ideal zero-error limit, a ceiling from a single comparison, the direct running credit, and a near-invariant two-projection rule. Quantum coherent probabilities do not automatically obey the credit requirements. State any additional hypotheses.

Seek a sharp envelope for this deadline. Check against an independent direct small-dimensional optimization, at least one exactly soluble direction and increasing spectral resolutions. Separate quadrature, optimization and model uncertainty. Target $10^{-5}$ absolute agreement in the independent check and a primal to dual gap below $10^{-5}$ in reported optima, preserving failures. Stop extending a path when the per-step charge alone precludes improvement. Show the numerical path costs, including infeasible unconstrained controls. No sampling. For an instrument emulate a finite chain of programmed paired histories. Preassign .002 absolute normalized error per report including prefix and turn preparation, with independently measured total actions. Check whether crediting the full past can survive the pair allowances, terminal budget and error propagation. Each additional trial is a comparison on a different preparation, never an intervention on earlier light.

## Search ledger

~~~text
n7201  approximate phase invariant causal photodetection number observable Hilbert transform finite energy Reeh Schlieder quantitative estimates local detection coherent state bounded energy
n7202  quantitative stability almost invariant functions two projections subspaces principal angles sphere bounded alternating projections optimal control Halmos
n7203  optimal recovery Hilbert space energy bound truncated Hilbert transform ellipsoid minimizing residual Carleman operator spectral continuation inverse problem
n7204  approximate data consistency maximum Lipschitz function edge constraints graph envelope obstacles metric McShane extension
n7205  two orthogonal projections controllability finite horizon unit ball principal angles maximal correlation alternating conditional expectation common information approximate
n7206  Hamilton Jacobi Bellman graph largest subsolution obstacle shortest path McShane extension metric Lipschitz envelope
n7207  approximate global phase invariance bounded energy quantitative Reeh Schlieder bounds causality photodetection unidimensional time domain quantum optics
n7208  "Hilbert transform" energy minimization causal phase invariance data bounded energy past future analytic signal subspaces nearly phase independent readout
n7209  site:arxiv.org McShane greatest Lipschitz minorant arbitrary function inf convolution Pasch Hausdorff envelope greatest below theorem
n7210  site:arxiv.org "near" "angle" "Halmos" two projections  canonical decomposition principal angles two subspaces cosine sine operator Halmos
n7211  site:arxiv.org least squares norm constraint trust region optimality Lagrange multiplier necessary sufficient theorem Tikhonov regularization
n7212  site:arxiv.org causal "local" "detection times" Reeh Schlieder dark counts vacuum states upper bound quantitative detector relativistic local quantum measurement inequality 2026
n7213  site:arxiv.org control systems bounded state constrained linear reachability geometry subspaces alternating projection two operators steering norm constrained
n7214  finite horizon linear quadratic control quadratic constraints Lagrange multipliers Riccati recursion energy budget constrained inequality finite-dimensional duality optimal state constraints
n7215  Pasch Hausdorff envelope greatest Lipschitz minorant Gutev McShane infimal convolution citations
n7216  Carleman diagonalization Mellin two projections relative commutant finite Hilbert transform spectral tanh strip theorem
n7217  "Realistic prospects for testing a relativistic local quantum measurement inequality" DOI 2026 Falcone "Detection times"
n7218  convex quadratic constraints minimum norm terminal cost discrete time deterministic finite horizon LQ Riccati duality multipliers constrained linear quadratic control
n7219  quantitative Reeh Schlieder inequality local measurement dark count bound vacuum coherent state relativistic measurement Falcone Papageorgiou
~~~

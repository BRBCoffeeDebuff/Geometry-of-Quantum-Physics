# 61T · Can a nearly constant mean hide widely separated payments?

31 December 2026 UTC · [Source 4837e5c4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4837e5c4419a8b80f9d60057aa0dd466ef1c5d8c) · [Plan](../RESEARCH_PLAN.md)

## Target and screen

Keep the closed isometry and at most two accepted physical states of [61S](smallest.md), including the residual system, but drop exact constancy of both the success rate and the conditional mean. Can a uniform lower bound on the success probability and an upper bound on the range of the conditional mean constrain the gap between two distinct payments? Think of a rank-one direction for each payment. Optimize over mixed ready preparations common to both. The smallest question is for four incident modes. No energy gap is supplied. The readout is projective and commutes with acceptance.

* [61Q](mixed-ready.md) bounds each projected row of the interaction. [61S](smallest.md) gives the exact common-mean threshold. [Choi, Kribs and Życzkowski, Rep. Math. Phys. 58 (2006), Theorem 1](https://arxiv.org/pdf/quant-ph/0511101#page=2), [DOI](https://doi.org/10.1016/S0034-4877%2806%2980041-8), describe scalar compressions of a Hermitian operator. [Argentati et al., SIAM J. Matrix Anal. Appl. 30 (2008), Theorem 2.1](https://arxiv.org/pdf/math/0610498#page=4), [DOI](https://doi.org/10.1137/070684628), recall Lidskii's majorization theorem. Treat matrix rearrangement, Rayleigh quotients and concave spectral comparisons as established.
* [Cheng et al., PRA 105, 022411 (2022), Eqs. 18–19 and 26–27](https://arxiv.org/pdf/2109.03472#page=4), [DOI](https://doi.org/10.1103/PhysRevA.105.022411), relate strength and reversibility of qubit measurements. [Earlier reversal screen](after-click-protocol.md). Our quantities are total accepted weight supported by a mixed preparation and the spread of a normalized binary effect. [Kotowski and Kotowski, Theorem 5.1](https://arxiv.org/pdf/2606.08784#page=19), preprint, limit channel simulation success under an ancillary dimension constraint. Here the output dimension of one event is bounded and ready rank is free.
* Searched variance, compressed observables, measurement precision, majorization and realizability across fields. Followed selected references and recent work only. The target is a sharp finite-error inequality for an output energy difference with unknown incoming apparatus mixture. No priority claim.

## Predeclared comparison

Compare separate one-row bounds to a joint constraint using the common ready weights. Test a family spanning the allowed range by direct construction. Compare conditional extrema from an independent generalized eigenvalue solver, unconstrained amplitude tests and the projected density matrices. Test 2 and 4 modes, hold out 6 and 8, try 3 and 5 without assuming sharpness. Check a nonuniform success effect, repeated energies, zero eigenvalues and a third accepting direction. Tolerance $10^{-8}$. Keep all failed controls.

One possible experiment reconstructs acceptance and signed energy deviation effects on four modes from 16 preparations. Use energies measured in units of $\Delta$, assumed within $[0,4]$, nominal joint acceptance $3/16$, nominal conditional mean 2. Allow combined frequency error 0.002 in acceptance and 0.004 in the signed score (energy minus two, divided by two on success, zero otherwise). Use 4 million independent trials per setting, systematic limits 0.0005 and 0.001 respectively. Test exclusion of two sharp payments separated by at least $1\Delta$ within the specified model. Compare against the third-direction control and report the sampling cost. A direct histogram is preferred when individual energy resolution is available.

## Search log

~~~text
variance detection quantum two-valued POVM scalar first moment uniform bound all states fluctuations generalized eigenvalue numerical range compressed observable spread
site:arxiv.org quantum measurements energy conservation variance bound unsharp two point observable compression nearly scalar quantum error correcting codes numerical range width
site:arxiv.org robust bound dimension quantum effect mixed ancillary preparation trace norm Kraus operators rank POVM conditional probabilities tomography measurement certification
site:arxiv.org maximum variance bounded random variable mean interval Bhatia Davis Popoviciu operator inequality quantum variance
site:arxiv.org positive semidefinite power Jensen majorization trace square root chord lower bound spectral interval convex function Mond Pecaric Edmundson Madansky
site:arxiv.org measurement reversal two outcome eigenvalues sum smallest singular values quantum measurement trace square root Cheong Lee
site:arxiv.org quantum measurement tomography detector average acceptance fidelity tr sqrt effect eigenvalues arbitrary dimensions rank disturbance 2026
site:arxiv.org conditions for bipartite pure states orthogonal compatible prescribed reduced states quantum marginals Uhlmann unitaries 2025
site:arxiv.org measurement of quantum observable uncertainty operator norm bound residual error bars Busch Werner apparatus POVM 2025 2026
site:arxiv.org Lidskii eigenvalue sum decreasing majorization trace of concave square root f(A+B) positive matrices unitary orbit
site:arxiv.org matrix rearrangement trace inequalities Hermitian von Neumann Fan Theobald eigenvalues oppositely sorted products density operators
site:arxiv.org min over density matrix trace inverse A trace square root conditional entropy 1/2 fidelity variational expression
site:arxiv.org orthogonal purifications fixed Schmidt coefficients two matrices marginals minimum average subspace mixed apparatus distinguishability rank one measurement ancillary dimension
site:arxiv.org binary measurement information disturbance tradeoff reversibility qubit strength complementarity square root 1-s^2 Cheng Hall measurement quality biased
site:arxiv.org positive effect minimal dimension measurement mixed ancilla projection spectrum rank prescribed conditional probability postselection equal output fidelity tradeoff 2026
site:arxiv.org POVM distance diameter eigenvalues weak extraction measurement backaction measurement energy cost purity tradeoff joint channels 2025 2026
~~~

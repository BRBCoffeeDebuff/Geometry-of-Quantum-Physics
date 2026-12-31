# 62U · Can one infer the gap from local readings even during trapping?

31 December 2026 UTC · [Source 98319665](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9831966565eb3945f52eb35b641d52dadc8a1087) · [Plan](../RESEARCH_PLAN.md)

## Prior result and comparison

Keep the bit in [62S](offset.md) but allow completely unknown time-dependent motion of the rest, including a trapped wave. Take a real flip with a Hermitian coefficient and a fixed bare gap. Use a transverse initial preparation and measure only local spin quadratures on fresh replicas. Look for a fixed finite window with uniform conditioning when the coupling has a known norm bound. Remove the calibrated interaction axis and test a false gap. Keep the preparation failure for an ordinary ready bit.

* **The integral method is prior work.** [Bounded-error simulation via Hamiltonian and Lindbladian learning, Appendix A, Eqs. A2–A5](https://arxiv.org/pdf/2511.23392#page=15) writes the integrated adjoint equation as linear constraints, following Olsacher et al., Quantum Sci. Technol. 10, 015065 (2025), reference 29. [Bairey et al., Eqs. 2 and 9](https://arxiv.org/pdf/1807.04564#page=2) discuss mean commutators. The Pauli identities are elementary. [Subspace speed limit, Theorem 3.6 and Eq. 3.16](https://arxiv.org/pdf/2111.05677) covers the angle estimate. The contact application, conditioning, its tight example and false positives are the remaining tasks. Text locations use open preprints. No priority claim.
* Compare the free Ramsey calculation and the occupation check of [62T](after.md). Determine if the coupling itself drops out of a local equation and whether one can infer the **absolute** energy or only a frequency. Avoid treating an identifiability result as a new measurement postulate.

## Registered checks

Use $\hbar=1$, gaps 0.25 and 1.25, bounded flip coefficient of norm at most 1 and interval length $2/3$. Measure the change in $X$ and the uniform-time mean of $Y$, starting with the positive $Y$ state. Compare combined steps 0.5 and 1.5, extra reflections and random Hermitian backgrounds. Independently integrate with a time-dependent solver and refine quadrature separately. Check identities to $10^{-8}$, use seed 621235. Include a misaligned flip and a complete-turn singular example. Hold out the trapped high-gap case.

For two gaps with strong trapping, use three groups per gap and 50,000 binary signed observations per group. Allow 0.004 absolute bias on each signed mean and 0.020 sampling radius. Propagate the interval on the denominator before rejecting either specified gap. Include contact-axis error in the budget.

## Search log

~~~text
site:arxiv.org Hamiltonian learning Ehrenfest integral finite time constraints time-averaged observables energy conservation Heisenberg equation local measurements quench
site:arxiv.org Hamiltonian reconstruction open quantum systems time integrated Heisenberg equation randomized times local observable learning coefficients linear systems
site:arxiv.org spin boson model exact relation time derivative transverse magnetization sigma z population sigma y equation motion tunneling bath commutes
site:arxiv.org spin-boson model Bloch dynamics exact identity "sigma_y" "sigma_z" equation of motion overdamped spin bath
site:arxiv.org integral Hamiltonian learning partially accessible observables time integrated Hamiltonian identification weak formulation dynamic 2026
site:arxiv.org "spin-boson" "exact relation" expectation value spin y derivative z Orth Le Hur
site:arxiv.org spin boson "exact" "Heisenberg equation" time derivative spin component sigma y sigma z Bloch vector Le Hur Orth
site:arxiv.org Hamiltonian learning "integrated" Lindblad learning Heisenberg "time-averaged" constraints integral Magnus Lindblad Liouvillian Zoller
site:arxiv.org Hamiltonian learning Ehrenfest "integral" constraint Hamiltonian quench dissipative learning integrated Ehrenfest theorem algorithm randomized time sampling
site:arxiv.org subspace quantum speed limit transition probability Fleming projection sine arcsin Hamiltonian off diagonal norm bound arbitrary time dependent leakage
site:arxiv.org geometric quantum speed limits transition probability between subspaces constant maximal coupling time dependent angle bound
~~~

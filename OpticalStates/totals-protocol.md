# 41N · Can three count settings replace six separate flags?

29 December 2026 UTC · [Source 9729c6f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9729c6f5ec2ff06c5e599d62eede14fdfe5f1224) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Keep [41M's register and null](six-proof.md). Form the usual orbital pseudospin on each pair. Count total upper and lower populations after a common mixing in each pair, along three axes. Can first and second count moments alone exclude free preparations including classical mixtures with unobserved spectators? Can a high value constrain the local wave fraction?

* [Tóth et al., PRL 99, 250405, Eq. (2c)](https://arxiv.org/pdf/quant-ph/0702219#page=2) is the closest inequality. For $r$ separable qubits it gives $\langle J_x^2+J_y^2\rangle-r/2\le(r-1)\operatorname{Var}J_z$. This settles the case of one independently prepared fermion per pair. [Saideh et al., PRA 94, 032312, Eqs. (6) and (8c)](https://arxiv.org/pdf/1606.08801#page=3) handle fluctuating local occupations with modified moments, a correction and local separability assumptions.
* [Ideal gases, Eqs. (6)–(9)](https://arxiv.org/pdf/2401.15357#page=3), [published version](https://doi.org/10.1088/1361-6455/ad2861), discuss exchange-induced particle entanglement even in a free Fermi gas. See also [closed shells, Eq. (1) and discussion](https://arxiv.org/pdf/2505.09411#page=2). The null here allows particles delocalized across pairs. An empty pair or a double has spin zero. Assuming one spin on each site or conditioning on the occupation changes the test.
* [Kraus et al., Lemmas V.1 and V.2](https://arxiv.org/pdf/0810.4772#page=10) compare quartic observables on free states and number-conserving states. [Spectroscopy witness, Wick reduction on p. 9 and Eq. (27)](https://arxiv.org/pdf/2408.04876#page=9) and [exciton condensation, Eqs. (3)–(4)](https://arxiv.org/pdf/1807.09191#page=3) treat related four-point correlations and disconnected contributions. A connected moment of a classical mixture can be nonzero. A bound on each determinant must survive mixing.
* [Dicke witnesses, Eq. (29) and Appendix C](https://arxiv.org/pdf/0903.3910#page=10), and [Scalable experimental bounds, pp. 2–3 and references to Somma et al.](https://arxiv.org/pdf/2210.03048#page=2) establish three-setting approaches for fidelity of fixed qubit registers. The issue left here is the spectrum on **all** local Fock sectors.
* Screened the named inequalities, their later variants, Slater pairing, particle-hole coherence, ideal gases, fermionic spectroscopy, spin extraction and Dicke verification. Public papers, manuscripts and excerpts accessed. No priority inference. Treat the spin inequality and spectral-gap method as prior work.

## Fixed comparison

1. For $r$ lower and $r$ upper orbitals let $n$ be their total occupation, $a$ the upper count and $J_z=a-n/2$. Test whether $\langle J_x^2+J_y^2-n/2\rangle$ is bounded by $(r-1)\operatorname{Var}a$ on the full free class. Check the coefficient for sharpness and relate to the standard spin form. Use a fixed center at $a=1$ for a linear score and retain all trials. Check whether the target uniquely maximizes it and find any fidelity bound for $r=3$.
2. Compare direct Fock space measurements, Wick calculations and the angular momentum spectrum. Use independent random complex orbitals, spectators, $r=2,3,4$ with $r=4$ held out, errors below $10^{-9}$, record seeds. Include the target, incoherent promotions, equal partial rotations, unequal particle counts, missing trials, loss of an axis and removal of the fluctuation term. Refine sampling separately. A valid free counterexample above tolerance defeats the bound.
3. Primary design for three pairs. Randomize axes with probabilities proportional to outcome ranges. Use a midpoint threshold between the free ceiling and the prediction for a 95% target plus 5% reference mixture. Allow .05 absolute bias on the full score in each hypothesis and one-sided risk .01 conditional on calibration. Other tests are exploratory. Compare simplicity and sample cost to [41M](six-check.md). Classical independent choices of one promotion and ordinary quantum dynamics are the comparators. No change to fundamental physics is assumed.

## Queries

~~~text
1 W state witness collective spin second moments criterion W state two body correlators bound arbitrary n-qubit permutation invariant entanglement Dicke spin squeezing Tóth
2 fermionic pairing correlations fermion Slater witnesses two body observable expectation number conserving Slater determinant electron hole entanglement current noise fermionic linear optics
3 entanglement of indistinguishable electrons W state witness spin squeezing inequalities fluctuating number fermionic states Slater determinant orbital entanglement two point charge correlations
4 electron-hole coherence Slater determinant witness fermionic optical Hong Ou Mandel second order correlations electronic tomography pair operator number variance exciton condensate witness fermions
5 fermion particle hole entanglement witness second order correlation Slater determinant quantum Fisher information bound fermionic separable states covariance collective spin squeezing
6 bipartite qutrit entanglement witness using covariance two particle observables noisy indistinguishable fermion pairing witness reduced entropy Krammer superconductors
7 Toth spin squeezing inequalities optimal separable spin inequalities (N-1) variance Jz Jx Jy collective angular momentum Dicke states
8 generalized spin squeezing inequalities fluctuating local particle number spin 0 empty double occupation sites fermionic lattice Slater determinant
9 two-body particle-hole reduced density matrix eigenvalue Slater determinant exciton condensate Garrod Rosina Mazziotti fermionic witness separability upper bound
10 angular momentum sum rule excitonic coherence Slater determinant spin squeezing variance fluctuating number indistinguishable particles Tóth
11 spin squeezing criterion for fermions 'Slater' spin squeezing entanglement witnesses indistinguishable fermions Slater determinants separable states variance spin operator
12 fidelity lower bound W Dicke state collective spin measurements second moments angular momentum symmetric eigenvalue spin number fluctuations witness
13 collective spin entanglement witnesses orbital fermion separability free fermions Toth optimal spin squeezing criterion for noninteracting spin 1/2 fermions Wick
14 fermionic entanglement witness collective spin Slater determinants Fermi gas quantum dots squeezing magnetization two moments free fermion Jz variance
15 fermionic linear optics Slater determinant second moments collective spin squeezing inequality Toth entanglement free fermion metrology identical particles 2026
16 Optimal spin squeezing inequalities detect bound entanglement in spin models Phys Rev Lett Toth generalized inequalities fluctuating number Saideh 2016
17 spin entanglement noninteracting fermion exchange correlations squeezing violations indistinguishable particles fluctuating number number operator for separable states collective spin
18 fidelity W state witness spin squared z angle second moments Hamiltonian ground state Somma Knill Dicke spin inequality fidelity 3 measurements
~~~

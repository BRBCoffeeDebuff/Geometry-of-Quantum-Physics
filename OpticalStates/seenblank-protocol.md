# 56D · Can we price a phase response using only the ports we see?

31 December 2026 UTC · [Source 434cdfa](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/434cdfa375d151905dbb6340b22768b84f76a967) · [Plan](../RESEARCH_PLAN.md)

## Narrow question

Drop completeness in [56C](blankphase.md). Compare **absolute** squared lengths of two calibrated mean field responses at every observed group of modes. What minimum mean photon number must the same groups show with the signal blocked? Permit unknown additional outputs, arbitrary pump and attenuation. Try two levels of assumption.

1. A linear Gaussian channel with coherent probes and a stable reference, measuring changes of the field amplitudes.
2. A general deterministic quantum channel with the input restricted to vacuum and one photon. Measure mean output quadrature differences for opposite signs of the vacuum plus one photon and repeat with a quarter turn of the single-photon term. Does this finite experiment constrain the same blank without a linear response hypothesis?

## Prior work

* [Caruso et al. (2008), Eq. (15) and Theorem 3](https://arxiv.org/pdf/0804.0511) ([NJP](https://doi.org/10.1088/1367-2630/10/8/083030)) give complete positivity and minimal noise conditions for Gaussian channels. [Their 2011 paper](https://doi.org/10.1103/PhysRevA.84.022306) minimizes environment size. [Vuglar and Petersen, Theorem 3](https://arxiv.org/pdf/1304.6815#page=3) bound additional quantum noise inputs for dynamical realization. Matrix positivity, skew block decomposition and Gaussian realization are prior tools. Here minimize the photons in the **observed** modes over unknown phases as well as noise.
* [Kouznetsov, Ortega and Rohrlich, theorem pp. 2–3](https://arxiv.org/pdf/cond-mat/9407011#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.52.1665)) exploit transitions between displaced number states to bound nonlinear phase-invariant amplifier noise using gain derivatives. [Namiki, Theorem 1](https://arxiv.org/pdf/1502.05031#page=3) ([PRA](https://doi.org/10.1103/PhysRevA.92.032326)) bounds quadrature deviations for coherent-state ensembles even for stochastic operations. [Caves et al., §II](https://arxiv.org/pdf/1208.5174) ([PRA](https://doi.org/10.1103/PhysRevA.86.063802)) discuss linear phase-preserving amplifier noise. None of these cited statements directly uses four finite superpositions and two lists of output magnitudes with unequal phase response. Check whether the elementary transition-vector argument suffices. This is a specialization of quantum noise geometry, with no claim of priority. Public texts only.

## Predeclared tests

Preserve a fixed input-independent channel for every run. Retain missed events. Compare against the covariance prediction of the conventional Gaussian channel and an explicit quantum isometry with non-Gaussian outputs. A stationary classical zero-input linear map produces zero on blank. It does not supply vacuum/one-photon states. Test pure loss, amplification, an exchange partially obscured by a lost mode, two or more observed ports, and a broken use of normalized shares. Compare a direct quadrature simulation, singular values and a separate construction of feasible noise. Check finite basis effects on moments and test deterministic identities to $10^{-8}$. Include precision requirements and a decision rule for a single visible contrast.

## Queries

~~~text
1 Gaussian channel minimum added noise trace fixed gain matrix skew commutator canonical dilation vacuum Holevo Caruso multimode channels minimal noise
2 site:arxiv.org symplectic dilation multimode bosonic Gaussian channels minimal noise matrix pure environment skew symmetric Caruso Holevo minimal solution
3 site:arxiv.org linear quantum systems minimum additional quantum noise inputs physical realizability skew matrix trace Vuglar Petersen quadrature signal transfer
4 site:arxiv.org optimal noise multimode linear amplifier given gain matrix Caves phase sensitive general commutator added noise
5 site:arxiv.org bosonic channel nonclassical passive channels classical gain phase-sensitive minimal vacuum photons trace minimization full rank conjugate
6 site:arxiv.org Gaussian completely positive covariance trace lower bound absolute value norm antisymmetric matrix added noise passive Gaussian channels fixed transfer matrix
7 phase sensitive amplification quantum optics minimum total output vacuum photons phase conjugating output accessible modes coherent probe complete positivity noise unknown loss amplifier bound
8 site:arxiv.org stimulated photon counting spontaneous emission lower bound classical gain coherent probe phase dependence Gaussian channel emission tomography
9 site:arxiv.org one mode to many output modes Gaussian channels quantum limited minimum noise skew symmetric matrix trace amplifier channel noise Minkowski
10 site:arxiv.org minimum trace covariance canonical commutation relations matrix norm quantum uncertainty relation |commutator| trace norm skew-symmetric Robertson sum variances
11 site:arxiv.org measurement error sum trace norm imaginary part Holevo Cramer Rao commutator sum variance real covariance matrix minimum
12 site:arxiv.org noise added Gaussian channel multimode fixed gain squeezing quantum limited minimum photons transmission amplifier 2026
13 site:arxiv.org constrained passive Gaussian channels minimum noise realizing a channel environmental modes multiport optical gain stimulated emission Gaussian amplifier noiseless phase conjugation
14 site:arxiv.org arbitrary non-Gaussian amplifier minimum added noise bound differential linear response coherent states Glauber Grangier Kouznetsov nonideal gain derivative
15 site:arxiv.org "noise" "gain" nonlinear quantum amplifier coherent state derivatives noise minimum amplifier analytic gain phase sensitive non Gaussian Caves
16 site:arxiv.org uncertainty relations coherent state probes output mean Jacobian quadrature quantum channel gain added noise bound phase sensitive arbitrary channel amplifier Namiki
17 site:arxiv.org quantum interference stimulated emission tomography derivatives coherent states quantum process output field reconstruction vacuum photon number gain noise lower bound arbitrary quantum channels
18 site:arxiv.org quantum linear response noise quadrature susceptibility Fisher gain pure input output commutator inequality amplifier force imprecision multiple outputs signal
19 site:arxiv.org amplifier added noise bounds multimode phase conjugation arbitrary nonlinear derivative coherent states amplifier noise optimal local quantum channel
20 site:arxiv.org source replacement single rail qubit coherent superpositions vacuum single photon prepare measure quadrature moments expectation value matrix positivity quantum channel benchmarking Hauesler Rigas Lütkenhaus
21 site:arxiv.org quantum channel certification expectation value matrix qubit mode quadrature coherent states benchmarking quantum optical devices Rigas
22 site:arxiv.org Holevo matrix inequality pure state estimation Schur quantum Fisher information imaginary commutator trace norm Matsumoto multiparameter estimation Hermitian matrix lower bound
23 site:arxiv.org simultaneous measurement gains multiport quadrature noise commutation arbitrary channels phase conjugating Gaussian derivative coherent Suzuki quantum metrology
~~~

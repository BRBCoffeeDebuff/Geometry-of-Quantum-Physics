# 42M · Can the minimum generate the assumed vacuum?

29 December 2026 UTC · [Source de94433](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/de944338b12fb3585b70795733d0428d72f937a3) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[33G](../ActionScale/boundary-proof.md) minimized a squared gradient in the time half-plane. [36H](clock-proof.md) selected the exponential of that minimum for a binary match from an independent mixer law. [42J–L](polarity.md) assumed a free quantum current. Seek the smallest transparent route between these results. Separate a real noise law, a positive-energy continuation and an operational detector.

* [Lodhia, Sheffield, Sun and Watson, Probab. Surveys 13 (2016), Theorem 7.1](https://arxiv.org/pdf/1407.5598#page=38) trace a fractional Gaussian field to a hyperplane. In two dimensions the massless field gives the one-dimensional logarithmic field modulo constants, up to normalization. Differentiation produces the current covariance. The [extension theorem of Caffarelli and Silvestre](https://arxiv.org/abs/math/0608640) and [33G sources](../ActionScale/boundary-protocol.md) concern the deterministic quadratic form. [Berestycki, Powell and Ray, Theorem 1.4](https://arxiv.org/pdf/2005.02349#page=4) characterize bulk fields under further hypotheses including a domain Markov property. This is stronger physical structure than knowing a boundary distance.
* [Schoenberg 1938, Theorem 2, as stated on p. 1 here](https://arxiv.org/pdf/math/0504603#page=1) and [Freedman's theorem discussed on p. 1 here](https://arxiv.org/pdf/1903.02058#page=1) already classify radial characteristic functions in all dimensions by Gaussian scale mixtures. A fixed scale under mixing at large separation is a direct consequence. Give a proof avoiding a mixture theorem. Radial means dependence on only the squared norm for **every** test.
* [Neeb and Ólafsson, Theorem 4.11](https://arxiv.org/pdf/1206.2039#page=27) covers positive kernels and Fourier–Laplace representation. [Reflection positive stochastic processes, §5.1 and pp. 32–34](https://arxiv.org/pdf/1510.07445#page=32) cover Gaussian and Fock constructions. These belong to established Osterwalder–Schrader reconstruction theory. [Unitary vertex algebras and Wightman conformal field theories, Theorem 3.12](https://arxiv.org/pdf/2203.10795#page=24) works with a positive-energy representation and field hypotheses. [Garbarz and Palau, Eqs. (28)–(30)](https://arxiv.org/pdf/2209.00035#page=9) are the destination for the free current conventions.
* Searched these open papers and indexed references, including earlier characterization results and subsequent work on conformal fields, reflection, mixtures and restrictions. No systematic coverage of monographs. Treat the general machinery as prior work. The purpose here is to audit which physical inputs can be combined or removed in this particular proposal.

## Frozen comparison

1. Take a real random distribution on time tests. Hypothesize that its characteristic function depends on the same minimum as the pulse and that distant records cluster. Derive or break the Gaussian law. Remove clustering and repeat. Is the use of the whole metric justified by covariance alone?
2. Reflect the tests about time zero, first as an ordinary scalar, then with the derivative sign. Check positivity including higher products and the spectrum of time translations. Identify exactly how an imaginary-time calculation would yield ordinary real-time current noise, a commutator, positive energy and a phase orientation. Benchmark against a classical process with identical symmetric noise. Track factors of two and the dimensionful action. No claims about clicks without a meter law.
3. Use smooth probes away from the origin or piecewise polynomial ones in the same norm. Check the reflected Gram matrix by direct time integration, a separate spectral representation and refinement. Seek absolute error below $10^{-6}$ at the finest resolution including an unequal-width held-out probe. Check clustering, the wrong reflection sign and an equal-covariance Gaussian mixture with equally likely variances 1/2 and 3/2. Seed 4210. Flag sampling errors beyond four standard errors. Use one fixed test for comparing blank distributions, with bias allowance .005 and one-sided error .01. Treat the rest as diagnostics.

## Queries

~~~text
1 Gaussian free field boundary Neumann half plane conformal field theory boundary current chiral boson restriction derivative logarithmic field Dirichlet to Neumann
1 half laplacian fractional Gaussian field Neumann half space trace covariance action free field boundary
2 site:arxiv.org boundary Gaussian free field trace Neumann Dirichlet to Neumann free boundary GFF logarithm covariance half-plane action
2 site:arxiv.org fractional Gaussian fields survey trace hyperplane index 1/2 Hurst
3 reflection positivity massless gaussian field one dimensional logarithm fractional gaussian field half laplacian Osterwalder SchradER current derivative boundary free field chiral reconstruction
3 site:arxiv.org reflection positivity conformally invariant kernels complementary series ax+b half line Laplace transform reflection positivity chiral current
4 site:arxiv.org Osterwalder Schrader reconstruction chiral conformal field theory free U(1) current vertex operator algebra Heisenberg derivative Gaussian Fock space
4 site:arxiv.org Gaussian reflection positivity Fock reconstruction Euclidean field exponential vectors Neeb Olafsson Klein
5 site:arxiv.org characterization of Gaussian free field domain Markov property Berestycki Powell Ray conformal invariance boundary free Neumann Gaussian field characterization independence
5 site:arxiv.org gaussian field independence conformal characterization free boundary gff characterization axioms scale mixtures
6 site:arxiv.org wave functional vacuum local Dirichlet to Neumann half space massless scalar ground state gluing factor of two Euclidean quantum theory
6 site:arxiv.org Euclidean quantum field theory probability reconstruction harmonic extension real time chirality phase space Hilbert transform
7 site:arxiv.org Schoenberg theorem Gaussian scale mixture rotatable sequence Freedman radial positive definite Hilbert space Maxwell theorem isotropic random fields
7 site:arxiv.org rotational invariance Gaussian measures random tempered distribution Fourier transform gaussian mixtures Schwartz Hilbert Schoenberg
8 site:arxiv.org reflection positivity fractional Brownian motion derivative white noise Hurst Ornstein Uhlenbeck reflection negative kernel helices H=0
8 site:arxiv.org reflection positivity generalized Gaussian fields derivative half-line reflection positive Hankel quantization exp kernel
9 site:arxiv.org free boson current Fock space reconstruction from euclidean correlation functions Wightman axioms chiral CFT rotation Heisenberg net
9 site:arxiv.org boundary conformal field theory gaussian derivative Neumann GFF boundary Wilson current covariance Dirichlet 1/(x-y)^2
10 site:arxiv.org Gaussian free field law uniqueness ergodicity euclidean invariance isotropic Hilbert gaussian Schoenberg cluster Euclidean random fields field strength mixtures free fields
10 site:arxiv.org vacuum clustering mixtures Schwinger functionals stochastic positivity convex envelope nontrivial mixtures Gaussian random field Osterwalder Schrader cluster
11 site:arxiv.org multidimensional current conformal invariance characterization abelian currents correlation functions Gaussian chiral dimension one Wightman positivity Huygens Borchers Buchholz Fredenhagen
11 site:arxiv.org currents d=1 conformal dimension 1 n point Gaussian chiral U(1) current any chiral CFT Lie algebra weight one uniqueness
12 site:arxiv.org chiral Moebius invariant field reconstruction from correlation functions reflection positivity Wightman vertex algebra unitary Carpi Tener
12 site:arxiv.org chiral conformal fields Wightman reconstruction correlation functions euclidean theory vertex algebra Raymond Tener
13 site:arxiv.org Schoenberg theorem radial positive definite functions hilbert space Laplace transform schoenberg euclidean every dimension theorem
13 site:arxiv.org rotatable sequence Freedman theorem probability real Schoenberg radial Gaussian mixtures theorem
14 site:arxiv.org gaussian reflection positive space exponentials Fock quantization reflection positivity automorphism time reversal current sign vector fields
14 site:arxiv.org vector fields time derivative reflection positivity tensor signs Wick rotation derivative of scalar field Gaussian Euclidean reconstruction
15 site:arxiv.org scale mixture Gaussian random field Osterwalder Schrader convex combinations Schwinger functionals cluster property Gielerak
15 site:arxiv.org 2025 2026 positive reflection Gaussian action half-laplacian boundary fractional Gaussian fields GFF characterization holography half plane
~~~
## Additional normalization check before computation

For a unidirectional voltage divided by the square root of impedance, compare [Clerk et al., Rev. Mod. Phys. 82 (2010), Eqs. (D7), (D11)](https://arxiv.org/pdf/0810.4729#page=67) and [the pulse paper, Eqs. (34)–(37)](https://arxiv.org/pdf/2307.14756#page=5). Both use conventional canonical quantization. These provide independent checks on the two-sided symmetric voltage spectrum and coherent photon number respectively. Fix the threshold statistic for the comparison above to the mean cosine of twice the measured single balanced quadrature in units of blank standard deviation. Standardize from independent samples and use all triggers. Use the midpoint of the model means.

~~~text
16 site:arxiv.org quantum transmission line voltage spectral density zero point noise travelling right moving power normalization hbar frequency over 4 Yurke Devoret field operator
16 site:arxiv.org input output theory right moving line power wave normalization vacuum voltage hbar omega 4 impedance quantum noise incoming voltage
17 site:arxiv.org quantum thermal noise transmission lines anticommutator spectral density voltage hbar omega resistance 1/4 power flux zero point fluctuations quadratures microwave line
17 site:arxiv.org chiral current normalization voltage coherent state energy photons voltage pulse vacuum spectra directed transmission line quantum fluctuations
~~~

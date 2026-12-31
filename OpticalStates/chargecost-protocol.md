# 40Y · Can the shortest charged drive force a single transfer?

29 December 2026 UTC · [Source 79696e7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/79696e7790b6993032b5632c0eebdca5d61acb37) · [Plan](../RESEARCH_PLAN.md)

## Screen and selection

[40X](chargeplane.md) excludes continuously rotating the two neutral currents by a full lattice symmetry. Switch to charged weight-one states in the same enhanced $A_2$ model. Ask if **minimizing the time derivative cost** of a periodic local $SU(3)$ drive at a specified mean loss from a single source forces one transfer, with continuously adjustable port probabilities. Separate this from minimizing a harmonic filling and from minimizing fluctuations directly. Derive a tolerance for failures to reach the minimum. Test whether a calibrated repeated drive must behave as a bosonic mode.

* [Bondesan and Quella, Eqs. (50)–(52) and root currents just below](https://arxiv.org/pdf/1405.2971#page=14) and [the conformal embedding at Eq. (66)](https://arxiv.org/pdf/cond-mat/0008372#page=27) give standard level-one current constructions. See also [Halperin (221), §III](https://arxiv.org/pdf/1611.07968#page=7). The filled fermion ladder and charge unit are assumptions. [32O](../Receivers/leviton.md) already relates disk area and excitation count to a scalar edge phase. [33A](../ActionScale/edge.md) excludes deriving a dimensional action unit from the winding alone.
* Atiyah and Pressley, *Convexity and loop groups*, and [Harada, Holm, Jeffrey and Mare, introduction, Fig. 1 and reference 2](https://arxiv.org/pdf/math/0503684#page=2) place loop energy and torus momenta in a convex image with lattice vertices. Treat the lower envelope of mean charge and energy as prior geometry. Check the equality states and individual records directly. The convex image by itself is a statement about means.
* [Avron et al., Eq. (4) and discussion of optimal pumps](https://arxiv.org/pdf/math-ph/0105011#page=2) already obtain integral noiseless pumping at channelwise optimal dissipation. [Makhlin and Mirlin, Eqs. (15)–(19)](https://arxiv.org/pdf/cond-mat/0105414#page=3) give the harmonic surface for pump noise, with a transformed scattering observable as boundary. Compare [entangler and single-electron source, Eq. (6)](https://arxiv.org/pdf/0812.4433#page=2) and [later counting control in a two-state model](https://arxiv.org/pdf/2503.14614#page=3). The proposed test fixes only one source mean, allows fluctuating output labels and asks about a finite periodic ladder, the total energy and an error bound for the full desired subspace. No new general theory of pumps is claimed.
* [Composite pair normalization, Eqs. (1)–(4)](https://arxiv.org/pdf/1208.5985#page=2), [interference of composite bosons](https://arxiv.org/abs/1209.3610), and [Kronecker's finite Hankel rank theorem, Theorem 2.1](https://arxiv.org/pdf/1701.05805#page=5) already cover Schmidt-mode exclusion and rank. Use a single-frequency repeat as a control. Defer any broader energy versus purity optimization to a separate comparison.
* Screened public manuscript versions, abstracts and some follow-up and background references. Several searches were empty or led to different problems. Incomplete coverage. No priority claim.

## Design before derivation or simulation

1. Three equal chiral complex fermion ladders with half-odd-integer levels in units $\hbar\Omega$ and a filled zero-temperature sea. Only the zero-total-charge space. One periodic $SU(3)$ matrix multiplies the three amplitudes locally around the circle, with positive Fourier indices raising energy. Measure excess occupations relative to the filled edge. Use the rotation-invariant integral of half the squared matrix speed. Test that this equals mean excitation energy. Fix mean charge received by the first two ladders together to one and target a real 70/30 spinor, holding out complex phases and 50/50. Cost and source constraint refer to the same cycle. No stationary physical mechanism for selecting this optimum is assumed.
2. Seek a robust unconditional bound on failure to be in the two states with one particle in either receiver's first empty level and one hole in the source's highest filled level. Compare ordinary free fermions, a neutral bosonic input and a classical prescribed field. Test a noninteger mean, neutral extra motion, an empty sea, two successive uses without resetting, and a changed number of available source directions. Check whether the cost actually explains an individual quantum or merely moves it into another assumption.
3. Control with equal mean transfer, equal total mean energy and comparable harmonic extension cost. Compare one phase turn with a nonuniform clock to two uniform turns at partial coupling. Use mean energy two, test the unconditional probability of **two or more** positive receiver particles. Choose independent preparations, one primary contrast, midpoint with .02 combined absolute bias, one-sided Hoeffding size and miss below .01. Include all injected periods, misses and recovery. State what can be measured and what calibration is missing.
4. Independently propagate occupied orbitals by Fourier multiplication. Vary ladder depth and time resolution. Use an explicit small exterior product or a distinct correlation calculation, compare both energies, port signs, probabilities and conservation to $10^{-9}$ on resolved cases. Check the sharpness of any error constant independently on the lattice. Keep any failures, including finite-depth artifacts. No sampling argument for the theorem.

## Queries

~~~text
1 lattice VOA A2 affine su3 level one principal subspace quasiparticle basis simple root alpha1 alpha2 exclusion minimal energy character Geogiev vertex currents annihilation Fourier modes
1 site:arxiv.org SU(3) level 1 principal subspace two colors root vectors monomial exclusion relation vertex operators Georgiev Feigin-Stoyanovsky
2 site:arxiv.org Feigin Stoyanovsky subspace vertex operator A2 level k principal picture two colors relations difference conditions A2 Primc
2 site:arxiv.org SU(3) 1 CFT pair Halperin 221 boson spin doublet charge spin singlet state exclusion wavefunction k
3 site:arxiv.org compact boson edge chiral SU(3) 1 WZW conformal embedding SU(2) U(1) doublet bosons currents charge 221 vertex operators beam splitter
4 site:arxiv.org SU(3) Holstein Primakoff finite bosons coherent states contracted multiphoton spins quantum optics phase space collective excitation symmetric atomic ensemble bosonic memory
5 site:arxiv.org affine SU(3) level k current modes SU(2) doublet finite capacity su(3) lowest mode parafermion exclusion root fields quantum optics physical Hilbert space
6 site:arxiv.org affine su(3) integrable representations current modes fundamental null relation k+1 vertex algebra highest root vacuum integrability singular vector x theta
7 site:arxiv.org fermion bilinear composite bosons Schmidt purity norm many bosons elementary symmetric polynomial Law Tichy coboson interference beam splitter Fock states creation
8 site:arxiv.org quantum Hall leviton Hankel matrix Lorentzian rank one electron hole coherent pulses exact quasiparticle counting determinant particle hole pairs optimal pure state bosonization voltage
9 site:arxiv.org SU(3) free fermions bosonization root currents spin charge doublet current SU(2) chiral vertex operator Halperin 221 operator spins
10 site:arxiv.org rank finite Hankel matrices operators Kronecker exponential polynomials positive reals momenta Schmidt decomposition down-conversion entanglement sum frequency spectral function
11 site:arxiv.org composite bosons interference bosons with common fermionic constituent beam splitter HOM constituent rotation internal spin antisymmetrization normalization Schmidt coefficients
12 site:arxiv.org time dependent scattering matrix nonabelian minimal excitations particle-hole fermions quantum pump eigenvalues pairs Ivanov Lee Levitov
13 site:arxiv.org optimal quantum pumps binomial statistics minimal noise charge winding analytic row Blaschke Andreev Kamenev Makhlin Mirlin full counting statistics harmonic map disk
14 site:arxiv.org harmonic disk area minimization optimal quantum pump minimal noise fractional charge Makhlin Mirlin Blaschke geometric SU(2) full counting statistics lead transformation coherent state
15 site:arxiv.org perfect entangler electron hole pair two channel Lorentzian time dependent point contact entanglement binomial Zhang Sherkunov Keeling
16 site:arxiv.org SU(n) affine current algebra level one free complex fermions bosonization construction u(n) fermion bilinear lattice vertex currents su(n) 1 A lattice algebra
17 site:arxiv.org geometric quantum pump U(N) row energy cost scalar pumped charge time parameter bound optimal Avron noise minimum single charge dissipated Dirichlet
18 site:arxiv.org 1+1 dimensional non abelian bosonization fermions su(N)1 current J bilinear Witten conformal embedding u(N)1 currents formula charge separation
19 site:arxiv.org free fermion construction affine vertex algebra level one A n-1 lattice su(n) currents boson fermion correspondence off diagonal
20 site:arxiv.org Hardy Hankel matrices trace inequality Sobolev norm Hilbert Schmidt rank purity lower bound mean energy cubic Szego trace H4 Hankel inequality Nikolskii Peller
21 site:arxiv.org quantum harmonic oscillator purity bounded energy minimum purity fixed mean number triangular distribution linear entropy extremum entanglement Schmidt rank
22 site:arxiv.org Hankel operator purity Levy electron hole entanglement photons single electron energy minimum analytic pulse leviton Schmidt coefficients purity
23 site:arxiv.org singular values Hankel operator trace cubes cubic Szego trace inequalities energy Gérard Grellier Peller Tr H4 shift identity
24 site:arxiv.org minimum energy charge transfer quantum pumps fermions minimal heat current bound time dependent scatterer pump noise energy particle hole Avron optimal pumps quantized transport
25 site:arxiv.org loop group moment map image convexity theorem Atiyah Pressley fixed energy parabola SU(3) root lattice level one torus charge
26 site:arxiv.org optimal coherent states loop group moment map energy convex hull lattice points minuscule weights representation positive energy affine SU(n)
27 site:arxiv.org ensemble density functional fractional particle number piecewise linear energy spin charge flats derivative discontinuity convex hull energy ground states particle sectors
28 site:arxiv.org full counting statistics quantum pump energy optimum integer transport minimal shot noise deterministic Floquet scattering chiral transfer multi-terminal
29 site:arxiv.org stability quantitative charge noise optimal pumps arbitrary loops energy departure transport bound charge quantization phase currents minimum energy deterministic transfer
~~~

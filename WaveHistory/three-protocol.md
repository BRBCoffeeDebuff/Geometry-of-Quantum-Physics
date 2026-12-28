# 27M · Can three directions test a single quantum?

28 December 2026 UTC · [Starting commit e8b751d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e8b751d82550ba0e0919116e87ea6bd5599534df) · [Continuous angle benchmark](shadow.md)

## Priority check

The target is a bounded, phase-independent test of the three absolute quadrature readings of an attenuated number-one state, with one axis measured randomly per trial. A classical alternative is an arbitrary planar random vector with three linear projections. We want a small proof and an error budget for unknown orientation and unbounded amplitude.

* [Semenov and Klimov, NJP 24 (2022)](https://doi.org/10.1088/1367-2630/ac40cc), [§5.3, Eqs. 29–32 and discussion after Fig. 3](https://arxiv.org/pdf/2009.05843#page=10) explicitly say one or two settings can always be simulated in the Wigner problem. Credit this limit also in 27L. Their three-photon density score requires at least seven settings for that example. Their general inequality includes arbitrary scores. No claim of a new general formalism.
* [Kot et al., PRL 108 (2012)](https://doi.org/10.1103/PhysRevLett.108.233601), [Eqs. 6–9](https://arxiv.org/pdf/1110.3060#page=2), use radial moments. [Fresta et al., PRA 92 (2015)](https://doi.org/10.1103/PhysRevA.92.062111), [Theorem 1 and Eqs. 17–18](https://arxiv.org/pdf/1508.00828#page=5), optimize a polynomial class using equally spaced cuts. A bounded piecewise-linear function poses a different problem.
* [Zaw and Scarani, npj Quantum Information (2025)](https://doi.org/10.1038/s41534-025-01098-7), [Eqs. 1–3](https://arxiv.org/pdf/2411.03132#page=2), study the three-setting sign score in Tsirelson's precession protocol. This gives 1/2 on even distributions. [Chen et al., PRA 110 (2024)](https://doi.org/10.1103/PhysRevA.110.062408), [§II, Eq. 2 and Appendix A](https://arxiv.org/pdf/2405.17966#page=2), alternate the sign of a central-window score on an even number of settings. This cancels on identical projection laws. [Huynh et al., 2026 preprint](https://arxiv.org/abs/2608.27337) extend the precession comparison to dissipative dynamics. We use fresh copies and late reference-phase changes.
* Three projections 120 degrees apart sum to zero. Asking if three identical marginals admit that coupling is the known **complete mixability** problem. See [Wang and Wang, Mathematics of Operations Research 41 (2016)](https://doi.org/10.1287/moor.2015.0755), [Definition 2.1 and Theorem 2.1](https://sas.uwaterloo.ca/~wang/papers/2015Wang-Wang-MOR.pdf#page=4). Their monotone density results do not directly settle this bimodal example. The general strategy of bounding a sum of functions pointwise is also standard in transport duality.

Searched finite-direction negativity, optical tests, precession protocols and subsequent work, three-variable coupling, periodic scores and marginal inequalities. The exact tent or periodic triangle comparison on the lossy one-excitation law with these error controls was not located. Search coverage is limited by indexing, searchable manuscripts and incomplete citation access. Absence from this screen carries no claim of priority.

## Freeze before calculation

1. Test the ordinary [one-excitation projection law](shadow-proof.md) with vacuum RMS one, independent late choice among three directed axes $0,120,240$ degrees. Use the tag and linear meter from [27L](shadow-test.md). For each $s>0$, try a tent score $(1-||x|-s|/s)_+$ and its extension by repeating every $2s$. The absolute value of one projection equals the sum of the other two for a zero sum triple. Attempt a classical cap of $2/3$. Check sharpness, two axes, arbitrary amplitudes, unbalanced and imperfect angles, zero survival and early leakage of the choice. Include 27L's score as a control under three angles.
2. Use the **single tent** as primary, optimizing its width only on the known analytic law at 0.95 survival on $[0.6,3]$. Simulate no trials until that width is fixed. Apply it unchanged at 0.5, 0.7, 0.8, 0.9 and 1. Record both the predicted crossover and any failure of the ideal inequality. The periodic score is an exploratory check of sensitivity to angle errors. If neither works, retain the failure and return to an angular grid for the 27L score. Do not claim a global optimum over bounded scores.
3. Check the prediction by two independent quadratures or a formula and numerical quadrature, absolute tolerance $10^{-8}$. Check the classical maximum with direct vectors on at least three meshes plus deliberately adverse directions. Use $n=300000$ independent launches per illustration, seed 271300, tag probability $1/e$, all trials included. Choose axes uniformly. Test one unconditional statistic with one-sided 99% Hoeffding size. Report a sufficient launch count for 95% power where possible. Keep the earlier 0.01 reading and 0.0015 exceptional error budget and allow each phase error up to 0.001 rad, with no fitted phase. Include an independent tighter sensitivity calculation for reading error 0.002, exceptional probability 0.00025 and phase error 0.0002 rad. Separate finite sample noise, calibration and mathematical thresholds.
4. Prefer a geometry that explains the whole inequality in one drawing. The test presupposes the excitation law. It cannot by itself select a physical measurement rule or a fundamental action.

## Query record

~~~text
m2916  finite number of homodyne phases single photon Wigner negativity witness classical probability phase space Kot angles minimum nonclassicality
m2917  few angles homodyne measurements Wigner negativity quadrature oscillator Fock number one minimum settings phase-space noncontextuality
m2918  positive joint phase space distribution homodyne oscillator marginal polytope finite many phases hidden variable linear programming Fock quantum
m2919  "homodyne" nonclassicality "three" phase constraints Wigner negativity witness finite angles positive phase space description Fresta Kot
m2920  minimum quadratures number of cuts positive joint distributions homodyne single photon witness 3 4 settings harmonic oscillator nonclassicality Fock
m2921  Tsirelson nonclassicality positive oscillator projections sign phase space angles inequality precession single photon number state 2026
m2922  "precession" "Fock" even parity protocol phase space Wigner negativity single photon finite settings harmonic oscillator test
m2923  Semenov Klimov "balanced homodyne" measurements phase space classical simulation small numbers of settings duality test 2026
m2924  "finite" "quadrature" angles marginal problem phase space classical simulation nonclassicality linear programming single photon Semenov
m2925  homodyne single photon finite settings optimal bounded score positive classical phase space inequality Tsirelson precession projection polytope
m2926  "marginal problem" classical phase space probability distribution three quadratures rotating observables n Fock Wigner impossibility positive marginals
m2927  "quadrature" incompatibility common classical phase space density "homodyne" three rotated marginals position momentum single photon 2026
m2928  Wigner negativity "discrete" homodyne phase estimation finite angle classical bound nonclassicality threshold oscillator Wigner Fock 2026
m2929  "Test of Quantumness" even parity oscillator protocol centered region Fock state harmonic phase space inequality histogram
m2930  finite angular Radon dual test nonclassicality semidefinite program phase space lower bound Wigner negative volume quadrature number phases 2026
m2931  positive phase space representation marginal theorem three distributions tomographic compatibility "quadratures" Bell Fock nonclassicality linear constraints
m2932  maximum of sum of convex ridge functions hyperplane arrangement harmonic oscillator classical bounds piecewise convex function vertices
m2933  "three quadratures" "Wigner" negativity classical hidden variable noncontextuality quadrature marginal problem 2025 2026
m2934  "joint mixability" "Wigner" marginals quadrature quantum phase classical impossibility three homodyne distributions
m2935  "joint mixability" Fock oscillator homodyne three quadrature single photon nonclassicality multimarginal transport Wigner
m2936  "complete mixability" symmetric bimodal distributions three optimal transport radial quantum harmonic oscillator marginals probability triangle
m2937  odd complete mixability bimodal symmetric distribution 3 necessary condition upper third expected shortfall Wang extreme negative dependence
m2938  quantile inequality joint mixability conditional expectation upper tail complete mixability necessary conditions symmetric distributions 3 monotone multimodal densities
m2939  classicality test harmonic oscillator 3 measurements absolute value "triangular" precession nonclassicality symmetric phase space homodyne
m2940  Tsirelson precession three angle witness nonlinear score quantum harmonic oscillator Fock state triangular function classical bound
m2941  "precession" "Fock states" test quantumness rotational invariant absolute position oscillator inequality radial distributions triangular scores 2026
m2942  single-photon three homodyne phases Wigner positivity witness sum zero constraint "three" angle 120 degree marginal problem quantum optical phase space
m2943  detect negativity Wigner Fock 3 directions moment Kot Fresta nonclassicality for particle in number state minimum angles three marginals
m2944  "complete mixability" bimodal symmetric "necessary" tail mean |X| inequality absolute value joint mixability (n=3)
m2945  "even-parity precession protocol" generalized score continuous observables nonclassicality harmonic oscillator one photon Fock homodyne 2026
m2946  "three angles" quadrature single photon classical impossibility position momentum "Tsirelson" precession protocol single quantum Fock 2026
m2947  homodyne classical "three quadratures" "positivity" Fock state sum absolute values Wigner positivity triangular function optical phase tomography
m2948  "mixability" support three marginals triangle inequality symmetric distributions shortfall crossing zero sharp bounds quantile range
m2949  2026 Fock state witness probability homodyne finite quadratures projection positivity classical Wigner functions phase space three single photon
m2950  "joint mixability" "Dual" Bin Wang Ruodu 2016 DOI Proposition 2.1
m2951  site:arxiv.org precession nonclassicality score continuous even number Fock state homodyne quadratures witness positivity single photon 2026
m2952  site:arxiv.org three quadrature marginals positive phase-space distribution Fock state test nonclassicality optimization nonnegative Wigner homodyne
m2953  "Breakdown of the classical description" single photon alternative quadratures criterion fewer moments homodyne negativity optimal number Fock test
m2954  classical phase space homodyne "Dual form" Semenov Klimov Fock state relative violation number measurements inequalities 2025 2026
m2955  Bell inequality three variables sum zero absolute values triangle positivity joint probability Wigner marginal problem homodyne witness few angles
m2956  "complete mixability" "symmetric" bimodal necessary sufficient conditions 3 mixable 2026 quantiles gap
m2957  "complete mixability" for distributions with a hole around zero non-unimodal densities Wang joint mixability 2026
m2958  "heterodyne" three quadratures homodyne test phase space "precession" rotated probability witnesses N photon Wigner Fock
m2959  optical continuous variables test nonclassicality three phases finite settings tomography proof single photon joint distributions no positive Wigner full distribution 2026
m2960  homodyne witness "modular" "phase-space" "nonclassicality" triangle wave fock states Tsirelson three angle quadrature inequality
m2961  phase space nonclassicality "triangular wave" quadratures oscillator number state Wigner positivity marginal inequality three 120 degrees
m2962  "mixability" "modular" triangular wave lattice inequality constant sum distribution Fourier complete mixability
m2963  homodyne single photon Wigner negativity witness Weyl displacement characteristic function equilateral triangle wave periodic function 3 directions Bochner
m2964  Bochner Wigner function negativity three equilateral points displacement characteristic function single photon nonclassicality Fock state bound negative cosine harmonic oscillator
m2965  classical correlation cut polytope three random variables angles distance circle inequalities hidden variables equilateral triangle sign correlation Bell
m2966  three quadrature phases "Wigner negativity" bounded statistic phase-space projection witness harmonic oscillator nonclassicality modular variables 2026
m2967  "joint mixability" "Mathematics of Operations Research" Wang doi 2016
~~~

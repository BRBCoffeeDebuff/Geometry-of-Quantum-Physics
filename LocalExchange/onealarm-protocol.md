# 72Z · Can a single yes or no about the total energy bound the error in the whole state?

1 January 2027 UTC · [Source a4d932ee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a4d932eeabc05a9eb9223aa054208445ec98edde) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Retain the exchange in [72Y](atomcheck.md) and an initially independent thermal reference. Replace the unbounded work average by a single alarm per fresh launch for a resolvable absolute change of joint energy. Allow arbitrary energy eigenvectors and no upper bound on occupation or work variance. Use a bounded interval of pulse areas. Seek a necessary and sufficient condition on an area distribution for uniform stability of the full state. Ask separately about the bias of a detector that only measures a thresholded change.

* [Wei and Plenio, Eq. (38)](https://arxiv.org/pdf/1509.07043#page=5), [NJP](https://doi.org/10.1088/1367-2630/aa579e), already relate the half-exponential work average to the squared Hellinger distance. See also [the generalized Gibbs case](https://doi.org/10.1103/PhysRevA.97.042132). [Salazar, Eq. (6)](https://arxiv.org/pdf/2208.11206#page=1), [PRE](https://doi.org/10.1103/PhysRevE.106.L042101), uses detailed fluctuation symmetry to fold expectations. Treat any bounded version by forward and reverse pairing as elementary. The question concerns an inverse estimate to the whole set of product states.
* [72Y's screen](atomcheck-protocol.md) covers resonance, slow relaxation and invariant states, including [Bruneau, Thm. 3.3 and proof of Lemma 5.5](https://arxiv.org/pdf/1312.6521#page=19). Compare a uniform lower bound on the probability of a flip at each step with a condition on mixing rates. The desired result is for one averaged collision and a possibly correlated spectator.
* [Noisy work, Eq. (26) and discussion](https://arxiv.org/pdf/1512.07481#page=4), [PRE](https://doi.org/10.1103/PhysRevE.93.032103) and [finite-resolution work distributions](https://doi.org/10.1103/PhysRevA.105.052411) underline the need to specify the instrument. Assume a calibrated coarse record of the ideal two-time measurement. A meter that changes the intervening dynamics needs new analysis. Exact binomial inversion is conventional. Some follow-up sources available in abstracts and search excerpts only. No claim of priority.

## Plan before computing

Use $s=1$, fresh independent uniform t on $[0,\pi]$ with either sign equally likely, one controlled exchange per preparation. Check the more general criterion $\inf_{n\ge1}\mathbb E\sin^2(t\sqrt n)>0$ without monotonicity. Test the first-step defect .8 from [72Y](atomcheck.md), a smaller .01 defect that fits entirely inside the resolution, the hidden switch at $s=\log2$ and a clock-nonstationary rotation as held-out controls. Challenge any claim about mean work with a very costly rare transition. Compare a fixed menu, random uniform, Gaussian and a contaminated law. Distinguish exact closure from approximate closure and from lack of any registered energy change.

Use an alarm at measured absolute dimensionless work above .02. Assume the instrument error is at most .005 except on events of probability at most .00002, including any missed events. Require a .1 trace-distance target at one-sided .999 confidence on 100,000 launches with zero alarms. Compute required sample size and how much bias the design can afford. For the two simple models use the registered halfway rule on the ideal alarm probabilities with the same misclassification budget. Report both error probabilities by variance bounds. Simulate exact readout with independent uniform additive errors within the stated interval. Use seed 72026, pilot 5,000, then 100,000 shots. Use five standard errors plus .0001. No threshold fitting on the secondary cases.

Compare independent spectral averaging, direct two-time transition probabilities and sampling. Require the bounded statistic to agree with the square-root commutator calculation to $10^{-8}$ and pass the state estimate to $10^{-9}$ at finite oscillator dimensions 8, 16 and 32. Vary integration order separately. State explicitly the preparation, projective work, calorimetry, isolation and calibration costs. An ordinary classical wave needs an extra readout model.

## Search log

~~~text
quantum work statistics fluctuation theorem Hellinger distance affinity Wigner Yanase skew information characteristic function relative entropy work Wigner-Yanase equilibrium finite size cyclic
work distributions Renyi divergence alpha 1/2 quantum dissipation fluctuation relation Hellinger work values thermal equilibrium unitary process exact
work fluctuation theorem bounded function tanh entropy production Hellinger distance hyperbolic secant fluctuation theorem experimentally measurable quantum
"time symmetric" fluctuation relations "Hellinger" quantum thermal work negative probabilities Bhattacharyya coefficient bounded tanh function
site:arxiv.org Gibbs quantum fluctuation theorem "sech" entropy production fluctuation theorem Hellinger tight
site:arxiv.org entropy production quantum work "Hellinger" fidelity "tanh" detailed fluctuation theorem 2026
site:arxiv.org time symmetric fluctuation theorem Hellinger divergence fidelity Bhattacharyya work distribution Renyi 1/2
site:arxiv.org Wigner Yanase skew information work extraction distributions statistical distance work protocol fluctuation quench
site:arxiv.org characteristic function at imaginary time "Wigner-Yanase" irreversibility fidelity work 2025 quantum state
"sech" "fluctuation theorem" entropy production hyperbolic sech path probability thermodynamic uncertainty Hasegawa Nishiyama
"sech" Bhattacharyya entropy production "fluctuation" theorem integral detailed symmetry Hellinger moment energy trajectories
"sech" "entropy production" fluctuation theorem hyperbolic secant cosmology irreversibility Salazar Vo Van Vu
"Renyi" quantum work fluctuations dissipation forward backward protocol relation Wei Plenio measurement work
"Bhattacharyya" irreversibility work fluctuation theorem Crooks Hellinger divergence quantum thermodynamics overlap bounded
"fluctuation theorem" "bounded" overlap Bennett acceptance ratio Crooks hyperbolic cosine work symmetric forward reverse measure estimator
"fluctuation theorem" "tanh" finite sample inference negative tail bounds entropy production time reversal symmetry
"Fluctuation theorem" "sech" work Crooks lower bound overlap affinity
site:arxiv.org "fluctuation theorem" "Bhattacharyya" entropy production bound generalized fluctuation theorem time reversal
site:arxiv.org "work" "Rényi" entropy production quantum nonequilibrium work cumulant generating function 2017 2025
site:arxiv.org quantum thermal state certification work distribution coarse energy measurement binary fluctuation theorem noisy projective energy resolution
site:arxiv.org coarse graining fluctuation theorem inaccurate measurements two point energy measurement work distribution noisy quantum fluctuation theorem finite resolution detector
site:arxiv.org "Thermal" "quantum birth and death" spectral gap uniform positivity reversible chain comparison stationary geometric convergence semigroup bosonic oscillator Poincaré exponential ergodicity quantum Markov
site:arxiv.org "Rabi" "quantum birth" micromaser transition rates spectral gap random times invariant mixing bounds coherent Gohm condition
site:arxiv.org "micromaser" random interaction times invariant state trapping failure convergence Jaynes Cummings thermal channels quantitative bound uniform Fock levels 2025 2026
site:arxiv.org irreversible dissipated work "Hellinger distance" "Renyi" coherence entropy production experimental quantum 2026
site:arxiv.org "hyperbolic secant" fluctuation theorem quantum Gibbs characteristic function heat affinity
site:arxiv.org "detailed fluctuation theorem" symmetric entropy production absolute value magnitude probability distribution two-state Salazar Hellinger
zero failures exact binomial upper bound sample size nonparametric Clopper Pearson rule of three one sided probability
"work" "fluctuation" "finite resolution" quantum work measurement Watanabe Talkner errors measurement gaussian energy work Fluctuation Theorems
"quantum birth and death" "spectral gap" Fagnola Carbone Poincare inequalities geometric invariant state quantum detailed balance
"micromaser" "spectral gap" convergence repeated interactions faithful state random Jaynes Cummings "birth" Fagnola convergence speed
site:arxiv.org "thermodynamic skewness" "tanh" Salazar function entropy production detailed fluctuation theorem
"arbitrary" "quantum birth and death chains" micromaser random interaction times invariant state Haag convergence Kraus geometric
site:arxiv.org 2026 fluctuation symmetry bounded estimation dissipation work Hellinger divergence measurements coarse graining battery
~~~

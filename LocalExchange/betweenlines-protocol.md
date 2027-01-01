# 76V · How much continuous action can perfect level readings miss?

1 January 2027 UTC · [Source 0e6783a8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0e6783a8f8ec089078f3b207d3d75cb45b294870) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and prior work

[76U](firstgap.md) assumes a finite spectrum. Give two resonant classical oscillators uniform bounded actions and uniform phases. Both recorded labels must match ideal exchange in every trial at one fixed resolution. Seek a sharp upper bound on hidden mean square error, including whether smooth Hamiltonian interactions can approach it. Compare with the same binned initial ensemble on a discrete ladder. Keep the bin readout constant across models.

* [Puccetti and Wang, Thm. 3.1](https://arxiv.org/pdf/1512.03232#page=11), [Statistical Science](https://doi.org/10.1214/15-STS525), treat reversed order for two fixed marginals. [Classical and quantum coarse graining](https://doi.org/10.1103/PhysRevE.102.032106), [manuscript](https://arxiv.org/abs/1905.03841), treats macrostates and entropies. Here the objective is the difference between stored and incident actions subject to conservation and exact equality of **both** bins per preparation.
* [Yao and Zlatoš, Prop. 2.1 and §3](https://arxiv.org/abs/1407.4163), [JEMS](https://doi.org/10.4171/JEMS/709), use equal-period streamlines on a square. [Kunde, pp. 8–9](https://www.math.uni-hamburg.de/en/personen/kunde/rigid.pdf#page=8), manuscript version, uses a localized rotation in smooth dynamics. Treat approximating flips by smooth area preserving maps as prior. Need a lifted Hamiltonian conserving the two actions' sum with smooth matching across bin edges, angle seams and changing sections. No fixed force or bandwidth budget.
* [Jacques and Cambareri, p. 10, expectation just before Prop. 3](https://arxiv.org/pdf/1607.00816#page=10), [Information and Inference](https://doi.org/10.1093/imaiai/iax004), already derive the two independent offsets estimator. Apply the scalar case as a diagnostic for the proposed analogue. The separate [two-lamp control](watchedtap.md) is about detector thresholds. Search by oscillator exchange, finite resolution, rearrangement, mixing and random binning. Public texts and indexed results. No priority claim.

## Registered checks

Act on two resonant modes with no hidden auxiliary. Compare a discrete exchange, literal continuous exchange, a deliberately discontinuous permutation of parts of the actions, smooth Hamiltonian approximants and an unconstrained within-bin reflection. Check Liouville measure, the conserved total and every label. Compute the finite-bin optimum also by discrete assignment at several resolutions. Compare direct Hamilton equations with an independent area coordinate, refine the orbit discretization and the sample size separately. Seek $10^{-6}$ agreement in normalized coordinates after refinement, $10^{-9}$ for action balance and zero changed bins. Seed 76022.

One diagnostic. Fix the resolution, use two independent random offsets common to the before and after readings of each compared pair, count simultaneous disagreements. Test a perfect physical exchange against mean square mismatch of at least .10 bin widths squared with 2,000 independent trials, .01 total rate bias, .001 sampling and .001 calibration risk, power target .95, 20,000 simulated campaigns. No discarding. Include a duplicated-offset control and specify what access this requires.

## Search log

~~~text
Hamiltonian flows approximate permutation cubes symplectic measure preserving weak density Katok rearrangement theorem
Hamiltonian diffeomorphisms rearrangement swap rectangles volume preserving approximation Lusin permutation smooth
smooth Hamiltonian compactly supported rotation rectangle superellipse flip half period measure preserving construction
smooth approximation rectangle permutation volume preserving cut paste elliptic rotation flat boundary Katok superellipse Anosov Katok
maximum mean square difference two uniform fixed sum rearrangement countermonotone optimal transport binned variables conditional
coarse graining continuous hidden action classical oscillator energy conserving measurements partial swap finite resolution quantum discrete analogue
Hamiltonian two classical oscillators energy exchange finite precision coarse-grained actions hidden transfers discrete photons bins
resolution quantization action variable classical Hamiltonian hidden energy storage within bins coarse-grained exact measurement indistinguishable
finite resolution energy quantum continuous spectra measurements cannot distinguish quantization reference discrete energy bins
classical energy exchange coupled oscillators action distributions partial swap heat two harmonic oscillators energy conserving phase space
site:arxiv.org "Hamiltonian" "Katok's lemma" measurable partitions sets approximation symplectic measure preserving
site:arxiv.org measure preserving Hamiltonian diffeomorphisms weak dense Katok basic lemma ergodic theorem symplectic
site:arxiv.org Anosov Katok quasi rotations rectangles smooth measure preserving diffeomorphisms inner square identity near boundary lemma
site:arxiv.org "rotation" "identity" "square" incompressible flow mixing rectangle stream function finite rotation Yao Zlatoš
site:arxiv.org countermonotone bivariate rearrangements convex sum maximal quadratic difference uniform marginal theorem
site:arxiv.org "two coupled harmonic oscillators" exchange energy classical quantum heat characteristic function
site:arxiv.org "coarse-graining" action space finite resolution measurements harmonic oscillator classical vs quantum energy indistinguishability
site:arxiv.org phase-space conservation under coarse graining heat exchange oscillator finite resolution energy distribution quantum classical
"rotation" "identity" "boundary" "Anosov-Katok" quasi-rotation square lemma smooth preserve
"rigid rotation" "boundary" square "measure-preserving" Katok lemma Fayad Saprykina weak mixing
"quasi-rotation" "boundary" area preserving diffeomorphism rectangle quarter turn Banerjee Kunde
"stream function" mixing "period" square Yao Zlatos incompressible rotation constant period
"On mixing and stopping" Yao Zlatos time period stream function arxiv
"heat" "exchange" two harmonic oscillators quantum classical Jarzynski Wójcik exact heat resonant coupling
"Classical" "quantum" measurement of heat exchange resonant harmonic oscillators energy exchange characteristic functions heat statistics arxiv
"Mixing and Un-Mixing by Incompressible Flows" doi arxiv Yao Lemma
"Uniform rigidity sequences for weakly mixing" Kunde arxiv quasi rotations squares
"extremal dependence concepts" Puccetti Wang doi
"Fayad" "weak mixing" smooth area preserving identity boundary diffeomorphism square quarter rotation lemma arxiv
two independent uniform thresholds squared distance estimator random binning collision probability squared error dither
arxiv random shifted grid dither embedding squared Euclidean distance two independent measurements Jacques quantized random projections
"two" "dithers" quantization embedding squared distance estimator Jacques quantized restricted
random shifted bins probability distance Rahimi Recht random binning kernel threshold collision
site:arxiv.org "square" "period" mixing unmixing incompressible flows stream function constant period lemma
"bi-dithered" distance squared Euclidean quantized embedding Jacques Cambareri arxiv
"two independent dithers" quantization "embeddings" Euclidean random distance
"Mixing and un-mixing" Zlatos Yao doi JEMS 1911
~~~

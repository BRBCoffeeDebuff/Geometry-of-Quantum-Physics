# 37L · Can an independent repeat reading replace assumed sharpness?

29 December 2026 UTC · [Source f8e2633](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f8e26338c54edd4f86049732f074c6ca49cccdfc) · [One split](split-proof.md)

## Narrow question

Assume the vacuum and coherent splitting tests in 37K for the score $U=e^{-sY}$ and its square. Is the existence of a preparation with one reproducible nonzero finite reading enough for sharpness on all represented inputs? Alternatively can we use the mean squared disagreement of successive readings with a freshly initialized copy on the outgoing oscillator and a positive probability of nonblank? Include continuous reports. Quantify the obstruction to accidental agreement on blank or on almost zero scores. Seek the smallest counterexample if only the first score is tested.

## Closest results

* [Pietrzycki and Stochel, Theorem 1.1 and Eq. 1.1](https://arxiv.org/pdf/2103.09964#page=2) record the known characterization of sharp bounded measurements by a vanishing intrinsic noise operator. The exponential transformation puts the outcome in a compact interval. We need to infer the operator equality from a much smaller set of comparisons, using [37K](split-protocol.md).
* [Buscemi, D'Ariano and Perinotti, Eqs. 14–16](https://arxiv.org/pdf/quant-ph/0310041#page=3) give repeatable nonprojective instruments and a nonrepeatable alternative for the same effects. [Ozawa, §VIII.B, Theorem VIII.1](https://arxiv.org/pdf/quant-ph/0307057#page=32) treats discreteness under repeatability. [Heinonen et al., Proposition 1](https://arxiv.org/pdf/quant-ph/0212091#page=2) links the norm-one property to arbitrarily reliable preparation for nonzero effects. Theorems for all events or repeated measurements on all inputs do not supply the present optical assumption.
* [Guerlin et al., Figs. 1–3](https://arxiv.org/pdf/0707.3880#page=1) use sequential probes of cavity photon numbers. [Later proposals for measurement certification](https://arxiv.org/abs/2610.03168) include other devices and assumptions. Searched repeatability, norm-one properties, noise of a measurement, older counterexamples and later measurement testing. References use preprint locations. Some leads were only abstracts. No priority claim for a combination of these tools or the stability estimate sought here.

## Frozen checks

1. Work at $s=\log 2$ in calibrated energy units. Use the 37K power split, all weak complex amplitudes and a fixed positive measurement on one oscillator, with an independently initialized second device. Test unit payments, equal chance of 0 or 2 per excitation, continuous exponential of mean one, a sharp destructive meter, classical memory and rounding to even reports adjusted to pass the first exponential test. Include a single nonzero repeatable level in the one-score counterexample. Treat the claimed input range, calibration and reset as hypotheses.
2. Primary test uses a phase-randomized pulse of mean one. Compare ideal nondestructive number reporting with independent 0-or-2 marks on both probes, leaving the occupation unchanged. Average the squared score difference over every pair. Use midpoint, .0015 adverse bias, independent pairs and .01 one-sided risk. Price the trial cost separately from establishing either splitter law. Clip no records. Include missing or saturated trials as intervals.
3. Test approximate claims by independent conditional second moments and an explicit two-readout distribution. Refine the input truncation separately. Use $10^{-9}$ for final sums. Sweep candidate states, a coherent superposition, poorly informative readings and a missing branch. Include an approximate calibration error at the level justified by an actual bound. Challenge a uniform inference when only finite optical tests pass.

## Search ledger

~~~text
n9232  quantum measurement repeatable nonorthogonal nonprojective repeatability theorem POVM 1-eigenvalue discrete infinite dimensional Ozawa Busch D'Ariano
n9233  two moments projection valued measure observable sharpness equality first second moment intrinsic noise operator bounded functions t2 POVM Kiukas Lahti
n9234  repeatability stability approximate repeatable measurement POVM epsilon repeatability distribution concentration uniform noise error probability theorem
n9235  photon counting weakly repeatable nondemolition measurement repeatability unsharp quantum instrument photon number calibration repeated readout cavity measurement
n9236  site:arxiv.org measurements repeatability 1 eigenvalue POVM non projective infinite dimensions Ozawa repeatable measurement operators Busch theorem
n9237  site:arxiv.org 'repeatable' 'nonorthogonal' quantum measurement D Ariano Perinotti Buscemi repeatability theorem non projective
n9238  site:arxiv.org sharpness of observable two moment characterization positive operator valued measures Pietrzycki Stochel operator variance equality noise
n9239  site:arxiv.org approximate repeatability quantum instrument POVM norm one property Busch epsilon repeatability measurement Heinonen Lahti
n9240  site:arxiv.org quantum non demolition measurement repeated verification photon number measurement trapped photons cavity jump Gleyzes record
n9241  site:arxiv.org quantum instrument repeatable weakly repeatable only discrete observables Ozawa 1984 theorem precise value state probability eigenvalue measurement probability reproducibility
n9242  site:arxiv.org intrinsic noise operator positive observable measurement moment M2 - M1^2 vanishes sharp PVM theorem note quantum variance
n9243  site:arxiv.org single measurement detector quantum verification repeatability second moment nondemolition self testing photodetectors quantum non-demolition repeated observables Fock approximate stability
~~~

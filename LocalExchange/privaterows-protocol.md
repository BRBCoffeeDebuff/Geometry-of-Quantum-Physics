# 78K · Can a small private optical variation hide path mismatch from an arbitrarily sensitive receiver?

1 January 2027 UTC · [Source bf352d30](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bf352d305f67f381449855b99fc48aae470975d8) · [Plan](../RESEARCH_PLAN.md)

## Claim

Keep the seven real four-path settings in [78G](samerow.md). Replace the assumption of exact repeatability by a calibrated distribution of incoming complex amplitude rows. Use an active main mixer close to the prescribed matrix. For each receiver add a small independently randomized linear combination of the **same four fields**. Aim for independent uniform balls in the eight real coordinates of a complex row. Test passive realizability with only vacuum auxiliary inputs, without loss of label identity. Require a total flag bound conditional on all pre-existing causes for arbitrary measurable local response, however discontinuous, with no limit on incident field strength. Only the resulting local waveform may carry information about the choice. The fresh random controls and unused optical outputs must be inaccessible to counters and source.

Try first to bound disagreement by overlap, then optimize the seven-setting score given paired probability differences and independence of outputs conditional on earlier common variables. Distinguish a sharp probability-only bound from sharpness for the optical model. Challenge the premises with correlated controls, discrete settings, bypass modes, records of the control values and no perturbation at all.

## Closest work

* [Winter, Definition 3 and Proposition 4](https://arxiv.org/pdf/1408.0945#page=5), [J. Phys. A](https://doi.org/10.1088/1751-8113/47/42/424031), already uses an error probability for repeated answers and a union bound to control the replacement by a common answer. The issue here is deriving an error from the distribution of a physical input under a specified local model. [Mazurek et al., Fig. 1](https://arxiv.org/pdf/1505.06244#page=4), [Nature Communications](https://doi.org/10.1038/ncomms11780), use operational mixtures to make secondary procedures equivalent. We need control conditional on the particular field and common causes. Equal observed statistics would not provide it.
* [Cohen et al., Theorem 1](https://proceedings.mlr.press/v97/cohen19c/cohen19c.pdf#page=4), ICML (2019), treat randomized smoothing with Gaussian noise for an arbitrary classifier. [Li, volume calculation on pp. 68–69](https://stacks.cdc.gov/view/cdc/191858/cdc_191858_DS1.pdf#page=3), [Asian J. Math. Stat.](https://doi.org/10.3923/ajms.2011.66.70), supplies the hyperspherical cap formula. Total variation contraction and the ball overlap are prior mathematics.
* [Tischler, Rockstuhl and Słowik, Fig. 1](https://arxiv.org/pdf/1712.01413#page=2), [Phys. Rev. X](https://doi.org/10.1103/PhysRevX.8.021017), give optical realizations of linear maps with loss and gain. Only contractions are admissible here. [78H](lostone-protocol.md) screens parity inequalities and noise thresholds. Here the pair errors are conditional biases in an otherwise unrestricted independent flag law and all blanks and coincidences count. Looked for follow-up work on faithfulness, physical measurement randomization, smoothing and parity noise. Open sources and search excerpts only. No priority claim.

## Decision fixed before computing

Target perturbation radius $b=.0075$, main amplitude factor $a=1-2b$. Each unscaled main row must deviate by at most .00025 in Euclidean norm from its target including phase, with a lossless common main matrix. Try a passive splitter construction with vacuum in all extra modes. Use [78G's state](samerow.md), uniform efficiency .95 after the perturbed optics. Use the most conservative label success floor allowing all stated errors. Reserve .005 additional harmful probability per trial on either side for all other faults including imperfections of the implemented randomization. Use 8,192 scheduled gates, smallest one-sided binomial upper cutoff at .001, additional .001 joint calibration risk. Use the stronger proven paired-bias bound if available. Require .95 power. One prospective decision.

Check exact cap probability against independent integration and sampling. Compare direct row propagation against separate splitter stages, probability extrema against complete enumeration on one context and independent finite optimization or exhaustive assignments on the seven settings. Test narrow response bands, extreme power, unobserved modes and the zero-noise limit. Arithmetic tolerance $10^{-8}$, sampling six standard errors, seed 78011. Any alternative radii and error levels are diagnostic only.

## Search log

~~~text
site:arxiv.org contextuality robust noncontextuality measurement imprecision hidden variables smooth response finite precision coupling total variation randomized optical KS controls physical row perturbation
site:arxiv.org contextuality approximate operational equivalences secondary procedures randomized convex mixing Mazurek noisy devices
site:arxiv.org Winter finite precision Kochen Specker ontological faithfulness approximate joint coupling epsilon faithful measurement noncontextual model probability mismatch
site:arxiv.org universal noise randomization smooth threshold arbitrary measurable responses randomized smoothing uniform L2 ball overlap total variation probability certification image classifiers
site:arxiv.org optimal randomized smoothing total variation two translations uniform distribution on ball exact formula projection spherical cap
site:arxiv.org optical realization arbitrary contractive matrix unitary dilation passive linear optical networks ancillary modes quantum POVM singular values
site:arxiv.org independent optical dither randomized projectors finite precision contextuality detector error tolerance passive interferometer weak taps tunable noise
site:arxiv.org 2025 2026 loophole compatibility optical contextuality common physical observable randomized measurement oblivious hidden variable actual distributions finite precision
site:arxiv.org detector device mismatch random beam splitter perturbation passive input splitting uniform ball rows secret randomness contextuality noncontextuality finite precision
site:arxiv.org robust noncontextuality two devices couplings identity error sufficient condition total variation operational equivalence measurement disturbance
"total variation" "uniform" "ball" randomized smoothing classifiers volume intersection two balls corruption
site:arxiv.org randomized smoothing uniform ball certificate incomplete beta function robustness smoothing classifier volume intersection Yang
site:arxiv.org physical randomization Kochen Specker finite precision smooth response independent settings approximate faithfulness Winter misalignment dynamical hidden variables model identical
site:arxiv.org arbitrary linear transformations networks beam splitters loss SVD vacuum ancilla modes Tischler quantum optics loss
site:arxiv.org Dzhafarov probability coupling bound winter approximate Kochen Specker faithful models contextual fraction disturbance
site:arxiv.org 2026 finite precision loophole noncontextuality probability distributions hidden model apparatus misalignment error tolerance outcome statistics physical equivalence
"uniform ball" "randomized smoothing" exact certificate volume intersection d-ball adversarial smoothing Yang high dimensional uniform ball
"randomized smoothing" "total variation" uniform distribution l2 ball hypersphere certificate overlap classification Lecuyer wine
distance "total variation" uniform distributions balls centers beta function normalized overlap n-ball volume spherical cap formula Li
"Concise Formulas for the Area and Volume of a Hyperspherical Cap" Li equation 2011 doi spherical cap volume
site:proceedings.mlr.press Cohen randomized smoothing theorem 1 Gaussian 2019 classifier robustness certificate
"ontological faithfulness" independent response functions measurement context finite precision disagreement outcome probabilities Ky Fan parity inequalities binary epsilon contextuality
site:arxiv.org "Kochen-Specker" probabilistic-independent outcomes noncontextuality inequality perturbations 7 measurement contexts epsilon good assignment hidden noise
site:arxiv.org robust contextuality large noise exact thresholds independent bit flips parity proof detector probabilities odd number
site:arxiv.org measurement dependent probability bounds product conditional response function perturbation CHSH multi-affine extremal ontological models contextuality
~~~

# 37F · A finite energy test using two attenuations

29 December 2026 UTC · [Source c5d4d93](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c5d4d937f5814c3709124bb68ee200851c44f235) · [Local derivative test](steps.md)

## Question

Can two bounded averages on the unfiltered and depth-filtered phase-randomized probes fix a whole nonnegative energy meter on the represented optical space? Use the likelihood ratio for the two preparations as a target and a bounded exponential of the meter label as an estimate of it. Look for failures with hidden preparation information, unresolved modes, imperfect phases, photodetection loss and rare levels. Distinguish a test for the reported variable from measuring how the device stores energy.

## Closest prior results

* [Kanamori, Hido and Sugiyama, JMLR 10 (2009), § on least-squares importance fitting, p. 5 of the PDF](https://www.jmlr.org/papers/volume10/kanamori09a/kanamori09a.pdf#page=5) expand the quadratic risk under one law using the expectation of the candidate under the other. This **is** the loss identity. [Jenčová, Theorem 7](https://arxiv.org/pdf/1604.02831#page=12) treats preservation of Rényi relative entropy and recovery by channels. Equality preserving a binary statistical experiment is a known idea. Here the candidate is fixed by harmonic attenuation and the physical energy calibration. We need no likelihood estimates from rare measured bins.
* [Probing single-photon state tomography using phase-randomized coherent states, Eqs. 1–3](https://arxiv.org/pdf/1610.06854#page=2) uses exactly the Poisson decomposition for different intensities. [Single-Shot Fidelity, 2609.02503, pp. 2–3](https://arxiv.org/pdf/2609.02503#page=3) distinguishes individual assignment from statistical fit and resolution from efficiency. See [37E references](steps-protocol.md) on optical tomography, operator moments and thermometry. Comparisons of photon-number input and detector response, bounds from decoy intensities, and classical least squares are prior. The narrower question concerns one fixed finite depth and two bounded meter averages, including rigorous action on superpositions at agreement. Indexed preprint versions checked, other searches partly abstract-only. No priority claim.

## Choices frozen before computing

1. Main meter as in 37E, unit candidate action and angular frequency, mean occupation 2. Attenuate amplitude by one half, so the second mean is .5. Transform nonnegative readings $Y$ into $e^{-2hY/b}$ at this fixed $h$, and assign missing or invalid readings the separate score −1. Compare the mean square of scores at the initial setting with a weighted mean of scores at the attenuated setting. Prove or refute a certificate for any nonnegative fixed meter. Check sensitivity to wrong input scale and settings not hidden from the device.
2. Primary contrast ideal versus the unbiased even-rounding meter on the two settings together. Count all launches. Use equal numbers per setting, .002 adverse systematic allowance on the combined discrepancy for either rule, midpoint and .01 directional risk with bounded-variable concentration. Include missed shots, .8 efficiency, .01 independent dark increment probability and independent nonnegative readout jitter. Keep calibration cost separate.
3. Diagnostic held-out cases are power transmission .6, two colors with means (.7,.4) at angular frequencies (1,2), and an adversarial superposition on the first few occupations. Compare direct conditional square loss, measured averages and exact transforms. Check cutoff refinement separately from sampling. Exact target $10^{-9}$. Use seed 3706 for finite samples. Compare energy bin error with the ideal spectral measurement on a finite subspace. Report why very high levels cannot be certified uniformly.

## Search ledger

~~~text
n9125  measurement certification two states quantum sufficient statistic likelihood ratio chi square divergence preservation recovery equality photon counting detector calibration
n9126  quantum thermometry two temperatures energy optimal measurement sufficient PVM equality classical f divergence quantum likelihood ratio commuting states sharp energy measurement
n9127  variational representation Pearson divergence density ratio estimation least squares uLSIF binary hypothesis likelihood ratio loss unique scoring rule quantum measurement calibration
n9128  conditional expectation likelihood ratio deficiency two measures quantum statistical sufficient observation photon number measurement reconstruction Poisson optical detector
n9129  optical detector tomography coherent states calibration two coherent intensities exponential energy statistics characteristic functions quantum work fluctuation relation detector efficiency noise
n9130  site:arxiv.org quantum f divergence reversibility measurement equality likelihood ratio conditional expectation Petz sufficient statistic binary states projective optimal testing Matsumoto
n9131  site:arxiv.org quantum divergence measurements classical dichotomy commuting equality quantum likelihood ratio optimal observable quantum sufficiency chi squared Braunstein Caves
n9132  site:arxiv.org least squares density ratio matching empirical loss true likelihood ratio uLSIF quadratic density ratio estimation identity
n9133  site:arxiv.org data processing Fisher exact equality projection weighted error Le Cam statistics likelihood ratio two points sufficient Blackwell information chi square conditional variance
n9134  site:arxiv.org finite calibration photon number detectors coherent states two intensities fidelity measurement estimation threshold tomography efficient energy spectral observable Gibbs likelihood ratio certification
n9135  Kanamori Hido Sugiyama least squares approach direct importance estimation squared loss uLSIF Eq 1 jmlr density ratio
n9136  site:arxiv.org 'measurement' sufficiency preservation divergence pair quantum states equality in data processing inequality measurement Petz distinguishability sufficiency instruments commutativity
n9137  site:arxiv.org unambiguous certification photon number detector energy calibration two phase-randomized coherent states Poisson statistics witness photon number resolving detector POVM self testing
n9138  site:arxiv.org saturation data processing quantum relative entropy measurement commuting density measurable likelihood ratios equality conditional distribution sufficient recovery maps Jenčova
n9139  site:arxiv.org quantum calibration energy measurements two probes work fluctuation relation projective thermal distribution Jarzynski energy measurements characterize projective measurement
~~~

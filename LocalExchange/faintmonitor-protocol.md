# 92H · Can sixteen imperfect phase settings certify most of the whole pulse?

2 January 2027 UTC · [Source 946de61b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/946de61bc1bde606b0c5540efeecd0099523345d) · [Plan](../RESEARCH_PLAN.md)

## Try the whole-pulse comparison with a weaker monitor

[92G](uneventurn.md) limits arbitrary finite lists of common phase rotations for a fixed monitoring efficiency. Can a different optical attenuation make bright escape strategies more costly relative to a single photon? Seek a bound using only a finite list of measured low Fourier coefficients of the *actual* hidden rotation. Do not assume any upper bound on energy, exact settings, or control of high harmonics.

* [The on/off law, Eq. (1)](https://arxiv.org/pdf/quant-ph/0502060#page=1) is a generating-function measurement. [Rigorous calibration, Theorem 1](https://arxiv.org/pdf/1710.00457#page=2) bounds number statistics under multiplexed detection. [The standard random phase channel, Eq. (1)](https://arxiv.org/pdf/2402.05793#page=2) and the residue argument in [92F](wholeturn-protocol.md) are prior work. Here combine one inclusive threshold rate, an independently chosen bit and finite phase calibration. Try separating just the part of the phase environment aligned with the vacuum, and bounding the remaining decision by perfect knowledge.
* Looked for efficiency selection, photon statistics and bounds from phase-averaged optics, environment overlaps and prior verification methods. Search includes accessible theory and experimental manuscripts. No priority claim. The physical assumptions about number, the action of phase, and counting remain part of the comparison.

## Registered comparison

Choose a nominal uniform menu of 16 private common turns. Assume the actual rotation distribution has absolute Fourier coefficients at most .02 at integer indices 1 through 15, independently of preparation. Require a common rotation of *all* reference and signal modes before readout. The fair independent bit can only act through a number-preserving relative phase. The monitor randomly replaces the entire phase trial, with the [92F](wholeturn.md) calibrated response, now at least .10. Keep the simulated source, gate, dark rates and sign apparatus from 92F. Compare against the continuous limit, the previous .35 case, and lower or higher attenuations, including a regime where the attempted bound fails. Check random complex states, a bright coherent alternative, uneven angle probabilities, a completely leaked angle and an unmonitored input. Use direct averaging independent of the proof. Seed 92008, tolerance $10^{-8}$.

One new prospective test with two million independent trials per arm, also forecast weaker samples. Ask if the **whole monitored pulse** contains exactly one excitation with probability greater than .85. Lower the one-sided .9975 binomial limit on sign accuracy by .001 and raise the .9975 monitor upper limit by .001, charge lost logs adversely and use all trials. Require independent calibration of the phase harmonics, all-mode efficiency, setting privacy, target randomness and recovery. Reject only at a rigorous lower bound above .85. Distinguish ideal mathematical calibration from an empirical uncertainty budget. Use this setting only, with other choices as sensitivity checks.

## Search log

~~~text
site:arxiv.org single photon quantum optics certification deliberate attenuation optimal click detector efficiency lower bounds occupation nonclassicality optimal attenuation calibration
site:arxiv.org choosing attenuation efficiency reconstruction photon number distribution optimal detector decoy method one threshold photon number linear programs variable efficiency attenuator lower bound single photon
site:arxiv.org phase randomization finite mod photon number attenuation independent threshold detector optimal phase menu coherent probe bosonic dephasing nonclassicality quantum sensing energy constraints click statistic
site:arxiv.org optical photon statistics attenuation threshold detector linear programming lower bound single photon source detector variable quantum efficiency no click mean brightness photon-number probabilities optimal calibration efficiency
site:arxiv.org experimental reconstruction photon statistics using on/off detectors different efficiencies maximum likelihood estimation Rossi Paris variable efficiencies photon number probability distribution multichannel
site:arxiv.org Poisson single photon probability estimate significant confidence intervals linear programming photon decoy inverse binomial transformation efficiency choice detector model click attenuation 2026
site:arxiv.org bosonic dephasing complementary channel isometry environment states vacuum number Gram overlap Fourier coefficients distinguishability photon number phase noise signal leakage
site:arxiv.org optical phase randomization uniform imperfect discrete Fourier coefficient low numbers vacuum component dephasing channel gram states photon number
~~~

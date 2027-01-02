# 87Y · Can one photon reveal which of the equal-power preparations was used?

2 January 2027 UTC · [Source 4f5445d1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4f5445d1c2cde283ad2ec2a90b87150a4afc5819) · [Plan](../RESEARCH_PLAN.md)

## Exact target and closest results

Use [87T's two known preparations](sameall.md), equally likely, at $T=4$. Send one photon in the central input of a passive four-mode implementation of the programmed unitary. Give the receiver just the four outgoing modes at the turn. The source choice, detuning control, intermediary row labels and any other preparation tags are inaccessible. No repeated queries of the unknown device. Compare direct counts, a quarter-turn mixer and the optimal quantum receiver. Require unconditional decisions, including all losses.

* [Acín et al., Eqs. (3)–(7)](https://arxiv.org/pdf/quant-ph/0410097#page=2), [PRA](https://doi.org/10.1103/PhysRevA.71.032338), give the optimal binary pure-state and multicopy error. This is the Helstrom bound. [Jiang et al., p. 1](https://arxiv.org/pdf/2612.05337), December 2026 preprint, explicitly account for inaccessible outputs and readout loss. Our test charges every trial and does not optimize a retained fraction.
* [Bondani et al., Eq. (1)](https://arxiv.org/pdf/quant-ph/0502060#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.95.063602), give the threshold no-count law. [Brida et al., Appendix](https://arxiv.org/pdf/0804.1646#page=4), [Optics Express](https://doi.org/10.1364/OE.16.011750), check a heralded source with gating and a near-balanced split. See [the repository's earlier instrument comparisons](../PhaseRouting/FollowUp/experiments.md). Anticorrelation and unequal decision rates are different observables.
* All measurement bounds are prior. The task is to translate the special symmetric pair and its quarter-turn response to the correct finite-copy resource. Searches include subsequent collective discrimination, passive receivers, correlated counts and readout. Selected text only, with no claim of priority.

## Registered record

Check the turn columns by adaptive propagation and step refinement to $10^{-7}$. Evaluate optimal success also by diagonalizing the state difference. Compare 1, 2, 4, 16, 64, 128 copies of the same choice and find the number required for at least 95% correct guesses ideally. Retain a phase-erased control. Simulate 100,000 independently randomized gates per receiver, seed 8725. Test ideal and an illustrative source distribution (.08,.91,.01) for 0, 1, 2 identical-mode photons with equal .72 efficiency, independent dark probability .0001 per channel per gate. Use a common 10 ns gate every 1 µs, recovery below this interval and dead time at least the gate, no afterpulsing. Confirm all 16 click patterns by enumeration against independent gate sampling, including vacuum, double and higher clicks. Blind inputs and fix the likelihood decoder before trials. Allocate .05 across six accuracy tests by a two-sided concentration bound. Distinguish calibration error from trial fluctuations.

## Search log

~~~text
site:arxiv.org pure state discrimination two known pure states equal probability optimal collective n copies Helstrom adaptive Acin pure states error probability
site:arxiv.org quantum state discrimination geometrically uniform binary states unitary involution swap symmetric antisymmetric Helstrom receiver
site:arxiv.org single photon spatial modes state discrimination arbitrary projective measurement passive linear optics helstrom polarization discrimination
site:arxiv.org phase-only encoded single photon two nonorthogonal states equal intensities branches relative phase Helstrom discrimination interferometer
site:arxiv.org quantum discrimination phase imaging one photon finite copy phase measurement probability loss erasure dark counts
site:arxiv.org minimum error discrimination one photon two spatial phase objects coherent modes thermal photons phase plates quantum Chernoff bound
site:arxiv.org classical analogue optical wave single photon normalized power interference Helstrom homodyne threshold noise finite photon limit
site:arxiv.org photodetector threshold model dark counts coherent state inefficient multiphoton coincidence anticorrelation Grangier experiment measurements 2026
site:arxiv.org 2026 minimum error discrimination many copies photons mode encoded quantum states phase receiver collective local measurement
site:arxiv.org single photon discrimination nonorthogonal pure states interferometer displacement projective basis modes loss unambiguous
site:arxiv.org photon anticorrelation beam splitter Grangier Roger Aspect heralded single photon revised low dark counts anticorrelation clicks thresholds
site:arxiv.org single photon source multiphoton coincidence gate conditional detection pulsed detector on off dark probability formula two detectors
site:arxiv.org "on/off" detector "dark counts" POVM no click number state quantum optics equation efficiency detector
site:arxiv.org photon counting state discrimination one photon linear optics minimum error spatial phase mode quantum measurement any unitary projective Reck
site:arxiv.org 2026 "photon" "minimum error" optical binary pure states single photon passive projective discrimination phase quantum interferometer
site:arxiv.org two state discrimination optimal binary pure adaptive multiple copy Helstrom attainability 2025 experiment photon polarization
~~~

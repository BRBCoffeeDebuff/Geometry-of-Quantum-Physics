# 32L · How much of the pulse cannot return?

28 December 2026 UTC · [Source 5ed1999](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5ed1999c155801b7289b0ef4731e4bcfd56ed696) · [Two timing classes](deadline.md)

## Prior claim identified

**Direct mathematical precedent.** [Guan, Fang and Ying, Robustness Verification of Quantum Classifiers, §5, Lemma 1 and Theorem 1](https://arxiv.org/pdf/2008.07230#page=10) already give the square-root gap divided in quadrature by two as a bound on how close two differently classified states can be in infidelity. This is exactly the necessary inequality for a changed winner here. Treat it as prior work. Their discussion after Lemma 1 explains the bound need not be exact for a general operation. Check attainability for an optical projection, mixed waves and degenerate competitors. Compare [Weber et al., npj Quantum Information, Theorems 1–3](https://doi.org/10.1038/s41534-021-00410-5) and [Guan and Huang, 2026 manuscript, §5](https://arxiv.org/pdf/2609.11637), concerning robustness of decisions under changes of state. No priority claim.

Optical neighbors include [our two-path energy bound](budget-proof.md), [held-over phase after silence](../Retention/tail.md) and [the divided exit](divide-proof.md). The new comparison to evaluate is the transfer of the known infidelity inequality to an unconditional energy measurement at an inverse, without assuming unit brightness or two timing classes. Searched projection margins, classical fidelity, phase and energy measurements, decision geometry and later work. Some material available only as indexed abstracts. No exhaustive citation search.

## Fixed comparison

* Prepare the reference signal with path amplitudes $(\sqrt{p/2},\sqrt{p/2},\sqrt{1-p})$. At that same plane admit **any** classical pulse in the three paths, arbitrary energy, unresolved modes and prior redistribution, independent of the later readout. Either transfer all available energy to a brightest pad, or coherently reverse the specified optics and use calibrated energy instruments at the two unmatched outputs. Compare capped blue payment V with capped unmatched energy R, both in units of the energy of one photon of the reference frequency. Allow varying total energy and empty launches. Seek the sharp constant $d$ in $E R\ge d E V$. Try extending the number of equally weighted blue paths to 1, 2, 3 and 8. Keep the role of the two meters distinct.
* In the primary two-blue test take $p=(1-1/\sqrt3)/2$. Compare the previous 5/8 as a sensitivity, with .1 and .4, holding out .27 and complex phases. Verify analytic maximization independently. Seed 3212000. Compare direct complex field propagation with constrained optimization, explicit extremizers and finite angular refinement. Energy tolerance $10^{-9}$, solver tolerance $10^{-7}$. Include ties, high energies, a setting leak and an uncalibrated return that itself pays only a brightest pad.
* In independent runs of 32,768 launches per setting reject if $d\bar V-\bar R>.016$ with total propagated bias at most .004. Aim for size below .01 and missed rejection below .05 at a mean of .028. Cap both readings at one and include all launches. Simulate actual repeated photon energies, independently thinned at efficiency .96, .000002 independent dark chance per pad per ready window. Retain occupation at each pad, misses and coincidences, 1% pair and vacuum controls. For analog tests model explicit meter errors and direction-dependent loss separately. Seed 3212001. Use simultaneous 99% sampling checks. No inference without independent calibration of the energy response.

## Search ledger

~~~text
n6786  distance to decision boundary multiclass probabilistic classifier Bhattacharyya fidelity nearest distribution different argmax square root probability top two robustness certificate quantum classification
n6787  quantum classifier robustness maximum overlap margin top two probability square roots fidelity closest pure state Weber Zhao 2022 sharp theorem
n6788  quantum hypothesis testing robustness certification pure quantum classifiers largest class probability misclassification distance pA pB lower bound fidelity square roots two largest
n6789  coherent inverse dark port return probability interference efficiency multiport closest energy hidden wave model largest output Born statistics single photon
n6790  quantum optics phase retrieval measured power maximum closest different ordered components fidelity classical hidden field coherence witness splitter power transfer single photon
n6791  stability quantum decision rule robust accuracy bound mixed quantum states arbitrary measurements lower probability argmax certified fidelity independent adversary 2025 2026
n6792  closest distribution reverses order of two probabilities Hellinger fidelity top two hypothesis testing optimal projection simplex Bhattacharyya divergence
n6793  geometric coherence resource theory fidelity pure states maximally coherent state overlap subspace witness classical light intensity interference dark port closeness eigenfunction
n6794  adversarial quantum classification probability fidelity maximum second class square root first sharp certificate quantum neural network Weber 2021 2025
n6795  quantum state adversarial robustness fidelity exact square roots class probabilities argmax nearest decision boundary 2026 multiclass
n6796  which path single photon dark detector interferometer classical field maximum output threat alternative waves dark fraction power reversal quantitative test energy
n6797  distance nearest change point argmax probability distribution Bhattacharyya coefficient Hellinger divergence robustness certificates randomized smoothing top two formula
n6798  quantum classification robustness against adversarial examples fidelity classification pA pB analytical bound square root tighter third class
n6799  Robustness verification quantum classifiers Guan Jordan Lemma 1 fidelity square roots robustness bound pure state maximum probability Guan Ying Q classifier verification
n6800  certifiable robustness quantum classification fidelity sharp bound probability difference square root optimal projector measurement vector overlap trace distance paper pure state 2025 Hellinger
n6801  quantum robustness verification pure-state adversary projector measurement fidelity class probability gap square root dimension 2026 arxiv theorem robustness radius projective readout
~~~

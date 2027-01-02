# 92E · How many of the odd inputs must contain just one photon?

2 January 2027 UTC · [Source 6515743b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6515743b104ed18957941dccaa7b1fa636f6a389) · [Plan](../RESEARCH_PLAN.md)

## How much of the shifted input contains exactly one photon?

Keep the [late binary sign](phasesign.md). Distinguish an odd number from exactly one. Infer a lower bound on the single-occupation probability of the shifted modes from the success rate and an on/off monitor. No source model, photon number cutoff or energy estimate. The reference can be quantum and arbitrarily bright. Test whether high efficiency is always desirable. Seek a sharp bound, identify states saturating it, and check a controlled departure from the ideal sign.

* [Sekatski et al., Eqs. (19)–(25)](twocounters-protocol.md) give lower bounds with a two-counter correlation measurement. [Nair et al., Theorem 1, Eq. (13)](lastsign-protocol.md) supply the parity overlap. [Photon statistics with multiplexed on/off detectors, Eq. (9), Fig. 3](https://arxiv.org/pdf/2503.17480#page=3) treats a linear program for bounds on photon occupations. Compare [PRL 123, 153604](https://doi.org/10.1103/PhysRevLett.123.153604) on reconstruction and [86I](fringecost.md) on interference at a speed limit. The latter needs a frequency cap on each entire sector.
* Here the extra constraint comes from the probability of reading the phase correctly on other trials. Distinguish a calibrated single-mode sorter from the total photon number of all modes exposed to the sign. Probe the unresolved $1,3,5,\ldots$ ambiguity. Searches in accessible indexed manuscripts, later work and experimental literature found no verified identical two-rate inversion. No priority claim.

## Tests

Use [92D's](phasesign-protocol.md) probabilities and sample size as a reference. For a new comparison on independent launches change the monitor efficiency from .80 to .35 while keeping the shifted fraction .43. Include .01, .1, .5 and unit efficiency as diagnostics, deliberately miscalibrated response, odd pulses with three excitations, and a random complex input. Compare direct coherent propagation in number sectors and finite linear programs with increasing truncation against an all-number proof. Check whether small per-photon phase errors on sectors above two matter. Distinguish a response bound on each sector from one applicable even to coherent superpositions. Seed 92005, tolerance $10^{-8}$.

For the .35 setting alone ask whether the single-occupation share exceeds .25. Use two million independent trials per arm, a lower one-sided .9975 exact binomial limit on success and an upper .9975 one on monitor clicks. Apply .001 adverse systematic error per rate. Count every trial with [the same readout](phasesign.md), assign missing guesses zero success and missing monitors a click. Reject at a bound strictly above .25. All other settings are sensitivity checks. Reanalyzing the same trials as two primary tests would require a multiplicity correction.

## Search log

~~~text
site:arxiv.org lower bound single photon probability parity photon number odd probability threshold detector click efficiency Wigner function marginal vacuum detection
site:arxiv.org bound one photon weight Wigner parity number probability single photon Fock fidelity autocorrelation inefficient detector photon number parity odd states nonclassical light HBT Sekatski
site:arxiv.org binary phase shift discrimination single photon number probability certification witness phase discrimination success photon number odd parity lower bound occupation single excitation
site:arxiv.org quantum optics single photon certification phase discrimination coherent BPSK prepare measure nonclassicality overlap Wigner parity lower bound one photon Fock sector random phase measurement
site:arxiv.org detector decoy threshold single photon lower bound linear programming detector attenuation arbitrary photon number verification Fock probabilities analog decoy measurements Kato Tsurumaru
site:arxiv.org tight bounds photon number statistics single photon probability arbitrary number threshold on off varied efficiency detector no truncation 2025
site:arxiv.org energy constraint self testing one photon single excitation probability measurement correlations quantum communication binary phase shifts nondegenerate Fock lower bound
site:arxiv.org measurement device independent witness one photon probability Fock sector distinguishability lower bound single photon BPSK odd even number phase discrimination 2025
"Fundamental limits on determination of photon number statistics" detectors doi single photon probability sharp bounds
"Accurate detection of arbitrary photon statistics" linear inequalities main result DOI few threshold measurements photon statistics photon number
~~~

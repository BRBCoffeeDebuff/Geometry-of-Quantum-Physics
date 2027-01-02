# 92F · How much of the whole pulse contains one excitation?

2 January 2027 UTC · [Source 85697c4e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/85697c4ee40d60f81409d891a80b3caa08feb090) · [Plan](../RESEARCH_PLAN.md)

## The whole pulse, with an unknown phase origin

Move the [92E monitor](oddcount.md) to the entire incident system, including the reference path. On separate launches rotate all these modes by a common independent uniform angle, then imprint the binary sign only on the signal. No record of that common angle goes to the reader. Compare the continuous circle with $K$ equally spaced choices. Can phase discrimination and one total click probability certify a pulse containing precisely one excitation? Let the receiver use any independent phase reference, a purifying memory and an arbitrary measurement. Calibrate a lower bound on the optical modes that the monitor sees. Do not assume that the input is diagonal in photon number.

* [Van Enk, relative phase with weak references, Eqs. (4)–(5)](https://arxiv.org/pdf/quant-ph/0207142#page=1) averages a pair of coherent fields over the global angle. [Cao et al., Eq. (2.7)](https://arxiv.org/pdf/1410.3217#page=5) give the exact residue-class decomposition of discrete phase randomization on coherent inputs. Treat this elementary Fourier projection and [Nair et al.'s parity reduction](lastsign-protocol.md) as prior. [92E](oddcount.md) treats only the shifted subsystem. [86I](fringecost.md) used dynamical speed bounds on number sectors.
* [Single-photon path witnesses](https://arxiv.org/abs/1502.02996) address entanglement with specific measurements. Here allow arbitrary receivers and all source sectors, even when a block contains coherent alternatives at widely separated total numbers. Search covered total number, relative phase decisions, randomized phase choices, optical mode discrimination and witnesses, including indexed follow-ups. No verified identical bound in accessible material. No priority claim.

## Registered checks

Use the fair delayed sign from [92D](phasesign.md) with the reference and shifted input both inside the randomization and monitor. Use its imperfect preparation, readout and .43 splitter fraction. Keep the [92E](oddcount-protocol.md) .35 monitor, now seeing **all** incident modes. Compare $K=2,3,4,8,16,32$ and continuous. Check ideal success one, finite leakage, and .1, .5 and .8 efficiencies. Look for the least total click cost at specified sign accuracy and single weight, first at zero, then with a given single contribution. Include constructive impostors, an independent matrix average over angles, random mixtures, truncation checks and analytic tails. Seed 92006, tolerance $10^{-8}$.

Primary design with independent new trials uses $K=16$ equally spaced rotations and asks whether any single weight is forced. Two million launches per arm. Use one-sided .0025 exact binomial limits on each of success and clicks, adverse .001 calibration per rate including randomization error. Treat missing guesses as failures and missing monitor records as hits, keep all launches. Reject zero single weight only below a certified minimum click rate at the lower success. Forecast missing logs. Compare diagnostics only, no selection among settings for rejection. A hard photon-number cutoff is disallowed as a shortcut to uniformity.

## Search log

~~~text
site:arxiv.org discrete phase randomization phase encoded BB84 photon number modulo coherent states quantum key distribution Cao Zhang Lo Ma parity states single photon component leakage partial phase
site:arxiv.org discrete phase randomization finite phase choices source phase locked coherent states binary phase discrimination relative encoding optimal distinguishability parity vacuum aliasing 2025 2026
site:arxiv.org single photon certification phase randomization receiver measurement device independent generated single photon witness energy relative phase interference untrusted sender quantum visibility vacuum photon number threshold
site:arxiv.org witness single photon entanglement single-rail qubit one click vacuum estimate linear optics threshold detector measurement-device-independent self testing single photon across two modes coherent superposition
site:arxiv.org discrimination phase randomized weak coherent signal photon number vacuum relative phase two-mode coherent reference beams optimal phase decision BPSK phase randomization global phase blocks
site:arxiv.org discrimination binary relative phase distributed phase reference random global phase Helstrom mixed state coherent beams one bit discrimination finite set unknown photon number reference
site:arxiv.org joint vacuum coherence witness click efficiency single-photon weight temporal modes one photon delocalized mixed photon number mod K phase randomization channel parity sign success energy constraints
site:arxiv.org lower bound single photon emissions phase randomisation passive coefficients photon number mod photon detector efficiency coherent attacks distinguishability discrete phases
site:arxiv.org phase reference no superselection relative phase single photon path coherence witness multiple photon occupation untrusted receiver count visibility single photon entanglement verification
site:arxiv.org phase randomized interferometer single photon source certification vacuum count visibility path entanglement single mode detector independent no postselection
~~~

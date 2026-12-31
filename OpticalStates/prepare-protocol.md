# 36W · Which states can the apparatus prepare?

29 December 2026 UTC · [Source dd624c6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dd624c6937b253f18879bac48460ad12a8c45e88) · [Representation](latent-proof.md)

Take positive transmission $a$ in 36V. Is the trace-norm closure of the reachable pre-loss states the entire optical state space in any fixed finite number of modes? Restrict to the same repeatable stretches, rotations, passive networks, calibrated reference waves, vacuum and conditional on/off records. Check the full output table after conditioning, including very high occupations. Success probabilities can be small but must be positive for each requested nonzero error.

## Closest results

* [Jabbour and Cerf, Eq. 6](https://arxiv.org/pdf/1803.10734#page=3) give the exact four-variable generating function for the two-mode squeezer. Setting both output variables to the miss probability gives the binary two-blank kernel of [36V](latent-check.md). Treat this rational formula and the number-difference selection rule as prior. [Loss-tolerant optical amplification](https://arxiv.org/abs/2005.08843) and the [prior screen](latent-protocol.md) cover measurement and heralding. Seek an operator-norm estimate after positive rescaling, including the imperfect auxiliary.
* [Fiurášek et al., Eqs. 23–25](https://arxiv.org/pdf/quant-ph/0304005#page=5), [Aralov et al., Theorems 1–2](https://arxiv.org/pdf/2507.19397#page=3), [Pregnell, Ch. 3](https://arxiv.org/pdf/quant-ph/0508088#page=40) and [36A](rays-protocol.md) already supply conditional synthesis, retrodictive projection and the polynomial constructions. Credit these methods and the entangled-pair remote-preparation identity. [Continuous-variable postselection](https://arxiv.org/abs/quant-ph/0512094) and [non-Gaussian resource theory](https://arxiv.org/abs/1804.04669) address related preparation questions. The remaining issue is whether these particular binary observations with common nonzero inefficiency can approximate the necessary measurements and preparations with no postulated sharp photon counter.
* Searched arbitrary optical state generation, bosonic universality, heralding, conditional projections, interference generating functions, projection via active optical amplifiers, and subsequent work. Some entries accessible by indexed abstract only. No priority claim. This question concerns probabilistic approximation, not efficient computation.

## Frozen tests

1. Use the two-quiet event with an independent blank or a weakly heralded single from 36V. Check whether the rescaled effects converge uniformly to occupation zero and one and whether the entire conditioned preparation survives the limit. If uniform convergence fails, try a trace-norm argument on a specified input. Check vanishing efficiency, zero gain, fixed nonzero dark probability and tails.
2. Demonstrate preparation with phase. Use a pair of parameter $p=.36$, keep one member and interfere the other with a coherent reference of pre-loss amplitude $\beta=\mp i\sqrt p$ on a balanced mixer, sum first, difference second. Test one in the sum, zero in the difference. Replace those tests by the two amplified comparisons. Target the two signs of vacuum plus imaginary single. At $a=.5$, amplitude gain $G=4$ and auxiliary pair parameter $\lambda=.1$, count the joint herald, four blanks and retained-arm quiet at measured displacement $+i/2$. Include every launch. Compare the two signs with the midpoint, absolute bias budget one percent of the gap in each predicted rate and .01 directional risk. All other settings and controls exploratory. Separate preparation probability, conditional fidelity before loss and final readout.
3. Check against independent number amplitudes or generating functions and the ideal projection. Refine occupation cutoff, auxiliary strength and gain separately. Target $10^{-8}$ absolute at convergence. Hold out a different transmission, include phase randomization and choose a smaller error target only after accounting for the raw event price.

## Search ledger

~~~text
n8954  universal quantum state synthesis Gaussian operations heralding single photon inputs arbitrary multimode photon added ancillary projections stellar optical quantum state engineering no number resolution
n8955  continuous variables teleportation projection number comparison via two mode squeezing vacuum probability amplifier on off detector loss bell measurement displaced overlap conditional amplified homodyne sampling
n8956  quantum optics state projection synthesis lossy threshold detectors Gaussian squeezing single photon comparison two mode coherent amplification filter heralded state universal engineering with on off detector
n8957  optical quantum computing Gaussian operations single photon resource homodyne detection universal arbitrary state preparation postselected bosonic loss efficiency double homodyne measurement Fock access
n8958  continuous variable quantum state remote preparation any Fock truncated multimode photon addition projection detector single counts threshold inefficient number resolving conditional projections fidelity squeezed state
n8959  uniform approximation POVMs single photon projection heralded two mode squeezing parametric amplifier inefficiency lossy on off detector synthesize conditional homodyne single photons
n8960  site:arxiv.org universal single mode multimode state preparation Fock states homodyne projection arbitrarily high fidelity photon additions gaussian operations stellar aralov universality linear optics
n8961  site:arxiv.org universal continuous variable quantum computation single photon states and Gaussian operations homodyne preparation teleportation postselection Gaussian resource theory non-gaussian
n8962  site:arxiv.org two-mode squeezed number states SU(1,1) transition probabilities photon-number difference conservation recurrence generating functions beam splitter partial time reversal amplifier Chabaud Cerf
n8963  site:arxiv.org noiseless detection POVM inefficient detectors postselected strong amplification retrodicted states two mode squeezed light herald Gaussian vacuum projection Bell measurement comparison
n8964  site:arxiv.org conditional preparation arbitrary optical quantum states remote arbitrary state using two mode squeezed vacuum projection continuous variable postselection multimode fidelity Fiurasek detection inefficiencies
n8965  site:arxiv.org time reversed photon addition gaussian projection loss tolerant parametric amplifier vacuum projection imperfect detector conditional quantum measurement squeezed two mode fidelity heralded
~~~

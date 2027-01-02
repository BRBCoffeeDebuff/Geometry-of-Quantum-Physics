# 89N · What can a successful two-to-one conversion tell us about energy fluctuations?

2 January 2027 UTC · [Source 8c0be6a4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8c0be6a40fb26ef6356c916a46066017b4c45b32) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and exclusions

On two equal rows of $d$ tone labels, prepare a product of two possibly coherent states with uniform label probabilities. Each tone may support a distribution of energies. A unitary preserves summed frequency. Count fusion into one specified pure outgoing mode per total, recording all failures. Test whether a large forward probability and a small energy mismatch in separate **inverse** trials bound input energy variation, departures from a common slope and sum-dependent offsets. Seek a sharp bound for one bounded mismatch reading, and a mean-square version with a separately justified cutoff. Compare a spread across labels and a spread at fixed labels. Ask if a universal nonzero coefficient or an indivisible amount follows.

## Prior work that narrows the question

* [26M §§2–3](../Fields/energy-proof.md) already rules out obtaining a fixed amount from independent addition of energy laws. Gamma laws pass every link. Exact additive nonnegative energies of the same family are linear when every positive sum is available. An extra scaling comparison can force sharpness there. [71O](twoledgers.md) counts accepted and failed transfers assuming proportional energy and angular generators. [89K](resplit.md) gives the sharp common-slope fit for two deterministic lists. Retain those results. Test the missing link from a measured fusion probability to that fit and to variation within a label.
* [Merkouche, Thiel and Smith, Eqs. 18–21](https://arxiv.org/pdf/2101.06360#page=4), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.103.043711), already identify a resolved upconverted photon with a rank-one two-photon effect and the corresponding downconverted mode. The paper uses a nonlinear optical approximation. Here take the exact adjoint of the entire apparatus as a separate assumption. [Guerreiro et al., Fig. 2](https://arxiv.org/pdf/1403.2084#page=2), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.113.173601), report a heralded sum-frequency experiment with overall conversion efficiency $1.56\times10^{-8}$, far from a near-certain event. Compare [Wang et al., Fig. 1 and Eq. 3](https://arxiv.org/pdf/2401.02738#page=2), [Nature Commun.](https://doi.org/10.1038/s41467-025-63783-7), on resonant coupling of one and two quanta. Neither demonstrates the proposed instrument.
* Credit the mode-count obstruction to the established brightness argument. [Zhang, Hsu and Miller, Eq. 7](https://arxiv.org/pdf/1810.02727#page=3), [Optica](https://doi.org/10.1364/OPTICA.6.001321), [Miller, Eq. 1](https://arxiv.org/abs/2608.12578), 2026 preprint, and [66H](tailcount.md) bound concentration from incoherent inputs. Apply the argument on pair Hilbert space, with the state map linear even when the optical interaction is nonlinear.
* [Chiribella and Yang, Theorem 3, Eq. 37](https://arxiv.org/pdf/1502.00259#page=9), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.96.022327), give the optimal fidelity via energy distributions for pure states under exact energy preservation. [Fuchs and Caves, Eq. 6](https://arxiv.org/pdf/quant-ph/9604001#page=3), public manuscript, give the measurement interpretation of fidelity. The geometric overlap inequality is established. Test what a single inverse ensemble, weighted by observed successes, certifies with imperfect energy matching, multiple totals and independent sources.
* Searched by optical process, linear concentration, asymmetry, probability laws, selection, known forward/reverse comparisons and references in earlier notes. Public versions and some snippets, uneven forward coverage. No priority inference.

## Predictions and registered checks

Conventional one-excitation inputs have sharp $E=\hbar\omega$ after vacuum subtraction and give zero mismatch for an ideal summed-frequency output. They need not convert efficiently. In particular compare coherent uniform waves with independent dephasing on the same rows. Classical fixed-action preparation also satisfies energy addition. Independent classical energies can fluctuate at every label while passing checks of summed distributions. Neither model gets a free map from light to a registered count.

Construct a direct reversible interaction and its inverse by matrix exponentials. Test at least $d=3,5,9$ and held-out 7 with dephasing, a miscalibrated pulse, unequal slopes, offsets, rare hidden energies, coherent work contamination and a zero-coupling control. Break independence or output resolution separately. Measure efficiency on all attempts. Test bounded discrepancy against the overlap limit, compare direct moments to an independent least-squares fit and check a two-dimensional saturation example and random unitaries to $10^{-10}$. Refine the sampling error separately from the matrix calculation. Preselect one precision and rejection scenario, preserve failures and state the narrowest inference.

## Search log

~~~text
site:arxiv.org sum frequency generation two single photons single photon conversion energy Manley Rowe relations independent sources quantum yield fusion process unit efficiency
site:arxiv.org classical sum frequency generation complete conversion independent amplitudes Manley Rowe perfect conversion pulse two photon conversion limit
site:arxiv.org universal Planck constant derivation sum frequency photon energy addition fusion proportionality relative action Manley Rowe
site:arxiv.org convolution semigroup subordinators frequency additive independent energies positive jumps variance subordinator Poisson continuous Gamma time
site:arxiv.org "smoothing transform" fixed point averages two independent random variables nonnegative distribution Laplace transform weighted arithmetic mean
site:arxiv.org fixed point arithmetic average iid variables distributions nonnegative Cauchy stable laws mean independence nonnegative Laplace transform
site:arxiv.org stability of smoothing transform approximate fixed points random variables equal mean law positive Laplace variance rate Kac pooling averages
site:arxiv.org characterization of degenerate distribution by sample mean positive variables equality in distribution Laplace Jensen stability average
site:arxiv.org stability Cauchy random variables approximate fixed point distribution sample mean positive Kolmogorov distance averaging iid distributions stability
site:arxiv.org measurement of quantum optical intensity fluctuations no click probability unbalanced detectors click moments nonclassicality Jensen inequality coherent Poisson
site:arxiv.org no click probability product inequality independent joint photodetection photon statistics classical mixtures Laplace transform variance on-off detectors
site:arxiv.org threshold detector no-click Jensen click counting moment variance intensity hidden action creation photons two independent sources energy conservation
site:arxiv.org "sum-frequency generation" two single photons conversion independent sources upconversion unitarity bound temporal modes efficiency entanglement Schmidt maximum uncorrelated
site:arxiv.org "sum frequency generation" photon pairs maximum efficiency separable entangled photons Schmidt modes projection quantum pulse gate bandwidth time reversal
site:arxiv.org "sum-frequency generation" quantum limit efficiency two photons real up-conversion unitary SFG multimode joint spectral amplitudes independent photons loss
site:arxiv.org "sum frequency generation" entanglement detection energy time Bell state success d frequency bins conversion efficiency dimension bright dark states rank
site:arxiv.org two photon absorption entanglement enhancement spectral modes broadband quantum interference upper bound separable states sum frequency time reversal
site:arxiv.org two photon quantum state joining dimension no go linear optical coupling sum frequency erasure unitarity distinguishability
site:arxiv.org passive combining incoherent inputs efficiency arbitrary modes unitary maximum brightness theorem scattering optical concentration number channels Ky Fan
site:arxiv.org "brightness theorem" wave scattering incoherent input unitary concentration combining Schmidt eigenvalues
site:arxiv.org frequency upconversion bound "independent photons" sum frequency generation Schmidt many modes conversion probabilities entangled photons
site:arxiv.org single photon upconversion input photon pair two photon to one photon deterministic energy sum waveguide cavity Hong Ou Mandel pulse mode
site:arxiv.org "sum frequency" maximum conversion structural bound single bright state quantum nonlinear optics pair to single photon temporal bandwidth
site:arxiv.org no hiding theorem unitary information transfer photon conversion entropy cost erasure pure ancilla thermal energy modes degeneracy erased
site:arxiv.org energy preserving single photon fusion pure target conversion success probability resource theory coherence time translation pure states energy distribution sector overlap
site:arxiv.org probabilistic pure state transformations U(1) asymmetry coherence resource theory time translations energy eigenstate maximum fidelity conversion overlap
site:arxiv.org energy conserving unitary state transformations probability distribution energy eigenstate maximum overlap fidelity pure mixed quantum battery
site:arxiv.org quantum source and detector energy preserving conversion Wigner Araki Yanase quantitative energy distribution outcome concentration coherence pure inputs
site:arxiv.org "sum frequency" "energy conservation" phase matched monochromatic upconversion broadband coherence distinguishable time energy indistinguishability
site:arxiv.org "sum frequency generation" single photon pair pulse shaped independent spectral phase upconversion photon pairs superposition efficiency unitarity 2025 2026
site:arxiv.org "sum-frequency generation" "measurement" Merkouche joint projection photons efficiency 2024 2025 2026
site:arxiv.org collision invariants triad sum frequency approximate Pexider stability L2 energy conservation additive equilibrium independent random energy
site:arxiv.org concentration functions "sum" independent random variables maximal probability atom Kolmogorov Rogozin stability energy
site:arxiv.org "sharp" energy conserving unitaries Hamiltonian mean square error approximate conservation state transition probability uncertainty projections Wigner Araki Yanase
site:arxiv.org "brightness" upconversion sum-frequency generation rank modes concentration bounds coherent combination multi mode mixing frequency
site:arxiv.org "Manley-Rowe" "sum-frequency generation" maximum conversion efficiency energy transfer pump input signals
site:arxiv.org "time reversal" sum frequency generation biphoton wavefunction reversed measurement upconverted distinguishable phase matching time energy reversed photons
site:arxiv.org forward backward quantum tests time reversal survival probability postselection fidelity conditional inverse operation preparation overlap wrong subspace
site:arxiv.org Landau Pollak generalized uncertainty joint probability bound two outcomes angles pure state projectors fidelity triangle
site:arxiv.org "single" "sum-frequency generation" reverse downconversion time reversal energy entangled photons Merkouche two photon detector Schmidt purity limits 2025
site:arxiv.org "Bell" joint spectral amplitude time reversed sum frequency phase matching two photon measurement high efficiency mode projection energy conservation 2026
site:arxiv.org "sum-frequency generation" time reversed HOM interference measure two photon mode reversed SPDC quantum frequency upconversion projection pure
site:arxiv.org near saturation energy-preserving quantum operation overlap total energy sectors fidelity probability approximate energy conservation uncertainty error reverse tests
~~~

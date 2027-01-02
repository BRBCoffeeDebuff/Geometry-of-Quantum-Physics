# 65K · Can we bound a single deposit without destroying the next phase comparison?

31 December 2026 UTC · [Source eb4d4b1a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eb4d4b1a5dafab7bf64506b5c7827d9d97d065d3) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint and narrow target

Try a single probe which adds the incoming total energy and subtracts the final clock energy **before** anyone reads it. Read an outgoing port separately. Seek a finite-resolution bound on the energy retained on each event with bounded hidden heat. Ask if the complete state delivered to the next pulse is preserved when the new readings are ignored. Compare independent recordings of the two terms. Test against [65J](missingheat.md) with its unconstrained hidden output.

* [Roncaglia, Cerisola and Paz, Eqs. (4)–(5)](https://arxiv.org/pdf/1409.3812#page=2), [PRL 113, 250601](https://doi.org/10.1103/PhysRevLett.113.250601), combine amplitudes of equal energy difference using a single probe. [Ahmad and Smith, Sec. II, coupling after Eq. (3)](https://arxiv.org/pdf/2111.15470#page=2), [PRA 105, 052411](https://doi.org/10.1103/PhysRevA.105.052411), cite that work as Ref. 5 and consider finite localization and interaction duration. Take the two couplings and difference measurement as established. Here the outgoing system touched on the second pass is only the continuing clock. The output is used again, and our digital bins idealize the coherent controls. The [2017 experimental report](https://doi.org/10.1038/s41467-017-01308-7) appeared in search but the publisher page was inaccessible.
* [Janzing, Theorems 1–2](https://arxiv.org/pdf/quant-ph/0407144#page=10), [JMP](https://doi.org/10.1063/1.2142839), resolves time-covariant maps by energy transfer. [Kwon et al., Fig. 1 and definition of total dephasing](https://arxiv.org/pdf/1711.03395#page=2), [PRL 120, 150602](https://doi.org/10.1103/PhysRevLett.120.150602), distinguish within-energy coherence from coherence between totals. [Perarnau-Llobet et al., Secs. I–II](https://arxiv.org/pdf/1606.08368#page=2), [PRL 118, 070601](https://doi.org/10.1103/PhysRevLett.118.070601), rule out a universal positive work measurement satisfying two requirements. Here energy is conserved, independently stored outputs commute and we do not assign a definite initial color to a superposition.
* [Swordy et al., abstract and Fig. 1](https://arxiv.org/pdf/2611.17350#page=2), preprint, compare sensor designs to reduce phonon escape. A resolution or mean collection efficiency is insufficient to guarantee a bound on every trial. The added restriction on unobserved heat needs independent evidence. Searches covered clock and work, relative phase, energy selection, photon losses, coherent probes and later citations in accessible indices. No priority claim.

## Before the calculation

Use the three-pulse preparation, geometry and contrast score of [65H](nextsign.md). Keep all signs and labels, and allow the [65J](missingheat.md) allocation of 1 or .25 to a fresh meter. Include hidden heat $x/2$ within a proposed .10 gap-unit allowance and measure all other escaping energy. Use bins .05 gap units wide and a degenerate counter. Compare coherent subtraction with two actual records and with no added probe. Hold back a mismatched .08 grid and a large invisible heat channel. Check event coverage and the full final clock under each history independently of the proposed formula, tolerance $10^{-9}$. Refine the offset grid separately.

The quantum comparator propagates every pointer and energy amplitude. A classical network on the joint modes gives intensity weights. One settled event requires a separate readout rule. Use seed 65011 and 20,000 independent triples per implementation. In the aligned design test mean adjacent contrast below .38 and, for the device advertised to keep one unit, first-event balance above .65 on fewer than .85 of triggers. Allow .01 bias per score including invalid records scored zero. Test the controls against these same thresholds. Count both primary errors. No inference of action from a frequency-dependent gap without a separate source calibration.

## Search log

~~~text
quantum thermodynamics measuring total energy global dephasing local coherence internal coherence relative phase two qubits work locking energy eigenspaces Page Wootters
site:arxiv.org nondemolition measurement total energy dephasing phase between pulses calorimetry which path photonic energy conserving interferometer remaining clock
two point measurement scheme total energy distribution quantum heat missing energy calorimetry initial coherence measuring energy quantum work no-go theorem
site:arxiv.org measuring energy conservation hidden heat calorimeter single events finite resolution losses bound photon detectors energy photon escape calorimetry
site:arxiv.org quantum reference frames conserved total number relative phase measurements nondestructive group averaging sequential repeatability clock correlations
site:arxiv.org "Clock-Work" internal coherence single-shot total energy dephased state
site:arxiv.org work locking thermal operations dephasing Lostaglio Korzekwa relative time coherence degeneracies
site:arxiv.org relative phase twirling total photon number degeneracy Bartlett Spekkens phase reference interferometry joint state accessible observables
site:arxiv.org measuring work coherent quantum systems collective measurements no-go Perarnau-Llobet positive energy statistics measuring quantum work
site:arxiv.org single photon calorimetry missing energy outdiffusion photons hot electron phonon energy loss detector resolution optical calorimeters tungsten transition edge sensor incomplete energy collection
"internal coherence" "clock" thermodynamics total energy coherence Kwon reference frame 2024 2025 2026 energy superselection relational time
site:arxiv.org measuring total energy degeneracy sequential coherences single qubit reference frame "total energy" clock work locking cumulative
site:arxiv.org energy preserving instruments path distinguishability fringe visibility Englert which path marker information overlapping pointer interference joint measurement
site:arxiv.org partial which time information temporal distinguishability visibility time-bin interferometer measurement energy conservation relative phase
Roncaglia Cerisola Paz measuring work with a single projective measurement two coupling ancilla difference spectra
site:arxiv.org quantum pointer weak work measurement quantum work meter Talkner arbitrary state difference total energy ancilla projective
site:arxiv.org successive measurements full counting statistics nondestructive change conserved quantity unmeasured calorimetry energy probe pointer two interactions cancellations
site:arxiv.org measuring sum nonlocal observables without disturbing Aharonov Albert modular sum nondemolition quantum entangled meters photon
site:arxiv.org measuring work single shot work distribution qubit single photon energy difference quantum work meter ancilla experiments 2025 2026
"Work measurement as a generalized quantum measurement" Roncaglia measuring energy change coherence full counting statistics 2025 2026 ancillas
site:arxiv.org energy transfer decomposition dilation Kraus operations covariant Janzing "energy" measured exchanged energy environment definite shift
site:arxiv.org non destructive measurement energy change interfering trajectories same work full counting energy detector pointer work coherent histories finite resolution
~~~

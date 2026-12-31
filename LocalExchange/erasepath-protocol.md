# 67C · How much light survives a filter that removes the delay clue?

31 December 2026 UTC · [Source 8db75a3f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8db75a3fc1c780d6b274d3b026a2bc0dd288dff4) · [Plan](../RESEARCH_PLAN.md)

## Literature and scope

Take the three *static* phase choices of [66W](watchedtap.md) and the arm delay of [66Z](earlypiece.md). Let the complex field at each final lamp first pass through a fixed linear contraction, with no access by that lamp to the rejected modes or the control. Require exact equality of the accepted fields in its two tests. Optimize ideal one-photon disagreement. Distinguish one calibrated delay, uncertain delay throughout an interval, and time-invariant optics. Compare the translating envelope model with a physical frequency spectrum bounded below. Check what the answer implies for the [deadline proposal](beforetail.md).

* [Raymer and Banaszek, Eq. (11)](https://arxiv.org/pdf/2008.09280#page=5), [Optics Express](https://doi.org/10.1364/OE.405618), specify the ideal coherent mode filter. [Patel et al., Fig. 5](https://arxiv.org/pdf/1205.4346#page=3), [PRA](https://doi.org/10.1103/PhysRevA.86.033809), demonstrate increased two-photon visibility by single-mode filtering. A normalized transmitted shape can still have an input-dependent amplitude and phase. We require equality including both and charge all lost trials. See the related [63J screen](fixed-protocol.md) for the difference between mode projection and time-invariant reception.
* [Hegerfeldt, Theorem 2](https://arxiv.org/pdf/quant-ph/9809030#page=6), Annalen der Physik 7 (1998), treats expectations of positive operators under semibounded generators. [Gulla and Skaar, discussion after Eq. (9)](https://arxiv.org/pdf/2008.07483#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.126.073601), address realizable pulses. See also their [2026 review preprint, Theorem 1, Eq. (14)](https://arxiv.org/pdf/2610.30473#page=7) with [journal DOI](https://doi.org/10.1103/wxqn-hj7x). Their Paley–Wiener argument already forbids an exact front for a nonzero square-integrable positive-frequency amplitude. [63X](depthfilter.md) applies boundary uniqueness to a filter transfer function. These standard results, and orthogonal projection to remove known interference, are prior work.
* The narrower check is how an exact common complex amplitude fares in the monitored triangle. Searches included timing estimation, spatial nulling, subsequent photon localization and filtering work. Access via public indexes and versions above, with no claim of priority.

## Independent checks chosen before calculation

Units are one pulse width and its inverse. For unit rectangular envelopes compare delays throughout $[0,D]$ at $D=0,1/4,1/2,1,2$ and held-out $3/8,11/8,9/4$. Compare a constant integrating mode and a matched prompt reader, include a tiny parallel phase error, and check the best analytic throughput by elimination on two nested time partitions, tolerance $10^{-9}$. Require pointwise amplitude agreement on independent interior delays. Compare propagation through the full mixer to the score from the common field and distinguish ideal inference from hardware feasibility.

For a unit-width flat band in cycles per unit time, compare centers 1, 10 and held-out 25, with and without phase compensation. Test fixed delays .01, .001, .0001, .00001 and the exact zero, refining spectral quadrature separately. Use tolerance $10^{-8}$ against the fixed-delay prediction. Keep a failed numerical method if cancellation is visible. Compare exact matching at a finite grid of delays to one extra delay and to matching over an open interval.

Primary illustration uses the ideal rectangular model with $D=1/4$, the [66W count assumptions](watchedtap.md), seed 67003 and 30,000 independent launches, uniform choices. Count all eight patterns plus a separate flag for detected light in the rejected modes. Reject the matched-input local premise for mean disagreement above .71 with a separately justified .015 bound on adverse bias. A lossless reference monitor for rejected light is inaccessible to the early readers. Calibrate relative phase, dispersion, gate efficiency and setting leakage independently. Even a small unmatched component might invalidate the premise.

## Search log

~~~text
site:arxiv.org interferometer erase path information optimal temporal mode filtering delay coherent quantum eraser projection no postselection
site:arxiv.org optimal passive filter efficiency temporal mode projection time delayed pulses identical output quantum pulse gate distinguishability modes
site:arxiv.org optimal linear operator erasure coherent state amplitudes equalizing different wave packets gram matrix probabilistic pure state transformations
site:arxiv.org contextuality loophole interferometric mode filters erasure operational equivalences Specker triangle disjoint events detector mode mismatch
site:arxiv.org temporal mode projector passive interferometer orthogonal waveforms linear mode sorting counter pulse quantum 2026
site:arxiv.org single photon quantum eraser time delay spectrally filtered visibility temporal distinguishability efficiency erasing displaced input pulses
site:arxiv.org optimum beamforming null steering projection orthogonal steering vector maximal desired response norm projection matrix nulling removal interference
site:arxiv.org "Erasing quantum distinguishability" single-mode filtering 2025 2026 photon filtering quantum eraser temporal gate
site:arxiv.org "time-frequency optical filtering" quantum pulse gate matched delay coherent temporal modes single photon projector 2025
site:arxiv.org temporal modes "matched" interferometer classical bound indistinguishability sorting odd even two translated waveforms SLIVER symmetric antisymmetric modes projection pulses
site:arxiv.org bandlimited time shift nuisance orthogonality translates open interval constant overlap quantum positive frequencies Hardy uniqueness theorem delayed wavepacket positive energy
site:arxiv.org single photon positive frequencies wave packet strict localization Hegerfeldt no photon before detector time Paley Wiener
site:arxiv.org interval of translations completeness positive frequency time shifts span analytic continuation cyclic vectors Reeh Schlieder one-particle
site:arxiv.org "flat top" beamforming constant response delay uncertainty rectangle pulse optimum constrained filter time shift plateau gain
site:arxiv.org "Hegerfeldt" localization positive energy wave packets photon finite time vanishing both quadratures strict localization single photon positive frequencies theorem Gulla
site:arxiv.org "strictly localized" photon single photon state Gulla positive frequencies Paley Wiener approximate states
site:arxiv.org Hegerfeldt positivity energy lemma instantaneous spreading on interval analytic continuation reflection principle
site:arxiv.org "strict localization" photons 2025 tails photon single photon finite interval Gulla Skaar 2026
site:arxiv.org single photon time estimation delay bandwidth carrier phase known Fisher information second moment variance frequency time measurement optical
site:arxiv.org optimal passive filter nuller suppress bright star interfering wideband wave packet delay erasure stellar interferometer orthogonal projection temporal
site:arxiv.org temporal-mode filtering distinguishing pulses remove arrival shift first derivative projection erasure single photon phase coherence
~~~

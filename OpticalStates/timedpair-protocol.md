# 40W · Can the counters stop listening?

29 December 2026 UTC · [Source e23e130](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e23e130cc60f367d751f58eba49c6c7125337883) · [Plan](../RESEARCH_PLAN.md)

## Prior comparison

[40V](visible.md) bounded the cost of a low-frequency cutoff but used a complete time record. Check a passive causal filter and a finite measurement window with an independent clock. Seek a lower bound on actual two-counter coincidences. Distinguish the causal filter from the physical locality of the detector's time observable.

* [The time-dependent spectrum of a single photon and its POVM, Eqs. (47)–(48)](https://arxiv.org/pdf/1705.09033#page=6) treats an interval after filtering. [Time-frequency optical filtering, Eq. (29)](https://arxiv.org/pdf/2008.09280#page=8) gives the frequency-then-time kernel. [Theory of frequency-filtered and time-resolved N-photon correlations, supplement on the one-photon spectrum](https://arxiv.org/pdf/1203.6016#page=13) provides the many-photon context. [Realistic detection](https://arxiv.org/pdf/quant-ph/0206125#page=1) explicitly includes inefficiency and dead time. Treat these readout tools as standard. They do not by themselves supply a finite observation time for the octave example.
* The [40V screen](visible-protocol.md) covers the inclusive inelastic spectrum. [40Q](sheettime-protocol.md) covers timing and ideal gates, and [40S](earlyshare-protocol.md) the difference between positive-frequency signals and local interventions. A Fourier second moment from a squared derivative, a tail bound by that moment and a union bound on misses are prior tools. Look for sufficient regularity of the full outgoing amplitude even though the junction has features down to zero frequency.
* Screened passive filtering, propagation and arrival observables, finite time and spectral uncertainty, scattering pulses, current detection, detector dynamics and the published inelasticity calculation. Public manuscripts, selected abstracts, incomplete forward links. No priority claim.

## Fixed design

Use the exact 40U unitary at $\theta=\pi/12$. Keep the support $[0.999,1.001]$ and the 40V splitter and receiver efficiencies. Prepare a real normalized sine arch vanishing at both ends on that interval, with zero spectral amplitude outside. Its changed intensity is allowed by the uniform 40U bound. Set the time origin at its reference center. Apply two identical high-pass stages in series, each of transfer $k/(k+i\kappa)$, $\kappa=0.004$ in reference units, with Fourier propagation $e^{-ikt}$. Use independent vacuum loss ports, a balanced splitter, flat 80% counting efficiency after the filter and ideal arrival readout. No hard spectral cut at the instrument. Reference 40V's visible range to give an efficiency floor. Keep both counters open for $|t|\le200000$ inverse reference units. Fail any invalid event. No conditional heralding.

Seek a rigorous probability loss bound and a remaining coincidence floor of 0.15 or more. Use 0.005 bias and a midpoint threshold for one primary test against zero ideal coincidences. Size and miss each at most 0.01 via Hoeffding, conditional on calibration. Check a doubled window and a delayed preparation at identical spectral intensity. Test the uniform sharp-edged pulse, look for any divergence, and compare with a whole transmitted excitation. Do not infer a lower count from a mean alone.

Check signs and normalization by propagating filter impulses and the one-quantum response independently. Compare time second moments or a strict lower estimate under truncation with differentiated spectral norms. Test the inelastic part on a resolved subset or a converged quadrature including the spectator. Vary pulse, spectator and time resolutions separately, seek $10^{-5}$ relative agreement on smooth pulse checks and use elementary inequalities for the actual decision. Document missed events, clock and material assumptions.

## Queries

~~~text
1 site:arxiv.org finite measurement time single photon inelastic scattering spectrum temporal gate soft modes photon wavepackets time-dependent two photon quantum impurity input output finite detection time
1 site:arxiv.org chiral current local detection response time single photon Landau Pollak positive frequency signal arrivals finite bandwidth POVM inefficient time count operator
2 site:arxiv.org time resolved photon counting detection POVM bandwidth frequency aperture filter field arrival time photon detector pulse quantum wavepacket filtered finite time intensity
2 site:arxiv.org exact photon number measurement in finite time interval optical detection prolate Fourier truncated measurement efficiency operator Slepian photon counting
3 site:arxiv.org positive frequency signal timing tails photon detection spectral phase first order coherence gate energy bounds Fourier modulus translation difference error classical probabilities
3 site:arxiv.org time dependent inelastic spectrum scattering single photon wavepackets detection time optical homodyne S matrix output cross section microwave down conversion photon soft modes
4 site:arxiv.org time-frequency measurement limited time localized band detector clipping frequency resolution finite time measurements Hegerfeldt causality Glauber detectors signal arrival memory
4 site:arxiv.org frequency filter finite time measurement photodetection boson detection time causal filter photodetector response nonlocal idealized measurement quantum optics output wave packets
5 site:arxiv.org quantum photodetection finite time gate normally ordered no click multimode projection coherent wait counting detector efficiency spectral filtering detection quantum state tomography
5 site:arxiv.org single photon counting full statistics finite bandwidth frequency measurement time resolved number detector continuous field operator POVM
6 site:arxiv.org time limited Fourier transform tails Sobolev translation bound sinc uncertainty Bessel absolute first moment waveguide emission finite detector photon time waveform
6 site:arxiv.org Landau Pollak energy time single photon finite measurement time bandwidth detection transition trace norm disturbance photodetector filtering spectral window wave packet
7 site:arxiv.org 'Inelastic decay from integrability' photon emission arrival time difference wave packet scattering probability finite time detectors frequency gate time delays photon number
7 site:arxiv.org input output quantum light time dependent mode correlation function photon scattering single photon inelastic time domain shape artificial atom dynamics
8 site:arxiv.org time frequency limited functions quantum photonic detector time gating finite time bandwidth Slepian soft tails detector effects causal filters sequential spectral then temporal measurement photon
8 site:arxiv.org identification bad filter non causal frequency cuts pulse switching photodetection causal model realistic photodetectors on off time modes detector integration
9 site:arxiv.org time of arrival photodetection filter high pass regularization infrared arrival distribution time variance positive frequency second moment duration switching energy derivative spectral amplitude quantum optics
9 site:arxiv.org time moments finite time window photodetection probability tail derivative spectral phase wavepacket Parseval group delay photonic pulse variance
10 site:arxiv.org time resolved photon counting microwave photon frequency distribution soft infrared photon number filtered positive photon spectra temporal width inelastic scattering integrability
10 site:arxiv.org measuring photon number above threshold finite duration causal bandpass filters two photodetectors filtered photon correlations finite time multiple detection positive operator
11 site:arxiv.org few photon wavepacket scattering filter transfer time bandwidth filter inverse operator highpass bandpass passive photon causal detection estimate moment input output quantum network
11 site:arxiv.org first order coherence single-photon time-resolved arrival distribution counting operator second moment time variance Wigner Smith integrated transmission scattering group delay finite wavepacket
~~~

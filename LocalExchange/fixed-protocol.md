# 63J · Can fixed optics and direct counting separate the returning waves perfectly?

31 December 2026 UTC · [Source f37c91f0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f37c91f0495087e0c5f8a1499d1eb86350d8cb97) · [Plan](../RESEARCH_PLAN.md)

## Scope and literature checkpoint

Start with the [63G](scatter.md) and [63H](beam.md) outputs, one normalized excitation, vacuum in unused inputs. Allow a common causal time-invariant linear passive receiver with arbitrarily many output ports and ideal time-resolved counting. Include every arrival and all missed launches. The receiver cannot mix with a prepared external oscillator, second photon or active synchronized drive. Compare port totals, port plus arrival time using a supplied launch reference, and the mathematical mode projection. Check whether compact temporal support of the incident mode and the special relation of the output amplitudes force both signs to be present at some of the same times. Try a fixed-delay interferometer for a quantitative comparison.

* [41V](../OpticalStates/blind-protocol.md) covers orthogonal waves with identical time and frequency distributions and the added projection. [58G](../OpticalStates/sixdelays-protocol.md) and [Raymer and Banaszek, Fig. 1](https://arxiv.org/pdf/2008.09280#page=2) distinguish stationary filtering from time-dependent mode selection. [The time-dependent spectrum of a single photon, Eq. 1 and following sections](https://arxiv.org/pdf/1705.09033), [PRA 96](https://doi.org/10.1103/PhysRevA.96.033834), explicitly describes passive frequency filters with subsequent time readout. The port-total obstruction is elementary Parseval theory.
* [Coherent ultrafast measurement of time-bin photons, Fig. 1a](https://arxiv.org/pdf/1306.1250), [PRL 111](https://doi.org/10.1103/PhysRevLett.111.153602), describes isolation of the interfering bin of an unbalanced interferometer. [Frequency encodings, Fig. 1, pp. 2–3](https://arxiv.org/pdf/2007.07386#page=2) uses passive networks and projects with a narrow detection window. These are relevant to the risk of discarding edge arrivals. [Programmable mode sorting](https://arxiv.org/pdf/2410.03606), [Optics Express](https://doi.org/10.1364/OE.544206), and [61G's references](leakage-protocol.md) allow a quantum pulse gate, a different operation.
* Test the special differential relation of the two compactly supported scattering outputs after **any** common causal filter. Count uniqueness of solutions of linear differential equations and one-photon scattering theory as prior. Indexed searches and citation trails were selective. No priority claim.

## Fixed comparisons

Use 63G's original pulse at unit separation. Compare the ideal mode projection with a balanced two-path network, one static relative phase, one delay. Compute the best decision from port and registered time. Optimize the delay analytically for this family, compare a direct delay grid, a different causal propagation method from the incident envelope and an independent likelihood calculation. Primary apparatus delay $T/3$, phase $\pi/2$. Hold out $T/5,T/2,0.8T$ and include zero delay, no relative phase, loss, a clock offset and conditioning on just the overlap. Require probability conservation and analytic versus numerical agreement to $10^{-8}$ after refinement. Count tails. Compare ordinary mode-power and single-excitation predictions.

Primary observable is correct-vote frequency for each gap, and first-port frequency for each gap with time ignored. On 10,000 independent launches per gap, systematic error at most 0.01 per rate, reject a calibrated rate if any discrepancy exceeds 0.035. No selection of time bins using measured data. A failure of a specific receiver is not a bound for all stationary networks.

## Search log

~~~text
site:arxiv.org temporal mode discrimination orthogonal photon pulses time stationary passive filters time resolution linear time invariant impossibility
site:arxiv.org orthogonal time bins superposition measurement unit success passive linear optics interference lack time reference unbalanced interferometer passive optical network
site:arxiv.org time invariant filters temporal mode demultiplexing linear sorting temporal modes pulse power same spectral intensity passive quantum pulse gate 2026
site:arxiv.org Pauli partners time frequency phase retrieval compactly supported perpendicular signals discrimination dispersion time domain filtering
site:arxiv.org time translation covariant POVM classification pure states optimal discrimination time resolved measurement equal spectrum phase invariant receiver
site:arxiv.org time bin passive linear optics perfect discrimination zero-error states detection passive limit measurement time resolved multiple interferometer modes single photon qubit
site:arxiv.org stationary causal filters arrival-time counting discrimination single photon temporal mode detection time frequency resolved quantum pulse shaping spectrotemporal
site:arxiv.org time-frequency mode sorting passive fixed linear time invariant filters photon counting arrival time optimal temporal mode selectivity orthogonal waveforms causality vanishing theorem
site:arxiv.org interferometer time-bin phase measurement passive multi-arm arbitrary delay single-photon lossless deterministic X basis active switch time resolving passive success
site:arxiv.org linear time invariant filter equations disjoint support outputs differential inequality same power spectrum phase recovery single photons distinguishability
site:arxiv.org Hardy uniqueness semibounded Hamiltonian nonzero almost everywhere positive energy wavefunction arrival detection Hegerfeldt
site:arxiv.org time-dependent electromagnetic sensing orthogonal Pauli partners disambiguation convolution filters phase shift detection 2026
site:arxiv.org "arbitrary" single photon time frequency "passive" mode projective measurements passive time stationarity filtering gate cascaded sorting cavity 2026
site:arxiv.org interferometric measurement distinguish two single photon temporal wave packets phase delay spectral shearing phase retrieval interference delay carrier
~~~

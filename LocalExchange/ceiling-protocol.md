# 62H · What can a single late energy reading already exclude?

31 December 2026 UTC · [Source 0f040801](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0f040801850646717d074ecb249cc9330eb08aa1) · [Plan](../RESEARCH_PLAN.md)

## Scope and screen

[62G](two-times.md) excluded a large late high-band rate from a small early departure rate. Remove the early reading. Use only the occupied width of the generator and the high-band threshold of the compressed receiver, initially empty. Test the probability ceiling suggested by trace distance, whether all arrivals must be in the measured band at equality, and which of the two comparisons is stronger on the same data. Check signed lower frequencies. Do not infer a bandwidth cap on a measured state without justifying that it belongs to the occupied spectral subspace.

* [Fuchs and van de Graaf, IEEE Trans. Inf. Theory (1999), Eq. 46](https://arxiv.org/pdf/quant-ph/9712042#page=17), [DOI](https://doi.org/10.1109/18.761271), give the standard state distance and fidelity bound. For two pure states the upper bound is equality. Bounding any spectral-range measurement by that distance is standard. This is the simplest comparator, with no priority claim.
* [Information Transfer Fidelity in Spin Networks, Quantum Inf. Process. (2015), Eq. 4](https://arxiv.org/pdf/1408.3765#page=6), [DOI](https://doi.org/10.1007/s11128-015-1136-4), bounds transition probabilities in terms of all spectral projector overlaps. [Bounds with respect to readout time, Theorems II.1–2](https://arxiv.org/pdf/1510.05550#page=3) considers readout errors near transfer. These require different network or timing information. [Earlier leakage screen](spectrum-protocol.md) addresses separated bands. We need only the occupied width and the compressed energy threshold here. Access to citations and later work was selective.

## Comparison before computing

Use the 0.8 threshold, 0.09 early departure and 0.30 late high-band rate of 62G. Test a second hypothetical 0.43 late rate and 0.45 early rate at the same bandwidth and delay calibration. Retain the same systematic allowance 0.002 and sampling radius 0.008 per rate for 100,000 independent launches per group. Give a common error budget if both studies are used. Check known two-mode saturation analytically and by direct propagation, signed and positive dense spectra, a decoupled outlier, a readout that mixes occupied and unoccupied energies, and an underreported bandwidth. Tolerance $10^{-9}$. Determine the crossover using the binary form of the earlier test under its own hypotheses.

## Search log

~~~text
site:arxiv.org maximum transfer probability two quantum states different energy expectation diagonal potential spectral spread fidelity determinant strong cospectrality bounds
site:arxiv.org bound maximum transition probability difference diagonal entries Hamiltonian spectral width spin networks state transfer fidelity maximum upper bound ratio potential detuning
site:arxiv.org "pretty good state transfer" quantitative bounds noncospectral vertices fidelity total variation spectral measures
site:arxiv.org Fuchs van de Graaf inequalities trace distance fidelity expectation values distinction observable norm quantum speed limit Bures angle
site:arxiv.org quantum transfer upper bound "information transfer fidelity" Hamiltonian diagonal spectral projection potential detuning transfer probability ITF spin
site:arxiv.org eigenvalue distributions distinguishability fidelity variation difference means sharp distributions variance Nishiyama Hellinger
site:arxiv.org quantum observable difference expectation fidelity variance states inequality Fleming Bhattacharyya nonorthogonal Aharonov Vaidman 2026
"Information Transfer Fidelity in Spin Networks" DOI
site:arxiv.org sharp fidelity "expectation values" trace distance upper bound observable spectral range two pure states difference energy upper bound
site:arxiv.org "trace distance" "spectral diameter" expectation quantum observables bound variance quantum states
site:arxiv.org quantum state transfer "eigenvalue spread" diagonal entries transition probability direct tight bound detuned couplers symmetric
"Fuchs" "Cryptographic distinguishability measures" 1999 DOI
site:arxiv.org "transfer" "bounds" "fidelity" graph quantum spectral measure pretty good state transfer state energy barriers 2026
~~~

# 62E · How strongly must a detuned junction couple to its two entrances?

31 December 2026 UTC · [Source 3eb6f2ce](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3eb6f2ce31ef03d88a216462664b609eb884277a) · [Plan](../RESEARCH_PLAN.md)

## Scope after the first design

[62D](late.md) supplies a family of exact solutions at fixed energy splitting. Ask whether its weak-coupling endpoint gives a sharp infimum on the Euclidean norm of the two couplings **even without minimizing the transmission between entrances**. Keep the Hamiltonian diagonal $(0,1,0)$, no direct link between entrances, two real positive constant couplings and a freely chosen single time. Prescribe the two leaf populations $a,b$ after launching the center. Reciprocity gives the entrance-to-center rates. Use conservation of the first two moments of the full generator. Compare with using the first moment alone. Test exact attainment via the signs of the eigenphases at the limiting reflection.

## Screen

* [Marvian and Lidar, PRL (2015), Eq. 2](https://arxiv.org/pdf/1505.07850#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.115.210402), control leakage relative to a gap using the interaction norm. [Robust quantification of spectral transitions, PRA, Theorem 7](https://arxiv.org/pdf/2505.19904#page=7), [DOI](https://doi.org/10.1103/j44p-13j7), treats general perturbed spectra. The stronger information sought here is a joint boundary for a specified pair of populations at any time in a fixed three-site topology.
* [Quantum velocity limits for multiple observables, Eqs. 10 and 12](https://arxiv.org/pdf/2305.03190#page=3), manuscript version consulted, already uses conservation to tighten bounds on rates. [Andrews, PRA (2007), Eqs. 5–7](https://arxiv.org/pdf/0705.1823#page=1) uses moments of an energy distribution. We use moments as exact constraints on the final state rather than estimating its speed.
* [Kempton, Lippner and Yau, QIC (2017), Corollary 2.2](https://arxiv.org/pdf/1611.02093), [DOI](https://doi.org/10.26421/QIC17.3-4-7), and [62D's screen](late-protocol.md) cover the established spectral parity method and the identical split Lambda Hamiltonian. The previous three-port lower bound is prior. We are testing the coupling infimum, finite-time attainment and operational stability. Selected searches include more recent transition bounds. Coverage is incomplete and no originality is asserted.

## Design before the numerical test

Check against arbitrary constant contacts by direct matrix propagation and moment residuals, and a separate minimization over output phases and couplings. Include two exact rational spectra, one with odd relative gap integers $(1,3)$ and one with mixed parities $(1,2)$. Examine finite-time approach to the second, half-populated or decoupled controls, long excursions, the $a+b=1$ obstruction and changed diagonal. Compare to [62D's saved results](late-data.csv). Use $10^{-9}$ for exact identities and $10^{-7}$ for independent minimization. Preserve any failure of a proposed bound to be a minimum.

For a finite test at fixed contact choose the center input, count both leaves and include the central remainder and losses in all 50,000 launches. Preselect the hypothetical rates $(0.64,0.16)$ and an independently calibrated coupling-norm ceiling 0.27 splittings. Use per-rate absolute bias 0.005 and sampling radius 0.01. Reject the stated Hamiltonian class if the entire simultaneous region needs a larger norm. This tests the hardware assumptions. Standard quantum and classical wave calculations both conserve these generator moments.

## Search log

~~~text
site:arxiv.org off-resonant transfer gap bound probabilities maximum coherent coupling detuning Hamiltonian energy variance conservation speed limit 3-level
site:arxiv.org perfect state transfer detuning defects potentials energy expectation coupling bound nondegenerate three level lambda maximum transfer
site:arxiv.org unitary matrix for lossless three-port reciprocal beam splitter minimum crossing probability coupling coefficient detuned fixed Hamiltonian graph design
site:arxiv.org optimal constant Hamiltonian coupling strength for population transfer three level probability bound energy variance quantum speed limits
site:arxiv.org almost perfect state transfer path with potentials graph three vertex loops arithmetic spectral ratio obstruction coupling minimum weighted
site:arxiv.org leakage bounds quantum systems detuned Hamiltonian induced norm constant dynamics finite energy penalty Marvian Lidar operator spectral projection
site:arxiv.org "coupling strength" "perfect state transfer" lower bound fixed Hamiltonian site energies quantum speed limit coupling bound weighted chains
site:arxiv.org "Hamiltonian" minimal time independent norm "constant" quantum state transfer arbitrary probability spectral bounds 3-level saturation
site:arxiv.org "tritter" "orthostochastic" generator reflection three mode realization coupling strength bound
site:arxiv.org quantum channels Hamiltonian reconstruction target transition probabilities amplitudes energy bound perfect transfer spectrum weighted adjacency constant time
site:arxiv.org quantum inverse problem Hamiltonian given transition probability matrix at one time complex phases symmetric matrix low dimensional arccos tridiagonal 3-level endpoint
site:arxiv.org "Quantum speed limits for leakage" "DOI" 2015 unitary population
"Perfect state transfer on graphs with a potential" arxiv DOI Kempton condition
"Quantum speed limits for leakage and decoherence" doi Physical review
"Robust quantification of spectral transitions" DOI perturbations 2026
"Kempton" Lippner Yau "perfect state transfer" DOI 2017 graph potential
site:arxiv.org autonomous Hamiltonian transfer target state minimum energy expectation eigenstate transfer cosine variance bound quantum brachistochrone control fixed couplings 2026
site:arxiv.org minimum norm couplings "energy moments" probability transfer quantum walks three site inverse problem populations equal moments cospectrality conservation
site:arxiv.org Hamiltonian state transfer "first two moments" lower bound arbitrary target state time independent Hamiltonian probability transfer cospectral
site:arxiv.org strength detuning "Lambda system" optimal transfer probabilities arbitrary lower bound conservation moments constant Hamiltonian detuning three levels invariant
site:arxiv.org speed limits population leakage quantum "energy moments" block spectral transitions finite Hamiltonian
site:arxiv.org speed limits with invariant observable conservation probability flux quantum transition probabilities bound three-state path coupling lower limit
~~~

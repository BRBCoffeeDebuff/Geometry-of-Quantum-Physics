# 41T · Can the spectrum alone set the interaction cost?

29 December 2026 UTC · [Source 9cf9e26](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9cf9e26ddab57627846f7977247be0592b80a64c) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Take one pure traveling density quantum on the open line as in [41S](lastterm-proof.md). Include the complete probability density of angular frequency, with a calibrated clock scale and known pulse family. Does it determine the [41Q](oneangle-proof.md) preparation cost, the integrated spectral half-width in units of $\hbar$? The width of the interaction spectrum is a property of the driving Hamiltonian. The wave spectrum is a different measurement.

* [Grohs, Koppensteiner and Rathmair, Theorem 4.8](https://arxiv.org/pdf/1901.07911#page=31) review the Akutowicz–Walther–Hofstetter classification by reflecting zeros for compactly supported signals. [Stability of zero flipping, §1](https://arxiv.org/pdf/2103.05937#page=1) examines that ambiguity in the Paley–Wiener class. Our signal has positive frequencies and an exponential tail. For a polynomial factor the reflection follows directly by factorization. Attribute the device of reflecting a zero to prior work.
* Closest physical comparison, [Davis et al., spectral phase and the Schmidt decomposition, Fig. 1 and discussion on p. 2](https://arxiv.org/pdf/1809.03727#page=2), [earlier chirp analysis, Eq. (21)](https://arxiv.org/pdf/0904.3923#page=7) and [diagnosing phase correlations, Eq. (12) and figure on p. 5](https://arxiv.org/pdf/2007.00441#page=5). A phase on the sum of frequencies can change effective Schmidt rank while leaving the joint spectral intensity unchanged in the theoretical model. Actual data can include changes in amplitude. That observation is established physics. The question here concerns the largest singular amplitude and an optimized preparation cost for one fermionic density excitation of finite rank.
* [Single-photon spectral shear, PRA 98, 023840, §III](https://doi.org/10.1103/PhysRevA.98.023840) and [the earlier project clock example 27C](../WaveHistory/arrival.md) use additional phase information. The earlier example changes polarization-resolved propagation and arrival moments. It does not test the cost of a single promotion.
* Searched continuous and polynomial phase retrieval, earlier and later pump phase experiments, finite-rank Hankel spectra, electron-hole excitations and controlled preparation. Access via public manuscripts, journal and index excerpts. No claim of priority. Avoid attributing a new origin of quantization to an inverse problem.

## Frozen comparison

1. Use the first three Laguerre wave shapes at one width. With $x=2\tau k$, multiply $\sqrt{x}\exp(-x/2)$ by $(x-u)(x-v)$, normalize and compare against reflecting $v$ across the real line. Classify whether the costs agree for all such pairs. Test the lower degrees first. Try real zeros, repeated zeros, conjugating both, independent common phase and clock translations. Require a strict counterexample or proof. Keep exceptions to any simple rule.
2. Primary example $u=v=2+i$. Compare the full spectra, the finite matrices, a direct positive-frequency kernel quadrature and the angular cost. Check the finite duration control by evolving a promotion under pairwise exchange. Check whether a single known coherent mode projection distinguishes the alternatives. Hold out complex nonidentical roots and changed scale. Check algebra to $10^{-9}$, converged quadrature to $10^{-7}$, and vary cutoff and grid separately. Use seeds 4125 and 4126 for random tests and simulated counting.
3. Primary readout projects on the second Laguerre shape with registered clock. Use both unconditional success probabilities, midpoint discrimination, .01 absolute bias under either hypothesis, one-sided error at most .01 if separated. Analyze drift, lost reference, direct time traces, a control that drops phase and an independent reference setting. This compares pure input promises in conventional quantum mechanics. Classical matched wave intensities are the other benchmark. A single count is not a Hamiltonian measurement.

## Queries

~~~text
1 one dimensional phase retrieval zero flipping Akutowicz Walther Hofstetter theorem polynomial Fourier spectrum phase chirp pulses
2 quantum optics pump spectral phase same joint spectral intensity different Schmidt number entanglement SPDC chirp pulse spectral phase largest Schmidt coefficient sum frequency only
3 single electron quantum optics bosonization phase of pulse Schmidt modes electron hole entanglement identical spectrum distinct excitations single plasmon chiral channels
4 pulse shaping identical spectral intensity phase entanglement nonlocal spectral phase two photon pure state Schmidt decomposition same spectrum spontaneous down conversion phase spectral entanglement
5 Hankel matrix singular values ambiguity given modulus function kernel polynomial exponential zero flip linear phase Hankel operator norm maximal nonnegative
6 phase retrieval for Laguerre functions and Cauchy wavelets half line polynomial times exponential zero flipping phase reconstruction time frequency Pauli problem Walther zeros theorem
7 phase dependent quantum speed limits fermionic preparation equal energy distribution entropy spectrum orbital entanglement Schmidt number pulse resource coherent control same intensity nonlinear spectral phase
8 spectral phase entanglement intensity only pump chirp joint spectral phase purity measurement frequency resolved interference Schmidt number experimentally ultrafast pulsed photon pairs correlated phase
9 Pauli partners positive frequencies one-dimensional probability distribution spectral phase ambiguity Akutowicz zeros polynomial times exponential Laguerre wavefunctions Cauchy measurements
10 Hankel operators finite rank Laguerre singular values isospectral modulus ambiguity zero flipping kernel spectral phase norm rank two rank three inverse scattering
11 spectral entanglement same intensity different Schmidt coefficients two photon chirp pump lower bound joint spectral intensity phase only coherent photonics experiment
12 one variable polynomial phase retrieval complex roots conjugate real line zero flipping polynomial modulus coefficients Kok Mallat phase retrieval theorem
13 quantum optics two photon spectral phase identical time and frequency intensities different entanglement joint spectral intensity nonlocal phase pump chirp JSI witness 2026
~~~

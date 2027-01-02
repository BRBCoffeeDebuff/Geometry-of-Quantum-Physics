# 66I · When the material keeps a mark, what happens to the photon?

31 December 2026 UTC · [Source 1f4a7269](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1f4a7269e5c5729667c2364fc9216fdf27739615) · [Plan](../RESEARCH_PLAN.md)

## Prior work and scope

Compare a strictly bound final state with a material change accompanied by escaping radiation, under stationary scattering. In the second model test material activation on two orthogonal delayed input modes, their coherent sums and their mixture. Price the frequency shift. Seek a bound on phase contrast for a specified mean activation. This concerns late readings of a material state, with no assumption of a microscopic collapse law.

* [Trivedi et al., opening statement and discussion of bound-state excitation](https://arxiv.org/pdf/2009.08602#page=1), [PRA](https://doi.org/10.1103/PhysRevA.104.013705), and [Calajó et al.](https://doi.org/10.1103/PhysRevLett.122.073601) distinguish asymptotic single excitation from trapping accompanied by another scattering channel. Use spectral orthogonality as a standard fact.
* [Biswas and van Enk, Eqs. (1)–(2), Fig. 1](https://arxiv.org/pdf/2108.00498#page=2), [PRA](https://doi.org/10.1103/PhysRevA.104.043703), give the precise single-photon transition and metastable state used here. [Propp and van Enk, Fig. 3](https://arxiv.org/pdf/1901.09974#page=3), [PRA](https://doi.org/10.1103/PhysRevA.100.033836), give the simple two-continuum network. [Koshino et al.](https://doi.org/10.1103/PhysRevA.91.043805) consider an engineered microwave implementation. [Passive swap, Fig. 1](https://arxiv.org/pdf/1711.10974#page=2), preprint version, uses single-photon Raman interaction. We assume distinct channels and a stable final level over the observation time. No claim to have discovered the mechanism.
* [30E](../Absorption/span-proof.md) uses orthogonal delayed copies of a flat spectrum with a time reference. [47T](../OpticalStates/foldedruler.md) already uses wrapping a frequency axis around a circle. Extremizing a Fourier coefficient at fixed transmission is the [Lieb–Loss bathtub principle, Theorem 1.14](https://www.math.toronto.edu/almut/MAT1000/LL-1.pdf#page=28). Test the resulting bound from material readings alone. Searches including filter, grating, detector and memory equivalents are incomplete.

## Design

Use equal unit radiative rates and a spectrum uniform on angular frequencies 19 to 21 in units of that rate. The material gap divided by the supplied action scale is 8. Check gap 4 as an independent control. Test the two normalized superpositions of the original pulse and its translate by $\pi$, with phases zero and $\pi$. Keep a mixture of the same two modes as the incoherent comparator. Measure the final material symbol on every trial. Check both outgoing bands, action, energy and the signed difference from the overlap. Include an unphysical control that discards outgoing energy. Compare a direct scattering calculation with quadrature to $10^{-9}$ and retain mesh errors separately.

Use 10,000 launches per phase setting, seed 66009. Score a valid charged symbol as one, every other trigger zero. Reject equal means above absolute difference .11, allowing combined adverse bias .02. This tests the incoherent replacement for this preparation and contact. It does not compare to a different prediction of quantum mechanics. The bandwidth and threshold scans are controls.

## Search log

~~~text
site:arxiv.org single photon permanent absorption stationary waveguide bound states in continuum time independent cannot excite incoming asymptotic one photon bound state scattering time reversal
site:arxiv.org spontaneous Raman single photon transfer SPRINT passive deterministic long pulse reflection atom state detection irreversible Lambda system photon herald storage stationary
site:arxiv.org single photon irreversible absorption waveguide Raman interaction detection efficiency single atom detection outgoing photon energy scattering lambda
site:arxiv.org "trapping" single photon stationary time independent Hamiltonian bound state continuum no capture asymptotic scatter wave packet initial overlap resonance switching
site:arxiv.org one photon Lambda detector architecture irreversible measurement shelved atom amplification Propp van Enk transmission two channels bandwidth single photon detector filter
site:arxiv.org irreversible photon absorption single photon lambda transfer probability shape bandwidth sharp pulse duration optimum exponential convolution Paul strange single photon
site:arxiv.org "Raman" "deterministic" single-photon scattering pulse shape transfer efficiency waveguide one dimensional bright dark lambda emitter analytic control impedance matched
site:arxiv.org finite duration photon perfect absorption exponential integral kernel lambda detector efficiency optimal pulse single photon transduction finite time capacity
"single-photon" Raman "time bins" phase memory SPRINT scattered photon which time information matter system spectral selectivity overlap unitarity
site:arxiv.org "time-bin" photon absorbed time-bin qubit stationary emitter spontaneously emitted photon which time information herald transfer Lambda memory
site:arxiv.org scattering Raman passive time bin quantum memory quantum eraser photon photon conversion efficiency spectral filtering bounds indistinguishability
site:arxiv.org "Detecting two photons with one molecule" subsequent shelving detector autonomous measurement energy conservation frequency single photon phase 2025 2026
site:arxiv.org energy filter "visibility" sinc upper bound interferometer distinguishability spectral filtering rectangular spectrum passband visibility tradeoff
site:arxiv.org "bathtub principle" Fourier coefficient characteristic function bound sinc bounded density uniform circle arc maximum first moment
site:arxiv.org single photon filter spectral shaping distinguishability efficiency adaptive shaping bandwidth "Hong-Ou-Mandel" upper bound indistinguishability sinc visibility
site:arxiv.org single photon time bin qubit phase superposition detection probability Lorentzian filter absorption single photon spectral interference stationary single emitter
"sinc" "maximum" first Fourier coefficient characteristic function set given measure rearrangement circle interval sin(pi density)
"bathtub principle" Lieb Loss 1.14 theorem density 0 1 integration infimum
site:arxiv.org Fourier synthesis "duty cycle" diffraction efficiency first order binary amplitude grating sin pi transmission function limit
~~~

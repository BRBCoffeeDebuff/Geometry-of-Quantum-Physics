# 53O · What does the surface cost measure at a real frequency edge?

30 December 2026 UTC · [Source 72c4243](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/72c424364866237e8fb7b3797c216c20015653b3) · [Plan](../RESEARCH_PLAN.md)

## Scope

Test the identity between the disk energy of the switching column and the mean **absolute** shift in sideband index, for an incoming single frequency. Compare the signed change, second moment, time gates and full-device work. Test whether an instantaneous unitary multiplier can be exactly reversible on the physical half ladder of frequencies. For even controls, try the existing sine-transform image construction and seek uniform estimates that carry [53N](switchgate-proof.md) to positive frequencies. Ask which estimated quantities survive a fixed mean-square derivative bound and which require more.

## Sources

* [Generation of frequency sidebands on single photons, Eq. 5 and Fig. 3](https://arxiv.org/pdf/1706.07499#page=4), [published](https://doi.org/10.1103/PhysRevA.98.011802). The monochromatic sinusoidal-control example and measured spectra are prior work. [Talkner, Lutz and Hänggi, p. 2, distribution of work](https://arxiv.org/pdf/cond-mat/0703189#page=2), [published](https://doi.org/10.1103/PhysRevE.75.050102), use differences of measured energies. Our preparation already has definite energy. No thermodynamic equality for the complete drive is inferred.
* [Capmany and Fernández-Pousa, Eqs. 37–39, Fig. 3 and discussion](https://arxiv.org/pdf/0911.0657#page=22), [published](https://doi.org/10.1364/JOSAB.27.00A119), derive the correction from the frequency floor for a sinusoidal phase modulation. [Their amplitude modulator, Eqs. 12–15 and 17](https://arxiv.org/pdf/1103.4733#page=6), [published](https://doi.org/10.1364/OE.18.025127), uses those path elements. The image mechanism belongs to prior work. Compare [Toeplitz and Hankel waves §2, Eqs. 5–7](https://arxiv.org/pdf/2005.04561#page=5), manuscript, on the sine basis for other wave equations.
* [Prior disk and filled-sea result](onepole-protocol.md) uses the **matrix** cost to count mean excitations relative to a sea. The one optical column and one incident frequency are different preparations. Checked neighboring work on Floquet noise and synthetic frequency ladders through public texts or abstracts, including [periodic pumps](https://doi.org/10.1103/PhysRevB.70.245305). Selective search. No priority claim. The remaining question is a uniform estimate for general even columns and its use in the gate experiment.

## Failure tests

Use both an infinite signed envelope ladder and a positive-frequency model. Resolve all outgoing frequencies in both paths, then test a time gate on separate identically prepared pulses. Optical flux amplitudes and ideal photon probabilities give the same normalized records. Compare a discrete sine propagation at two increasing cutoffs to the Fourier image formula. Require $10^{-9}$ absolute agreement on probabilities and resolved first moments for smooth controls. Use the 53M trial, a single harmonic, a large harmonic riding the carrier and a deliberately truncated nonunitary control. Hold out carrier indices 7, 32 and 256. Check the gate against the uniform estimate even for low carriers. Test whether changing unused input columns or reversing a frequency shift changes the inferred work. Keep the observational cost of frequency coverage explicit.

## Queries

~~~text
1 Floquet modulation single photon frequency conversion energy sideband work distribution absolute moment microwave optical modulator periodic harmonic scattering mean squared sideband order
2 site:arxiv.org adiabatic quantum pumps energy shift matrix fluctuations heat dissipation sideband distribution Moskalets Buttiker Floquet scattering energy current
3 site:arxiv.org Floquet photon frequency synthetic dimension unitary phase modulation positive frequency lower cutoff energy modulation single photon electro optic modulator unitary model
4 site:arxiv.org phase modulation photon positive frequency correction lower boundary electro optic single photon Bessel scattering frequency lattice unitary quantum model
5 site:arxiv.org Sobolev Dirichlet integral optimal electron pump counting statistics noise first absolute moment Fourier scattering Lebedev harmonic extension
6 site:arxiv.org harmonic disk energy H1/2 Toeplitz scattering total electron hole excitation number sideband index levitons spectral weight
7 site:arxiv.org two time measurement energy work distribution periodic scattering single photon absolute difference work cost quantum optical driven systems
8 site:arxiv.org 2026 frequency qudits phase modulation single photon Floquet work statistics energy sideband optical unitary positive frequency modulator
9 site:arxiv.org electro-optic modulators multi-tone quantum scattering positive frequency sine transform method images Bessel S matrix Capmany frequency modes
10 site:arxiv.org half line scattering quantum walk sine kernel negative frequency unitary Toeplitz Hankel reflection spectral image phase modulator
11 site:arxiv.org finite Toeplitz plus Hankel sine cosine transform algebra matrix valued symbols unitary odd extensions Toeplitz matrices eigenvectors Strang
12 site:arxiv.org Hardy Toeplitz operator unitary compression positive frequency unimodular constant matrix inner theorem
13 site:arxiv.org work distribution frequency scattering Floquet energy change absolute deviation transition probability two-time measurement sidebands quantum thermodynamics
14 site:arxiv.org single photon frequency shifts optical phase modulation negative frequency sideband cutoff 2025 2026 quantum frequency processor electro-optic unitary model
15 site:arxiv.org Toeplitz plus Hankel continuous discrete wave Green function reflection DFT sine transform Strang MacNamara
16 site:arxiv.org optical phase modulator quantum model very low frequencies negative modes Bessel corrections electro optic Capmany Fernandez-Pousa multi-tone 2011
17 site:arxiv.org work measured twice energy changes quantum systems work not observable 2007 Talkner equation
~~~

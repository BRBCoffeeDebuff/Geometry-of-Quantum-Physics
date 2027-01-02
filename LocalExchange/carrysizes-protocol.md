# 83W · Can the allowed action sizes of one pulse carry over to other spectra using ordinary delays?

2 January 2027 UTC · [Source 2eb8c06d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2eb8c06dc0527ac74ba6b99a7de1624c747f95f0) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Check whether closure in spectral shape plus an unchanged action label on successful transmission through two-path filters forces a common set of sizes. Use only intensity spectra for this claim. [83V](pulsezeros.md) gives a possible spacing at one shape from pooling, ordering and measured winding. [63V](onepath.md) derives the continuous action functional from symmetry and additivity across exits. Neither asserts that a filter can change shape while retaining a whole input size on a successful trial.

* De Vicente and Streltsov, [Theorem 7 and Eq. 13](https://arxiv.org/pdf/1604.08031), J. Phys. A 50, 045301 (2017). Stochastic genuinely incoherent pure state conversion is equivalent to support inclusion in finite dimension. Optimal probability is the minimum input to target weight ratio. The diagonal filter idea is prior. Those arbitrary diagonal operations freely address every coordinate. Here the question is about spectra on an unbounded axis, a restricted real delay device and closed sets of physical labels.
* Mičuda et al., [PRL 109, 180503 (2012)](https://doi.org/10.1103/PhysRevLett.109.180503), noiseless attenuation, followed via Ref. 9 of [Nunn et al., §II opening transformation](https://arxiv.org/pdf/2112.11990), [PRA 105, 033702 (2022)](https://doi.org/10.1103/PhysRevA.105.033702). Vacuum heralding multiplies each number amplitude by $t^n$. This gives a mechanism **given** a number state. Later Mach–Zehnder [subtraction proposal](https://www.sciencedirect.com/science/article/abs/pii/S0030401825004456) located at abstract level. A bright wave in a lossy arm has a different conditioning problem.
* Classical filter synthesis and uniform approximation by cosine polynomials on a finite interval are background. We use the ordinary polynomial approximation theorem on the cosine coordinate and give the optical construction explicitly. Publication texts above were checked where arXiv versions were accessible. Abstracts or snippets for several integrated filter papers and no comprehensive forward index. No priority inference.

## Registered checks

Keep the setting fixed at an isolated input port and vacuum at all unused ports, matched linear two-path devices with real signed relative amplitude and variable nonnegative delay. Log intensity targets $g(x)=b e^{-cx}$ at dimensionless frequency $x>0$ relative to a normalized $x e^{-x}$ spectrum. Use $(b,c)=(1.8,1)$ and hold out $(-1.4,0.5)$. Reflect at 0 and 16, take 4, 16, 64 harmonics, 1, 4, 16 repeats. Compare actual complex field multiplication with the desired normalized spectrum in total variation and track the transmitted fraction separately. Halve grid spacing and check a small cascade by summing path amplitudes with the exact input transform. Fail the implementation if transmission differs by over $10^{-6}$ on the fine grid or either final shape distance exceeds 0.01. Check an aliased pair with a fixed delay, a hard spectral gap and ordinary coherent illumination with the same mean action.

Compare survival for one and several identical excitations and the classical deterministic wave. Specify a finite rejection rule for a single short cascade separately. No inference about reachability from extrapolated tiny success probabilities. Check whether the limit requires closure at unbounded resource cost and whether a gap in the [83V example](pulsezeros.md) prevents applying the argument.

## Search log

~~~text
two beam cascaded Mach Zehnder delay filter positive real cosine polynomial spectral shaping universal approximation optical pulse shaping synthesis lattice filters
causal pulses Paley Wiener logarithmic integrability nonzero almost everywhere spectrum Hardy theorem vanishing Fourier transform causal light
single photon spectral filtering postselection no photon lost vacuum Kraus amplitude frequency filter photon wavepacket normalized multiphoton
postselected spectral filters single photon state transformation pure coherence support convert stochastic incoherent diagonal resource theory
"filters" "delay" optical waveform shaping cascade Mach Zehnder arbitrary spectrum optical pulse synthesis cosine filters tunable interferometers
universal action quanta spacing photon spectral filter postselection null sets conditional convolution powers action geometry
site:arxiv.org logarithmic integral "Paley-Wiener" function supported half line Fourier vanishing real axis causal nonzero almost everywhere
site:arxiv.org stochastic genuinely incoherent operations support pure conversion "Theorem" coherent states de vicente Streltsov
site:arxiv.org vacuum heralded noiseless attenuation filter photon number T^n state generalization experimental loss suppression
site:arxiv.org Mach zehnder cascaded universal finite impulse response synthesis lattice filters optical arbitrary transfer functions
phase independent "cascaded" two beam interferometers optical filters spectral shaping Fourier series programmable arbitrary wavelength response DOI
site:arxiv.org delay filters "Stone-Weierstrass" quantum optical spectral filtering frequency wave packets
Hardy "boundary values" "vanish" a set of positive measure Luzin Privalov boundary uniqueness theorem upper half plane Hardy Paley Wiener Theorem
site:arxiv.org Fourier transform "cannot vanish" positive measure function supported on half line Hardy theorem support
"genuine coherence" stochastic support "Streltsov" pure state transformation theorem conversion probability de vicente
"Noiseless attenuation" "zero-photon subtraction" 2025 negative binomial states photon attenuation photon experiments frequentist
"programmable" Mach Zehnder "Fourier series" optical filters synthesis lattice cascaded stages delay classical Fourier synthesis asic DOI
~~~

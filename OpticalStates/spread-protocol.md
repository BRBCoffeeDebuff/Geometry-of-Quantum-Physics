# 42C · Can pulse duration and bandwidth guarantee a pair signal?

29 December 2026 UTC · [Source 5d96856](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5d96856b88b287a414009b742406d9b33fd36317) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Follow [42B](randtime-proof.md) with a **quantitative** lower bound. Take symmetric two-particle inputs of trace one, allowing mixtures. Cap each marginal's root mean square (rms) time relative to the registered origin by $D$ and angular-frequency deviation from a fixed carrier by $W$. Average same-cavity double storage over a finite rectangle of times and pitches. Seek a usable number without assuming a mode count.

* [Holevo and Shirokov, §4, Eqs. (8)–(9)](https://arxiv.org/pdf/quant-ph/0408176#page=6) state the established compactness of states under an expectation cap for an operator with discrete spectrum of finite multiplicity. The oscillator form is the sum of our two moment costs. This plus [42B](randtime-proof.md) already gives positivity for a fixed open rectangle on a nonempty constrained class. It supplies no numerical constant. [Shirokov, §4](https://arxiv.org/pdf/1706.00361#page=5) also uses energy constraints for continuity of channels.
* [Two-photon spectra of quantum emitters, Eq. (1) and following discussion](https://doi.org/10.1088/1367-2630/15/3/033036), [open text](https://arxiv.org/pdf/1211.5592#page=4), and [The colored Hanbury Brown–Twiss effect, p. 2](https://arxiv.org/pdf/1406.0964#page=2) give the physical filter comparison. Our statistic is the unnormalized probability of two stored photons on one transient input. Separate marginal gates, independent sensors or stationary normalized correlations have different normalization and control parameters.
* [Mallat and Waldspurger, §§2 and 4](https://arxiv.org/pdf/1404.1183) address analytic wavelet modulus recovery and instability. Here a single pooled squared amplitude must be bounded below for an unknown symmetric pair. [Earlier screen](randtime-protocol.md) includes gated spectrometry and boundary uniqueness.
* Searched photon capture, filtered correlations, time-band concentration, frame bounds, analytic inversion and energy compactness, including journal records and open manuscripts. Used indexed excerpts where full text was unavailable. Standard compactness and Fourier identities are prior work. No priority claim.

## Fixed comparison

1. Use $b=1/(4D)$, uniform physical stop time $[-6D,6D]$ and independent uniform pitch on the carrier plus or minus $8W$, with carrier at least $8W$. Try a direct time-domain argument using the first-order evolution of the stored pair amplitude and a parabolic time taper. Prove constants, include mixed states and test removal of either bound and loss of absolute clock registration. Compare only with procedures using the same incident pulse. Keep the proportionality of the dimensionless product $DW$ explicit. Do not replace a centered second moment by a variance without a calibrated center.
2. Primary calibration $D=W=1$, carrier 10, in common reciprocal units. A is any single excitation and B emits vacuum or a pair with equal probability, with the bounds applying to the pair conditional on its presence. Use the release splitter and threshold detectors of [42B](randtime-check.md). Score the product of the two click indicators after subtracting .001 from each to remove the unknown mean in expectation. Additive residual bias at most $10^{-5}$ per prediction. One-sided .01 risk for the midpoint test if a gap survives. Compare the same score on the whole pulse with independent dark calibration, and give the collection cost. This is one confirmatory design. Other variants are diagnostic.
3. Verify the identity with independent Fourier and time-domain propagation and check gates and bandwidth separately. Use a compact band with endpoint-vanishing cosine modes and a held-out smooth three-shape pair with a coincidence node. Try complex superpositions, separated times, broken registration and high frequency, refine quadrature and include a deliberately broken phase. Require final differences below $10^{-7}$. Seed 4203. Keep worst-case guarantees separate from grid minima and precision requirements for moment calibration.

## Queries

~~~text
1 two photon wave packet simultaneous storage passive resonator coincidence filtered photon pairs lower bound temporal spectral width delay detection probability time frequency localization
2 quantum state space compactness energy constrained harmonic oscillator compactness expectation finite energy trace norm entropy compactness Holevo Shirokov
3 stability analytic phase retrieval energy bounds time frequency localization infinite dimensional observability spectrogram lower frame bounds Cauchy wavelets
4 quantum time bandwidth prolate spheroidal functions two photon detection spectral temporal uncertainty Hermite Laguerre modes entangled pair lower bounds
5 lower bound compact inverse operator data error conditional stability energy bound trace inverse problems spectral inequalities conditional stability Holder source condition
6 time frequency correlation spectrometer detector filtered photon pair coincidence lower bound biphoton spectral bandwidth finite time resolution coherent two photon absorption wave packet
7 two-photon absorption double excitation probability integral Lorentzian filter same two photon capture Schmidt modes analytic Cauchy transform causal exponential response joint spectral amplitude time integrated coincidence
8 identical frequency photon pair integrated spectrum sum rule time frequency integrated frequency-resolved correlations two photon spectrum sum rule Lorentzian shelving decay
9 phase space frame bounds localization energy constrained coherent states frequency-time continuous frame quantitative stability short time Fourier two-photon kernel compactness
10 observability inequality Volterra integral conditional stability negative norm interpolation Cauchy exponential finite interval energy derivative Hilbert inverse time frequency
11 2 photon Lorentzian convolution time resolved power coincidence sum rule filtered photon correlations integral normalized sensing input output lower bound
12 quantum states energy constraint compact Hamiltonian discrete spectrum compact set states Shirokov proposition finite energy bounded Hamiltonian trace norm compact
13 quantum states compactness energy constraint compact resolvent density operators expectation trace norm Shirokov discrete spectrum theorem
14 photon storage detection with Lorentzian filters time integration equations two photon frequency resolved correlation colored Hanbury Brown Twiss Fourier filtering overlap
~~~

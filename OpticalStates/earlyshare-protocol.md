# 40S · Does a causal clock require whole transfer?

29 December 2026 UTC · [Source 29bc8fa](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/29bc8faf29de09da383c1a02002f7076e6356176) · [Plan](../RESEARCH_PLAN.md)

## Claim under examination

The [two chirps](chirplimit.md) needed an exact finite-rank cap with no physical derivation. Try instead a time requirement. Compare the integrated reading of one output up to a given cutoff with the integrated incident reading, allowing a fixed finite gain. Does this rule for **every** incident pulse prohibit a joint output with two positive energies? Test both a canonical arrival probability and the positive travelling-wave energy flux. Determine whether relativity, energy conservation or an independently stated storage law could justify this comparison. Include a finite incident band with a positive lower edge and unknown fixed delays.

## Related results and boundaries

* [Kulczycki et al., §2 Eq. (2.4)](https://arxiv.org/pdf/0906.3113#page=6) recall half-plane support and Hardy functions. [Causal operators, Definition 11](https://arxiv.org/pdf/1506.01737#page=10) and the [previous filter screen](ticks-protocol.md) treat causal functions and operators. Spectral gaps, uniqueness on an open interval and the impossibility of an exact stop band for a nonzero stable causal linear filter are standard facts. Check the argument directly because our input space has only positive frequencies.
* [Gulla and Skaar, PRL](https://doi.org/10.1103/PhysRevLett.126.073601), [Tunneling times of single photons, Figs. 1–2](https://arxiv.org/pdf/2110.01483#page=2) distinguish tails of a single-photon state and a controllable leading edge. [Manifest causality, introduction](https://arxiv.org/pdf/1312.3871#page=1) connects source-dependent responses by retarded propagation. [Recent review manuscript, section titled Relativistic causality](https://arxiv.org/pdf/2610.30473#page=42) addresses local observables. None of these comparisons alone licenses a time ordering of two entire probability curves.
* [Zhang and James, Theorem 5 and Remark 6](https://arxiv.org/pdf/1212.1862#page=24) give the frequency response of a quantum linear system to specified photon inputs. [Full two-photon downconversion, Fig. 1](https://arxiv.org/pdf/1602.05603#page=1) proposes nonlinear conversion in a waveguide. [Strong coupling between a photon and a pair, Fig. 4](https://arxiv.org/pdf/2401.02738#page=6) studies photon conversion in a particular circuit. Neither a linear splitter nor resonant conversion in limited modes gives a device acting exactly as our proposed response on all positive-frequency packets. [One-particle negative energy, Proposition 4.1](https://arxiv.org/pdf/1502.01714#page=8) concerns different interacting models and cautions against a blanket local positivity assumption.
* Test a reduction from measured, unconditional total output to a subspace with a strict threshold in **incident** frequency, including thresholds in unmeasured spectator modes. Compare the quantum and ordinary signal versions. Public papers, author versions and selected abstracts. Citation tracking included later photon localization work but was incomplete. No claim of priority.

## Fixed tests

Use the converter and units of 40R with $f(E)=\sqrt E\,e^{-E/2}$ and constant unit share amplitude. Compare with the unchanged pulse routed entirely to the first output. Assume no external energy source and no unobserved residual excitation in this test. Evaluate a cutoff at $-0.5$ time units relative to a common pulse center, with free propagation compensated. First compare the canonical time distribution of the first output to that of the input. Also check the normalized flux summed over both arms, assuming the intensity law for freely travelling modes with equal action per quantum. Retain the spectral lower endpoint. Check zero transfer, a fixed delay of 1, an independently chosen earlier cutoff at $-3$, finite observation and incorrect frequency weighting. Allow superpositions of output sectors only where the readout separates them.

Independently propagate by Fourier quadrature and compare to analytic curves and a second method. Vary frequency cutoff, spectral resolution, timing integral and aperture separately, aim for absolute agreement $10^{-6}$ at the main test. Predeclare only the arrival comparison as primary. Observe from $-10$ to $-0.5$ and bound all earlier reference weight independently. Keep all launches. Include missing and multiple events, calibrated relative delays, and an assumed combined bias budget 0.01 on the difference, separate from the calculated pre-window tail. Use a midpoint cutoff and equal launch counts giving one-sided size and miss below 0.01 via Hoeffding if the predicted difference permits. Distinguish tests of the stronger premise, physical passivity and actual signaling.

## Queries

~~~text
1 site:arxiv.org covariant time observable causal partial order time delay positive energies arrival time POVM causality cumulative probability delay scattering
1 site:arxiv.org covariant time of arrival POVM positive energy scattering no delay transmission contraction Hardy function causality quantum channel
2 quantum scattering no superluminal cumulative transmission probability Hardy analytic contraction barrier transmission arrivals time of arrival covariant POVM Kiukas Werner
2 site:arxiv.org quantum positive energy no faster than light causal transmission tunneling time probability bound detector time delay ordered POVM first arrival causality
3 site:arxiv.org photon splitting parametric down conversion causal probability detection precursors positive frequency photodetection Hegerfeldt nonlocality detector signaling causality
3 site:arxiv.org causality quantum photodetection single photon localization signal oscillator positive frequency bandlimited time pulse causal modulation Glauber
4 site:arxiv.org passive energy conserving time covariant quantum channel photon loss arrival time causality Hardy spaces frequency scattering causal filters output cumulative norm photon
4 Hardy space positive energy input cannot have exact frequency stop band causal filters Paley Wiener transmission attenuation energy arrival nonlinear unitary two photon
5 'faster' tunneling comparison Hardy bounded transmission probability arriving earlier than free 'Hardy' positive operators quantum Lorentz Werner Castrigiano
5 site:arxiv.org 'transmission probability' earlier free flight arrival before quantum tunneling operator inequality cumulative probability faster than light Hardy
6 site:arxiv.org strict localization photons causality positive frequency arrival detector signal front energy initial tail isometry Knight single photon Skaar Gulla
6 site:arxiv.org single photon realization strictly localized causal positive frequency states before time zero detector first photon Skaar
7 site:arxiv.org Paley Wiener Hardy space causal filters passive light wave signal early localization pulse reshaping output energy integral negative time superluminal inequality quantum
7 causality passive systems no advancement integrated energy early time operator inequality filter one sided contraction no superluminality Hardy band gap
8 site:arxiv.org scattering inelastic S matrix thresholds causal Hardy input output time subunitary finite channels threshold analytic branch energy channel open bound causality
8 site:arxiv.org energy conserving detector quantum time of arrival conditional earlier detector bound Naimark covariant time observables positive kernels channel
9 site:arxiv.org detection photons acausal Glauber rotating wave approximation positive energy signaling photons causal order local detector spacelike measurements
9 site:arxiv.org relativity covariance causal localization positive energy massless photons operator valued measure causal time evolution Hegerfeldt
10 positive frequency bandlimited functions dense on half line restriction prediction analytic continuation causal energy time signal processing Paley Wiener
10 site:arxiv.org approximation arbitrary function on half line by band limited functions density causal extrapolation Hardy uniqueness future half time
11 site:arxiv.org passive linear devices cumulative output energy can never exceed cumulative input front velocity causal passive system energy inequality filter Hardy
11 'energy' 'output' 'input' passive causal system cumulative energy causality inequality wave packet no advance tunnel
12 site:arxiv.org no faster than light detector cumulative counts causality group delay inequality photon pulse transmission before input probability Mandel superluminal
12 site:arxiv.org no faster than light quantum tunneling time of arrival probability transmission no overflow early response arrival time operator quantum scattering analytic causality
13 site:arxiv.org local photon detectors causality rotating wave photodetection Glauber exact local measurements field causality positive frequency detectors quantum field theory signals
13 site:arxiv.org local detector no causality superluminal propagation temporal detection photons absorption tails detection probabilities Hegerfeldt Glauber photodetection
14 site:arxiv.org causality passive nonlinear quantum scattering photon multiphoton single photon downconversion action energy flux positive local storage Fock state scattering matrix passivity time domain input output
14 site:arxiv.org exact single photon splitting into two ultrastrong coupling inelastic scattering photon production negative frequency interference energy flux circuit waveguide QED
15 site:arxiv.org passivity scattering energy inequalities localized states quantum field theory positive negative local energy flux passive system causality rotating wave approximation
15 site:arxiv.org quantum field theory energy density negative energy effects expectation single photon positive stress tensor squeezed state anomalous coherences normal order
16 site:arxiv.org quantum frequency down converter single photon multiplier experiments deterministic single photon multiplication waveguide QED single photons convert into two pump energy splitting number quantum detector
16 site:arxiv.org causality frequency conversion ideal photon splitting no go theorem positive energy bounds on passive photon multiplication isometry
17 site:arxiv.org half-line Fourier transform signal spectrum uniqueness open interval Hardy theorem uniqueness boundary zero function one sided functions dense approximation bandlimited predictable time
17 site:arxiv.org causality bandlimited approximation L2 negative half line function is dense analytic signals causal extrapolation predict negative half line
18 site:arxiv.org 'one-sided' 'spectral gap' Paley Wiener theorem band limited on a half line density negative Hardy function interval uniqueness half-line signals predictability Dokuchaev
18 site:arxiv.org band limited function restriction half line dense all processes Hardy uniqueness approximation interval past bandlimited signals predictor
19 site:arxiv.org linear quantum systems passive lossless causal integrated norm energy incoming output signals system passivity quantum optical system single photon pulse input output adaptation
19 site:arxiv.org passive linear quantum systems storage function energy input output time signal photon number scattering dissipativity energy balance
20 site:arxiv.org pulsed single photon flux versus energy density photodetection time of arrival detector positive frequency photon wave amplitudes square root frequency broadband
20 site:arxiv.org optical pulse energy density single photon photon number amplitude temporal wavefunction positive frequency time photon localization Mandel frequency square root Glauber field
~~~

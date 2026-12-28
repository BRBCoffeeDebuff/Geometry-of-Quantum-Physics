# 30M · Can the input number be checked from the four detector records?

28 December 2026 UTC · [Source e721a6f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e721a6f0e9d8a6c7c400992426b0013593606c35) · [What was assumed](lamps-proof.md)

## Before deriving a new bound

For an arbitrary input to **both** path modes, use the same two threshold counters after one of several lossless rotations chosen independently of the source. What is the minimum set of axes that can force some double clicks from *every* multiphoton state? Seek a sharp bound on one-excitation weight, with inefficient counters, using only unconditional counts. Test unknown common loss as a separate inference. Do not take a passive splitter with guaranteed vacuum on the other port for granted.

* [Zhang and Lütkenhaus, PRA 2017](https://doi.org/10.1103/PhysRevA.95.042319), [Eq. (16), Eqs. (19)–(21) and Fig. 2](https://arxiv.org/abs/1609.03911), construct the double-click effect for two active measurement bases and use numerical sector minima. [Zhang et al., PR Research 2021](https://doi.org/10.1103/PhysRevResearch.3.013076), [Eq. (14), Fig. 3 and the paragraph after Eq. (21)](https://arxiv.org/abs/2004.04383), explicitly give a two-photon zero for two bases. Credit any overlap. Our optical problem has no other party measuring a correlated system, and considers any axes including three that span physical analyzer space.
* [Ye, manuscript 2026](https://arxiv.org/abs/2607.04186), Theorem 1, Eqs. (18)–(21), uses the partial trace to bound cross clicks in a passive network. Corollary 1 gives $1-3^{1-n}$ in a balanced three-way **passive** analyzer. That event involves distinct output groups behind a splitter. Here one basis is chosen per trial and we count opposite ports **in that basis**. Use the established nesting argument wherever applicable. [Fung et al., PRA](https://doi.org/10.1103/PhysRevA.84.020303), [Theorem 1 and Appendix A](https://arxiv.org/abs/1011.2982), use a single reduced photon with number-resolving sampling. Our single-click postprocessing is different.
* [Roy and Scott, JMP](https://doi.org/10.1063/1.2748617), [Definition 2.1 and Theorem 3.3](https://arxiv.org/abs/quant-ph/0703025) establish the minimum number of bases for a weighted complex projective 2-design and the mutually unbiased equality case. [Bogdanov et al., PRL](https://doi.org/10.1103/PhysRevLett.93.230503), [p. 1](https://arxiv.org/abs/quant-ph/0405169), describe a two-photon qutrit. Treat both the isotropic two-copy identity and biphoton representation as known. Compare all choices with the same allowed rotations.
* [Sekatski et al., Quantum 2022](https://doi.org/10.22331/q-2022-12-13-875), [Eq. (2), §3.1.1–3 and Appendix C](https://arxiv.org/abs/2112.11370), already infer single-photon probability from a splitter with one occupied input. The threshold of two thirds above which uniform loss cannot increase the weight is theirs. Include a check below that threshold. [Prior project comparison](../PhaseRouting/FollowUp/experiments.md) gives the classical intensity comparator and calibration hazards. [30L](lamps.md) showed why phase-sensitive auxiliary inputs preclude a simple threshold model.

Search by optical name, photon subspace reduction, Stokes geometry, number benchmarking and subsequent citations. Some hits supplied only abstracts. No priority claim. Limit the present calculation to optical detector statistics. In particular, the most promising difference is a directly usable loss-aware count with arbitrary two-port quantum inputs, including the case where the random basis probabilities are unequal.

## Frozen comparison

Use lossless common two-mode rotations on every accepted internal mode, independent true per-photon absorption probability $\eta$ equal on both exits, dark-free threshold readout first. Allow any photon number, coherence and unobserved labels. Keep zero reports. Compare ordinary quantum optics and mixtures of coherent waves with independent Poisson photoelectron counts. Treat the one-path trusted source as a control. Test one axis, two perpendicular axes, the three Cartesian axes and unequal probabilities (.5,.3,.2), and hold out a tilted triple and a tetrahedron. Test numbers 0–6, with 7 and 10 held out, and efficiencies 0, .2, .5, .8 and 1, with .37 held out. Check a symmetry-breaking path-dependent blind mode and a setting leak. Compare independent many-photon propagation to the two-particle calculation, a mode-distinguishable control, and a discrete optimization. Require probability checks to $10^{-9}$ and optimized bounds to $10^{-6}$. No finite cutoff in the proof.

One proposed test. Choose the three Cartesian axes uniformly, $\eta=.8$. Reject at most 80% one-excitation input if the sum of scores 0 on neither, +1 on either single and −3.5 on both reaches **45,000 in 65,536 independent launches**. Test against a mixture of .05 vacuum, .92 one and .03 two photons, the latter two in the first mode. Allow .005 adverse error in the expected score including rotation, recovery, dark-event and efficiency calibration. Require size .01 and power .95 or better. If that fails, withdraw the design. Other variants are diagnostics.

## Search ledger

~~~text
m5487  three polarization bases threshold detectors double click probability six state protocol lower bound multiphoton component basis independent BB84 flag state squashing Pauli
m5488  six state protocol lower bound double clicks multi photon state three bases arbitrary number photons threshold detectors minimum coincidence probability proof
m5489  single photon certification arbitrary two input modes no vacuum threshold counters polarization tomography fraction multiphoton double clicks mutually unbiased bases detector efficiency
m5490  photon number bound threshold detectors double-click operator expectation value n-photon subspace QKD Fock space reduction flag squasher detector efficiency mismatch six states
m5491  bound number multiphoton pulsed light untrusted source passive linear optics random basis threshold detectors second order anti bunching single photon source characterization two arbitrary input modes
m5492  squashing models optical measurements six state double clicks Pauli bases symmetry n photon space Beaudry Gittsovich qubit multiphoton occupation bound
m5493  Fock cutoff multiphoton component upper bound multi-click events threshold detectors n photon state linear optical network singular value bound multi photon optical threshold 2025 2026
m5494  single photon fraction self testing two mode polarization qubit arbitrary internal degrees diffraction double click rate efficiency heralding single photon certification autocorrelation Sekatski
m5495  mutually unbiased bases multi photon coincidences arbitrary photon number double click lower bound random polarization measurements bunching uncertainty spin coherent projectors
m5496  two photon polarization spin one nematic zero projection states frames measurements double counts three bases polarization qutrit biphoton
m5497  double click lower bound six state proof Appendix randomized basis measurement photons arbitrary multimode active basis choice threshold inefficient detectors 2025 2026
m5498  multiphoton falsification polarization single particle threshold detection double click measurements mutually unbiased single photon certification detector decoy unknown input quantum optics
m5499  "double-click" "three bases" lower bound multiphoton subspace Fock polarization state three mutually unbiased bases rate two photons six-state
m5500  "double clicks" "two-photon" bound "three bases" photons threshold measurement polarization monitoring multiphoton events measurement-device six-state
m5501  "double-click" "one third" six-state protocol probability two photons three random bases squashing efficiency optical measurement
m5502  "double-click" six-state "1/3" active basis choice two photons threshold detectors arbitrary state double clicks distinguish single photon
m5503  "double-click" "lower bound" photon number arbitrary input angular momentum polarization minimum efficiency mismatch flag-state squasher monotonicity analytical proof n photons
m5504  "multi-click" analytical Fock space reduction threshold detectors lower bound arbitrary n-photon states mode dependent efficiency experimental photonic receiver multiple modes contribution
m5505  threshold photon detection basis independent two qubit state polarization spin photon-number witness multiple photons using three Pauli measurements coincidence probabilities no click source independence
m5506  second order polarization coherence unpolarized biphotons polarization squeezing maximum coincidence probability three Stokes parameters bunched unpolarized two photons perfect correlations
m5507  symmetric two photons second order anticoherence polarization total variance mutually unbiased three measurements spin one biphoton quantum tomography linear optics Pauli correlators
m5508  generalized uncertainty bound collision probability mutually unbiased bases two copies symmetric Pauli 2-design coincidence probability all particles bunched qubits optical threshold source
m5509  monotonicity lower bounds "double-click" squashing "flag-state" light receiver modes detector device measurements n photons dimension reduction 2025 2026
m5510  analytical proof monotonicity minimum double-click operator active photodetection multiphoton subspace Zhang Lutkenhaus conjecture active detection measurement 2026 multi-click Huppert Scholz
m5511  threshold photodetection "double-click" "monotonicity" "active" n photons arbitrary bases optical detectors efficiency mismatch minimal click eigenvalue
m5512  six state polarization active detection "double-click" double click rate multi photons t design reduced density matrix three orthogonal bases squashing photon number certifying source
m5513  entanglement verification with detection efficiency mismatch 'double-click' minimum n photons Zhang Lutkenhaus active conjecture solved 2026
m5514  projective 2 design mutually unbiased bases qubit measurement swap symmetric projector exact Roy Scott theorem qubit octahedron state tomography
m5515  second order polarization moments two photon polarization density matrix spin 1 biphotons tomography Stokes parameters orthogonal analyzer three axes coincidence tomography qutrit
m5516  self calibrated bound single photon probability before attenuation number resolving detector efficiency unknown Bernoulli thinning probability one count upper bound one half Fock input single-photon fidelity loss
m5517  single photon benchmark probability exactly one detected photon lower bound preloss photon fraction unknown efficiency loss attenuation p1 Wigner negativity Sekatski 2/3
m5518  probability one surviving photon after loss at most 1/2 two photon Fock multiphoton loss input single photon fidelity detector efficiency independent lower bound analytical Sekatski
m5519  single-photon content photon number statistics benchmark at least single photon weight unknown efficiency Bernoulli loss source-independent autocorrelation one half two thirds quantum optics 2026
~~~

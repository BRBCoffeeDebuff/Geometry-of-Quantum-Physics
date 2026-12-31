# Note 21 · Literature and pre-computation design

27 December 2026 · [Source 570fc43](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/570fc4394ce31b10dcd6106656150dbaeaa849cb) · [Previous action study](../ActionTransfer/README.md)

**Claim under test.** Which parts of a universal exchange follow from compact phase, a normalized symplectic area or a number-conserving two-mode detector? Given the pre-recombination distribution of $k$ units in the second arm out of $n$, can a lower bound on the probability of a click in an intended dark output exclude depositing all $n$ in one arm even with arbitrary phase coherence and imperfect efficiency? The two measurements are on independent randomized repetitions.

## Prior results

The search included web and scholarly queries, the cited perfect polarization characterizations and their precursors, prior and subsequent optical certification work, geometric quantization and operational photodetection. Locations below refer to public texts. Coverage is selective, without a complete citation graph. No priority claim.

* [Wernli, Theorem 16 and Eq. 68](https://arxiv.org/pdf/2306.00178#page=33), lecture notes. Integral symplectic flux already contains a scale of action. Compare [LocalPhase §4](../LocalPhase/README.md) and [ActionTransfer §3](../ActionTransfer/README.md) for common scaling and the classical counterexample.
* [Gour & Spekkens, Lemma 2](https://arxiv.org/pdf/0711.0043), [New J. Phys.](https://doi.org/10.1088/1367-2630/10/3/033023). A covariant operation admits number shifts with number-dependent coefficients. This permits multiple transfer laws. The excitation ladder is built into the setting.
* [Goldberg & James, Eqs. 23–30, especially 28](https://arxiv.org/pdf/1710.06869#page=6), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.96.053859), following [maximally polarized states](https://arxiv.org/abs/quant-ph/0610032). Perfect polarization allows an arbitrary state in a single bright mode with vacuum orthogonal to it. In a fixed number sector this is a spin coherent state. Use the exact dark-port fact as prior work.
* [Aolita et al., Theorems 3 and 5](https://arxiv.org/pdf/1407.4817#page=5), [Nature Communications](https://doi.org/10.1038/ncomms9498) and [Schadow et al., Theorem 1, Eq. 32](https://arxiv.org/pdf/2602.12269), 2026 preprint consulted. They bound fidelity to optical targets using measured observables, including reversal of the intended transformation in the latter. Our target has all excitations in one input. We ask which dark rates are compatible with a specified **other-basis diagonal**.
* [Brida et al., Eqs. 1–3 and preceding single-detector formula](https://arxiv.org/pdf/quant-ph/0606201), [Optics Letters](https://doi.org/10.1364/OL.31.003508). Standard no-count weight $(1-\xi)^j$ on $j$ photons. [Lolli et al., Fig. 2](https://arxiv.org/pdf/1306.5385), [journal](https://doi.org/10.1063/1.4815922), resolved multiple pulse heights at 1570 nm. Their zero peak was excluded from that histogram. It supplies no unconditional zero fraction here.

The ideal efficiency envelope is the squared classical fidelity overlap, a direct positivity calculation. For inefficient detection test whether the same aligned amplitudes maximize the no-click probability at every efficiency. The proposed useful step is an explicit compatibility check under known losses. It relies on the bosonic measurement model and does not explain the origin of the integer spectrum.

## Frozen tests

1. Separate a continuous classical circle, a prequantized sphere, and a quantum number ladder. Vary the action units, skip harmonics and remove a fixed excitation count. Compare a uniform rescaling in Note 12. Demand the same universal absolute step without inserting a scale, or record the point where it enters.
2. With one independently calibrated action unit, use a source containing exactly one excitation, a vacuum input and coherent light of mean .2. For frequencies 200 and 400 THz report energy in units of the calibrated first spacing. Resolve transmitted and absorbed energy separately. Compare to continuous calorimetry, ideal quantum counts and a readout that puts all units in one arm with the same mean. Check a balanced splitter and an unbalanced one. Keep zero events.
3. In each fixed $n$ sector put both outputs in a calibrated inverse mixer. Freeze the bright direction $(\sqrt{1-p},\sqrt p)$ and monitor the orthogonal output with a threshold counter of efficiency $\xi$. Test the extremal no-click proposal for $n=1,2,3,5,8$, $p=.5,.23,.81$, $\xi=0,.35,.8,1$ and vacuum separately. Check independent construction in a symmetric tensor basis against exponentiation of the two-mode generator. Include the ideal binomial, the two endpoints only, loss of coherence, a wrong phase and random mixed states, seed 210019. Require probability and matrix discrepancies below $10^{-11}$ and zero violations beyond that tolerance. Keep clicks due to inefficiency separate from background clicks. Test zero coupling, both endpoint directions and vanishing efficiency analytically.
4. The main contrast is two units at a balanced splitter, with the recombiner calibrated independently. Treat other simulations as checks. State a realistic decision rule with its source, dark noise, recovery, efficiency and calibration assumptions. A discrepancy concerns the indicated transfer/readout model only.

## Searches

Run a10 used the scholarly interface. The others used web search. The broad screen extended to candidate single-coherent-probe reconstructions. Those are not needed for the count comparison.


~~~text
a1  site:arxiv.org quantum mechanics particle circle self-adjoint extensions momentum spectrum shifted phase quantum rotor angle U(1) angular momentum periodic action operator
a1  site:arxiv.org Geometric quantization Bohr Sommerfeld circle action holonomy integral symplectic sphere Wernli harmonic oscillator examples
a2  site:arxiv.org geometrical formulation quantum mechanics CP1 sphere spin expectation momentum map quantum measurement energy quantization Ashtekar Schilling symplectic form
a2  site:arxiv.org compact group quantum harmonic oscillator phase circle canonical phase POVM number unilateral shift lowering Susskind Glogower unitary vacuum
a3  site:arxiv.org quantization energy photons optical homodyne coherent wave indivisible Planck postulate detector action phase winding Poisson energy measurement optical passive linear loss detection counting statistics Glauber theorem
a3  site:arxiv.org beam splitter conditional photon subtraction pulse single photon detecting energy number resolving binomial losses Fock photons photon statistics beam splitter photon number resolving detection coherent
a4  site:arxiv.org U(1) representation weights ladder phase covariant quantum channel Kraus definite energy transfer quantum reference frames asymmetry modes symmetric operations shifts exact
a4  time translation covariant quantum channel energy shifts Kraus Bohr frequencies heat measurement exact quantum interaction covariant instruments Marvian Spekkens Lostaglio
a5  site:arxiv.org "U(1)-invariant" Kraus operators shift number reference frame Gour Spekkens U(1) shift operator Lemma number superselection degree quantum
a5  site:arxiv.org resource theory quantum reference frames Gour Spekkens Lemma U(1) Kraus operator definite shift S k
a6  site:arxiv.org Bosonic mode phase covariant operation loss channel Kraus photon loss beamsplitter binomial Poisson pure attenuator operator-sum fock states analytic Ivan Sabapathy Simon
a6  site:arxiv.org energy resolving detectors single photon energy measured calorimeter TES optical wavelengths photon number resolving energy photons wavelength spectrum photons visible two wavelength
a7  site:arxiv.org harmonic oscillator angle variable no self adjoint phase number shift operator vacuum unitarity Susskind Glogower unilateral shift phase operator number positive
a7  site:arxiv.org "Wernli" Lectures Geometric Quantization example spectrum harmonic oscillator prequantum bundle sphere integrality
a8  site:arxiv.org loss channel characterized mapping coherent states coherent states quantum limited attenuation phase covariant pure output coherent circle tomography exact rigidity attenuator channel amplifier minimal noise
a8  coherent state process tomography single radius phase circle covariant quantum channel unique pure loss attenuation moments input amplitude maps beamsplitter uniqueness
a8  site:arxiv.org channel maps coherent states into coherent pure states classify bosonic channels maps pure annihilation eigenstates phase covariant
a9  site:arxiv.org robust certification pure loss channel coherent state input output self testing attenuator estimate fidelity quantum benchmark truncation Fock energy conservation
a9  site:arxiv.org energy conserving beam splitter unitary expectation coherent amplitude equality pure optical loss channel identification non Gaussian same mean photon number calibrated output coherent
a9  site:arxiv.org certification bosonic Gaussian channel pure loss attenuation single coherent probes verification Wu Bai coherent
a10  site:arxiv.org phase covariant coherent states  phase ring finite number tomography loss channel unique coherent shot noise saturate pure channel linear independence output
a10  site:arxiv.org certification loss channel phase covariant coherent probes phase randomized Fock decoy states trace distance energy bounded tomography beam splitter
a11  site:arxiv.org dark mode annihilation operator fixed total photon number polarization perfect polarized n photon binomial SU(2) coherent states theorem degree polarization beam splitter visibility
a11  site:arxiv.org first order coherence unity visibility perfectly polarized states quantum optics two modes fixed total photon number SU2 extremal mean spin proof dark port
a11  site:arxiv.org first-order polarization fixed photon number all photons in same polarization pure state SU(2) coherent unique Stokes operators perfect polarization
a12  site:arxiv.org fidelity witness number of photons orthogonal modes bound target Fock fidelity certification linear optical networks Aolita Fock state transformed static modes measurement
a12  site:arxiv.org verification fidelity Dicke spin coherent total angular momentum extremal eigenvalue first moments self test optical photons polarization dark port photon number
a12  site:arxiv.org decoy states coherent pulse mixture estimate single photon yields positive error contributions bound quantum optics detector tomography dark port imperfections
a13  site:arxiv.org verifying passive unitary linear bosonic operations on Fock input photon number dark counts certification multiphoton interferometer using coherent light probes nonlinear deviations single input beamsplitter
a13  site:arxiv.org nonlinearity losses optical beam splitter transformation Fock single mode phase shift dependent photon number intensity visibility first order bounds binomial quantum measurement
a14  site:arxiv.org "perfectly polarized" "SU(2)" states all photons in same polarization mode necessary sufficient degree polarization one quantum light pure mixed states Goldberg
a14  site:arxiv.org "perfect polarization" Stokes fully polarized quantum states polarization degree unity coherent states mixed theorem
a15  site:arxiv.org single photon pulse height two wavelengths detected photon number optical transition edge sensor two different laser wavelengths energy peaks calibration near infrared optical TES photon energy spectrum
a15  site:arxiv.org single photon detector optical energy resolution photon number calorimeter energy spectrum wavelength TES photon number visible infrared peaks
a16  site:arxiv.org optimal pure state given diagonal maximization observable entrywise positive matrix off diagonal coherence nonnegative density operator maximizing fidelity given photon number distribution
a16  site:arxiv.org maximum interference visibility given photon number statistics two mode fixed number phase amplitudes phase aligned Stokes polarization dark port no-click bound
a16  site:arxiv.org maximum fidelity given diagonal of density matrix pure state Bhattacharyya positivity aligned absolute amplitudes probabilities quantum coherence
a17  site:arxiv.org no click probability phase coherent maximization two mode Fock statistics binomial photon detector POVM recombiner dark port Bures angle pure state nonnegative coefficients photon distribution
a17  site:arxiv.org quantum interferometer photon counting min dark port power fixed populations total number coherence extremes visibility positivity inequality
a17  site:arxiv.org photon number statistics first order coherence inequality upper bound visibility two modes off diagonal Schwarz polarization
a18  site:arxiv.org second quantization contraction identity bosonic no click detection efficiency operator q^N second quantized matrix quantum optics beamsplitter
a18  site:arxiv.org purity constraints optical coherence fidelity maximum fixed probabilities classical fidelity maximum Uhlmann rank one pure state probability overlap diagonal mixed states
a19  "High intrinsic energy resolution photon number resolving detectors" Lolli DOI
a19  "Certification of linear optical quantum state preparation" Schadow published DOI
a19  "Joint multipartite photon statistics by on/off detection" DOI Brida
~~~

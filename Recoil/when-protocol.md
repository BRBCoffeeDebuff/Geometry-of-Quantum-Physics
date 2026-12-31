# 28D · Coherent times of transfer

28 December 2026 UTC · [Source ad71c5e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ad71c5e588b6f899da9b4dc4daa9ddb2e050a697) · [When a record is made](urn.md)

**Claim to test.** Keep each fresh source and column together after it meets the common receivers. No time-of-transfer record. Can the state of two successive launch registers always be a mixture of independent alternatives when the reported labels have a common-ray model? Test a necessary and sufficient criterion using coherence summed over matched ports, zero transfers and two transfers. Allow a fixed but unknown receiver state and partial loss of coherence between the two possible times.

## Nearest results before the calculation

* [Datta et al.](https://doi.org/10.1209/epl/i2004-10138-1), published Europhysics Letters (2004), [Eqs. (3)–(10)](https://arxiv.org/abs/quant-ph/0307207) derives the two-atom reduced state and sequential micromaser correlations. Closest dynamical special case is [Ghosh, Majumdar and Nayak](https://doi.org/10.1142/S0219749907002840), Int. J. Quantum Information 5 (2007), [Eqs. (9)–(13)](https://arxiv.org/abs/quant-ph/0603039). Two excited two-level atoms traverse a single Fock-state cavity. The four amplitudes already exhibit the single-mode effect. Entanglement of successive atoms and number-dependent Rabi oscillations are prior work.
* [Chou et al.](https://doi.org/10.1038/nature04353), Nature (2005), [Eqs. (3)–(4)](https://arxiv.org/abs/quant-ph/0510055) gives the coherence threshold with vacuum and double-event penalties for a pair of projected modes. [Usmani et al.](https://doi.org/10.1038/nphoton.2012.34), Nature Photonics (2012), [Eq. (1)](https://arxiv.org/abs/1109.0440) measures a corresponding visibility bound. See also [Ray and van Enk](https://doi.org/10.1103/PhysRevA.83.042318), PRA (2011), [Secs. III–IV](https://arxiv.org/abs/1101.0846) on unresolved modes and differences with two-photon interference. No priority claim for such a witness.
* The [28C screen](urn-protocol.md), particularly Brzić et al. Theorem 2, covers the shared direction conditional on a fixed number of additions. The question here keeps coherence between different allocations of the **same** total to two times. Investigate exact sufficiency for separability in this constrained family with arbitrarily many internal labels. A projected two-qubit concurrence by itself cannot prove that direction for high-dimensional registers.
* Screened predecessor and later micromaser work, number-state inputs, multiple cavity modes, single-rail witnesses and coherent histories. Locations refer to open manuscripts. Citation and full-text coverage are incomplete. Treat mathematical consequences as applications of these results unless independently established otherwise.

## Frozen controls and rejection rule

Use the same m equivalent oscillator ports as [28B](bright.md). The active label includes the empty source. Keep all source levels accessible. For a baseline, impose the [28C](urn.md) time record or trace out the two sources. Compare also direct conventional joint quantum propagation. A matched time interferometer combines the two allocations of one transfer separately for each port. Its two signs, no transfer and two transfers are recorded on every pair. An instrument on columns alone is a negative control.

Check normalization, the full two-register state, partial transpose and a direct separable construction where claimed. Require absolute errors below $10^{-8}$. Use exact resonant matrix exponentials against analytic rotations and include the original chirp, zero coupling, equal steps, complex seeds, dephasing, imbalance and three modes. Hold out four modes and unequal pulse timings. Mark the boundary cases. Any nonzero witness in the alleged separable region beyond tolerance or any negative partial transpose there rejects the classification. Numerical positivity alone cannot certify separability.

Single primary circuit comparison from vacuum with two modes and resonant areas $\pi/4$ and $2\pi\sqrt{2/3}$ in the [28C units](urn.md). Tune the second pulse to return after a full amplitude cycle in the one-occupied sector. Combine the paths at their calculated relative phase. Score +1 for the constructive one-transfer output and −1 for all other registered outcomes including zero and double transfers. Unregistered pairs score zero. Independent registration .92, symmetric sign confusion .02, further mean error bounded by .010, one-sided size .01 and target power .95. Other settings are diagnostics. No new physics is implied by agreement with quantum theory.

## Search ledger

~~~text
m3936  "micromaser" "entanglement" successive atoms initial excited cavity Fock state PPT concurrence sin theta n+1 two atoms entanglement generation consecutive atoms
m3937  "entanglement" two consecutive atoms excited vacuum micromaser one after another concurrence sin sqrt2 Rabi reduction condition
m3938  "micromaser" "successive" atoms entanglement witness two-level Schrödinger field entanglement transfer initially excited atoms pure number state
m3939  "entanglement" atomic beam successive entangled atoms vacuum field Jaynes Cummings excitation two atoms non-overlapping initial excited cavity criterion concurrence
m3940  entanglement of two three-level Lambda atoms successively interacting two-mode cavity spontaneous emission polarized photons entanglement atoms bright states quantum correlation
m3941  "two-mode" "successive" entanglement Lambda atoms cavity two modes degenerate entanglement generation micromaser atomic correlations
m3942  "sequential" "entanglement" two Lambda atoms interacting with two mode cavity single excited modes stimulated emission atomic entanglement PPT qudit
m3943  micromaser atom pair single photon path coherence entanglement witness indistinguishable photon stimulated emission two-time interference anticorrelation vacuum probabilities dual rail
m3944  coherence in single photon entanglement witness vacuum two photon emission single excitation PPT concurrence visibility sqrt P00 P11 temporal modes
m3945  "entanglement" multi-mode single photon witness concurrence detection lower bound internal modes vacuum two photons sum coherence beam splitter Simon DLCZ
m3946  "single-photon entanglement" "multimode" internal degrees of freedom witness vacuum two-photon probabilities concurrence PPT single excitation indefinite modes
m3947  "entanglement" block isotropic single excitation qudits vacuum symmetric state twirling Werner symmetric extensions internal degrees modes witness partial transpose single excitation entangled
m3948  "stimulated emission" "successive" entanglement atomic pairs universal cloning micromaser atom atom entangled time bins
m3949  "consecutive" "micromaser" entanglement atomic pairs concurrence initial Fock state 2025 2026
m3950  Pólya urn process coherent superposition quantum trajectories missed emission Dicke temporal entanglement number dependent Jaynes Cummings sequential photons
m3951  quantum walk Pólya urn coherent addition time bins correlations emission one photon entanglement unrecorded histories discrete stimulated emission heralded cloning channel
m3952  "transposition" "cloning" complement quantum channel symmetric projector postselected coherent superposition emission partial transfer separability
m3953  quantum channel coherent superposition different numbers emitted photons unruh channel bosonic universal cloner SU(d) temporal modes entangled emissions
~~~

~~~text
m3956  single excitation entanglement verification "multimode" concurrence lower bound 2 sqrt p00p11 photon entanglement Chou van Enk 2005 coherence visibility equation
m3957  "two atoms" "Fock state" entanglement Majumdar Nayak effect cavity statistics Ghosh Jaynes Cummings sequential atom pair published DOI
m3958  "successive" two multilevel atoms "two-mode" cavity "atom-atom" entanglement Lambdas degenerate vacuum emission sequential nonoverlapping
m3959  "consecutive" "multilevel" atoms entanglement successive degenerate micromaser sequential interaction three-level atoms two-mode vacuum cavity polarizations
m3960  multimode photon entanglement criterion single photon temporal modes coherent "single photon" two memories multiple polarizations local partial transpose visibility multimode qudits
m3961  multipartite single photon entanglement indistinguishable particle occupation modes superselection separability visibility multimode single vacuum overlap mode pairing
m3962  "micromaser" successive atom pairs entanglement single-mode thermal Fock concurrence b1 b2 "one-atom" early micromaser two atoms Fock entanglement 1990
m3963  "atom-atom" entanglement "micromaser" sequence excited concurrence 2026 vacuum trapping states successive atoms entangled
m3964  "single-photon" entanglement witness multimode multiple modes qudits vacuum two photon term coherence matrix trace swapping single-rail
m3965  entanglement in two temporal bins successive emission emitter multidimensional local Fock spaces single excitation qudit separability probability ratio
m3966  "Effects of Cavity-Field Statistics on Atomic Entanglement" "10.1142" Ghosh Nayak 2007
m3967  "successive" atoms quantum cavity "two atoms" Fock state arbitrary multimode emission Jaynes Cummings sequential entanglement Ghosh 2007 Schrodinger single photon partial transpose
m3968  "single-photon entanglement" "multiple modes" bounding concurrence measurement unknown modes local filter flag probabilities Cauchy Schwarz Chou van Enk
m3969  measuring entanglement of atomic ensembles Chou van Enk 2005 "concurrence" presence of more than one mode probabilities witness partial transpose different internal modes
m3970  "single-excitation" "entanglement" "vacuum" multiphoton contribution postselection memories entanglement lower bound coherence overlap modes sum local measurement witness W states
m3971  "single excitation" "partial transpose" photon witness higher dimensional vacuum bound entanglement criteria pair of local Hilbert spaces excitation overlap sum coherences
~~~

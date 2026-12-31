# 28B · Can we fix the oscillator with one calibration?

28 December 2026 UTC · Source [9cad5d9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9cad5d9e00bc80eced0dce64275620f5fdb34cd6) · [Original test](test.md) · [Original solver](check.py)

**Small claim.** A source can raise either of two receivers at an exact tie. Replace the ideal unit steps by the ordinary square-root matrix elements. Can one forward coupling calibration restore the old total debit, allocation and phase-dependent probability of returning to the center? Inspect the final control of [sweep.csv](sweep.csv). The last two distinguishabilities computed by reports() there are ideal-shift reference values even on that row. Preserve it, compute the physical values separately and annotate.

## Originality check before extending the calculation

* [Simon, Weihs and Zeilinger](https://doi.org/10.1103/PhysRevLett.84.2993), published PRL (2000), [preprint](https://arxiv.org/abs/quant-ph/9910048) Eqs. (6)–(10), relates stimulated pair creation and cloning. [Kempe, Simon and Weihs](https://doi.org/10.1103/PhysRevA.62.032302), PRA (2000), [Eqs. (1)–(7), (19)–(21)](https://arxiv.org/abs/quant-ph/0003025), gives the three-level emitter, the enhanced matrix element and the atomic partners. The physical state and its 2 to 1 preference with one initial photon are prior work.
* **Closest general result.** [Fan, Weihs, Matsumoto and Imai](https://doi.org/10.1103/PhysRevA.66.024307), PRA (2002), [Eqs. (13)–(15)](https://arxiv.org/abs/quant-ph/0112094) gives the whole fixed-number qudit transformation. Set their input number M to K, d to the number of receivers and N and l to one. This includes the occupation multiplier and collective coupling. No fresh claim for that reduction or its one-body consequences.
* [Kyoseva and Vitanov](https://doi.org/10.1103/PhysRevA.73.023420), PRA (2006), [Eqs. (2)–(9), Sec. II](https://arxiv.org/abs/0802.4254) gives the common-envelope Morris–Shore reduction with degenerate branches. The interaction ratios must remain fixed. [De Martini, Pelliccia and Sciarrino](https://doi.org/10.1103/PhysRevLett.92.067901), PRL (2004), [Eq. (2) and following fidelity ratios](https://arxiv.org/abs/quant-ph/0312124) gives a related optical experiment on cloning and the complementary output, with a different source and analyzer.
* Traced the stimulated-emission result back to the earlier Hamiltonians and forward to the qudit extension and optical tests. Also screened phase references, photon addition, which-way information and subsequent reviews including [Scarani et al.](https://doi.org/10.1103/RevModPhys.77.1225). Locations refer to open manuscripts. Indexed web and academic searches, no exhaustive citation graph or paywalled full-text check. The narrow task left here is diagnosing the fixed reset and the two readers in this particular comparison. No priority inference.

## Frozen comparison

Keep the previously supplied one-excitation source and energy-matched receivers. Dimensionless sweep, p = X = .7, equal links and the original bare column inverse. Compare the quantum ladder and ordinary bosons by direct propagation. The classical star predicts equal continuous deposits at a tie with no stored occupation parameter. Its phase reset retains interference with the center. Attaching quantum degrees of freedom changes both the preparation and record. The standard quantum comparator uses the identical Hamiltonian, trace and number measurement. It should agree.

* Use K = 1 balanced coherent input at T = 32 to compare to the last row. Adjust only the common forward amplitude from the known coupling norm to match the bare pulse. Hold the setting at T = 8 and 128 and for K = 0, 2, 3, 6. Test imbalanced, complex and incoherent inputs, zero coupling and a three-port case. Require absolute probability and normalization errors below $10^{-8}$ between full occupation evolution and the reduced prediction at exact ties. Tighten the solver separately. Compare to the stored record to the same tolerance. Zero duration is an identity check. Deliberately break degeneracy or link equality. Report failures of the symmetric formula.
* Failure of the single calibration claim requires even one incompatible observable after matching total debit. Seek a bound independent of any pulse rescaling. Record misses and central events. Use one prospective test, the difference of two central returns at phases 0 and $\pi$ for K = 1 and T = 128. One-sided size .01, target power .95, symmetric outcome flip .02 on .92 registered, additional bounded probability bias .005 per setting. Remaining scans are mathematical and numerical checks only. No experimental data.

## Search ledger

~~~text
m3880  "Morris-Shore" quantized field two-mode Raman V Lambda Jaynes Cummings degenerate atom bright state photon-number dependent Rabi angular momenta two outputs
m3881  stimulated emission Lambda three-level atom cavity "n+1" polarization two-mode exact time dynamics bright state dark state laser detuning Fock total number fixed
m3882  stimulated photon emission bosonic enhancement two modes universal quantum cloner qubit one atom lambda stimulated emission creation operator bright mode fidelities optimal polarization number
m3883  "quantum cloning" "stimulated emission" Lambda atoms exact analytical solutions photons N+2 Hamiltonian angular momentum entangled qubit anticloning
m3884  optimal universal NOT cloning machine stimulated emission stimulated emission projected spin coherence emitted polarization single addition photon creation operator interferometer recovery phase unobserved ancilla recoil
m3885  "stimulated emission" "visibility" entangled photons two mode quantum cloner path distinguishability photon population Creations Jaynes cummings coherent reference equal couplings number shift
m3886  multimode Lambda atom quantum cloning SU(d) universal stimulated emission anti-clone information about state symmetry exact branching fraction N+1 N+d stimulated emission number two-mode
m3887  "visibility" "cloning" universal NOT optical phase stimulated emission path interference idler polarization quantum eraser photon addition interference adjacent states
m3888  "dephasing" stimulated emission two modes fixed total number covariance distinguishability photon number conditional states which way visibility translated photon addition optical interferometer complementarity
m3889  "stimulated emission" "which path" photon-added states visibility interference contrast atom two alternative orthogonal emission modes quantum state indistinguishability Fock states
m3890  "light" "bright states" multimode Jaynes-Cummings emission initial photons N state square root occupation Lambda atom two degenerate transitions Morris shore exact time dependent detuning
m3891  Lambda three level atom two-mode quantized field emission entanglement photon number probability amplification stimulated emission arbitrary photon field creation operators n+m+2
m3892  "two-mode" "stimulated emission" quantum SU(2) cloner N to N+1 Fock spin qubit environment partial trace shrink fidelity photon addition stimulated transition formula
m3893  "bosonic enhancement" "quantum cloning" photon addition linear amplification optimal universal quantum cloning arbitrary state stimulated emission Hamiltonian single atom Lambda system
m3894  "phase" "quantum reference frame" two mode interferometer photon creation operator stimulated emission visibility number readout optimal quantum cloner distinguishability
m3895  "universal-NOT" channel complementary channel universal cloning n symmetric decreased spin reduced matrix (N+2) environment depolarizing map photon number input
m3896  single excitation pulse phase transfer ordinary harmonic oscillator coupling vs Susskind Glogower photon creation operation which way Ramsey interferometer recoil Bell optimal spin coherent state 2026
m3897  "time dependent" "Morris-Shore transformation" degenerate Hamiltonian constant ratios quantum control bright superposition multi level couplings Rabi frequency
m3898  "interferometry" "photon addition" distinguishability coherence stimulated emission exactly two orthogonal modes conditional creation quantum interference visibility fringe photon which path
m3899  "which-way" stimulated emission state two resonator mode one photon cavity photon number entanglement interferometer visibility phase induced coherence quantum repeat
m3900  "quantum cloner" "phase reference" cloning stimulated emission photon addition SU(2) one photon addition charge asymmetric nonorthogonal arms which way information
m3901  L stimulated emission orthogonal modes one photon additions finite two mode which way visibility bosons interference induced coherence number states Hilbert space under stimulation two resonator delay
m3902  "general" "Kempe" "qudits" stimulated emission arbitrary symmetric states exact universal cloning machine d-level Fan single emission matrix elements
m3903  multi-mode stimulated emission "symmetric" Hamiltonian photon cloning anti-clone arbitrary states fidelity M+d qudits Fan
m3904  2026 cloning complementary channel single anticlone output conjugate cloning polarization photon creation fixed number coherence matrix bosonic coherent state
m3905  "stimulated emission" counting stimulated added photon versus coherent phase which path distinction path erasure maximum visibility photon seeded universal cloner distinguishability
~~~

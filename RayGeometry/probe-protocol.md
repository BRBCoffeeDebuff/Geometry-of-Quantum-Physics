# 34K · Can a ground-state stability test replace the energy budget?

29 December 2026 UTC · [Source 342617e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/342617e769123dc7497ecfea00651a3d92a4462e)

**Smallest question.** Start with the linear map $W$ and free energy $H$ of [34J](budget-proof.md) with a graph-norm bound only. A finite probe has one idle state and one excited state for each tested orthogonal component of $W$. Use a tunable excited energy $s>0$ and exchange coupling $\gamma\sqrt s$ multiplying the same lowering components. Keep the free source Hamiltonian on both sides. When is the idle vacuum still a lowest state? Can one infer the full budget from such tests, and is that any more fundamental than the original condition? Test individual versus simultaneous probes, product versus joint states, finite energy and coupling calibration.

## Prior work

* [Hwang and Plenio, Jaynes–Cummings lattice, Eq. 1 and Fig. 1](https://arxiv.org/pdf/1603.03943#page=2) use the ratio of the exchange amplitude to the geometric mean of the two frequencies. The critical point and ordinary ladder are known. Their discussion of counter-rotating terms matters here. [No-go debate](https://arxiv.org/abs/1006.1801) concerns actual microscopic couplings. A designed rotating exchange does not automatically describe matter in a cavity.
* [Schur elimination in Damanik et al., proof of Prop. 2.14](https://arxiv.org/pdf/0711.2703#page=27) is prior. [Helton et al. §1.3.2](https://arxiv.org/pdf/1412.1481#page=7) treat the distinction between scalar and matrix positivity for finite linear pencils. [Operator E-norms](https://arxiv.org/abs/1806.05668) concern energy-bounded operator estimates. The question here is a realization with energy charged for the remaining source and an arbitrarily tunable probe.
* [Skrzypczyk, Silva and Brunner around Eq. 2](https://arxiv.org/pdf/1412.5485#page=1) review complete passivity for independently composed copies and work under cyclic operations. It is different from stability of one reference vector under changing a coupling. Do not assume the latter follows from thermodynamics. Search covered high detuning, exchange, matrix positivity, stability, completely passive states, superradiance and subsequent work. Limited selected articles. No priority claim.

## Fixed checks

Use unit free frequency, one-channel ordinary and [repeated](ladder-proof.md) ladders. Compare the lowest energy in the total-excitation-two subspace at $s=8$, $\gamma=0.95$ to the idle vacuum, and refine $s$ and coupling separately. Hold out $s=1,2,16$. Check spectra with direct matrices, analytic blocks and an intentionally broken coupling or wrong charge. Include a model passing single-channel tests but failing a joint test if possible. State which family of probes is logically required and the physical cost of switching. Keep any excited-state energy below vacuum distinct from an energy extraction protocol. Primary sign test uses a calibrated differential energy with 0.02 systematic allowance and .01 one-sided risk per model. If there is no sign change, keep the failed setting and quantify how far below threshold it falls.

## Search ledger

~~~text
n7642  Jaynes Cummings critical coupling ground state instability rotating wave g squared resonance vacuum superradiant phase transition bosonic modes counterterm
n7643  positive linear pencil scalar versus matrix levels free spectrahedron oscillator row contraction Schur complement numerical radius operator norm completely positive dilation
n7644  Hamiltonian interacting system positive block operator matrix nonnegative coupling Pauli Fierz one photon auxiliary finite level probe ground state no go theorem superradiance A squared
n7645  energy preserving unitary resonant ancilla vacuum energy stability passive quadratic quantum harmonic oscillator spring coupling strong interaction Jaynes Cummings lower bound positive Hamiltonian
n7646  quantum energy constrained operator norm amplified observables positive energy budget matrix valued fields completely bounded Shirokov energy operator norm
n7647  passivity complete passivity Pusz Woronowicz coupled ancillas noninteracting activation ground state linear coupling quantum thermodynamics strong interactions measurement cost
n7648  Friedrichs Lee model singular coupling general energy form stability criterion self energy boson vacuum excited Schur complement positive threshold bound state
n7649  site:arxiv.org Jaynes-Cummings "ground state" level crossing coupling sqrt product frequencies vacuum instability JC quantum phase transition rotating wave 2016 Hwang
n7650  site:arxiv.org stability bounds Jaynes Cummings Hamiltonian positive coupling rotating wave radiation oscillator vacuum ground energy threshold no go superradiance A2
n7651  site:arxiv.org operator matrix positive block 2x2 Schur complement contraction positive semidefinite matrix unbounded forms factorization Kato
n7652  site:arxiv.org matrix range scalar level matrix convex domains completely positive linear pencil inclusion Choi difference positivity matrix tests Schur complements row ball
n7653  site:arxiv.org complete passivity tensor powers Pusz Woronowicz virtual temperatures ground states Gibbs state interaction V switched work
n7654  site:arxiv.org operator E norm energy constrained diamond norms Shirokov relatively bounded operators Hilbert spaces E norm
n7655  site:arxiv.org non rotating wave collective light matter coupling stability threshold superradiant no go theorem dipole gauge rotating wave critical scales Pauli Fierz optomechanics strong coupling
n7656  site:arxiv.org stability strong coupling vacuum breakdown Jaynes Cummings spectrum exact ground energies level crossings critical gc first excitation ground g squared omega
n7657  site:arxiv.org Schur complement positive block operator matrices quadratic forms nonnegative contraction lemma theorem Ando positive block matrices Douglas factorization
n7658  site:arxiv.org classical amplitude controls bosonic field matrix-valued coupling ground condition numerical radius ancilla spectral stability ladder coherent states quantum operator norm
n7659  site:arxiv.org general multilevel JC Hamiltonian high detuning limit effective operators dispersive Schrieffer Wolff shift second order qubit ground all frequencies stability
n7660  site:arxiv.org vacuum stable multimode model source rotating wave light matter positivity necessary sufficient condition linked operators no-go coherent quantum phase transitions
~~~

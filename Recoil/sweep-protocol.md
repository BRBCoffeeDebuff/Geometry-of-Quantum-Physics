# 28J · Does the prescribed frequency sweep admit the hidden phase?

28 December 2026 UTC · [Source e957c2b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e957c2be794f849b5324a5704d7a6853113926cc) · [Resonant construction](hidden.md) · [Degenerate reduction](bright.md)

**Small claim.** Replace the three resonant pulses by three positive-duration sweeps at a tie. Do any durations hide a phase applied to the third output from all pair states, while giving a strictly positive 28G score at a fixed analysis phase? Allow a single final phase adjustment but no intermediate phases or additional pulses. Track the size of the recoverable fringe independently. This tests the Note 12 pulse **shape** in the quantized 28B variation. It retains the assumed excitation, uses fresh source-column registers, vacuum receivers, no resets within a triple and equal links throughout.

## Closest results

* [Vitanov](https://doi.org/10.1103/PhysRevA.97.053409), PRA 2018, [Sec. II B preceding Eq. (9)](https://arxiv.org/abs/1802.00190), gives the real survival parameter for even coupling and odd detuning, citing [Vitanov and Suominen](https://doi.org/10.1103/PhysRevA.59.4580), PRA 1999. [Zlatanov and Vitanov](https://doi.org/10.1103/PhysRevA.101.013426), PRA 2020, [Eq. (24)](https://arxiv.org/abs/1909.07769), give the transpose rule on reflection. See also [Vitanov](https://doi.org/10.1088/1367-2630/ab6a38), NJP 2020, discussion of the two real special cases. This symmetry fixes one of two complex entries. It does not fix interference between transitions with different initial occupations.
* [Lazarou and Garraway](https://doi.org/10.1088/0031-8949/2009/T135/014016), Physica Scripta 2009, [Eqs. (1)–(3)](https://arxiv.org/abs/0809.3891), treat two atoms with displaced Gaussian couplings and extra chirps in one cavity. Compare [Ghosh et al.](https://arxiv.org/abs/quant-ph/0603039), Eqs. (9)–(13), IJQI 2007, sequential resonant amplitudes. [28B](bright-protocol.md) records the stimulated-emission and common-envelope reductions. We need cancellation of complex contributions from two different totals, in a fixed three-launch sequence.
* [Jansen, Ruskai and Seiler](https://doi.org/10.1063/1.2798382), JMP 2007, [Theorem 3](https://arxiv.org/abs/quant-ph/0603175), and [Cheung, Høyer and Wiebe](https://doi.org/10.1088/1751-8113/44/41/415302), J. Phys. A 2011, [Theorems 1–2](https://arxiv.org/abs/1103.4174), give quantitative adiabatic bounds. [Dalzell, Yoder and Chuang](https://doi.org/10.1103/PhysRevA.95.012311), PRA 2017, [Theorem 1, Eqs. (25)–(26)](https://arxiv.org/abs/1609.03603), use a bound involving the variation of an adiabatic parameter for a two-level search schedule. Any use here needs constants for our pulse and an implication for the pair experiment.
* Followed the reversal reference backward and forward into repeated-pulse and sign-jump work including [Chernev and Rangelov](https://arxiv.org/abs/2512.10432), preprint, abstract, which changes the detuning abruptly at peak coupling. See [28I](hidden-protocol.md) for collective interference and detection length. Open manuscripts and indexed searches, incomplete coverage. No priority claim.

## Comparison before computing

1. Durations $A,B,C$ replace the earlier area angles. For each previous occupation j use the real two-level Hamiltonian with diagonal $1.4s^2(3-2s)-.7,0$ and link $.4\sqrt{(j+2)/2}\sin^2(\pi s)$, time s from 0 to 1. The common .5 has been removed. Conventional quantum dynamics predicts every coherence by scalar paths or full occupation evolution. The original classical star at an exact tie predicts equal deposits for each independent pulse and has no stored quantum register to measure this observable. A lottery assigning definite transfer strings cannot generate a phase response through a diagonal density matrix.
2. Seek exact necessary conditions for the two complex cancellations, including vanishing amplitudes. Test whether chirp phases obstruct them. Use the best last phase for the 28G score, keep its operator fixed. Distinguish no phase response from a large response incompatible with this certificate. Try analytic exclusions in the weak and slow limits and a certified finite interval if possible. A complete negative result needs a proof. Report all finite searches with scope. The original duration 32, short launches and the resonant root are controls.
3. Compare an independent numerical sweep to a high-order reference. Aim for absolute error below $10^{-8}$ on refined points, separate grid resolution from integration error, check held-out durations 1, 8, 32, 128 and a broken phase control. Do not silently turn an approximate zero into an exact one. If viable use one fixed measurement, independent runs, size .01 and target power .95 with [28G calibration](robust.md). Otherwise quantify how large a gap a calibrated experiment would need. Do not use the phase optimizer as a set of outcomes to test on the same trials.

## Search log

~~~text
m4171  time reversal symmetric pulse two level systems even coupling odd detuning Cayley Klein parameter real Vitanov Landau Zener chirped phase proof
m4172  composite pulses chirped detuning antisymmetric coupling symmetric transition amplitude real phase parameter SU(2) propagator symmetry
m4173  "odd detuning" "even coupling" transition probability symmetric population inversion Rabi two-state
m4174  "antisymmetric" detuning "symmetric" Rabi pulse Cayley-Klein parameter real mirror symmetry time-dependent off-diagonal phase
m4175  chirped pulse adiabatic rapid passage phase symmetry two level Vitanov symmetric propagator final phase detuning reversed amplitude
m4176  chirped Jaynes Cummings chirped repeated atoms cavity changing detuning entanglement vacuum atoms time dependence three sequential
m4177  sequential chirped interaction cavity field Jaynes Cummings adiabatic entanglement atom pairs "three atoms" entanglement equal two-body measurements
m4178  "Jaynes-Cummings" chirped pulses interacting "successive" atoms cavity entanglement time-dependent coupling phases Poyatos Eberly
m4179  Landau-Zener-Stueckelberg interferometry spin entanglement no two-body coherence phase cancellation destructive interference in Jaynes-Cummings model
m4180  chirped driven stimulated emitter lower order phase interference marginal phase "entanglement detection length" Jaynes-Cummings
m4181  sequential adiabatic passage number dependent phase cavity two level repeated Jaynes Cummings chirp pulses hidden higher order interference quantum memory
m4182  "adiabatic rapid passage" Jaynes-Cummings photon number dependent phases adiabatic emitter vacuum coherent interference
m4183  "two state" nonlinear detuning smooth adiabatic passage sinusoidal coupling polynomial detuning phase parameter zero transition proof real Cayley Klein
m4184  three atom sequential cavity detuning suppression "two-body" entanglement Jaynes-Cummings dephasing GHZ adiabatic passage single chirp three pulses
m4185  marginal compatibility "three" phase dephasing cancellation pair GHZ excitation preserving sequential source chirps quantum collision model
m4186  two-level adiabatic passage symmetric detuning real survival amplitude generalized robust control real Cayley-Klein pulse 2026
m4187  Morris Shore stimulated emission complex phase two level pulse symmetry chirped detuning transition amplitude real reversal relation
m4188  symmetric real chirp survival amplitude zeros cancellation phase chirped sequential collisions quantum fields single mode "micromaser" atom coherence
m4189  analytic bound nonadiabatic transitions two levels mixing angle speed integral switching smooth detuning adiabatic error bound nonvanishing gap
m4190  rigorous quantum dynamics spectral gap error bounds adiabatic passage two-level atomic system probability upper bound mixing angle variations Jansen Ruskai integration by parts
m4191  Vitanov 2020 relations between repeated qubit gates symmetric antisymmetric detuning real parameter a earlier 1999 pulse propagator references 36
m4192  two-state time reversal Vitanov phase symmetry detuning reversal arxiv zero survival exponential chirp Allen Eberly model "real" pulse Cayley-Klein
m4193  time dependent effective Hamiltonian bounds nonadiabatic transitions quantum adiabatic theorem 2x2 integration by parts mixing angle adiabatic error adiabatic frame Landau Zener arxiv Kato
m4194  Jaynes Cummings cavity sequential three bodies atom chirp cancellation all two particle correlations phase W mixed state collective interference exact chirped Landau Zener phase
m4195  adiabatic passage micromaser atoms sequential cavity memory chirped "two-atom" phase detuning concurrence rotation pulse 2025 2026
m4196  geometric bounds transition probability nonadiabatic quantum search adiabatic algorithm fixed point two level bound error integrated derivative coupling angle schedule Dalzell Yoder
m4197  real Cayley Klein parameter even coupling odd detuning proof Vitanov time reversal 2026 symmetric composite pulses
~~~

## Quantitative follow-up after the exact exclusion

The first enclosure narrowed the last duration to [8.5625,12.984375] and the exact-cancellation second duration to [2.75,4.0625]. Signs in those cells forbid cancellation with a positive score. This motivated asking for a robust bound in terms of the larger of the two measured pair trace distances to the dephased output. The proposed strengthening is exploratory and uses no observed data.

[Peng et al.](https://doi.org/10.1103/PhysRevA.77.052107), PRA 2008, [Eqs. (2)–(4)](https://arxiv.org/abs/0811.2907), study complementarity in pure three-qubit systems. [Liu et al.](https://doi.org/10.1103/PhysRevA.111.062215), PRA 2025, [Proposition 1](https://arxiv.org/abs/2404.14323), compare classical information and coherence through discrimination. The proposed inequality instead bounds a particular mixed three-register witness by phase sensitivity of two marginals, restricted to the driven family. The resonant counterexample prohibits such a bound on all states. The expanded second-pulse interval was probed using the first run's saved data, after this further search. Retain both exact and quantitative checks. For the practical comparison test one score and four Cartesian pair readings simultaneously, allow independent calibration bias on all five, and specify a minimum resolvable gap.


~~~text
m4198  robust bound genuine tripartite entanglement witness by pair coherence trace distance approximate marginal compatibility sequential quantum emission pulses cavity higher order correlations
m4199  quantitative tradeoff three-qubit coherence visibility two-qubit fringe concurrence tripartite superselection W anti-W dephasing energy conserving amplitudes
m4200  Jaynes Cummings chirped coupling two-body coherence visibility upper bounds multipartite entanglement micromaser density matrices three atom number dependent
m4201  positive witness trace norm marginal lower bound pair distinguishability collective coherence linear bound biseparable two body phase energy conserving three qubits fixed chirp
m4202  quantum resource theory coherence correlated coherence pairwise trade-off genuine tripartite coherence marginal trace distance interferometry path distinguishability dephasing
~~~

## Challenge to the premise

After the pair bound, an exploratory grid of $160^3$ triples in steps of .25 up to 40 found **no positive score even without imposing pair invisibility**. The largest grid value was about −.0811, optimizing the last phase. If this obstruction is absolute the previous inequality has no discriminating power for positive readings from this sweep. Check that simpler possibility before recommending any pair experiment. Relax the first launch and the local readout phases if the proof allows. A positive example would instead retain the pair comparison.

[Schön et al.](https://doi.org/10.1103/PhysRevLett.95.110503), PRL 2005, [sequential isometries on pp. 1–2](https://arxiv.org/abs/quant-ph/0501096), describe the general reachable matrix-product family with controlled ancilla. [Naceur and Balada Gaggioli](https://arxiv.org/abs/2606.24645), preprint, Proposition 1, give finite-horizon reachability certificates. [Zhang et al.](https://doi.org/10.1103/PhysRevLett.127.110506), PRL 2021, abstract and examples, give conservation-law bounds in quantum control. The narrower test here restricts the last two waveforms and the 28G operator and asks for an all-duration certificate. Additional screen, still no priority claim.


~~~text
m4203  no genuine entanglement witness positivity sequential cavity atoms excited incoherent chirped sweeps positive semidefinite qubit witness nonresonant repeated interactions
m4204  dynamics entanglement 3 atoms in cavity field entanglement witness maximum tripartite coherences Jaynes-Cummings transition products rank 2 adiabatic quantum control restrictions
m4205  certified maximum witness value reachable states quantum control analytical bounds fixed Hamiltonian Jaynes-Cummings 3 qubit repeated interaction pulse area global optimization control quantum entanglement
m4206  upper bounds on entanglement detection witness accessible states sequential qubit channels repeated quantum interactions coherent quantum state generation matrix product states cavity 3 atoms
m4207  quantum control non-reachability witness convex optimization global upper bounds quantum optimal control unitary pulse durations 2026
~~~

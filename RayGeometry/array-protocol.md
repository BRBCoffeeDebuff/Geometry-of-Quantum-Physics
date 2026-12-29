# 34U · Can an array of individually weak receivers supply the missing bank?

29 December 2026 UTC · [Source 90096ba](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/90096ba4f8b5765e4188a1779cf82c6f5af9619d)

**Claim to test.** In [34S](collect-proof.md) and [34T](relay-proof.md), replace the ideal oscillator bank with $M$ independently prepared local systems in their vacuum. Require the same calibrated single-step transitions and positive lowering budget at each element, allowing arbitrary other levels subject to those restrictions. Scale the coherent drive of each element by $1/\sqrt M$. Is there a quantitative finite-size guarantee for storage and for the full transfer via this bank, uniformly over those unknown levels? Compare to collective oscillators using the known low-excitation approximation. Measure exact recovery separately from mean energy.

## Screen

* [Multilevel Holstein–Primakoff approximation, Eqs. 8–12](https://arxiv.org/pdf/0912.3947#page=3) gives symmetric occupation states and the square root of remaining population in the collective creation operator. [Atomic storage, Eqs. 4–6](https://arxiv.org/pdf/quant-ph/0203078#page=5) uses a weakly excited ensemble. [Quasi-homogeneous memory, Eq. 11](https://arxiv.org/pdf/quant-ph/0409185#page=2) studies the effective oscillator commutator. The collective boson limit itself is established prior.
* [Large-spin limit, Theorem 4.4](https://arxiv.org/pdf/math-ph/0310027) studies fluctuation operators. [Multilevel Tavis–Cummings, Table around Eq. 67](https://arxiv.org/pdf/2202.01433#page=12) and [recent regime comparison, Table I](https://arxiv.org/pdf/2605.24227#page=2) discuss finite excitation density and anharmonic corrections. Preprint links. The remaining test is uniform dynamical error over arbitrary covariant high-level transitions at bounded energy, with time-varying controls and a possibly noncanonical source. Literature and web indices and selected texts checked. No priority claim.

## Fixed comparison

Use the two-frequency source and target of 34T, frequency ratio three, initially one of each. Use the quarter-turn common-depth exchange on the way in and the reversed target exchange on the way out. Compare against an ordinary bank and the .75 direct limit of 34T, counting all elements and both operations. Consider simple elements unable to hold two, elements with extra transitions and unequal local behavior. Test one, two, four, eight, sixteen and larger numbers. Include a deliberately concentrated coupling or an unbounded upper link. Keep coherent sum amplitudes distinct from independent readings. Hold out equal frequencies and ratio five.

Compare a direct finite tensor or occupation enumeration with a reduced calculation, tracking norm and energy, convergence target $10^{-8}$. Count excursions that hit an already occupied element. Include a case where increasing the bank gives no guarantee. Report what assumptions are moved into its assembly and any dependence on allowed energy, time, bandwidth and connectivity. Primary question is whether the exact final target rate for eight calibrated single-occupancy elements exceeds the direct ceiling. If so give a comparison with .01 bias and .01 one-sided risk under each prediction, with independent preparation, endpoint checks, no conditioning on transfer, and no fitted controls.

## Search ledger

~~~text
n7827  collective oscillator quantum memory finite ensemble estimates Holstein Primakoff arbitrary spin levels low excitations 1/N storage fidelity dark state polaritons bosonic approximation
n7828  finite size errors in atomic ensemble quantum memory nonboson collision corrections probability duplicate excitation photon storage collective spin Dicke states Holstein Primakoff limit finite control
n7829  quantum central limit theorem fluctuations product states strong operator norm convergence bosonic Fock local spins low excitation energy subspace error bounds
n7830  oscillator limit of many multilevel emitters collective mode large N exact linearity universal saturation corrections dark states molecular polaritons nonlinearity multiple excitations
n7831  cavity quantum memory unknown two photon response ensemble atoms large N Dicke model state transfer bosonic approximation leakage higher excited states error bound Hamiltonian
n7832  site:arxiv.org collective spin memory exact transfer errors multimode quantum storage bosonic approximation ensemble finite number spin waves double excitations fidelity Fleischhauer Lukin
n7833  site:arxiv.org collective spin excitation Fock bosonic approximation Holstein Primakoff bounds norm error low lying convergence product state quantum central limit multilevel
n7834  site:arxiv.org quantum state transfer ensemble collective atom spin bosonic multimode number N fidelity scaling finite Tavis Cummings unwanted dark modes anharmonic excitons double occupations
n7835  site:arxiv.org ensemble anharmonic oscillators higher levels corrections order N collective modes linear response second excitation cavity molecular polaritons Tavis Cummings dark states two excitation subspaces
n7836  site:arxiv.org quantitative quantum local asymptotic normality strong convergence low density product states Fock norm comparison Dicke N multimode finite dimensional bounds
n7837  site:arxiv.org multilevel atoms collective excitation approximate bosonic mapping spin ensembles quantum memories Holstein-Primakoff representation N effective atom inhomogeneous coupling finite fidelity
n7838  site:arxiv.org bosonic birthday paradox collision free output finite modes bound photon pairs occupation norm bosonic Dicke state approximation conditional collective excitations
n7839  site:arxiv.org collective harmonic approximation Tavis Cummings molecular multilevel N to infinity nonlinear response few photons anharmonic harmonic limit permutation symmetry finite N exact upper polariton
n7840  "Multilevel Holstein-Primakoff" collective multilevel spin ensembles quantum memories fidelity corrections finite N boson mapping citations
n7841  "quantum memory" "Holstein" finite excitation corrections spin ensembles high-fidelity storage bound dark collective mode Tavis photon transfer nonsymmetric
n7842  site:arxiv.org collective bosonization error bound low excitation limit Fock quantum memory isometry storage retrieval Dicke Hamiltonian Holstein Primakoff finite quantum fluctuations norm bound quantitative
n7843  site:arxiv.org central limit theorem convergence rate collective excitations norm estimates mean field boson Fock operators quantum fluctuations strong operator low density atom cavity
n7844  site:arxiv.org atomic ensembles quantum memory symmetric Dicke states probability multiply excited individual atoms low excitation condition finite N beam splitter swap
~~~

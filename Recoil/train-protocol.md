# 28E · Can every pair be separable while the full pulse train is entangled?

28 December 2026 UTC · [Source cc0baf7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cc0baf7202cd64a32baf4ced4e1233a403ea7599) · [Two launches](when.md)

## Scope and originality checkpoint

Smallest observable claim to test. Prepare three launch registers successively at the same apparatus. Can all two-register marginals have explicit separable models, yet an interference measurement on the three registers rule out a fully separable state? Keep unresolved internal ports. Look for a criterion on the amplitudes of the ordered transfers for longer coherent trains. Do not infer genuine multipartite entanglement from failure of full separability.

* [Schön et al.](https://doi.org/10.1103/PhysRevLett.95.110503), PRL 2005, [Eqs. (1)–(5)](https://arxiv.org/abs/quant-ph/0501096) gives the sequential isometry and matrix-product description. The [two-atom micromaser precedents](when-protocol.md) and the [fixed-addition output](urn-protocol.md) already supply the two ingredients. [Milz et al.](https://doi.org/10.21468/SciPostPhys.10.6.141), [Sec. 2](https://arxiv.org/abs/2011.09340), 2021, addresses entanglement of processes. Our subsystems are accessible retained output registers.
* [Miklin, Moroder and Gühne](https://doi.org/10.1103/PhysRevA.93.020104), PRA 2016, [Eq. (5)](https://arxiv.org/abs/1506.05766), already gives a three-qubit state with separable pair marginals that even suffice to certify genuine multipartite entanglement. That general phenomenon is prior work. Our family is constrained by a repeated common oscillator, no access to different total-number coherences and no arbitrary choice of output state.
* [Peres](https://doi.org/10.1103/PhysRevLett.77.1413), PRL 1996, [partial transposition criterion](https://arxiv.org/abs/quant-ph/9604005), and [P. Horodecki](https://doi.org/10.1016/S0375-9601%2897%2900416-7), Phys. Lett. A 1997, [Lemma 1 and Theorem 2](https://arxiv.org/abs/quant-ph/9703004) supply the positivity and support tests. The range must contain every product vector of a separable decomposition.
* **Closest mathematical criterion.** [Yu](https://doi.org/10.1103/PhysRevA.94.060101), PRA 2016, [Theorems 1–2](https://arxiv.org/abs/1501.02957), gives an exact two-Hankel-matrix test for qubit states diagonal in the symmetric Dicke basis. [Rutkowski et al.](https://doi.org/10.1103/PhysRevA.99.022309), PRA 2019, [Theorems 8–9](https://arxiv.org/abs/1810.05522), gives moment and partial transpose versions. See also [Wolfe and Yelin](https://doi.org/10.1103/PhysRevLett.112.140402), PRL 2014, [Eq. (6)](https://arxiv.org/abs/1307.5779), [Quesada et al.](https://doi.org/10.1103/PhysRevA.95.042128), PRA 2017, [Theorem 1](https://arxiv.org/abs/1701.03399) and the [recent review](https://doi.org/10.1088/1361-6633/ae440a). These symmetric hypotheses need justification for a train in which early and late amplitudes differ. Determine when local filtering suffices. Keep zeros separate.
* Checked the precedents through subsequent work on symmetric diagonal states, entanglement witnesses and sequential cavity states. Open manuscripts, metadata and indexed searches only. Equation references use the linked versions. No exhaustive citation graph and no priority conclusion.

## Predeclared checks

Use three fresh source-column pairs, fixed total receiver preparation and lossless common links. The standard comparator propagates every occupation amplitude and traces only receivers. Compare a reduced calculation that uses scalar survival and addition amplitudes and integrates the unknown port direction. Compute the three complete pair states by partial trace. Require normalization and matrix agreement within $10^{-8}$, and a separable decomposition for each pair in the example. Check each partial transpose. A negative eigenvalue below $-10^{-8}$ is numerical evidence of entanglement. Positivity is insufficient as a general separability certificate. Include a recorded time, unknown directional seed, a zero pulse, a different number of ports, nonuniform areas and a deliberately separable control. A record with all times measured must pass a full separability check.

Design search, with no observed data. From vacuum and two receivers use equal resonant areas $j\pi/64$ for $1\le j\le128$. Seek an example with strictly separable-side pair tests and a negative three-register partial transpose across first versus rest visible in the subspace of vacuum and two equal-port additions including the first time. Also try unequal areas on $j\pi/8$, $1\le j\le 16$, on each of three launches. Store the scans and prefer a large margin in a normalized witness. Report both searches. Treat the best design as a prospective single measurement on fresh data. Use one-sided size .01, target power .95, registration .92, symmetric outcome-sign errors .02 and residual mean bias bounded by .010. Check the held-out waveform of Note 12 and a three-mode seed independently of design selection. Changes with seed number, dephasing or mode geometry are model diagnostics.

## Search ledger

~~~text
m3972  micromaser "three atoms" consecutive atoms sequential interaction coherent entanglement cavity pairwise separable multipartite entangled Fock Jaynes Cummings nonoverlapping all excited atoms
m3973  entanglement three atoms successive passage through cavity initially excited atoms micromaser negative partial transpose pair entanglement GHZ
m3974  "sequential" "three atoms" micromaser entanglement Greenberger spontaneous emission JC state Fock entanglement time single excitation tripartite successive
m3975  "micromaser" multipartite entanglement atomic beam successively interacting quantum correlations N atoms matrix product state detection Dicke time entangled
m3976  "sequential" one atom maser entanglement in many-atom output chain matrix product consecutive excited atoms spin chain
m3977  "atom" "sequential" micromaser multipartite entanglement emission collective entanglement atom train Fock partial transpose non-overlap 2026
m3978  "Jaynes-Cummings" "successive" three atoms entanglement initially excited photons "Fock" micromaser quantum correlations tripartite states
m3979  symmetric Dicke states mixtures separability criterion Hankel completely separable diagonal PPT mixture bosonic spin thermal binomial
m3980  entanglement across time bins sequential Dicke states weighted non-identical phases moment Hankel separability partial transpose general qudit diagonal symmetric
m3981  "separability" density matrices rank one fixed excitation block multipartite pure symmetric twirled product states U(1) invariant diagonal of Dicke time amplitudes entanglement
m3982  "q-deformed" Dicke "separability" mixtures weighted states local filtering PPT entanglement witnesses sequential emission
m3983  "entanglement" stimulated emission multiport bosonic quantum urn Dicke time-bin three qubits two excited atoms successive Fock state
m3984  entanglement detection permutationally invariant states two body separable globally entangled rank one blocks partial transpose conditional determinant
m3985  "PPT" "Dicke" mixtures full separability bipartite Hankel matrix positive partial transpose symmetric GDS states qubits polynomial criterion
m3986  fully separable diagonal symmetric "non-symmetric" qubits weighted Dicke amplitudes general local filter occupation rank one pure W conditional
m3987  "one-atom maser" "multipartite entanglement" matrix product states output trajectory sequential photon emission atomic beam three atoms PPT
m3988  "micromaser" "two atoms" "entanglement" N successive interaction Fock states pairwise multipartite Jaynes Cummings discord three atoms cavity
m3989  "entanglement" three atoms cavity crossing successively non overlapping pairs mixed state micromaser 2025 2026
m3990  "separability" multimode single photon qubits additional internal modes isometry separable Dicke tensor shared direction atom coherences
m3991  "internal degrees" indistinguishable photons spatial entanglement mode assignment trace out symmetric internal DOF entanglement preserving collective unknown mode separability Fock polarization
m3992  "rank one" charge block separability criterion qubits fixed excitation number Dicke symmetric local filtering PPT geometric progression occupations
m3993  "fully separable" "Dicke" states "local filtering" phase averaged product non symmetric diagonal blocks qubits rank one
m3994  "mixtures" generalized W states and vacuum double excitations 3 qubit separability PPT rank four entanglement partial transpose Dicke nonsymmetric amplitudes
m3995  "entanglement" "range criterion" product vectors support space rank 4 3 qubit PPT decomposition Kraus Cirac Horodecki 1997
m3996  "three qubits" separable pairs without pairwise entanglement all pairwise PPT marginals entangled system witness genuine entanglement GHZ states
m3997  "multipartite entanglement" separable marginals three qubit separable bipartite reduced states all pairs Miklin entanglement from marginals
m3998  "micromaser" quantum field two or three qubits collectively entangled despite pairwise separability sequential atom cavity quantum correlations three entangled atoms
m3999  "separability" rank four three-qubit mixed states all partial transposes rank four range criterion product span generalized GHZ W Biseparable
m4000  "collective" unknown internal mode separability single photon Fock internal degree of freedom identical internal photons many path entanglement tracing internal labels
m4001  "permutation symmetry" internal degrees spatial modes second quantization separability entanglement of identical bosons mode structure distinguishability mixed state
m4002  "Dicke" mixtures full separability diagonal symmetric qubits temporal measurements Hankel matrices coherent-state phase twirl subsequent 2025 2026
m4003  "conditional" separable states rank one measurement outcome entangled witness pure conditional states proportional entanglement block positivity Cauchy inequality
m4004  "multipartite entanglement" "single excitation" entanglement witness W three qubits rank mixed vacuum transitions local number superselection partial transpose
m4005  "emitted light" "separability" sequential quantum emitter photon entanglement without pairwise entanglement exchange symmetry irreducible time-bin entanglement 2026
m4006  "PPT" low rank "3 qubits" separable rank 4 state UPB qubit qudit 2xN Kraus criterion
m4007  symmetric projection of multiple qubits diagonal Dicke coefficient condition log convex moment sequence following Nengkun Yu theorem 1 2026
~~~

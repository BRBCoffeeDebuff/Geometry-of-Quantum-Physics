# 82T · How much coherent memory restores a joint measurement chosen in advance?

1 January 2027 UTC · [Source 11095b23](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/11095b233805fb83b7c3a78348167a83a1d5186e) · [Plan](../RESEARCH_PLAN.md)

## Smallest original question and extensions to challenge

For the three phases in [82S](pulsecut.md), can a qubit and ordinary data repeated at each cut implement the optimal joint measurement exactly? More generally, suppose the unknown input lies in a specified $d$-dimensional subspace of a finite sequence of finite-dimensional systems. Fix one finite positive operator valued measure (POVM) on that subspace before the first system arrives. Permit unrestricted local operations and local auxiliary space with unlimited forward classical information. Count the **dimension** of the quantum memory retained between successive systems. No preshared entanglement, return channel or delayed optical mode. Try to prove a worst-case bound of $d-1$ levels for $d\ge2$, including entangled subspaces. Compare with the stronger task of preserving the state for any later choice of measurement.

* [Blume-Kohout, Croke and Zwolak, pp. 1–2](https://arxiv.org/pdf/1201.6625), [published](https://doi.org/10.1038/srep01800), give coherent data gathering with a $K$-dimensional register for $K$ pure product hypotheses in their setting and address matrix product states. [Da Silva, Guha and Dutton, pp. 1–3](https://arxiv.org/pdf/1208.5758), [published](https://doi.org/10.1103/PhysRevA.87.052320), apply sequential compression to optical discrimination. Retaining the option to choose a measurement later can be expensive.
* [Nakahira and Usuda, Theorem 2 and Corollary 3](https://arxiv.org/pdf/1501.06222#page=3), [published](https://doi.org/10.1109/TIT.2016.2549994), **already prove the entire two-dimensional case**, including arbitrary entangled input subspaces. [Bisio et al., Proposition 3 and Theorem 3](https://arxiv.org/pdf/1112.3853#page=6), [published](https://doi.org/10.1103/PhysRevA.85.032333), characterize memory cost by simultaneous rank decompositions for a fixed strategy. [Bluhm, Rauber and Wolf, Definition 4.1](https://arxiv.org/pdf/1708.04898#page=6), [published](https://doi.org/10.1007/s00023-018-0660-z), define compression relative to observables by compression and recovery. We require only a prescribed output distribution and allow the later systems to participate.
* [Chefles, Jozsa and Winter, Theorem 3](https://arxiv.org/pdf/quant-ph/0307227#page=6), [published](https://doi.org/10.1142/S0219749904000031), give a Gram criterion for transformations with multiple possible pure outputs. [Pataki, Theorem 2.1](https://convexoptimization.com/TOOLS/Pataki.pdf#page=5), [published](https://doi.org/10.1287/moor.23.2.339), uses the dimension of supported symmetric perturbations to bound ranks. Use the complex Hermitian count here. [Kribs et al., Proposition 1 and proof](https://arxiv.org/pdf/1809.01203#page=9), [published](https://doi.org/10.1063/1.5047486), relate one-way discrimination to diagonal compressed operators. See also the [2023 local stability criteria, Theorem 3](https://doi.org/10.22331/q-2023-09-07-1101) on forcing trivial local operators. Try to force an almost full rank rather than a scalar.

Searched subspace measurement, discriminating orthogonal states with assistance, compression and recognition, programmable measurements, sequential receivers and resource costs, including later citations of the two-dimensional and coherent gathering results. Some patents and recent reports were indexed only in part. No claim of priority. The candidate general proof uses familiar facts about positive matrices.

## Before the tests

Represent the code by an isometry $V$ and the rank-one refined measurement by effects $E_j$. Seek branches of an early effect $A$ with $V^\dagger(A\otimes I)V=\sum_j c_j E_j$, $c_j\ge0$. Vary both the supported effect and the nonzero coefficients, keeping the trace fixed. Check the boundary with only one coefficient left and explicitly construct the remaining measurement even if the conditional map loses rank. Recurse with the new code. Try to break sharpness with a constructed bipartite code where the only orthogonality-preserving effects have equal diagonal and off-diagonal freedom only in the first row and column. Seek an explicit approximation floor using the distance to this set and two-state testing. Check smaller alphabets, forbidden late choice and local auxiliary cost.

Reconstruct the entire measurement by evolving basis amplitudes through independently assembled local instruments. Check completeness both locally and on the code, including superpositions and off-diagonal elements. Target $10^{-8}$ on well-conditioned cases, diagnose conditioning and retain failures separately. Use coherent phase blocks at total 0.25, 0.5 and 1 with two or more parts, and held-out random complex entangled codes with both orthogonal and overcomplete target measurements. Compare real memory dimension, number of branches and joint score. Independently test the sharp examples in dimensions 3 through 7 by constructing physical columns, solving for the local constraint rank and trying lower ranks. Include a broken memory control.

Use the [already specified exclusion test](pulsecut-protocol.md) at mean 0.5 with two equal parts and independent random labels, keeping all reports. The existing cutoff of at most one error in 2,992 trials is fixed. Verify the joint table from the explicit circuit and repeat with the memory dephased in the chosen transfer basis. Preserve the distinction between an abstract finite code measurement, an optical device and a fundamental physical explanation.

## Search log

~~~text
sequential measurement minimal quantum memory m pure states discrimination coherence one qubit plus classical memory online pure product states
"quantum memory" "state discrimination" product states three states one qubit memory sequential sufficient measurements
coherent data gathering sequential processing exact discrimination ancilla dimension K pure quantum states Blume Kohout Croke
"quantum memory cost" sequential POVM characterization quantum network feed forward measurement compression
one-way quantum communication cost restricted subspace state discrimination three states qutrit qubit one way quantum memory instrument
qubit memory required ternary coherent state discrimination sequential adaptive 3 PSK receiver qubit compression single auxiliary system
arbitrary POVMs on subspace dimension 3 local operations classical communication perfect simulation qubit quantum message pure product states
quantum memory cost of quantum measurements compression with classical memory product states exact rank reduction
"online" pure state discrimination trine sequential qubit memory ternary photon counting optimal measurement
finite memory adaptive measurements discrimination N hypotheses dimension ancilla compression minimal memory PSD Gram decomposition
"quantum memory" adaptive quantum state discrimination pure states fixed size memory compression sequential finite arxiv Blume-Kohout
"quantum data gathering" quantum memory dimensionality minimum K states sequential adaptive compression exact qubits 2026
"quantum memory" "coherent states" optimal discrimination arbitrary set laser pulses receiver compression ancilla Dolinar node
"quantum memory" sequential measurement resources cost state discrimination classical communication Bisio quantum protocol arxiv
"low-dimensional" subspace arbitrary measurements one-way local operations classical communication Nakahira two-dimensional quantum states
arbitrary measurement on three-dimensional subspace can be realized by one-way LOCC one qubit memory 3 dimensional qutrit
"quantum dimension" measurement compression post-measurement information qubit simulability arbitrary POVM family memory
"bounded quantum memory" minimum-error pure states discrimination online exact measurements multiple copies sequential
"state discrimination" "memory dimension" compression quantum machine finite measurement optimal
quantum pure state transformation Gram matrix multi probabilistic transformation Chefles Jozsa Winter theorem quantum information transformation feasibility Gram
"Projected Dynamic Programming for Sequential" quantum memory known strategies for photon numbers
"coherent-state" "quantum data gathering" sequential measurement qubit compression optimal arxiv da Silva
"two-dimensional" "one-way" POVM Nakahira Sasaki Usuda local operations any measurement local quantum subspace
"POVMs on Two-Dimensional" local POVM arxiv one way subspaces
"one-way LOCC" measurements "two-dimensional" subspace all POVMs higher dimensional arxiv extension 3-dimensional
"optimal discrimination" "one qubit" "coherent states" memory ternary quantum receiver 3PSK cavity
"quantum memory" "classical memory" simulability pure state sets dimension exact compression sequential POVMs set discrimination 2026
"quantum memory" "sequential" pure states discrimination communication local dimension compressing collective measurements 2026
sequential POVMs LOCC assisted by entangled pair low dimensional subspace teleport subspace dimension quantum communication differentiate 3 orthogonal states
"three orthogonal" one ebit entanglement discrimination LOCC arbitrary bipartite pure three state bound arxiv
"quantum data gathering" "classical" lower bound memory pure state compression postselective POVM limited setting quantum classifier
quantum compression relative to measurements classical memory qubit post-measurement information arxiv Bluhm Rauber Wolf
"single qubit" "3-PSK" coherent light sequential quantum memory optimal discrimination Dolinar processor
"Gram matrix" sequential pure product states joint optimal measurements ancilla dimension first operator rank Kraus
"Realizing a 2-D" generalization d-dimensional measurement classical and quantum communication Nakahira qubit cost subspace
"two-dimensional Hilbert space" "Nakahira" local operations classical communication POVM dimension arxiv one-way new proof 2026 extension
"2-D positive operator" POVM by LOCC higher dimensions quantum state discrimination 2026 higher-dimensional subspace generalization
"quantum communication" discriminate arbitrary d orthogonal pure states bipartite "one-way" d-1 resource dimension three subspace LOCC
"orthogonal states" "one-way" local discrimination quantum communication one qubit three entangled states upper bound postselection
"three" "one-way LOCC" distinguish orthogonal pure states entanglement assisted Bell pair povm subspace compression quantum transmission
Pataki rank bounds complex PSD constraints extreme positive semidefinite matrix convex cone rank reduction POVM extremality support Hermitian
"one-way LOCC" "rank reduction" discrimination measurement compression local POVM constrained bipartite matrix
"subspace" "quantum communication" compression simulate bipartite quantum measurement on subspace with classical messages communication complexity distinguishability
"local distinguishability" "Pataki" semidefinite programming orthogonal states bipartite state discrimination
"local measurement" rank "one-way" distinguishability quantum states "Nakahira" rank reduction pure states local protocol optimal measurement arxiv
"Arbitrary" "number of entangled states" perfect discrimination using entanglement resources one-way LOCC number qubit upper bound
"orthogonality-preserving" local measurement rank indistinguishability d-1 states nontrivial local measurement entanglement cost dimension one-way LOCC
"locally irreducible" "d+1" orthogonal states least number locally stable qudits orthogonality preserving measurement rank entangled states
"memory cost" "bipartite" quantum measurement compression classical communication subspace upper bound Schmidt number local dimension orthogonal discrimination
bipartite "rank" "orthogonality-preserving" quantum states distinguishability local operators one-way LOCC operator system noncommutative graphs states rank
"subspace" one-way assisted state discrimination sending qudit lower bound maximal entanglement communication distinguish pure orthogonal states
environment assisted quantum channel "distinguishable" basis operator system rank-one matrix Kribs Nathanson one-way local
"simulating" arbitrary measurements bipartite k-dimensional subspace one-way quantum memory LOCC 2026 Bluhm Oppenheim
"two-dimensional measurements" local operations "Nakahira" state discrimination arbitrary subspace higher dimensions proof 2026 arxiv
"dimension" "one-way" orthogonal states local measurements low rank Schmidt operators "one qubit" local discrimination
"local operations" classical communication rank-zero constraint "orthogonal" compression preserving ensemble arxiv Ghosh product
"d-1" "LOCC" one-way discrimination number d states rank local measurement dimension ancilla quantum communication
"one way" "memory" optimal quantum instruments yielding minimum rank local operations subspace d quantum compression
~~~

# 46S · Can the two receiver phases supply their own reference?

30 December 2026 UTC · [Source aafbd7a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aafbd7ac4e2cc4049c0bd442d82cb0cfdcac0a5f) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Use the stationary [46N optical comparison](arcaddress-proof.md) at two paths. Drop the per-launch bound on total energy. Keep nonnegative commuting local energies and only a mean bound for the uniformly mixed input. Can the baseline and separate quarter turns force whole storage without the extra [46R clock arm](averageclock.md) or a trusted retrieval? Count the retained optical reference separately.

* [Chau, Lemma 1 and Corollary 1, Eqs. (7)–(10)](https://arxiv.org/pdf/2305.10101#page=2) give the tangent construction for lower-bounding nonnegative energy by a trigonometric expression. See also [a note on arbitrary fidelity](https://doi.org/10.1007/s11128-024-04375-0), [recent unifying inequalities](https://doi.org/10.1103/nypk-t1qq), [Levitin–Toffoli, Thm 1](https://doi.org/10.1103/PhysRevLett.103.160502). The supporting line method and its saturation geometry are prior work.
* [Farmanian and Karimipour, introduction and unitary bounds](https://arxiv.org/pdf/2406.03964#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.110.042611)), [Fung et al., Thm 1](https://arxiv.org/pdf/1404.4134#page=3) and [Yang et al., Thm 1](https://arxiv.org/pdf/2212.11708#page=8) ([J. Phys. A](https://doi.org/10.1088/1751-8121/ac717e)) treat gate times, unitary extensions or energy requirements of a battery. Their resources need not be the occupied energy in two different local generators.
* [Quantum Reading of Unitary Optical Devices](https://doi.org/10.1063/1.4903142) optimizes probes for discriminating devices. The [46L](threechecks-protocol.md) and [46N](arcaddress-protocol.md) screens cover external fidelity, unknown readout and compression. Also searched near saturation, optical phase discrimination and unbounded energy. Some access only to preprints or excerpts. No novelty claim. The question here is cancellation of the unknown common environment phase **between two preparations** in a lower bound on their summed local energies.

## Registered comparison

1. Record the three unconditional Choi pass probabilities for baseline and either local rotation. Delay for a quarter cycle at target energy $E$. Compare exact routing to arbitrary nonnegative commuting pairs with possible spill and total energy at most $E$ in expectation on the uniform mixture. Try a pair of trigonometric lower bounds whose unknown terms cancel. Seek an absolute-energy error rate and an obstruction to any better exponent. Test removing a pattern and the mean. Analyze common phase offsets.
2. Use an independent finite moment optimization and explicit coherent capture and retrieval with inaccessible environment modes. Compare first moments, complex amplitudes and projection failures against algebraic identities. Check uniform and irregular grids, hidden tags, a deterministic tilt or split, and a fluctuating-energy example. Require absolute $10^{-9}$ on direct evolution and $10^{-6}$ on finite optimization certificates. Hold out a smaller perturbation and a nonuniform spectrum. Label truncation effects.
3. At fixed controls compare ideal routing to one explicit mean-preserving fluctuation with a 20% target absolute error on the intended receiver. Give a single decision on a named shifted setting with .0002 absolute probability bias, independent trials and at most .01 directional error. Compare an extra bypass on a sensitivity basis. Report if the error intervals overlap. These are ordinary quantum instrument models.

## Queries

~~~text
1 positive generator minimal expected energy implement unitary gate relative phase cost arbitrary channel dilation trace eigenphases time energy lower bound Margolus-Levitin
2 site:arxiv.org positive Hamiltonian average energy resource bounds gate implementation phase ancilla unknown recovery unitary time energy cost eigenvalues
3 site:arxiv.org relative phase mean energy minimal time-energy cost desired overlap convex roof Hamiltonian unitary dilation pure states Margolus Levitin arbitrary target phase complex overlap
4 site:arxiv.org relative phase full complex overlap minimal expectation value energy target complex survival amplitude generalized quantum speed limit phase embedded state positive energy
5 site:arxiv.org semi device independent energy constraints phase shift channel estimation mean photon number discrimination bypass reference absence phase ambiguity
6 site:arxiv.org certifying quantum gates energy-constrained input local time translations unknown decoder hidden energy outcomes quantum metrology error correction conservation
7 site:arxiv.org quantitative rigidity fidelity time energy bound Margolus Levitin near saturation arbitrary fidelity 2026
8 site:arxiv.org sharp bound trigonometric x cos sin support inequality mean energy quantum time orthogonal saturation Chau target phase minimal angle complex number
9 site:arxiv.org mean photon number optical phase shift unitary discrimination multiple modes phase states minimum energy fidelity quantum reading Dall'Arno Bisio
10 site:arxiv.org energy witnesses dephasing self testing phase shifters untrusted interferometer quantum average energy known time shift hidden local generator 2026
11 site:arxiv.org positive Hamiltonian phase speed limit geometric picture Margolus Levitin arbitrary fidelity optimal bounds generalized Andersson unified inequality cosine sine tight bounds 2025 2026
12 site:arxiv.org time energy cost quantum channels noisy systems Fung Chau minimum cost unitary extensions Hermitian angle
13 site:arxiv.org minimal average energy to rotate phase factor conditional phase unitary gate lower bound energy time eigenphase sum speed limits 2026
14 site:arxiv.org orthogonal quantum states time bound saturation stability Margolus Levitin equal amplitudes energies tight 2026 near saturation
15 site:arxiv.org measuring averages nonnegative generator expectation conditional unitary phases channel coherence expectation mean upper bound positivity observable phase covariant code logical qubit
16 site:arxiv.org quantum clock energy constraints saturating signal discrimination state numerical range generalized overlap survival phase time inequality Chau Levitin 2026
17 site:arxiv.org indistinguishable energy distribution two qubits common isometry unitary channel verification hidden environmental phases fourth root error covariance
18 site:arxiv.org average gate fidelity sharp worst error complementary channel trace statistical difference unitary verification isometry square root bound Choi 2026
19 "Solution to time-energy costs of quantum channels" DOI Fung
20 "Quantum speed limits for implementation of unitary transformations" DOI Farmanian
~~~

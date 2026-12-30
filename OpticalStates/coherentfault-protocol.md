# 46P · Can a coherent input hide from the phase comparison?

30 December 2026 UTC · [Source b173984](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b17398422afe8304c56cf7f2bf6f7a6849218f0b) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Retain [46O](crowding-proof.md) without assuming an inverse, an integer spectrum, or access to internal energies. Replace individual path error by the largest transport distance between the whole joint storage law and the intended vertex law over **all** logical inputs. Test balanced, separated binary arrays. Does an error of fixed size still force order $1/d$ pooled failure? Compare sparse masks to a complete family of signs.

* [Measurement Uncertainty for Finite Quantum Observables, Eqs. (5) and (6)](https://arxiv.org/pdf/1604.00382#page=5) ([Mathematics](https://doi.org/10.3390/math4020038)) separates maximal transport error from calibration on eigenstates. Use that distinction as prior work. We have continuous fractions at storage, observed indirectly through optical phases.
* [Miyadera and Imai, Lemma 1](https://arxiv.org/pdf/0809.1714#page=4) ([PRA](https://doi.org/10.1103/PhysRevA.78.052119)) uses the noise of compressed observables to bound their commutator, following [Janssens](https://doi.org/10.1007/s11005-017-0953-z). See also [measurement disturbance with conservation laws](https://doi.org/10.22331/q-2023-06-05-1033). This covariance idea is already known. The unresolved issue here is the dimension cost after unknown recovery and sparse phase averaging.
* [Dickinson and Nayak, Definition 2.1](https://arxiv.org/pdf/quant-ph/0611033#page=7) ([J. Math. Phys.](https://doi.org/10.1063/1.2400876)) uses small bias for randomization. [Diagonal designs, Theorem 1](https://arxiv.org/pdf/1206.4451#page=6) ([IJQI](https://doi.org/10.1142/S0219749913500627)) treat stronger moments of random phase circuits. Also screened subsequent property testing, measurement certification, approximate covariance and operator system work, including [Crann et al.](https://arxiv.org/abs/2506.17980). Some sources reached only as abstracts. No priority claim for the comparison or tools.

## Frozen comparison

1. Keep the Choi pass or fail record and half baseline probability. Consider the whole-law distance with cost half the sum of absolute differences including spill. Seek a uniform upper bound from sparse binary patterns with row balance and a fixed positive fraction of differing positions, and matching hidden faults. Check whether any logarithmic factor is necessary. Distinguish dimension dependence from impractical constants. No independent launch is spent on the matrix averages used in a proof.
2. Compare a coherent rotation between uniform waves on two disjoint sets of paths with a single-path split. Use even $d=4,8,16,32$, held-out 6, 18, 64. Include a deliberately blind pattern and check optical probabilities by explicit matrix propagation against a second method. Compare a worst input with the basis calibration error, retaining spill. Check dilations with a genuine environment and conditional phase averages, with absolute tolerance $10^{-9}$ on algebraic identities. Include a small parameter sweep. Do not certify the supremum by random sampling.
3. At 16 paths test a coherent exchange of the two equal groups versus perfect routing, pooling the sparse design. Give a single prospective two-sided model decision with directional binomial errors at most .01 under .0002 absolute bias. Separately calculate the sensitivity needed to certify uniform transport error below one half under the proved sufficient bound. Include a zero-bias scenario if necessary. Score as an instrument test using standard quantum inputs.

## Queries

~~~text
1 approximate joint measurement sharp observables uncertainty errors commuting dilation operator norms classical measurement calibration probabilities Wasserstein distance Busch Lahti Werner
2 site:arxiv.org approximate representations commuting generators Frobenius operator norm homomorphism finite group spectral gap approximate intertwiner conjugation dephasing quantum expanders
3 site:arxiv.org gate verification entanglement fidelity average worst diamond unitary coherent dimension sqrt(d) fidelity isometry continuity Kretschmann 2026
4 site:arxiv.org quantum measurement certification average fidelity worst case measurement testing phase query commutator diagonal observable energy POVM
5 site:arxiv.org quantum information approximate multiplicative domain completely positive maps Cauchy Schwarz covariance noise operator channels joint measurement commutator error bounds
6 site:arxiv.org robustness approximate hyperrigidity commutative uniform bounds Korovkin positive map operator system quantitative normal joint spectrum
7 site:arxiv.org random diagonal sign conjugation dephasing quantum channel approximate randomizing small bias log dimension converge discrete mixing times
8 site:arxiv.org approximately covariant code approximate Eastin Knill complementary channels Stinespring isometry covariance defect physical logical gates energy charge bounds
9 site:arxiv.org stabilizer measurements robustness observable certification operator norm commuting family generators group spectral gap conjugation self testing decoder 2026
10 site:arxiv.org small bias spaces Pauli channels log d dephasing quantum state randomization epsilon-biased sets matrix norm quantum expanders
11 site:arxiv.org diagonal Kraus maps quantum measurement quality approximate undisturbed observables noise commutator Janssens Miyadera Imai equation
12 site:arxiv.org Cauchy Schwarz lemma commutator channels quantitative approximate covariance measurement disturbance uncertainty Miyadera Loveridge Busch channel
13 site:arxiv.org quantum measurements calibration error Wasserstein worst case distance general outcomes joint measurement finite Werner Reeb
14 site:arxiv.org approximate commuting observables maps quantization positive operator valued measures unsharpness Janssens inequality noise Polterovich
15 site:arxiv.org randomized diagonal unitary design one design approximate dephasing 1-design phase random states Nakata Fourier small biased quantum
16 site:arxiv.org measurement certification coherent errors measurement infidelity average diamond metric basis states superposition projective quantum measurements 2026
17 site:arxiv.org dephasing conditional expectations finite group moments operator spectral gap quantum expander log d Hilbert-Schmidt
18 site:arxiv.org measurement error Lipschitz Wasserstein distances observable calibration operator norm coherent error measurement fidelity hidden device 2025 2026
19 site:arxiv.org robustness approximate representation local tests commuting observables operator norm bound self testing generator spectral gap Pauli tests 2026
20 site:arxiv.org diagonal dephasing sparse masks approximate random signs quantum channels approximate unitary design Hamiltonian calibration channel certification logical charge Wielandt measurement
21 site:arxiv.org quantum Werner Wasserstein 1 observable optimal transport Kantorovich duality compact metric measurement error instruments moments commutation
22 site:arxiv.org Janssens quant-ph/0606093 measurement inequality commutator lemma proof 2006
~~~

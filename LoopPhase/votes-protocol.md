# 29Q · How much independence does the grouping rule need?

28 December 2026 UTC · [Source b5828ec](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b5828ec1ac9c3b9c85da15dd42b0802cd048a9db) · [Previous assumptions](many-proof.md)

Test whether the group count in 29P survives with only pairwise conditional independence of the classical reports. Seek a binary tradeoff from mean individual accuracy, mean pair agreement and unconditional two-time interference under arbitrary correlations. Determine when the discrete vote count matters. Try to match every one- and two-reader probability of a product registration and exceed its fringe ceiling. Separate a limit theorem from a finite experimental test.

## What is known

* [Feller et al., PRL 126, 188901 (2021)](https://doi.org/10.1103/PhysRevLett.126.188901), [Eqs. (3)–(4)](https://arxiv.org/abs/2101.09186), already demonstrate conditional pairwise independence without a full product via parity. [Le and Olaya-Castro, PRL 126, 188902](https://doi.org/10.1103/PhysRevLett.126.188902), [correction to Eq. (9)](https://arxiv.org/abs/2101.10756), specify the stronger multipartite condition. The existence of higher correlations is settled.
* [Fleming, manuscript, Eqs. (1.1)–(1.2)](https://arxiv.org/abs/physics/0106077) and [Grübl and Ostermann, manuscript, Proposition 1, Eq. (26)](https://arxiv.org/abs/1204.2998) control the overlap of two unit vectors by the mean difference and two deviations of a single observable. [Nishiyama, manuscript, Theorem 1 and Remark 1](https://arxiv.org/abs/2010.13548) gives the tight classical Hellinger result for fixed moments and binary extremizers. See also [Nishiyama, Theorems 1–2, Eqs. (9)–(11)](https://arxiv.org/abs/2210.09571) for symmetric divergences and triangular discrimination. Applying these to square roots of probabilities and a vote count is prior mathematics. A real-valued extremizer need not be a possible vote count.
* [Ramachandra and Natarajan, SIAM J. Discrete Math.](https://doi.org/10.1137/21M1408294), [Theorem 2.3 and §4](https://arxiv.org/abs/2006.00516), study the union and upper tail of pairwise independent Bernoulli variables. [Diakin, repository preprint, abstract](https://hexagonmath.org/pdf/2612.00939v3) treats replicated votes and minimax aggregation. Its identifier belongs to a different paper on arXiv. These objectives concern a decision by an aggregator. Here we score individual reports while retaining interference.
* [Gu, Theorem 1, Eq. (14)](https://arxiv.org/abs/2608.00365), [journal link](https://doi.org/10.1103/fm9j-m9lh), restricts to exact product monitoring and studies the information available in a fragment and decoherence in its complement. [Tran et al., preprint, §II and Eq. (1)](https://arxiv.org/abs/2610.07568) compare direct and apparatus-mediated recording. [Siddiqui, preprint, Theorem 1](https://arxiv.org/abs/2611.02679) uses an eraser to certify entanglement with specified extra data. We do not attempt to certify entanglement.

Checked the comment, reply, earlier inequality, equality cases, later developments, exchangeable counts, bounded moment problems and recent monitoring studies. Manuscripts and indexed excerpts where journal text unavailable. No claim of priority for the following specialization.

## Frozen comparisons

1. Same fixed apparatus, completed reports and four-phase scoring as [29P](many.md). The named input is uniform. Use binary sign reports first. Average over a random observer and a random distinct pair. Seek an exact finite bound at the observed average pair agreement, including parity, full agreement, zero contrast, and two readers as an independent limit. Compare continuous moment and discrete optima against enumeration of every count level and a separate constrained numerical optimizer. Seek equality with conditionally pairwise independent reports. Check small k, held-out k = 9, 16, 31, 64 and growing k. Numerical tolerance $10^{-7}$ for optimization and $10^{-10}$ for identities at ordinary scales.
2. For eight observers compare a product with a distribution supported on a seven-to-one split and its reflection, uniform within each vote count. Match the first two moments for each named input, test pairwise factorization by directly marginalizing every pair, and propagate both probes with the full register states. As controls remove the phases, copy a single noisy bit, and try conditioning on the wrong variable. A classical report table with the same first two moments is a baseline. Quantum amplitudes are one possible realization.
3. Primary question is rejection of full conditional factorization without trusting the marginal accuracy in advance. Split trials between a random individual guess on named inputs and a bright bit on superpositions, retaining erasures as independent fair guesses. Set the cut in the individual advantage at .64. Use exact binomial tests of both necessary alternatives with .01 size and at least .975 power each, allowing .002 absolute probability bias on each arm. Require both to reject. Compare the synthetic rejection frequency with the design. A positive test challenges the product model or the fixed-instrument assumptions. No other combination or graph row is a primary test.
4. Extend the forest argument through centered report indicators. Check the limit on the same weighted graph and the first finite correction on disjoint pairs against a separate construction, including contrast thresholds. Track the role of the conditioning variable and whether an average covariance bound can replace exact independence. Stop short of inferring an irreversible result from evidence of agreement.

## Search ledger

~~~text
m4806  quantum darwinism pairwise conditional independence strong independence multiple observers pairwise correlations spectrum broadcast structure Feller collective measurements
m4807  many observers recording redundant measurement information independent pairwise fragments objectivity quantum error tradeoff covariance quantum Darwinism 2026
m4808  optimal lower bound Hellinger distance given means variances sharp Nishiyama Bhattacharyya coefficient finite discrete distributions two points
m4809  quantum overlap bound expectation values two states standard deviations Fleming master inequality distinguishability angle Uffink
m4810  pairwise independent binary exchangeable k random variables maximal deviation extremes binomial moment tight distribution count support 2025
m4811  moment problems pairwise independent random signs Hellinger fidelity indistinguishability binomial counts sharp Hamming weights two distributions conditional iid
m4812  quantum Darwinism pairwise independence coherent objectivity collective correlations environment fragments pairwise mutual information counterexample 2025
m4813  Darwinism imperfect records strongly independent fragments pairwise pointer decoherence fidelity accessible information 2026
m4814  measurement disturbance wave particle duality multiple observers conditional weak correlations covariance visibility records classical reports information disturbance quantitative
m4815  discrimination quantum measurements tradeoff which path noisy records number independent fragments macroscopic coherence variance bound distinguishability correlations measurement amplification large variance
m4816  quantum state overlap upper bound between two given expectation values variance master inequality Fleming angle Hilbert space 2001
m4817  Nishiyama Hellinger moment lower bound mean variance original journal 2021 correction equality Theorem sharp binary
m4818  sharp Bhattacharyya coefficient bound based on first two moments derivation geometry two distributions Fleming Uffink 2026
m4819  exchangeable correlated binomial pairwise independent Bernoulli k-wise extremal distributions linear program Ramachandra Natarajan 2023 tail bounds
m4820  optimal lower bound fidelity conditional independence quantum Darwinism spectrum broadcast recent follow up Feller strong independence pairwise correlations counterexample SBS
m4821  macroscopic distinguishability quantum states loss of coherence variance collective spin macroscopic superpositions interferometry local measurements many observers correlations Fisher information
m4822  2026 strong quantum Darwinism objectivity redundant information measurement independent observers decoherence imperfect correlations many environmental fragments Markov
m4823  pairwise independent binary signals classical Bhattacharyya information sharp upper bound visibility Hellinger exchangeable channel observations records Hamming count error correction
m4824  Nishiyama tight Hellinger distance given means variances information theory journal DOI Renyi divergence novel proof binary optimal coefficients 2025
m4825  Grubl Ostermann Reaching Fleming discrimination bound journal physics doi 2012 applications error propagation inequality pure states
m4826  Le Olaya Castro Reply Feller strong quantum Darwinism independent Physical Review Letters doi 2021
m4827  sharp Bhattacharyya or Hellinger fidelity on integer lattice moment constrained binary distributions same variance three point support optimization convexity
m4828  conditional pairwise independent classifiers majority voting exchangeable marginal accuracy correlation sharp bounds first two moments joint probability 2026
m4829  two equiprobable inputs pairwise independent copies channel fidelity sharp information disturbance tradeoff many macro records visibility collective spin Hamming weight moment inequality Fleming
m4830  quantum measurement redundancy finite fragment decoherence bounds pair correlations indicator summed variance observer interference fringe visibility guessing 2026
m4831  pairwise independent exchangeable votes minimum Bhattacharyya distance optimal Fisher information binary hypothesis testing constraints integer Hamming weight mean variance
m4832  Hellinger divergence two moments minimal value on discrete support Jensen inequality triangular discrimination Cauchy Schwarz Vajda signed count mean variance probability lattice
m4833  Nishiyama improved proof discrete f-divergence lower bound chi squared symmetric two point distributions given mean and variance 2025
m4834  visibility distinguishability multiple observers binary guesses pair agreement probability bound Bhattacharyya conditional independence pair fidelity collective decision records wave particle
m4835  accuracy agreement multiple voters pairwise probabilities minimax Anonymous Vote Replication majority voting envelope accuracy dependence Hamming weight optimization 2026
m4836  collective spin moment two constraints discrimination mean fidelity exact bound discrete spectrum Hellinger pair correlations visibility integer grid interpolation multipath
m4837  collective measurement quantum Fisher variance constraints fidelity two state distinguishability collective spin finite size optimal agreement qubits Englert wave particle duality generalized
m4838  Hellinger Bhattacharyya sharp bounded support mean variance concave envelope three points Rademacher exchangeable Bertsimas Popescu probability inequalities exact moments
m4839  pairwise independent optimal Hellinger distance agreement voting pair correlations bound quantum Darwinism nonuniform sensing classical binary signals copies 2026
~~~

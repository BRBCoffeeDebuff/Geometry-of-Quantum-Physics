# 88Y · Can identical outgoing waves and a second independent reading force a common amount?

2 January 2027 UTC · [Source a0af09b3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a0af09b3fa5560e6e265bb89932c781d84a59d2b) · [Plan](../RESEARCH_PLAN.md)

## Scope and comparator

[88X](smoothsplit.md) permits any positive size law. First test the claim that phase symmetry alone suffices in a cascade of two absorbers. For a genuine repeated reading the first apparatus must return a wave or use a nondestructive proxy. It cannot simply consume the same energy twice. Introduce this premise explicitly in the stronger comparison. Let $X$ be the first analog report, $\rho_x$ the entire returned signal state conditional on that report, and $Y$ the second report obtained by a fixed measurement of this signal alone. Compare independent copies of the signal by a swap test. Seek a bound on the probability of first reports differing by more than $2r$ for independent launches, in terms of purity and the chance of $|Y-X|>r$ or a missed repeat. Retain overlapping acceptance intervals and all failures. Investigate the exact attainable purity bound when the complete finite table is known.

## Screen

* [Montanaro, IEEE ITW 2008](https://doi.org/10.1109/ITW.2008.4578690), [Theorem 1](https://arxiv.org/pdf/0711.2012#page=1), gives $P_{\rm err}\ge\sum_{i>j}p_i p_j F(\rho_i,\rho_j)$ for exact discrete decoding with squared fidelity. This already implies a purity bound with error coefficient two in the discrete exact case. The target here includes tolerances that make some pairs of answers compatible, continuous first reports, a finite error correction and the directly testable optimum for a table. [Later discrimination work](https://arxiv.org/abs/1908.08312) and [quantum estimation bounds](https://doi.org/10.1109/TIT.2014.2365174) concern related distinguishability questions. Compare the earlier [73N](routecopy.md) on observed overlaps with a **known reference**.
* [Intrinsic unsharpness and approximate repeatability, §§2–3](https://arxiv.org/pdf/quant-ph/0611286#page=2), [J. Phys. A](https://doi.org/10.1088/1751-8113/40/6/008), treats repeatability and resolution. [Frenkel and Weiner](https://doi.org/10.1007/s00220-015-2463-0) and [Almost qudits](https://doi.org/10.1103/PhysRevLett.129.250504) provide dimension comparisons. Here the dimension need not be bounded.
* [Sun and Wong, Eq. (3) and surrounding purity discussion](https://arxiv.org/pdf/0811.2739#page=2), [PRA](https://doi.org/10.1103/PhysRevA.79.013824), and [Mosley et al.](https://doi.org/10.1103/PhysRevLett.100.133601) connect interference with the purity of independent photons. Use the swap expectation $\mathrm{Tr}(\rho^2)$, not the ordinary trace of a tensor product. [Detecting an itinerant optical photon twice, Fig. 1](https://arxiv.org/pdf/2105.14354#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.126.253603), uses two cavity devices. It does not measure an arbitrary analog energy twice.
* Searches covered repeatability, communication with dimensional or energy restrictions, guessing with error bars, discrimination bounds, conditional distributions and two-photon visibility. Checked selected backward and forward connections, no exhaustive priority or novelty claim. Distinguish algebra conditional on the calibrated quantum channel from derivation of that channel.

## Checks

Compare a direct two-copy swap probability against matrix formulas, nonprojective measurements, mixed states and an explicit table saturator if one exists. Require errors below $10^{-9}$ on at least 500 held-out random cases. Test zero and nonzero tolerance, equality at the cutoff, a diffuse amount, loss, hidden side information and correlated copies. Compare any scalar bound with the discrete prior formula where both apply. Include sample precision, records needed to reject and the scale ambiguity. Distinguish a repeatable reading from an actual transferred amount.

## Search log

~~~text
site:arxiv.org quantum measurement repeatability discrete outcomes theorem nondegenerate rank one measure and prepare repeatable POVM Ozawa
site:arxiv.org quantum instrument rank one POVM measure-and-prepare postprocessing complete measurement rank-one effect nuclear repeatable measurements
site:arxiv.org approximate repeatability continuous observables quantum instrument finite dimension resolution width probability concentration measurement
site:arxiv.org communication quantum systems no shared entanglement Frenkel Weiner classical channel same dimension convex hull quantum guessing probability dimension witness
site:arxiv.org exact guessing probability bounded dimension signal top d prior probabilities approximate intervals list decoding top mass communication dimension
site:arxiv.org probability concentration quantum dimension guessing probability continuous range estimate small ball concentration 1D interval cover
site:arxiv.org information storage quantum system dimension bound finite tolerance interval distortion rate approximate quantum encodings optimal classical channel Frenkel Weiner
site:arxiv.org repeated single photon measurements non destructive pulse energy estimate repeatability two detectors identical nonabsorbing photon number cross check photon counting single mode temporal
site:arxiv.org energy conservation measurement repeatability single photon calorimeter reemission identical excitation detectors quantum nondemolition photon number phase readout
site:arxiv.org channel dimension quantum encoding decoding approximate nonlinear loss guess measurement value interval classical one way communication finite possible messages no entanglement
site:arxiv.org "Almost qudits" prepare and measure guessing probability dimension one maximum general quantum states overlap reference pure constraints exact bound
site:arxiv.org "energy constraints" semi device independent guessing probability messages one vacuum average n-ary communication state discrimination arbitrary probabilities overlap
site:arxiv.org one dimensional leakage dimension witnesses guessing probability average reference overlap pure state discrimination m-ary distinguishability bound
site:arxiv.org state discrimination minimum error maximum eigenvalue average density matrix purity bound success probability fidelity distinguishability classical quantum min entropy
site:arxiv.org distinguishing messages dimension witness quantum leakage vacuum bias arbitrary prior probabilities energy constraint pmax maximal guessing probability
site:arxiv.org state discrimination bound success probability quantum ensemble unequal priors common overlap reference energy min entropy detection guessing
site:arxiv.org "Frenkel" "Weiner" "energy constraint" guess success probability shared randomness quantum channel simulation dimension
site:arxiv.org device independent two repeated measurements single photon energy distillation photon nondestructive detector repeatability single mode photon counting
site:arxiv.org photon transduction reversible storage reemission photon number tests cascading nondestructive detectors repeatability single photon cavity reflection
site:arxiv.org sequential nondestructive detection single optical photon two independent detectors nondemolition success rate repeated measures
site:arxiv.org purity of average state Tr rho squared discrimination probability classical label concentration quantum guessing measurement error entropy quadratic state discrimination Barnum Knill
site:arxiv.org distinguishability Hong Ou Mandel visibility purity which way information errors fidelity different states average purity inequality distinguishability Jensen collision
site:arxiv.org distinguishing quantum states bounds Hilbert Schmidt overlaps average probability error pairwise multiple hypothesis testing Tr rho_i rho_j
site:arxiv.org optimal lower bound error quantum state discrimination weighted average pairwise fidelities Montanaro Barnum Knill multiple
site:arxiv.org optimal state discrimination error probabilities pairwise fidelities Tyson Montanaro unequal priors tight bound sum squared overlaps
site:arxiv.org two photon interference anti bunching distinguishability purity nondestructive detector feedback non demolishing quantum number repeat measurement distinguishability
site:arxiv.org photon indistinguishability single photons HOM purity spectral correlations distribution time bandwidth frequency resolution distinguish information overlap
site:arxiv.org particle wave duality purity path knowledge average state entropy error interference guessing multiple slits linear purity complementarity
site:arxiv.org inequality collision probability square optimal guessing probability entanglement eigenvalues purity Hilbert Schmidt error Fano multi state
site:arxiv.org pretty good measurement trace rho squared success probability discrimination bound purity mixed states average pairwise fidelities 2026
"Montanaro" "pairwise fidelities" state discrimination "lower bound" improved quadratic successes probability squared 2 Perron 2026
"Montanaro" "pairwise fidelities" tighter lower bound error quantum hypothesis testing success probability squared error 1-sqrt
site:arxiv.org state discrimination "Montanaro" improved lower bound P error pairwise fidelity squared 1-sqrt 1-2
site:arxiv.org "Montanaro" "1 −" tighter lower bound "pairwise" weighted fidelity optimal multiple state discrimination quantum error
site:arxiv.org list decoding quantum state discrimination overlap disjoint lists Montanaro multihypothesis error list pairwise fidelity partial side information
site:arxiv.org quantum state discrimination disjoint acceptance regions fidelity Montanaro relation function adversary method quantum measurement success estimate continuous metric
site:arxiv.org quantum metrology finite tolerance estimation success probability distinguishability pairs distance binary testing fidelity Ziv Zakai estimation lower bounds accuracy
site:arxiv.org photon purity Hong Ou Mandel two independent single photons mixed state overlap trace rho squared visibility purity distinguishability
site:arxiv.org Hong Ou Mandel purity estimates independent pure photons assumptions source correlations pulse number bias distinguishability artifacts
site:arxiv.org quantum estimation error probability more than delta fidelity distinguishable overlapping messages list state discrimination Montanaro
"Montanaro" quantum state discrimination "pairwise" "square root" fidelity pairwise distinguishability Zhang Qiu pairwise fidelities error tight binary
"Montanaro" "pairwise fidelities" improved bound minimum error probability state discrimination tighter theorem optimal classical fidelity Barnum Knill
site:arxiv.org optimal error probability bounds collision entropy Fano state discrimination guessing probability Sason classical Bhattacharyya average pairwise
site:arxiv.org success probability state exclusion deterministic labels pairwise cross fidelity classical Bhattacharyya distinguishability tighter than Montanaro
site:arxiv.org generalized Fano inequality distortion continuous probability concentration Bhattacharyya upper bound Bayes risk statistical estimation relates to posterior collision probability
site:arxiv.org "Montanaro" state discrimination list decoding "fidelities" grouping weighted errors overlapping classes 2025 2026
site:arxiv.org preparing coherent superposition conditional probabilities optimal unobserved purity square root embedding classical channel fidelity overlap
site:arxiv.org Bayesian state identification square-root embedding Schmidt rank channel probability matrix classical distribution quantum memory purity overlap positive states
~~~

## Additional overlap screen

[Optimal stochastic modelling with unitary quantum dynamics, Eq. (10) and discussion below](https://arxiv.org/pdf/1810.09668#page=3), [PRA](https://doi.org/10.1103/PhysRevA.99.062110), already uses the fact that overlap magnitudes are maximal at zero phases in the specified stochastic simulator. See also [Loomis and Crutchfield](https://doi.org/10.1007/s10955-019-02344-x) on different entropy objectives. The positive square-root embedding and the comparison of classical and quantum fidelities are established techniques. The item to check is the conversion from an actual analog tolerance test to a bound with independent copies, including simultaneous attainability for a table when the signals can be chosen. Corrected the author names of the independent photon reference above after inspecting page one.

~~~text
site:arxiv.org optimal quantum model simulation classical channel purity "Rényi" square roots probabilities minimal memory collision entropy Bhattacharyya coefficient causal states
site:arxiv.org optimal quantum model classical channels purity entropy nonnegative square root phase stochastic maps maximum purity quantum simulator encoding classical distributions fidelity Gmeiner
site:arxiv.org "purity" "quantum models" stochastic process Rényi 2 entropy nonnegative matrix memory quantum simulation phase optimal square root
site:arxiv.org quantum embedding classical channel Bhattacharyya maxima purity phases positive amplitudes entropy Renyi q-sample quantum signal states
site:arxiv.org "Rényi" minimal quantum communication purity memory statistical complexity quantum simulation phase optimized square root amplitudes model entropy 2
site:arxiv.org "purity" "Bhattacharyya" quantum computational mechanics minimal memory compression square root output distributions fidelity upper Rényi
site:arxiv.org entropy order 2 quantum simulation classical stochastic processes optimal quantum models phase fidelity square root conditional probabilities 2026
quantum stochastic modelling phaseless quantum models Renyi entropy collision optimal Loomis Crutchfield Gu phase enhanced quantum models memory dimension
"quantum models" stochastic processes "Rényi" phase positive 2-memory stochastic square roots Markov chains optimal quantum entropy causal states
quantum stochastic process quantum models causal states memory "purity" algorithm input output quantum transducer square root Gu Elliott optimal proof
site:arxiv.org square-root factorization stochastic matrices quantum advantage entropies q-sample information complexity entropy "quantum models" phase-enhanced
site:arxiv.org quantum communication classical channels fidelity factorization overlap output distributions quantum signals Bhattacharyya coefficient optimality stochastic mapping
site:arxiv.org fully black-box classical channel "quantum" encoding entropy "factorization" Monras Winter minimal memory optimal fidelity nonnegative amplitudes
~~~

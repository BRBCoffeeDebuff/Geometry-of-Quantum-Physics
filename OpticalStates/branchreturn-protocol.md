# 45W · Does a reversible record imply the angle bound?

30 December 2026 UTC · [Source 870ca2c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/870ca2c00ba0f59ff3bba40c63b1c51c4bc43e2c) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior results

Seek the weakest short geometric argument for the binary probability bound used in [45V](matchcost-proof.md). Assume a symmetric measurable probability of returning to a specified pure preparation. Consider whether it defines an inner product, whether records give complementary ideal filters, and how to tell if the filtered branch of a pure input remains pure. Ask what can be measured by attempting a return after reading the record. Test reversibility, repeatability and reciprocity separately. Compare the assumptions with conventional quantum measurement, including the requirement of an enlarged apparatus.

* [Kimura, Nuida and Imai, Rep. Math. Phys., Eqs. (4)–(5)](https://doi.org/10.1016/S0034-4877(10)00025-X) define operational fidelity through measured Bhattacharyya coefficients. The desired step relates an independently specified sharp return probability to such coefficients. Simply defining the former as the minimum squared measured affinity would beg this question.
* [Barnum, Müller and Ududec, NJP, Prop. 25 and Prop. 29](https://doi.org/10.1088/1367-2630/16/12/123029) give the orthogonal decomposition by slit sectors and relate purity preservation by filters to higher interference under their postulates. [Barnum et al., Entropy, Props. 5.6–5.7 and §5](https://doi.org/10.3390/e19060253) establish pure projectors and their properties in sharp theories with purification. [Barnum et al., EPTCS, Def. 4.6](https://doi.org/10.4204/EPTCS.195.4) define symmetry of transition probabilities. [Niestegge, Theorem 1](https://doi.org/10.2478/qic-2025-0034) treats bit symmetry with conditions on the finite-dimensional state space. None of their stronger postulate packages is presumed from a drawing of a light pulse.
* Search covered self-dual and Jordan theories, operational fidelity, interference bounds, repeatability, conditional probabilities, coherence and recent work. Some papers were accessible only through abstracts or preprints. Count an elementary consequence of known projector structure as such. No originality claim.

## Predeclared challenge

1. Work in the real vector space of preparations if possible, including subnormalized postselection branches. Separate an inner product representing return probabilities from a Hilbert vector of complex amplitudes. Relate branch return to the squared norm and derive a quantitative correction if a branch is mixed. Supply a counterexample when assumptions are weakened, or prove the weakening harmless. Clarify what is needed to apply this argument to the hypothetical full pair in 45V.
2. Use direct matrix and finite convex-state examples. Check a qubit, nontrivial coarse outcomes, a reset control and an instrument that keeps extra information. Check repeated readings and reverse tests, record disturbance and boundary cases at zero and one. Validate identities to $10^{-9}$ or better. Separate mathematical counterexamples from optical realizations.
3. Design one feasible reversible analogue with a joint filter and return measurement. Keep every trial. Compare size and miss below .01 at a stated calibration bias, with a held-out setting or control. State precisely which ideality a null or nonzero defect tests. Reassess whether a physical premise has actually disappeared.

## Queries

~~~text
1 site:arxiv.org generalized probabilistic theories fidelity transition probability equality pure sharp theories with purification pure states dagger fidelity monotonicity
2 site:arxiv.org Jordan algebra fidelity pure state transition probability operational fidelity measurement upper bound generalized probabilistic theories Barnum Wilce Chiribella
3 site:arxiv.org general probabilistic theories self duality transition probabilities pure states projective filters orthogonal projection purity preservation Hardy Barnum Muller Ududec no third order interference
4 site:arxiv.org generalized probabilistic theories fidelity between pure states sharp measurements projectivity Bhattacharyya minimal angle Hellinger
5 site:arxiv.org sharp theories purification strong symmetry pure filters projectors pure bipartite states self dual inner product distinguishability measurement fidelity
6 site:arxiv.org Jordan algebras fidelity Fuchs Caves transition probabilities Euclidean Jordan algebra pure idempotents Hellinger coefficient measurement fidelity
7 site:arxiv.org quantum foundations operational reconstruction interference bound two slits geometric mean p1p2 projectors self dual GPT transition probability filter
8 site:arxiv.org self duality orthogonal projectors pure states transition probabilities reciprocal symmetric sharpness generalized probabilistic theories measurement dilation fidelity reversible
9 site:arxiv.org fidelity measurement overlap generalized probabilistic theory classical fidelity pure states Kimura Nuida Miyadera operational distinguishability Bhattacharyya monotone
10 site:arxiv.org generalized probabilistic theories transition probability inner product spectrality bit symmetry selfduality projections projectivity Barnum Hilgert compressions
11 site:arxiv.org operational derivation Born rule two slit interference symmetric transition probabilities geometry quantum angle pure filter probability Cauchy Schwarz Niiestegge
12 site:arxiv.org fidelity transition probability in Euclidean Jordan algebras monotonicity Barnum Wilce 2025 2026
13 site:arxiv.org probabilistic theory projections self dual inner product filters pure states symmetric transition probabilities Birkhoff von Neumann projectivity Alfsen Shultz
14 site:arxiv.org general probabilistic theory symmetric transition probabilities Hilbert Schmidt max interference measurement sharp filters slit experiment coherence norm purity
15 site:arxiv.org derivation of interference terms two-path interference transition probability inequalities Cauchy-Schwarz sharp Lüders rule generalized probabilistic theory Niestegge
16 site:arxiv.org generalized probabilistic theory uncertainty relation fidelity sharp measurement disturbance projection post measurement pure states 2025 2026
17 site:arxiv.org higher order interference quantum theory purity projects inner product Barnum Muller Ududec 2014 projectors proposition 29 coherence
18 site:arxiv.org interference power Born rule double slit Barnum orthogonal projectors purity norm sum of squared inner products interference sectors GPT
19 site:arxiv.org 'transition probability' 'fidelity' spectral projectors sharp theories purification operational general probabilistic theory transition probability upper bound 2026
20 site:arxiv.org Barnum Wilce operational fidelity sharp projectors selfdual pure maps no higher-order interference orthogonal decomposition information dimension quadratic norm
21 site:arxiv.org interference functional lower upper bound Cauchy Schwarz two slit conditional probabilities Niestegge interference terms quantum logics second order order derivation transition probabilities
22 site:arxiv.org transition probability Cauchy Schwarz inequality pure projectors slit interference operational fidelity majorization quantum reconstruction classical transition reciprocity
23 site:arxiv.org general probabilistic theories fidelity transition probability binary measurements independent observer pure state bit symmetry operational fidelity D'Ariano Lee Selby purification
24 site:arxiv.org 'purity preserving' ideal filters sharp pure measurements self dual projectivity fidelity Cauchy Schwarz inequality transition probability postselection Pythagorean interference pure return probability generalized probabilistic model
25 site:arxiv.org pure state transition probability filters repeatability conditional probability reconstruction Hilbert space self-dual projectors ideal measurements GPT coarse graining pure preservation reliability
26 site:arxiv.org slit projectors coherence norm identity sum squared probability interference second order quantum-like density cube single two slits symmetric Barnum general probabilistic theory Bhattacharyya coefficient fidelity bound 2025
27 site:arxiv.org quantum coherence generalized probabilistic theories squared norm two slit interference projectors sum p squared bound self-dual 'coherence' second-order
~~~

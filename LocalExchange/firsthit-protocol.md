# 82Q · How far can a sequence of exact cancellations go?

1 January 2027 UTC · [Source 986ce475](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/986ce4754bd321630552087f1d9f97412682b379) · [Plan](../RESEARCH_PLAN.md)

## Target and literature checkpoint

Use the same coherent phases as [82P](passivephase.md). Allow at most $n$ stages using a prescribed total mean signal amount $\mu$. The controller on any history chooses the next slice size and exactly cancels one of the three signal hypotheses by ideal displacement. Count photons or retain just click versus no click per slice. Include the complete history and randomization record. Optimize average and worst-pair root affinities. This assumes an ideal displacement channel without charging the auxiliary beam. It is a different physical resource model from the finite-reference static circuit. The [82P bound](passivephase.md) remains a static benchmark even with arbitrary displacement.

* [Van Enk, §III C after Eq. (7)](https://arxiv.org/pdf/quant-ph/0207138#page=2), [published](https://doi.org/10.1103/PhysRevA.66.042313), changes to a two-candidate measurement after eliminating one phase. [Izumi et al., §III A, Eqs. (17)–(18)](https://arxiv.org/pdf/1208.1815#page=5), [published](https://doi.org/10.1103/PhysRevA.86.042328), already prescribe repeated testing of one ternary phase until a click and then testing another. Their equal-stage error calculation accounts for dark counts and inefficiency.
* [Nair, Guha and Tan, Fig. 1 and receiver discussion](https://arxiv.org/pdf/1212.2048#page=4), [published](https://doi.org/10.1103/PhysRevA.89.032318), studies sequential waveform nulling for error exponents. [ISIT 2015, pp. 1665–1670](https://doi.org/10.1109/ISIT.2015.7282739), available here through bibliographic material and abstract, studies finite codelength. [Fujiwara et al., §3](https://arxiv.org/pdf/1308.2036#page=5), [published](https://doi.org/10.1016/j.physleta.2013.08.018), optimizes prior probabilities for mutual information.
* [Lo and Bloch, Theorem IV.1](https://arxiv.org/pdf/2501.16218#page=5), [published proceedings](https://doi.org/10.1109/ISIT63088.2025.11195351), treats open-loop error exponents. [Katz et al.](https://doi.org/10.1109/TIT.2023.3333414) supplies the binary Bhattacharyya comparison. These objectives differ from an exact finite-signal three-pair overlap for arbitrary history-dependent exact cancellations and unequal stage sizes.

Search included earlier signal elimination, coherent feedback receivers, controlled sensing, finite block sizes, displacements and later work. No priority claim. The controller idea and per-stage probabilities are established. Ask for a matching lower bound and the optimal partition for this score, not a new optical component.

## Registered checks

At each history track the three square roots of products of its probabilities. Cancelling label $i$ protects the pair of the other two. Compare the sum and minimum of these weights, separately controlling the all-quiet history even for adaptive slicing. Test if holding the initial null until a click and then switching gives the least overlap. Allow a recorded symmetric choice of order. Compare the continuous-stage candidate $(4r-r^2)/3$ with $r=\exp(-3\mu/2)$. Optimize the partition by a recurrence and check against unconstrained numerical minimization over sizes. Keep both the static and unrestricted benchmarks. Identify the extra resource and any limit-order issue.

Enumerate all binary histories for finite stages and independently search measurement choices by backwards induction with a discretized energy budget, allowing history-dependent slice sizes. Target $10^{-9}$ agreement for the exact policy and $10^{-5}$ or a reported discretization excess for the search. Hold out unequal stage sizes, $\mu=0.25,1,2$, the case of a single stage and a controller that never switches. Check convergence in the number of slices independently of photon statistics. Include a physical imperfection.

For one finite control send the phase labelled 1, set the initial test to 0 and the next to 1, with four optimized slices at mean one, efficiency 0.90 and independent dark mean 0.001 per stage. The statistic is at least two firing stages on the same pulse. Compare the functioning switch with a frozen controller. Set the cutoff midway with 0.005 absolute rate bias per prediction. Target one-sided size and miss probability 1%. Count all launches and independently calibrate dark probability, efficiency, phase, slice energies and recovery. Do not infer unrestricted optimality from this diagnostic.

## Search log

~~~text
adaptive displacement photon counting receiver phase shift keying 3PSK first click null one hypothesis then binary feed forward Dolinar statistical affinity
Dolinar receiver adaptive displacement M-ary hypothesis testing Hellinger Bhattacharyya coefficient 3PSK photon counting posterior dynamic programming
sequential nulling receiver Chernoff exponent coherent states multiple hypotheses optical pulse splitting ternary exclusion
optimal adaptive Poisson observation control Bhattacharyya distance multiple hypotheses Chernoff 3PSK coherent states
state exclusion phase PSK adaptive feedback quantum laser state discrimination finite hypothesis energy constraints Bloch Lo 2026
site:arxiv.org 3PSK "feedforward" displacement receiver conditional nulling minimum average error order feedback
site:arxiv.org "nulling" 3PSK "Bhattacharyya" optical communications feedback Kennedy binary decision
site:arxiv.org 2025 2026 receiver optimal ternary coherent feedback "active hypothesis testing" Bayes control optical PSK
site:arxiv.org "nulling" "Dolinar" symmetric coherent state ternary pulse receiver optimal information objective phase shift
finite energy coherent phase alphabet sequential testing likelihood ratio adaptive Bhattacharyya risk trine error correction
"Dolinar" "Bhattacharyya" optimal phase shift keying higher-order adaptive conditional pulse nulling three coherent states finite energy
"adaptive" "nulling" ternary 3PSK feedback order Poisson counting multiary displacement strategies lower bounds generalized conditional nulling
"sequential waveform nulling" Nair Guha Tan optimal error exponent Slice receiver 3PSK 2014 finite length exact
finite codelength waveform nulling receiver M-ary PSK exponent photon discrimination impossibility exact 2025
site:arxiv.org ternary PSK receiver dynamic programming displacement optimization error rate limit 2026 real time phase tracking
site:arxiv.org "feedback" "nulling" coherent optical communication receivers number resolution adjacent asymmetric Dolinar 3PSK
site:arxiv.org quantum ternary state discrimination adaptive restriction sequential operations impossibility coherent light binary and three symbols Nakahira
site:arxiv.org "adaptive" coherent signals PSK phase receiver optimizing displacements without nulling general optimized feed forward trine
site:arxiv.org "adaptive" constrained sequential hypothesis testing Chernoff three point Poisson posterior exponential terminal cost
site:arxiv.org classically controlled coherent channel adaptive receiver binary Poisson cost reliability energy efficient discrimination 2026
"Finite codelength analysis" "waveform nulling" DOI PSK error exponent unequal slices dynamic
"sequential waveform nulling" "unequal" slices optimal power allocation coherent PSK conditional pulse nulling
"displacement receiver" PSK unequal splitting ratios optimized slicing power feedback strategy binary optical communication number of stages
"3PSK" phase receiver variable splitting ratios probability error feedforward displacement fixed receiver optimization photon detection
"Bhattacharyya coefficient" dynamic programming sequential waveform nulling discrimination coherent PSK 3PSK binary hypotheses ternary
"sequential waveform nulling" dynamic programming optimal receiver slicing 3PSK feedback adaptive
optimal "Bhattacharyya" multiple hypotheses adaptive measurement allocation controlled sensing ternary value function pairwise
"step" optimization slicing displacement optical receivers binary phase compensation multiple PSK feedback Tsujino partition
optimal partition approximation exponential function Riemann sum endpoints geometric recurrence sum of squares perspective discrete equal density
site:arxiv.org 2026 sequential waveform nulling optical coherent alphabet phase shift K states optimal adaptive displacement receiver controls
~~~

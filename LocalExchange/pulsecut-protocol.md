# 82S · Does a classical record of an early part of the pulse suffice?

1 January 2027 UTC · [Source e3cd9efb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e3cd9efb854b6a30712fab797d71d78e8a3d84fb) · [Plan](../RESEARCH_PLAN.md)

## Comparison to prior work

Prepare one of three equiprobable coherent states at phases $0,2\pi/3,4\pi/3$. Split mean signal photon number $\mu=a+b$ into two positive parts. Allow arbitrary positive measurements with a classical record going from the first to the second, no shared entangled resource or surviving signal-dependent quantum system. Compare the average and worst classical pair affinities to unrestricted [82O](sharedtriple.md), including all quiet reports. Look for a strict gap for *all* positive $\mu$ if $a<2\log(2)/3$ and for the correct boundary when $a$ is larger. This would also limit arbitrary adaptive displacements with independent photon counting on slices. The following distinctions matter.

* [Nakahira, Kato and Usuda, pp. 1–2 and Fig. 2](https://arxiv.org/pdf/1706.02125#page=3), [published](https://doi.org/10.1103/PhysRevA.97.022320), **already use a cut in a three-phase coherent pulse** to bound adaptive photon counting. Their numerical comparison concerns minimum guessing error. [Nakahira et al., Theorem 3](https://arxiv.org/pdf/1707.04736#page=5), [published](https://doi.org/10.1103/PhysRevA.97.022340), treat cardinality for linear sequential decision problems. Verify compactness independently for a score on the entire record.
* [Nakahira et al., Theorem 2, Corollaries 3 and 4](https://arxiv.org/pdf/1806.08784#page=4), [published](https://doi.org/10.1103/PhysRevA.99.022316), and [Sentís et al., pp. 8–9](https://arxiv.org/pdf/2107.02127#page=8), [published](https://doi.org/10.22331/q-2022-02-21-658), discuss unambiguous identification and the dependence on complex overlaps. [Nuradha et al., Definition 5.40](https://arxiv.org/pdf/2404.16101#page=32), [published](https://doi.org/10.1088/1751-8121/adc645), gives the unrestricted measured average pairwise fidelity. A [formal separation example](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Quantum/Information/NMLWMeasuredFidelitySeparation.html) compares the unrestricted and separate-pair quantities. Here the two measurements are temporally ordered.
* [Manna and Bhowmik, Theorems 1 and 3](https://arxiv.org/pdf/2602.15452#page=7), preprint v3, characterize perfect local exclusion for multipartite product states under finite-round classical communication. This already forbids perfect exclusion for two dim portions. [Diebra et al., Eq. (5)](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), give the local minimum error. Try multiplying the **unnormalized** local minima for an explicit classical-communication error bound. This is a separate witness. Distinguish exclusion error, guessing error and pair affinity. A nonzero exclusion error alone need not imply a gap in affinity.

Searched the optical receiver result, earlier and later one-way and online measurements, multivariate fidelities, state exclusion, common mass and convex roofs. Some publication and citation records were available only as abstracts or indexed snippets. No priority claim.

## What could fail

Try the equality conditions from the Fourier lower bound in 82O for a dim pulse. Determine which first outcomes could be coarse grainings of optimal rows. Test all phases and loss of support, including zero parts, the transition and strong signals. For strong signals try conditioning the pairwise bound on an early outcome. Try to saturate it with a sufficiently strong first part. Distinguish a sequential receiver from an arbitrary collection of coherent optical modes with a mixing network across the cut.

Check complex overlaps, normalized row equality and the cut algebra to $10^{-9}$ away from vanishing denominators. Try to defeat the obstruction numerically with positive mixtures of optimal effects and independently generated local measurements. Construct an explicit attainable sequential competitor using a joint-optimal first meter, then a conditional second meter. Check $\mu=0.25,0.5,1,2$, extreme cuts, forbidden answers and the transition, and separate numerical residuals from proof. Include a coherent bypass as a control.

Test the exclusion witness before attempting full affinity estimation. Use two equal portions at total mean 0.5 and independently uniform true labels. Require a single excluded label on every launch, counting unreported results as errors. Calibrate preparations and classical label leakage independently. Allow a total absolute uncertainty $2\times10^{-5}$ on each predicted error rate. Prespecify rejection of the separate-reading class at at most one error and choose the least independent sample size giving one-sided binomial size below 1% on the analytic bound. Verify power against the ideal joint receiver with that same error allowance. This one count, separate from any search over receivers, cannot certify the optimal overlap.

## Search log

~~~text
ternary coherent phase discrimination sequential quantum measurement impossible optimal one-way LOCC Nakahira Kato
Bhattacharyya coefficient sum pairwise fidelity adaptive measurements multiple copies pure state discrimination gap collective
ternary phase shift keyed coherent pulses optimal discrimination local sequential strategies restrictions generalized Dolinar no-go
trine mixed ensembles LOCC local distinguishability adaptive double trine one way classical fidelity
state exclusion three symmetric states coherent states local operations LOCC sequential minimum inconclusive
classical fidelity simultaneously attainable measurement N pure states Bhattacharyya distance triangle Bargmann invariant LOCC
coherence concurrence convex roof l1 coherence 3x3 circulant Gram minimizing decomposition optimal branches
optimality of sequential measurements for symmetric ternary pure states state exclusion unambiguous followup
2026 local adaptive vs collective optimal measurements ternary optical coherent state receiver impossible
coherent state 3 phases optimality measurement multiary fidelity bhattacharyya adaptive photon counting arxiv
"Optimal Discrimination of Optical Coherent States" "photon counting" Nakahira arxiv 3-PSK gap theorem
"multivariate fidelities" measured average pairwise fidelities equality pure states arxiv
"multi-hypothesis" "Bhattacharyya" optimal Dolinar receiver local vs collective phase constellation measurement
"local unambiguous discrimination" "Nakahira" ternary coherent continuous time slice local follow up 2025 2026
"online identification of symmetric pure states" phase optimal protocol pure states trine sequence
"one-way" "state exclusion" optimal entanglement nonlocal exclusion product states
"Bhattacharyya" average quantum distinguishing three pure states optimal measurement Fuchs Caves simultaneous saturation
"optimal discrimination" "ternary" Nakahira sequential measurement coherent pulse one-way feedforward lower bound limits 2026
Sarroco "Bargmann" "local" distinguishing states sequential measurement multiple copies trine
"optimal sequential measurements" "sequential" Nakahira quantum detector optimality number of outcomes
arXiv "3-PSK" "sequential measurement" Nakahira local nonlocal optical phase receiver upper bound analytical 2026
"measured average pairwise fidelity" optimal POVM group symmetric qutrit local restrictions positive operators
"unambiguous exclusion" product states minimal failure probability collective measurement local measurement geometric uniform discrimination
"multivariate fidelities" measured fidelity discrimination multiple states 2026 one-way LOCC
"coherent states" "ternary" adaptive quantum receiver generalized Dolinar local joint 2025 2026 arxiv
"nonlocality without entanglement in exclusion" 2026 follow up nonorthogonal product states
"minimum error" exclusion product "one-way" nonorthogonal antidistinguishability probability product classical overlap Doeblin
"quantum Doeblin" antidistinguishability coefficient measurement tensor products common input overlapping probability arxiv
"quantum state exclusion" minimum error group geometrically uniform symmetric pure states antidistinguishability formula 2025 2026
"strict separation" "measured" Uhlmann average fidelities states qubit qutrit optimal trine
"Fidelity" antidistinguishability lower bound optimal exclusion LOCC one way sequential overlap minimum error
"Doeblin coefficient" "minimum" common component probability tensor product adaptive multiple hypotheses communication
"state exclusion" LOCC lower bound product local error probability adaptive quantum antidistinguishability separable measurements
"antidistinguishability" "LOCC" approximate errors quantitative Manna Bhowmik product states bound arxiv
"quantum state exclusion" product states multiple copies local measurements minimum error Doeblin coefficient supermultiplicative
"quantum Doeblin" exclusion error arxiv measured overlap update LOCC product channels
~~~

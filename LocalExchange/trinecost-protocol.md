# 82M · How much overlap must a fixed meter add for three phase directions?

1 January 2027 UTC · [Source ee9c5e43](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ee9c5e43752c27aee267c7af90b47fac766cb73e) · [Plan](../RESEARCH_PLAN.md)

## Claim and screen

Consider the normalized two-mode waves $(\sqrt{1-p},\sqrt p\,e^{2\pi i k/3})$ for $k=0,1,2$ with $0\le p\le1/2$. One fixed positive quadratic meter must handle every pair, including all failures. Ask for the smallest possible **average** and **largest-pair** classical root fidelity. Compare with a different optimal measurement chosen separately for each pair. Check whether one can use four recorded outcomes, including the unsuccessful attempt at balancing the intensities.

* [Nuradha, Mishra, Leditzky and Wilde, Definition 5.40](https://arxiv.org/pdf/2404.16101#page=32), [published](https://doi.org/10.1088/1751-8121/adc645), defines measured average pairwise fidelity. Use their unsquared convention. [A reported strict separation for three mixed qubits](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Quantum/Information/NMLWMeasuredFidelitySeparation.html) gives a lower bound for a different triple. This online formalization report was read as a lead, without independently checking its Lean build. A gap per se is not the target.
* [Fuchs and Caves, Eq. (6)](https://arxiv.org/pdf/quant-ph/9604001#page=3) gives the optimum for **one** pair. [Chen and Zhu, Fig. 3](https://arxiv.org/pdf/2511.22487#page=4) discusses the different optimal measurements on a pure pair. [Qi, Gao and Yan, Eqs. (15)–(16)](https://arxiv.org/pdf/1610.07052#page=3), [published](https://doi.org/10.1088/1751-8121/aa7638), defines the related convex roof of pure-state absolute off-diagonal sums. A rank-one meter on a pure ensemble induces just such a decomposition of its normalized Gram matrix.
* [Jiménez et al., Eq. (14)](https://arxiv.org/pdf/1112.5322#page=4), [published](https://doi.org/10.1103/PhysRevA.84.062315), gives symmetric state filtering and the failure probability for a different objective. [Trine and antitrine discussion, p. 7](https://arxiv.org/pdf/1103.1972#page=7), [published](https://doi.org/10.1103/PhysRevA.83.062304), concerns mutual information. [Finsler–Hadwiger, restated as Theorem 1.2](https://lupucezar.wordpress.com/wp-content/uploads/2010/04/finsler-hadwiger-reverse.pdf#page=1) is classical triangle geometry. Look for a way to join these known facts for this overlap objective.

Searched pure-state triples, simultaneous optimality, phase invariants, exclusion, symmetric filtering, convex roofs and later work on the multivariate fidelity question. No exact optimum for this family identified in the materials located. No priority inference.

## Registered checks

Check whether balancing by attenuation followed by the measurement that rules out one of the three directions attains both minima. Try a triangle inequality on a single detector row. Include zero weight, balanced input and postselection as controls. Look for the maximum mismatch as a function of $p$. Do not assume the optimum meter is unique without checking equality conditions.

Compare an independent finite linear program over rank-one directions to the proposed construction. Refine the angular grid without injecting the analytic candidate. Check random complete meters, compare with the best separate measurements and preserve a deliberate loss of failures. Require completeness to $10^{-8}$ and agreement of analytic and numerical optima to $0.01$ at held-out $p=0.25$ and the point of greatest predicted mismatch. Discretization gives an upper bound on the optimum and does not prove the lower bound.

For the complete four-output experiment at $p=0.25$, predeclare a simultaneous 99% bound using the nine nonzero cell estimates, allowing absolute bias at most 0.002 per cell, and source uncertainty 0.002 in the predicted wave overlap. Use one-sided lower bounds to challenge preservation of **all** pairs. Demand at least 99% power for the designed meter under these errors. Retain the failed balancing outcome. Specify a classical wave and a quantum comparator.

## Search log

~~~text
"Bargmann invariant" classical fidelity simultaneous optimal measurement three pure states Bhattacharyya phase obstruction measurement
simultaneously fidelity preserving POVM measurements triples quantum states Fuchs Caves equality positive matrices completely positive Gram nonnegative vectors
joint optimal fidelity measurements set of states Chen Zhu saturation Bhattacharyya angles fidelity classical "simultaneous"
"simultaneous" "Hellinger" quantum measurement equality phase optimum three nonorthogonal states preserving fidelity common POVM
quantum lower bound measurement three states overlaps classical fidelity Bargmann phase Gram unambiguous discrimination trine states
three coherent states trine classical fidelity lower bound sum Bhattacharyya discrimination exclusion antidistinguishability quantum states cyclic
coherent state displacement optimal Fisher measurement incompatible two quadratures joint Arthurs Kelly Gill Massar Hellinger triangle
site:arxiv.org trine states minimum average classical fidelity POVM Bhattacharyya distinguishability three states phase
site:arxiv.org Bargmann invariants classicality nonnegative amplitudes preserving fidelities projective measurement simultaneous
site:arxiv.org statistical distance several quantum states measurement triple root fidelity average pairwise multivariate fidelity SDP
"measured average pairwise fidelity" pure states conjecture separation optimal measurements 2026
"average pairwise fidelity" POVM pure states simultaneous equality multivariate fidelity  counterexample measured
"coherence concurrence" qutrit l1 norm saturation phase condition equality convex roof l1 norm coherence qutrit comparison matrix
"coherence concurrence" qutrit l1 norm analytical formula cyclic symmetric rank two equiangular convex roof
"convex roof" "l1 norm" qutrit coherence phase equality necessary sufficient three comparison matrix completely positive
qutrit incoherent comparison matrix 2-coherence Johnston robustness factor width resource theory multilevel coherence
"coherence concurrence" qutrit circulant analytic optimal ensemble rank 2 coherence t cyclic trine
"measured multivariate fidelity" "average" 2026 classical pairwise measurement inequality coherence concurrence
"Optimal Quantum Measurements" simultaneous all pairs fidelity Gram "three" Chen Zhu measured fidelity
"Multivariate Fidelities" open problem average pairwise equality "conjecture" 2026
site:arxiv.org "coherence concurrence" l1 norm "convex roof" equality Xu qutrit
site:arxiv.org "l1 norm" "convex roof" l1 norm coherence inequality necessary sufficient qutrit
site:arxiv.org coherence qutrit analytical formula convex roof coherence concurrence phase equality cyclic symmetry l1
site:arxiv.org "measured" "average pairwise fidelity" strict separation multi quantum fidelity
"Strict separation of measured and Uhlmann average fidelities" alternative proof
"coherence concurrence" convex roof l1 equality qutrit Xu Zhu phase condition arxiv
site:arxiv.org factor width coherence number comparison matrix k-coherence Johnston robustness
"trine" "average pairwise fidelity" measured trine qubit lifted cone amplitude filtering anti trine Bhattacharyya
"trine states" minimization "Bhattacharyya" POVM classical fidelity pairs lifted trine qubit exclusion three symmetric states filtering
"coherence concurrence" qutrit rank two mixture of two maximally coherent states Fourier basis convex roof l1 norm qutrit Finsler Hadwiger
"qutrit" "convex roof" l1 norm rank two Fourier maximally coherent pure state mixture circulant coherence concurrence
"Finsler-Hadwiger" inequality triangle sides area theorem arxiv proof
three symmetric qubit states maximum confidence discrimination filter equatorial trine inconclusive anti trine states
three symmetric qubit states "maximum confidence" filtering exclusion antidistinguishability conclusive nonorthogonal arbitrary latitude state exclusion
"classical fidelity" "trine" measurement full pairwise Bhattacharyya qubit three symmetric anti-trine
three lifted trine measurement angle fidelity least overlap state exclusion inconclusive discrimination POVM
site:arxiv.org "coherence concurrence" mixture maximally coherent rank two qutrit circulant symmetry l1 exact value
"Hadwiger" "Finsler" triangle inequality sum squared differences area theorem 1937 Weitzenbock original DOI
site:arxiv.org "antitrine" measurement accessible information optimal trine POVM experiment
site:arxiv.org three qubit symmetric state exclusion minimum failure probability anti trine cone
site:arxiv.org coherent exclusion measurement trine maximum confidence discrimination 2025 2026 qubit states
"multivariate fidelities" measured average pairwise closed form trine symmetric exact formula ensemble fidelity 2026
"symmetric" "coherence concurrence" "coherence" rank two qutrit cyclic convex roof exact expressions pure state decomposition
"measured average pairwise" fidelity "coherence" pure states optimal quantum measurement rank one
"Finsler-Hadwiger" "quantum" POVM qubit trine states inequality discrimination distinguishability
~~~

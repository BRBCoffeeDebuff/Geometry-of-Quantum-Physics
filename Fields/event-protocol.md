# 26Y · How bad can one probability be?

28 December 2026 UTC · [Source cda03fc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cda03fcd441cfbafa0c1dc9b0f1b6e93633f19a0) · [Calibration theorem](sphere-proof.md)

## Screen before analysis

Keep the calibrated 81-axis input and the same fixed receiver, arbitrary finite odd size, as in 26X. For a new independently supplied qubit and analyzer that need not be aligned, bound the absolute change of the majority probability from the ideal spin-half value using only the average matched error. Does a simple rigid rotation give the worst case at small error?

* [Kueng, Long, Doherty and Flammia, PRL 117, 170502 (2016)](https://doi.org/10.1103/PhysRevLett.117.170502), [supplement, Theorem 2, Eq. 20 and following line](https://arxiv.org/pdf/1510.05653#page=13), already give the sharp single-qubit **unitary** answer $\sqrt{3r/2}$ in diamond distance, for average infidelity $r$. Their Theorem 1 covers amplitude damping. Prior coherent examples and the square-root power are established. [Sanders, Wallman and Sanders, New J. Phys. 18, 012002 (2016), Proposition 1, Eq. 35](https://arxiv.org/pdf/1501.04932#page=12) treat scaling at fixed common dimension.
* [Carignan-Dugas, Alexander and Emerson, Quantum 3, 173 (2019), Theorem 3, Eqs. 31–32](https://arxiv.org/pdf/1904.08897#page=12) separate unitary and dissipative effects using the leading Kraus operator. We can try isolating the component that overlaps the ideal receiver, charging the remaining branches to the measured mean. Higher spins contribute to the calibration and may also change the answer being predicted.
* Checked earlier and subsequent citations and neighboring work on leakage, verification, average fidelity, Stinespring continuity and gate characterization. [Cho et al., preprint, Theorems 1 and 2](https://arxiv.org/pdf/2603.07495#page=5) include fidelity deviations and coherent hypotheses. [Picozzi, preprint, Eqs. 2–3](https://arxiv.org/pdf/2611.07344#page=1) optimizes final corrections using worst-input entanglement fidelity. Here there is no correction, the input metric is a **matched binary average**, and the test has only the sign of a collective output. See [26X screen](sphere-protocol.md) for cloning, spherical designs and coarse spin. Some results were available only in snippets. No equivalent sharp extension located. Priority remains open.

## Fixed comparisons

1. Prove or break the rotation envelope, first at low error, then try a large error. Expose every threshold as sufficient or optimal. Compare the estimate from 26X, the ideal spin prediction and a device ignoring its input. Treat any exact equality as conditional on the full quantum model. Use no conversion from power or continuous action to clicks.
2. Compute actual matched rates directly from spin matrices and the axis table. Compare pure rotations, damping, transfer to spin 3/2 and deliberately input-dependent loss of spin-half weight. Hold out joint rotations with leakage, random isometries and spin 9/2. At least 100 random channels with seed 262500. Check the analytic examples, trace preservation and any inequality at $10^{-10}$ numerical tolerance. Retain failures and distinguish search from proof.
3. For a concrete precision target, try bounding all individual deviations by 5 percentage points when the mean is small. Use two predeclared synthetic channels, ideal and rotated about $y$ with $\sin(\theta/2)=0.04$. Sample 30,000 matched checks per channel and 30,000 separate measurements each on the input $+z$ with analyzer $+x$. Use seed 262501, family 99% coverage, one-sided exact binomial limits on the primary means, two-sided limits on the two separate frequencies and independently bounded additive bias 0.0002 per measured probability. Exclude an error of at least 5 points only if the propagated upper limit is strictly lower. Keep independent settings and missing records in the scope discussion. No claim about actual hardware.

## Search log

Web and scholarly searches, 28 December 2026 UTC.

~~~text
m2295  sharp diamond norm worst case qubit versus average gate fidelity coherent error bound optimal unitary qubit high fidelity
m2296  tight analytical fidelity diamond distance qubits worst case error vs entanglement fidelity quantum channels qubit exact bound Sanders Wallman
m2297  tight bound diamond norm maximized by unitary near perfect average fidelity qubit 2026 coherent extremal average fidelity
m2298  "worst-case" "entanglement fidelity" qubits channel worst case trace distance sharp leading Kraus decomposition
m2299  qubit leakage subspace "average gate fidelity" diamond bound leakage gate quantum leakage out of computational subspace
m2300  qubit channel close to isometry Kraus polar decomposition diamond error rate upper bound coherent stochastic leading Kraus operator Carignan Dugas
m2301  tightest relation average gate fidelity diamond distance 2025 2026 exact unitary optimal fidelity coherent quantum gates
m2302  quantum channels geometry Bloch ball distance from identity largest deviation qubit gate worst-case same average over rotations
m2303  "average fidelity" "diamond" "tight" qubit lower upper bound worst-case gate distance unitary channels optimization 2025
m2304  majority vote quantum verification spin coherent measurement device average fidelity worst event deviation with escape leakage operator
m2305  fault tolerant quantum average worst-case error without ancilla trace norm distinguishability gates qubit unitary exact diamond fidelity
m2306  channel certification high fidelity loss leakage randomized benchmarking tight error bound subspace nonunitary trace-nonincreasing
m2307  "average gate fidelity" "least upper bound" diamond Sanders single qubit conjecture tight channel
m2308  "sharp" "diamond distance" "average gate fidelity" improved upper bound trace distance 2026 qubit error rate Wallman
m2309  "unitary" "maximizes" "diamond distance" average gate infidelity qubit unitary worst optimal fidelity
m2310  "diamond norm" "worst-case" Sanders Wallman Kueng bound qubit "polar decomposition" better bound unitarity
m2311  sharp conversion entanglement fidelity diamond norm distance optimal KSW Stinespring unitary high fidelity orthogonal Kraus qubits
m2312  "Diamond" "distance" optimal average fidelity relation tight upper bound qubit average infidelity 2026 nonunital
m2313  "Comparing Experiments to the Fault-Tolerance Threshold" optimal worst case error fidelity channel general channel improved bound
m2314  "average gate fidelity" "trace distance" maximum output distance Bloch sphere Choi qubit extremal unitary channel tight bound worst case passive leakage
m2315  "quantum error" "qubit" polar decomposition Kraus major average gate fidelity diamond distance trace maximizing operator
m2316  qubit detection worst case trace distance from identity leakage qudit averaged verification sign spin rotation unknown size odd majority
~~~

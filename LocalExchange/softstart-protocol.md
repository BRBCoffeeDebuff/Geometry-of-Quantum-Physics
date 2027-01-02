# 82R · Can a weak first reading beat every sequence of exact phase cancellations?

1 January 2027 UTC · [Source 9f44a46e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9f44a46e857cd48825ea660004fdb9a314541a4c) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Keep the real control resources explicit. The [82Q](firsthit.md) controller is limited to displacements cancelling one signal hypothesis exactly. Use one initial slice carrying mean signal $x$ out of total $\mu$ and displace by a fixed amount $-A e^{i\phi}$ before an on/off measurement. On each of its two outcomes, optimize the remaining exact cancellations. Can one beat even the limit of infinitely many exact-only stages for every fixed finite $\mu>0$? Do not claim optimality among general feedback policies.

* [Izumi et al., Fig. 2 and §III A](https://arxiv.org/pdf/1208.1815#page=3), [published](https://doi.org/10.1103/PhysRevA.86.042328), already compare exact and optimized displacements in three-phase optical receivers, and describe a click-dependent switch. [Müller et al., Fig. 3](https://arxiv.org/pdf/1204.0888#page=6), [published](https://doi.org/10.1088/1367-2630/14/8/083009), combine a quadrature readout with a displacement receiver for four phases. [DiMario et al., Fig. 2](https://arxiv.org/pdf/1803.07209#page=3), [published](https://doi.org/10.1364/JOSAB.35.000568), optimize displacement and splitting for four inputs. The architecture and the idea of imperfect cancellation are prior work.
* [Adaptive generalized measurements](https://doi.org/10.1103/PRXQuantum.2.020305), published, consider four-state unambiguous discrimination. [Lo and Bloch, Theorem IV.1](https://arxiv.org/pdf/2501.16218#page=5), [published conference paper](https://doi.org/10.1109/ISIT63088.2025.11195351), treats error exponents with explicit control budgets. [Katz et al., §I](https://arxiv.org/pdf/2311.02366#page=3), [published](https://doi.org/10.1109/TIT.2023.3333414), shows the binary Bhattacharyya criterion has many optimal strategies. Our comparison involves three pairwise affinities at finite signal power.
* [82Q](firsthit.md) gives the exact-only lower bound with equal initial weights. Extend it to arbitrary conditional weights. Look for a square-root gain in the choice of the next test against linear cost in spent signal, and identify the phase and displacement maximizing its leading coefficient for a **fixed binary first readout**.

Reviewed generalized Kennedy receivers, hybrid and Bayesian control, sequential detection, prior optimization, adaptive state elimination, multiple hypothesis testing and energy constraints. Some experimental papers were available as abstracts or excerpts. No claim of priority from the failure to find this exact comparison.

## Registered checks

Fix the candidate $A=1/\sqrt2$, $\phi=\pi/6$, under ideal displacement. Check other first settings including no reference, no information retained, exact cancellation, and using a click but refusing to change the next test. Record the first displacement energy relative to the tested signal portion. If useful, quantify the approximation by mixing with a finite coherent reference. Comparisons use fixed signal energy and account separately for the auxiliary energy and switching resources.

Calculate the full probabilities from a tree without the closed form, compare the conditional identity through eight later stages to $10^{-9}$, and verify long tails by aggregating histories with the same first signal click. Check the small-$x$ coefficient at several signal energies. Retain a blind search for the best first-stage orientation and size of displacement in the leading term. Hold out total means 0.05, 0.25, 1, 2 and 4. Explore first amounts along a log grid, report actual choices, and give a finite witness against the infinite exact-only limit if one exists. No inference from a numerical zero in a rare event.

Use the prespecified calibration case $\mu=1,x=0.01,A=1/\sqrt2,\phi=\pi/6$ with four subsequent equal slices. For known input 0 use the event that the first probe clicks and the first subsequent test also clicks. Compare the responsive strategy to one that always follows the no-click branch. Predict rates before sampling. Allow absolute systematic bias 0.002 per rate, use a midpoint test with one-sided 1% size and miss probability. Include all launches, not just those with a probe click. This is one test of the controller, independent of any search over later pulse divisions.

## Search log

~~~text
"non-nulling" "3PSK" optimized displacement receiver adaptive strategy coherent states ternary click not zero Bayesian
optimized displacement receiver sequential nulling vs exact nulling first displacement ternary coherent states adaptive minimum error Kennedy Izumi 3PSK
"adaptive" "optimized displacement" "3PSK" hypothesis testing hybrid receiver ternary phases single quadrature Poisson optical
adaptive receiver optical coherent ternary weak probe homodyne first and displacement receiver phase discrimination Hellinger fidelity Kennedy
classical Bhattacharyya coefficient optimal coherent phase-shift discrimination optimal receiver hybrid photon homodyne phase PSK optical
site:arxiv.org QPSK first homodyne measurement optimized displacement hybrid receiver ternary split coherent-state
site:arxiv.org three signal adaptive photon counting "optimized displacements" PSK quantum state discrimination feedback 2026
site:arxiv.org "phase elimination" "optimized" weak displacement ternary coherent signals hypothesis Kennedy photon
site:arxiv.org feedback receiver optimal group-symmetric states discrimination hybrid homodyne displacement photon-detection 3 PSK
site:arxiv.org Izumi "3PSK" displacement optimization staged feedback non-null displacements binary quantum receivers
site:arxiv.org "adaptive" "optimized displacements" "feedback" coherent states PSK receiver minimum error Bayesian 2026 squeezing Becerra
site:arxiv.org "PSK" "weak" optical receiver nonzero displacement without perfect nulling ternary quantum communication enhanced PSK Becerra
"real-time" "optimized" displaced photon counting non-nulling PSK 3 PSK "optimized" displacement decision trees
site:arxiv.org hypothesis testing multi coherent displacement heterodyne first adaptive feedforward optimal ternary PSK nonzero displacement generalized Kennedy
"QPSK" adaptive "nulling" "optimal" displacement waveform nulling mismatch likelihood receiver minimum error regime M-ary Bayesian photon counter
site:arxiv.org Dolinar receiver combined nulling strategy PSK optimized imperfect displacement amplitude energy constraint 2026
site:arxiv.org hybrid receiver ternary coherent state discrimination homodyne and photon counters weak field homodyne state discrimination 3PSK 2025
site:arxiv.org optical state discrimination multiple coherent states reinforcement learning feedback null Kennedy optimized displacement likelihood tree information
site:arxiv.org "sequential" M-PSK "optimized displacements" open closed receiver nulling Bayesian ternary coherent hypothesis testing Lo Bloch
site:arxiv.org quantum communications dynamic programming optimize detection phases Bayesian "Kennedy" receiver PSK optical feedback Becerra
"3PSK" "displacement" "feedforward" receiver optimized displacement Izumi numerical nonuniform Dolinar click conditioning
site:arxiv.org generalized Kennedy receiver near optimal discrimination multiple coherent states adaptive displacement homodyne Bayes 2026 exact elimination M PSK
"Adaptive Displacement" "PSK" photon-counting binary information Bayesian adaptive receiver real time multiary
"optimized" "feedback" quantum receiver optical hypothesis test weak first measurement minimum error multiple PSK states reference assistance adaptive three signals
"adaptive" "Bhattacharyya parameter" quantum three hypotheses binary posterior Katz ternary optical receiver Bayesian discrimination
"measurement" "multiple coherent states" "nulling" control receiver cost displacement detection adaptive quantum hypothesis testing
"coherent" optimal displacement Bayesian nulling heterodyne three PSK discrimination history tree Hellinger cost
"active hypothesis testing" Poisson cost adaptive M-ary phase shift keying optical receiver displacement waveform 2026 IEEE
"sequential waveform nulling receiver" optimized prior stage holevo extension unequal displacement
site:arxiv.org "homodyne" "photon" ternary phase alphabet hybrid optical Becerra phase estimation discrimination adaptive displacement
~~~

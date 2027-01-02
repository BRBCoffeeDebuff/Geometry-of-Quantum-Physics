# 82N · Can one meter preserve all pair overlaps of three coherent pulses?

1 January 2027 UTC · [Source ec4a635f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ec4a635f8297f4054f4fb80c21ababee1f3aa9f3) · [Plan](../RESEARCH_PLAN.md)

## Claim and overlap with prior work

Take the pure coherent states of one oscillator with amplitudes $\sqrt\mu\,e^{2\pi i k/3}$, $k=0,1,2$. Ask for the exact range admitting a fixed positive quadratic readout that attains the individual pair overlap bounds on all three pairs, and an explicit positive gap when impossible. Check the full phase circle separately. This uses the complete oscillator rather than treating two components in [82M](trinecost.md) as a faithful truncation.

* [Xu, Theorem 3 and Eq. (69)](https://arxiv.org/pdf/2110.10891#page=14), [published](https://doi.org/10.1088/1751-8121/ac552a), gives the phase alignment criterion for equality of the convex roof and the absolute off-diagonal sum. It applies via the [normalized Gram matrix argument](trinecost.md). Access was limited to indexed pages including Eq. (69) and the abstract when the direct PDF failed. Treat the alignment criterion as prior work.
* [Johnston, Russo and Sikora, Theorems 3.2 and 5.1](https://arxiv.org/pdf/2311.17047#page=13), [published](https://doi.org/10.22331/q-2025-02-04-1622), characterize perfect state exclusion by decomposing the Gram matrix into positive terms missing a coordinate. They give a necessary and sufficient spectral test for circulant Gram matrices. See also [generalizations to classification](https://arxiv.org/abs/2609.17411), preprint. For three equal mutual overlap magnitudes, exclusion is possible up to one half. A nontrivial phase around the triangle can force precisely such an exclusion structure if a meter preserves all pair fidelities. The exclusion criterion alone does not give a quantitative lower bound on lost pair distinguishability.
* [Measured average pairwise fidelity, Definition 5.40](https://arxiv.org/pdf/2404.16101#page=32), [published](https://doi.org/10.1088/1751-8121/adc645), is the objective. [Global saturation for one bosonic mode, p. 10](https://arxiv.org/pdf/1701.09144#page=10), [published](https://doi.org/10.1103/PhysRevA.95.042125), addresses local Fisher information over a whole orbit under projective measurements. Here test finite overlaps for arbitrary positive quadratic measurements on three states, then a whole orbit.

Screened multivariate fidelity, convex roofs, cyclic state elimination, phase-shift keyed coherent light, discriminating three symmetric states and global phase estimation. The exact exclusion threshold and phase alignment criterion are established ingredients. Look for the remaining gap bound and physical consequences. No claim of priority.

## Registered checks

Use the phase of the product of the three inner products. For one rank-one output try to bound the excess of its sum of absolute cross products over its projection on the target phases by the least of those products times a three-cycle phase penalty. Check if the penalty is nonzero for every noncoincident weak triple and if strong equilateral triples can always attain equality with just three ports. Try nearby phases on the same circle. Check indistinguishable states, phase-free triples and the error of truncating photon number.

Compare the infinite-dimensional formula to independently truncated number vectors and displacement matrices. Construct the meter in their span. Independently search with random isometries and a finite linear program using complete cyclic sets of rows in the three Fourier coordinates. Hold out the critical mean and a mean giving overlap 0.4. Require Gram and normalization residuals below $10^{-8}$ away from numerically singular near-coincident inputs. A search that misses a sharp lower bound cannot by itself disprove the bound.

For the three-port construction at overlap 0.4 compare its ideal exclusion rate with a phase-blind photon-number readout using a uniform prior on three labels. Count every invalid or lost report as a failed trial. Predeclare the event of **incorrectly excluding the true label** or an invalid report, with midpoint rule between ideal rate zero and 1/3, possible absolute bias 0.01, 1% size and 99% power. Bound missed events and independently check the phase reference. This one decision is a comparison of implementations.

## Search log

~~~text
"convex roof" l1 norm coherence qutrit necessary sufficient equality Xu qutrit phase "coherence concurrence" theorem
"l1 norm of coherence" equality "convex roof" "Xu" arxiv qutrit rank three phase
"convex roof of l1" norm qutrit 3-dimensional states necessary sufficient conditions equality 2026 arxiv comparison matrix
"coherence concurrence" "convex roof" l1 norm coherence "equality" qutrit full rank l1
"coherence concurrence" "comparison matrix" l1 coherence qutrit circulant three states
three coherent states equilateral "classical fidelity" Bhattacharyya phase equality simultaneous measurement Gram coherent state exclusion trine
"antidistinguishability" three pure states Bargmann phase conditions sufficient POVM phase covariance coherent states exclusion
"two-coherence" comparison matrix absolute off diagonal coherence number factor width three circulant
three symmetric coherent states state exclusion conclusive elimination pair overlap sufficient measurement fidelity circle coherent trine unambiguous
"coherence concurrence" explicit "qutrit" circulant convex roof examples mixed phase condition l1-norm
site:arxiv.org "norm of coherence is not equal to its convex roof" Xu
site:arxiv.org "coherence" "convex roof" equality l1 norm incoherent operations Xu phases inequality 2022
site:arxiv.org "antidistinguishability" three states Gram matrix Johnston spectral characterization circulant symmetric pure states overlap half
site:arxiv.org "three coherent states" "exclusion" unambiguous state elimination coherent phase measurement perfect exclusion
site:arxiv.org 3 pure states antidistinguishability exclusion overlap 1/2 phase product compatibility Caves Fuchs Schack
site:arxiv.org circulant Gram "antidistinguishability" symmetric phase shift coherent states 2026 exclusion
site:arxiv.org "coherence concurrence" minimum decomposition l1 norm coherence qutrit Xu phase
"l1 norm of coherence is not equal" conditions equality qutrit Xu paper arxiv 2021
site:arxiv.org coherence concurrence "comparison matrix" multilevel k-coherence necessary sufficient
site:arxiv.org "coherence concurrence" "circulant" exact convex roof qutrit lower bound
site:arxiv.org/pdf/2110.10891 "Theorem" "if and only if" l1 phase not equal Xu
site:arxiv.org/pdf/2110.10891 "qutrit" "condition" phase Theorem 1
site:arxiv.org/pdf/2110.10891 "3" diagonal phases "Theorem" quantifier coherence norm Xu
"three coherent states" "antidistinguishability" optical amplitude exclusion Gram matrix threshold exact half state elimination phase shift keying
"unambiguous state exclusion" "coherent states" three phase trine noiseless symmetric PSK threshold arxiv 2026
site:arxiv.org "state exclusion" "coherent states" phase trine optimum unambiguous elimination circular coherent states half
site:arxiv.org "antidistinguishability" 2026 three overlap Gram states necessary sufficient theorem conditions overlap
"average pairwise fidelity" "convex roof" minimum pure measured Hellinger triangle phase gap bound
single fixed measurement preserves coherent states fidelity entire phase circle phase estimation optimal quantum Fisher information globally real states antiunitary
site:arxiv.org global optimal measurements phase estimation Fisher information path independent phase coherent states photon distribution antiunitary real model
site:arxiv.org global Fisher information saturation pure states one parameter antiunitary symmetry quasi classical phase measurement pure states infinite dimensions
"global" "phase estimation" pure states coherent state fixed measurement saturation Braunstein Fisher information symmetry Toscano
three state complex phase "average fidelity" measurement root lower bound Bargmann invariant triangle inequality phase closure
"coherence concurrence" lower bound "phase" qutrit improvement l1 norm exact equality diagonal dominance Xu phase compatibility coherence number
site:arxiv.org equality convex roof "l1 norm" coherence qutrit 2025 2026 Xu additivity necessary sufficient phase
site:arxiv.org classical measurement fidelity phase shift optimal three phase coded coherent states exclusion unambiguous threshold
~~~

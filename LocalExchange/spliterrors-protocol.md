# 88U · Can a finite number of imperfect three-path comparisons certify the rate at a selected gain?

2 January 2027 UTC · [Source b15a2870](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b15a287076ce67c8852072c1ef4d8090c8e09578) · [Plan](../RESEARCH_PLAN.md)

## Question

Use [88T's phase pairs](threerays.md). For one frame assume three unknown tagged joint responses $f_i(t)$ on a grid including 0 and 1. Set empty-input responses to zero and allow individual full-gain masses to vary with known sum one. The sum on each tested split is close to the sum on each other tested split. Bound the deviation of one tagged response from its predicted joint probability, including the dependence on the target denominator. Seek optimal constants for exact endpoints, finite bounds under imperfect matching and the cost of measuring the combinations. Compare with direct conventional estimates. No interpolation from samples without an explicit extra premise.

## Prior screen

* [Wright and Weigert, Theorem 1](https://arxiv.org/pdf/1905.12751#page=3), [Foundations of Physics](https://doi.org/10.1007/s10701-019-00275-x), give exact linearity of bounded additive functions on an interval. [Skof, Abstract and Applied Analysis (2013), Theorem 1 and §2.3](https://pdfs.semanticscholar.org/fc9c/f0e974d0458861a0af094546f81b6c71a49f.pdf#page=5), [DOI](https://doi.org/10.1155/2013/380743), gives local stability of Cauchy equations, including discussion of Pexiderized versions with distinct functions. We seek probabilities at known rational arguments with boundary normalization and error measured by the range of the total, including a finite witness. No novelty claimed for linear stability or additivity.
* The repository's [43Z](../OpticalStates/seventyrate.md) treats a 70/30 value via simultaneous rotations, [56A](../OpticalStates/oneanglelaw.md) uses average errors over all orthogonal pairs and [26V](../Fields/axes-proof.md) uses a separate finite tag-weight check. The current inputs are three distinct functions of one squared projection. See the [88T search](threerays-protocol.md) for probability and optical comparisons.
* Checked bounded-domain stability, approximate additivity, geometry of frames and later work. Limited full-text access. No exhaustive claim.

## Checks

Run independent linear optimizations for grids including denominators 2, 3, 5, 10, 12 and an unseen larger one. Seek rational primal and dual certificates. Compare to $10^{-9}$ for well-scaled cases. Hold out 7/10, examine swapped labels, endpoint errors, a missing comparison and untested inputs. Test uncertainty amplification while keeping finite-sample error separate from numerical optimization.

## Search log

~~~text
Hyers Ulam stability additive Cauchy function restricted interval [0,1] sharp constants approximate additivity on a simplex Pexider equation domain bounded
sharp stability "Pexider equation" restricted bounded domain triangle approximate functional equation optimal constants interval additive Kominek Skof
site:arxiv.org stability approximate Gleason theorem explicit bounds finite frames Born rule probability approximate additivity robust qutrit
site:arxiv.org "stability" "frame functions" Gleason theorem robustness Born rule finite sample test approximate functional equations
site:arxiv.org self testing prepare and measure affine response approximate additivity functional equation triangle restricted intervals stability bounded Hyers Pexider
"approximate additivity" "interval" bounded domains Hyers Ulam sharp stability constant local additive functions linear in unit interval
site:arxiv.org Born rule "robust" no signalling approximate steering non contextual response unknown probabilities Gleason stability 2026
site:arxiv.org stability condition probabilities entropy equation mixing unit simplex linear function approximation optimal constants measurement probability Pexider
"stability of the Cauchy" "bounded interval" Skof local additivity  bounded domain sharp constant Tabor
"restricted" "bounded domain" "Cauchy" Hyers Ulam local stability on a bounded interval approximate additive skof additive functional euclidean triangular domain linear bound
"interval" "local stability" Pexiderized Cauchy equation bounded domains Jacek Tabor Skof optimal approximate additive mapping
site:arxiv.org restricted additivity additive on bounded interval Hyers stability convex combination approximate affine affine function unit simplex Cholewa Kominek
"stability" "Cauchy equation" finite interval approximate additivity local interval "Skof" Hyers-Ulam simple proof bounded domain integral Czerwik
"approximately additive" "interval" "bounded" additive function restricted domain discrete cyclic averaging functional equation unit interval
"About the Local Stability of the Four Cauchy Equations" Pexiderized additive equations Theorem Skof PDF
"About the Local Stability" "Pexiderized" bounded interval theorem 3.1 stability estimate DOI number additive Skof restricted domain
~~~

# 47M · How accurate must a thermal calibration be?

30 December 2026 UTC · [Source fde7937](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fde7937d1386ef87416df171faec4b833fbb5c82) · [Plan](../RESEARCH_PLAN.md)

## Neighbors and remaining question

Keep [47L](openfield-proof.md) at fixed $k$ and calibrated displacement, allowing each receiver's state an operational trace distance $\epsilon_N$ from its thermal state. Ask for the maximum possible visibility, including adversarial shared preparation errors. Use distance equal to the largest absolute change in a test probability. No energy cap on the unknown error component. Compare constant accuracy, accuracy improving as powers of $N$, and precision on the scale of the predicted fringe. Seek a simpler finite guarantee from one bounded position measurement.

* [Quantum optimal transport, p. 10, proof of continuity](https://arxiv.org/pdf/2105.06922#page=10), [published](https://doi.org/10.1007/s11040-023-09456-7), concerns a finite-dimensional coupling problem with a different cost. [Limits to catalysis, Theorem IV.4](https://arxiv.org/pdf/1405.3039#page=17), [New J. Phys.](https://doi.org/10.1088/1367-2630/17/8/085004), shows the importance of energy constraints in approximate thermal operations.
* [Building trust for continuous variable quantum states, Theorems 1–4](https://arxiv.org/abs/1905.12700), [TQC](https://doi.org/10.4230/LIPIcs.TQC.2020.3), and [optical parametric amplification, p. 7](https://arxiv.org/pdf/2607.17023#page=7), preprint checked, concern energy tests, cutoffs and certification. See [47I](thinfringe-protocol.md) for characteristic functions and the [47J precision warning](boxfringe-check.md) for the simple common contamination lower example.
* No equivalence identified in the checked results with dimension growing through the number of sites, a depth restriction, and a fixed translation. Some sources accessible only through excerpts. No priority claim.

## Frozen tests

Check an upper bound against a common rare, very broad preparation. Contrast with independently contaminated receivers. Test if a single bounded quadrature window suffices at fixed precision, including unknown mass beyond a detector range. Verify a geometric shift inequality by independent finite optimizations or sampled distributions at tolerance $10^{-6}$. At displacement power two, thermal relative variance two, local distance at most .001, and $N=256,k=1$, compare the bounded-window prediction with $V=e^{-2}$ from the collective design of 47G. Give a preassigned dark-port rule with .002 absolute bias allowance, .01 errors and calibration separate. Distinguish the cost of certifying a bounded window from that of establishing full trace distance.

## Queries

~~~text
1 continuity quantum optimal transport marginal perturbation fidelity coupling stability estimates infinite dimensional energy constraint trace norm quantum Wasserstein marginal changes
2 site:arxiv.org quantum coupling stability marginal rounding approximate density operators product separable channel trace norm continuities quantum transport plans
3 site:arxiv.org approximate thermal state trace distance high energy tails thermometers catalytic thermal embezzling error scaling displacement oscillator Gibbs marginals
4 site:arxiv.org robust thermal state certification photon number energy test infinite-dimensional quantum state closeness covariance homodyne test bosonic oscillator thermal
5 site:arxiv.org robust quantum marginal estimation continuous variables tail constraints Chernoff bounds energy limited channel phase space rare events characteristic function certification
6 site:arxiv.org optimal transport quantum marginal problem continuity coupling sets dimension infinite Skorokhod Strassen theorem 2026
7 site:arxiv.org thermal embezzling Ng Mancinska Cirstoiu limits catalysis energy constraint thermal states distance trace
8 site:arxiv.org quantum earth mover coupling Lipschitz modulus continuity of quantum optimal transport Wolansky Cole trace distance marginal stability
9 site:arxiv.org robust unbounded dimension quantum test energy cutoff bosonic de Finetti theorem orthogonal symmetry energy test QKD Leverrier thermal states
10 site:arxiv.org arbitrary continuous variable quantum state certification polynomial photon cutoff tails heterodyne Chabaud energy bounded examples
11 site:arxiv.org quantum marginal infinite-dimensional continuity extension state marginal Shirokov trace norm coupling semicontinuity
~~~

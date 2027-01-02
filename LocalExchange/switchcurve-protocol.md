# 67K · Which switch bias maximizes the difference, and when can no choice work?

31 December 2026 UTC · [Source 6027b131](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6027b1313bc1f8ba89401c6c82cad7ea823e5979) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Optimize the choice probability $p$ for the exact score and mean wave bound of [67J](paidchoice.md), including its availability of claimed payments and a source mean at most one. Direct reports are independent and fair when sole, and mixed bright flags have a fixed rate. Allow different rates for those two arrangements. Quantify the effect of storage, including whether the larger-store failure in 67J can be avoided. The metric is the difference of means against this particular optical bound. Optimizing probability of discovery or constructing the best possible classical controller is a different problem.

* [Pereira Alves, Gigena and Kaniewski, Eq. (18) and following text](https://arxiv.org/pdf/2302.08494#page=8), [PRA](https://doi.org/10.1103/PhysRevA.108.042608), optimize biased random access codes by eigenvalue methods. The [67J screen](paidchoice-protocol.md) covers the weighted two-projection bound. Treat the support function of a disk, its maximizing direction, and the two-axis uncertainty relation as standard. [Purushothaman, Baranwal and Pan](https://arxiv.org/abs/2612.17136), December 2026 preprint, abstract and Eq. (8), address preparation noncontextuality. Such an assumption is unnecessary for the present energy budget. See also [54D](../OpticalStates/paritymark-protocol.md).
* [30Q](../Absorption/balance-proof.md) and [67H](equalfeed.md) supply the long-run storage cost. The narrow question is which observed **paid** rates can be separated with this control and how the finite allowance changes that answer. Checked related coding problems, bias, duality curves and recent experiments via public texts and indexes. No priority claim.

## Test fixed before optimizing

Use 67J's primary source (.001, .998, .001), efficiencies .99, contrast .996 and false flags .00001. Compare stores $K=0,.5,1,1.5,2$ with held-out $.75,1.25$ and $4$. Analyze the infinite sequence and finite blocks at $K=1$, including 192 gates, 2,048 gates and a short case. Test an ideal source, lower absorption .95 and an incoherent source. Check the envelope against unconstrained scalar optimization on the full interval with endpoints and a grid, target $10^{-8}$ in the value. Check a finite expectation independently by a Markov recursion. Retain regions where this bound supplies no separation.

Primary retest with one-unit stores, 2,048 gates and $p$ chosen analytically to maximize the asymptotic gap from the specified independent calibration. No fitting to trial outcomes. Use 200,000 independent blocks, seed 67011. Reject above the wave bound plus .0046, with total adverse bias at most .0009. Derive the sample risk and retain underpowered comparisons. Simulate the same random experiment using sufficient statistics where possible and check against explicit short sequences. Keep all missing and double outcomes in the law.

## Search log

~~~text
site:arxiv.org fine grained uncertainty two Pauli biased weights probability optimal complementarity ellipse quantum mechanics weighted sum guessing probability boundary qubit x z
site:arxiv.org classical bias term two incompatible projective measurements optimal probability weights qubit biased random access code
site:arxiv.org biased random access codes weighted quantum 2 to 1 optimal qubit guessing probability analytical formula
site:arxiv.org wave particle duality visibility predictability ellipse nonideal efficiencies tradeoff classical complementarity upper bound 2026
site:arxiv.org optimal quantum witness visibility beam splitter unbalanced late choice efficiency threshold finite energy classical optical pulse two projection bound memory uncertainty
~~~

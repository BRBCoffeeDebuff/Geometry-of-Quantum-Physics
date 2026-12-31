# 33P · A direct comparison at two actual settings

28 December 2026 UTC · [Source 84cd312](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/84cd3126fbe05c1ff50cb09ed0bf8868610cf2d0)

**Question.** Given the vacuum and a single positive displaced pulse of 33N, can the joint table of the early and late readings rule out a common causal quantum measurement for the simultaneous Gaussian values of 33O? Try adding a third, virtual coherent state obtained by keeping just the early action coordinate. Only its early marginal is prescribed. Check whether the complex phase between the three preparations adds anything to their distances. Do not assume the field simply stops at the first deadline.

## Established methods

* Chefles, Jozsa and Winter, [Theorem 3, Eq. (7)](https://arxiv.org/pdf/quant-ph/0307227), give the positive Gram decomposition for probabilistic pure-state transformations. Taking identical target states gives the criterion for probabilities of a common measurement on pure states. [Wang et al., npj Quantum Inf.](https://doi.org/10.1038/s41534-019-0133-3), [p. 3 after Eq. (1)](https://arxiv.org/pdf/1803.04796), apply Gram constraints to prepare-and-measure networks. [Receiver-device-independent QKD, §IV D](https://arxiv.org/pdf/2111.04351) addresses the choice of Gram matrix. Known input overlaps are a substantial assumption.
* [Namiki, Prop. Eq. (16)](https://arxiv.org/pdf/1704.05299) gives a Gaussian-prior error tradeoff for canonical variables. [Lu and Wang Eqs. (5)–(6)](https://arxiv.org/pdf/2008.08888) concern local derivatives. [33O](bins-proof.md) bounds them by interpolation. This time constrain the finite laws directly using the chronological equality. [Quantum guessing games, §4](https://arxiv.org/pdf/2107.11873) give related decision problems.
* [Waudby-Smith and Ramdas, Theorem 2 and betting methods](https://arxiv.org/pdf/2010.09686) describe confidence sequences and variance sensitivity. Start with a fixed-sample range bound and a nonnegative product of one-step factors with a mean constraint. Use the assumed classical probabilities to calculate prospective power only. Indexed and full-text searches are incomplete. No priority claim.

## Frozen tests

Use the unit input, real phase convention, one-copy restriction and **two** readings of 33N. Actual preparations are vacuum and $\theta=.5$ of that pulse. Use 25 levels per reading with step .25, clamped at 3 as in 33O. Hold out the 13-level and sign variants and smaller $\theta=.25$. The classical model uses the finite weights of 33N, the full predicted two-dimensional normal distribution including its covariance, and all extreme cells. Compare marginals to 33O. No observed frequencies are used for design.

Use positive $3\times3$ test matrices with constant off-diagonal entries and early-only weight for the virtual state. Seek a simple member before optimizing. Require positivity cell by cell within $10^{-9}$ and agreement of independent Gaussian integrals and scores to $10^{-6}$. Check a measurement on an explicit joint dilation or random positive operators, an independent-channel or zero-imaginary-phase control, erased records and a deliberate two-copy failure. A negative test expectation under an admissible single-copy model breaks the proposed inequality. Failure to separate the two models with one score does not certify compatibility.

For a separation, report score ranges, calibration slack, total variation and source error sensitivity, and a fixed random-setting or paired design with at most .01 one-sided risk per model. Reserve 10% of the predicted separation on each side for systematic error and give the absolute budget the assumption needs. Compare to the previous sufficient costs 281,564,133 (bounded bins) and 630,356 (linear Gaussian). Evaluate uncertainty in power separately from quantum validity. No optional stopping unless explicitly justified. Stop pursuing detector statistics if this adds no practical or geometric explanation.

## Search ledger

~~~text
n7281  quantum prepare measure pure state Gram matrix semidefinite measurement positive decompositions outcome distributions nonorthogonal states interference compatibility SDP dual witness
n7282  fixed ensemble Gram matrix outcome probabilities common measurement finite preparations coherent states geometric phase Bargmann invariant local measurement witness discrimination prepare and measure
n7283  quantum Fisher information tradeoff finite parameter information regret Hellinger fidelity Bhattacharyya coefficient pure states simultaneous saturated overlap three rays incompatibility quantum measurements Gram bound
n7284  quantum Gaussian modulation coherent states semi-device independent receiver Gram matrices constraints homodyne simultaneous continuous variables measurement incompatibility witness
n7285  joint measurement uncertainty relations coherent quadratures Gaussian ensemble optimum joint homodyne mean square error Namiki finite prior displacement approximate joint measurements Bayesian estimation
n7286  data driven confidence sequence e-values bounded scores test composite convex quantum measurements finite preparation outcomes optimal design KL prediction based ratios
n7287  quantum state discrimination postmeasurement information guessing basis coherent states incompatibility joint POVM finite ensemble dual semidefinite program
n7288  Barnett Cheflès pure state transformation quantum instruments Gram positive probability multi probabilistic state transformations information inputs side information measurement
n7289  minimum-error discrimination with postmeasurement information dual joint measurements incompatibility measurement Gaussian ensemble Bayesian mean square cost Holevo bound optimal measurement
n7290  quantum measurements compatibility 'Gram matrix' 'POVM' probabilistic deterministic correlation pure state finite inputs semi device independent homodyne detection anti-distinguishability
n7291  prediction based ratios quantum Bell experiments finite statistics confidence game optimal expected log growth hypothesis testing convex sets
n7292  "bargmann invariant" measurement statistics triple states Gram matrix lower bound phases outcome distributions interference uncertainty prepare measure
n7293  pure state transformations Gram matrix Theorem multi probabilistic quantum transformations Chefles Jozsa Winter positive semidefinite Eq 12 Gram
n7294  quantum states overlap semi device independent quantum key distribution receiver POVM finite states Gram matrix semidefinite dual certification measurement incompatibility prepare-and-measure
n7295  site:arxiv.org optimal evidence confidence sequence test expectation ratio convex set betting bounded observations Kelly prediction based ratios confidence mean first moment model statistical power Bell Zhang Glancy
n7296  site:arxiv.org semidefinite programs measurement exclusion state discrimination Fuchs Caves compatible imaginary Bargmann invariants lower bound measurement fidelity tradeoff
n7297  site:arxiv.org quantum coherent states finite preparation measurement Gram model homodyne discrimination Cauchy Schwarz simultaneous measurement joint shifted Gaussian overlaps temporal
~~~

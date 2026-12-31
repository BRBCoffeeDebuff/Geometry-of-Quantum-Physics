# 66T · Can identical shared drift restore the exact power ratios for two coherent inputs?

31 December 2026 UTC · [Source 5ba3fa81](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5ba3fa81703e0a7031fae5e7f0a37cb90b6c0948) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior

Relax independence in [66Q](splitodds.md). On each launch draw a common response function for both receivers from a fixed law. Conditional on that draw the two local devices act independently. Each response can be any phase-insensitive quantum binary effect. Allow any dependence across photon numbers within the effect. Require exact 1-port proportions among sole marks on an open set of pairs of positive local means, equivalent to varying brightness and split. Ask which common fluctuations could make this possible. Test necessity of identical effects within the trial separately.

* [Hansen, §3 and Theorems 3.2 and 5.4](https://arxiv.org/pdf/1112.0098#page=8), [Linear Algebra and its Applications](https://doi.org/10.1016/j.laa.2013.01.022), characterizes positive matrices of divided differences by matrix monotonicity and gives Löwner's theorem. [Hansen, Ji and Tomiyama, Lemma 1](https://arxiv.org/pdf/math/0204204#page=2), [published](https://doi.org/10.1112/S0024609303002455), use coefficient matrices and moments. That mathematical structure is established. Seek a direct argument for common optical fluctuations, preferably elementary.
* [56I and its references](../OpticalStates/freeclick-protocol.md) constrain a channel from matched but poorly known receivers. [66P](blankcurve.md) tests common distributions across settings on separate trials. [66Q](splitodds-protocol.md) includes conditional click models. Here averaging products on a single launch matters. Later searches on receiver drift and conditional correlations did not establish priority.

## Check before computing

Derive any resulting moment identities and compare finite-order implications through orders 2, 4, 8 and 16 with a calibrated one-photon response. Try no sensitivity until two photons, a common random always-lit or always-blank state, and a mixture of ordinary independent counters with efficiency either .4 or 1 with equal weight. Check against direct sums through at least 20 photons within $10^{-10}$. Theoretical impossibility over an open set alone gives no power estimate for one split.

Use the ordinary common mixture at means .3 and 1.2 as the single primary prediction. Measure the signed all-launch score $.8 P(A\text{ alone})-.2 P(B\text{ alone})$. Two million launches, seed 66020, absolute cutoff .004, systematic allowance .001. Include the matched constant mean efficiency and a mixture of nonmonotone number responses as controls. Hold out means .75 and .75.

## Search log

~~~text
site:arxiv.org Loewner matrices positive semidefinite divided differences real analytic operator monotone Hankel coefficients entire implies affine theorem
site:arxiv.org Loewner theorem local matrix monotone entire function linear positive Hankel moment sequence divided difference kernel Donoghue Kraus
site:arxiv.org Hankel matrix positive moment problem analytic power series Loewner matrices operator monotone spectrum derivatives theorem
site:arxiv.org correlated random efficiencies matched detectors thermal light beamsplitter postselected single click Malus Born rule threshold fluctuating intensity detector model
site:arxiv.org conditional independence common random parameters detector threshold model quantum light optics conditional single click exact Malus Born rule intensity La Cour
site:arxiv.org detector mixtures threshold detector equality multiphoton power ratio independent Bernoulli exchangeable representation photon probabilities mixture 2026
site:arxiv.org Loewner matrix finite points prescribed interpolation monotone functions boundary Pick interpolation 2025 2026
~~~

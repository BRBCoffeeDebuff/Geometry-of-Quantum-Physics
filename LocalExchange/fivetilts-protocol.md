# 80U · Do four tilts and a repeat constrain a smooth mean response?

1 January 2027 UTC · [Source b2efea29](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b2efea2973e2667cc03f29aa4a93612645c49e75) · [Plan](../RESEARCH_PLAN.md)

## What is new to check?

[80T](midline.md) required the full sign curve. Keep a pure input perpendicular to the first axis $n$, an arbitrary stochastic replacement independent of the last choice given the old arrow and fixed preparation, and a last sign. Require only a scalar bound on the change of the expected signed axial projection across mirror inputs. Seek a sharp finite test using four equally spaced transverse bearings on a small cone about $n$ and a direct repeat. Allow errors on repeats. The hidden post-state distribution need not be a cosine law.

* [Gühne et al., PRA 81 (2010)](https://doi.org/10.1103/PhysRevA.81.022121), [§II, CHSH-like inequalities, §III on disturbance](https://arxiv.org/pdf/0912.4846#page=5), and [Corrected Bell and Noncontextuality Inequalities for Realistic Experiments, Theorems 1–2](https://arxiv.org/pdf/2310.19383#page=7), [journal](https://doi.org/10.1098/rsta.2023.0011), address imperfect compatibility or implementation. [Semi-device-independently characterizing quantum temporal correlations, PRL 132 (2024)](https://doi.org/10.1103/PhysRevLett.132.220201), [abstract](https://arxiv.org/abs/2305.19548), uses additional temporal constraints. We allow invasive measurement and constrain one mean response in a specified representation.
* The [80R screen](wedge-protocol.md) covers sign polytope tests. The [linear versus quadratic response](midline.md) is a familiar reason for examining short-angle correlations. The comparison here uses ordinary Euclidean covering by four bearings and a conditional mean, without a hidden-state distance cap. Checked subsequent work in steering, temporal and contextual inequalities and sensitivity. Exact five-setting comparison not located in this limited review. No priority claimed.

## Decisions before computation

The projector predicts disagreement $(1-\cos\theta)/2$ at tilt $\theta$ and zero for repeats. Count all launches with independently randomized final setting. Seek a bound on the weighted sum of disagreements linear in the outgoing signed height on each hidden state. Pair reflected incoming arrows and integrate. Challenge the need to count repeats with a deliberately wrong-sign component. Seek a matching extremal model in the ideal apparatus. Treat ties and arbitrary unmeasured heights, and allow known angular error in the final axes. Do not use smoothness of individual trajectories when only a mean is assumed.

Use seed 80021. Compare independent direct-vector samples with numerical convex optimization over possible heights and azimuths, then refine those grids separately. At least 500,000 samples per construction, .002 absolute probability tolerance and held-out tilt .18 radian. Primary case is mirror slope one, tilt .29 radian, four tilts equally weighted in two thirds of trials, repeats in one third. Bound final-setting chord errors by .002, additional total probability bias by .0005. Reject at 420 or fewer disagreements in 24,000 independent launches. Include unresolved records conservatively. Explore slope two separately. Retain failed alternative scores.

## Search log

~~~text
site:arxiv.org temporal correlations non-invasive measurements repeated outcomes small angular offsets qubit hidden variables sign response Lipschitz probability linear quadratic no go
site:arxiv.org Kochen-Specker qubit sign hidden temporal inequalities quadratic small angle sequential continuum Lipschitz fine measurement disturbance
site:arxiv.org chained Bell inequalities "small angle" uniform sphere linear quantum quadratic Leggett-Garg inequalities qubit hidden variables sequential probability disturbance
site:arxiv.org modified Leggett Garg "small" angle quantum Zeno effect general realism perturbations clumsiness probability robust stationary transition
site:arxiv.org single qubit "measurement disturbance" finite precision noncontextual model repeatability sign response sequential no-go ontological Lipschitz
site:arxiv.org steering inequalities Werner finite symmetric azimuth ring sign observables local hidden state moment qubit angular probability optimal choices
site:arxiv.org "disturbance" measurement gapped sensitivity continuous Hidden variables Markov kernel stochastic noncontextual continuity temporal Bell inequality angle perturbation 2026
site:arxiv.org qubit "ontic" continuous transformations update response post measurement sensitivity sign test finite no disturbance neural conditional mean
site:arxiv.org Leggett Garg inequalities unsharp bounded backaction Lipschitz angular velocity realism qubit chained inequality detector sensitivity
site:arxiv.org sphere sign hidden variables small angle quadratic Malus law impossible Leggett nonlocality angular bound first derivative zero
site:arxiv.org "small angles" Leggett-Garg experimental short time test superlinear temporal transition probabilities bound disturbance two measurements speed limit realism
site:arxiv.org hidden variable "noncontextual" finite precision continuity assumptions measurement two-point sign sequence probability mismatch linear bound preparation memory
site:arxiv.org "sequential" "qubit" measurement Lipschitz "ontological models" bounded response disturbance angular probability first repeated measurement 2025 2026
site:arxiv.org temporal inequalities four axes tilt repeatability robust cancellation disturbance qubit hidden variable measurement classical sign memory one qubit contextuality response function
site:arxiv.org finite settings cylindrical cone EPR steering inequalities qubit 4 axial tilt bound deterministic steering Werner measurement spin Jones Wiseman
site:arxiv.org Leggett inequality symmetric measurement cone hidden polarization small angle min disagreement slope bound experimentally Branciard
site:arxiv.org qubit repeated measurements "repeatability" disturbance generalized constraints facet compatibility inequality model sequential two projective conditioning disturbance robust
site:arxiv.org "upper bounds" "ontological" models hidden variables qubit "continuous" state-update mechanisms disturbance linear conditional measurements sensitivity small angle classical explanation
~~~

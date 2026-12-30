# 44D · Can unequal steps certify a target without using its readings?

30 December 2026 UTC · [Source ea56613](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ea566130e56a197cb58306a991e1fcc245bfa1db) · [Plan](../RESEARCH_PLAN.md)

## Prior work

Retain only the measured angular triangles and perfect opposite calibration of [44B](localangle-proof.md). Replace the equal semicircle partition in [44C](arcmean-proof.md) by two parts separated at a target angle, each split into two equal input steps. Our focal case has $\cos\theta=2/5$. Bound the response at the target using just the two half-angle pairs on either side. Check if one randomized statistic can test the entire law.

* [Galvão and Brod, Eqs. (2)–(3)](https://arxiv.org/pdf/1902.11039#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.101.062110), give sharp overlap bounds for triples of pure states. In particular the equal-arm lower bound is already there. Compare the project's [23C](../StateGeometry/time.md). Here the variables are conditional binary frequencies with only a metric compatibility rule. Evidence for this compatibility is a separate question.
* The four-link score has the form of an asymmetric CHSH expression. See [Woodhead, Acín and Pironio, Appendix and Eq. (121)](https://arxiv.org/pdf/2007.16146), [Quantum](https://doi.org/10.22331/q-2021-04-26-443), [Wang, Wu and Scarani, Theorem 1](https://doi.org/10.1088/1367-2630/18/2/025021), and [Quantum Correlations in the Minimal Scenario, Proposition 8](https://arxiv.org/pdf/2111.06270#page=15), [published](https://doi.org/10.22331/q-2023-03-16-947). Their quantum or bipartite models differ from one laboratory. The angular and disk bounds in that setting are prior work. The remaining comparison asks how to turn separately measured branches into a held-out rate interval, a mean deviation bound and a sphere-wide randomized binary statistic. No claim of priority. Searches of manuscripts and subsequent citations are incomplete.
* Compare the small-arc estimate of [44C](arcmean-check.md) and the [three-shape construction](seventyrate-proof.md), where the target occurred explicitly in the sums. Count both the cost and the strength of the physical assumptions.

## Frozen checks

1. Use the half angles $\theta/2$ and $(\pi-\theta)/2$ in a semicircle. Try an inequality directly on probabilities and the supporting linear score, with no global vector model. Derive exact, stable and imperfect endpoint versions. Keep fixed-pair and rotationally averaged targets distinct. Check a distribution of targets uniform over independent endpoints. Include an alternative that only changes unqueried pairs. Ask which premises still reference the target.
2. Compare direct vector geometry, constrained optimization in abstract angles and random rotations. Hold out the cosine $2/5$ for prediction and use $1/5,-3/5$ as transfer cases. Include anisotropy, a three-setting impostor from 43Y, the [local bump](seventyrate-proof.md) and the [narrow tent](arcmean-proof.md). Vary trial count separately. Require $10^{-8}$ on resolved deterministic cases.
3. Predeclare one comparison for the target of 70% against the 80% artificial law. Keep the target decision and budgets from [43Z](seventyrate-check.md), including .002 calibration error probability, .008 probability inference error, .002 instrument error, ideal opposite calibration, and independent target controls. Estimate costs from separated arm counts. Treat the sphere statistic and all variants as diagnostics. Test how much of any gain is conditional on an unverified geometric premise.

## Queries

~~~text
1 site:arxiv.org weighted chained Bell inequalities arbitrary angles self-testing singlet quantum bounds XOR weights tangent cycles analytical bounds asymmetric
2 site:arxiv.org weighted chained Bell Tsirelson inequalities correlation elliptope arccos sine weights cycle graph exposed points
3 site:arxiv.org self-testing singlet all planar qubit observables inverse sine weighting XOR games arcsin extremal correlation angles cycle criterion
4 site:arxiv.org geodesic rigidity metric sphere opposite triangle distances unequal steps sine weights antipodal star calibration Bell self-testing
5 weighted cycle Bell inequality sine lengths maximal quantum violation weights cotangent arbitrary angles projection binary calibration sphere
6 site:arxiv.org Wigner theorem finite angles approximate spin state sphere correlations device independent certified trine tilted chain Bell 2026
7 site:arxiv.org weighted Braunstein Caves chained Bell inequalities arbitrary weights XOR games cycle quantum maximum 2025 analytic bounds
8 site:arxiv.org "chained Bell" "weights" generalized chained inequalities weighted angle inverse sin self testing state optimality
9 site:arxiv.org robust self-testing using XOR games dual weighted frustration cycle spherical angle Bell functionals cotangent graph SDP 2025
10 site:arxiv.org exposed extremal quantum correlations cycle graph cotangent sine arccos Laurent 2025 correlation matrix
11 site:arxiv.org overlap inequalities three states squared overlaps quantum transition probability Galvao Brod cosine bound angle Jozsa coherence
12 site:arxiv.org Bell inequalities macroscopic locality metric correlation TLM Landau 3 settings triangle overlap CHSH 2 equal sides 2x^2-1 correlation bounds
13 site:arxiv.org perspective Gram matrices transition probabilities pure qubits 3 set squared anti inequalities measurement polarizers two half angles Jensen Wootters
14 site:arxiv.org positive definite correlations angle two step stationary spherical field Chebyshev 2r^2-1 extremal variograms inequality correlation function
15 site:arxiv.org chained Bell inequalities 4 settings saturation weighted angles self testing singlet robustness two probabilities cos
16 site:arxiv.org asymmetric CHSH inequality alpha sqrt bound Acin Massar Pironio correlators α E11+E12 symmetry inverse root
17 site:arxiv.org symmetric correlator region disk E00 E01 E10 E11 Uffink inequality Tsirelson Landau Masanes weighted CHSH self test angle disk 2025
18 site:arxiv.org cosine correlation heterogeneous chained triangle inequality qubit triple independent overlap Galvao 2025 2026 generalization
~~~

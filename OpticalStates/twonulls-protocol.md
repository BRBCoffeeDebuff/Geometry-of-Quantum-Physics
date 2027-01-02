# 57E · How much can one record overlap if we can null either pulse?

31 December 2026 UTC · [Source 8ca9634](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8ca96341508bfff0554351d27e71b586dbd7771f) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Test the geometry of **one setting-independent classical intermediate record** by the responses to two freely chosen later settings. Prepare either of two coherent pulses on a known real mode with separation $h$ in square roots of mean photon number. Displace to cancel one or the other, then read an on/off detector. Bound the largest possible square-root affinity of the two record laws compatible with the four rates. Compare with the modulus of the input overlap. [27P](../WaveHistory/narrow-proof.md) applied this comparison to one output law at a time. Moving it to a common classical surface is an extra premise.

* [Bertschinger & Rauh, ISIT 2014](https://doi.org/10.1109/ISIT.2014.6875280), [full paper §4, Props. 15–16 and Lemma 17](https://arxiv.org/pdf/1401.3146), invoking Blackwell's Theorem 10, give the binary least informative upper bound by convex hull. This already implies the optimum by data processing. Use an elementary two-setting proof and include asymmetric deviations. No general ordering theorem is claimed here.
* [Matsumoto, preprint §3, (9)–(10)](https://arxiv.org/pdf/1006.0302) maximizes classical fidelity over reverse tests. Those must prepare the target quantum states themselves. Here a response need only simulate two binary channels. [Leifer, PRL 112, 160404 (2014)](https://doi.org/10.1103/PhysRevLett.112.160404), [Eqs. (6)–(8)](https://arxiv.org/pdf/1401.7996) compares overlaps from total variation and trace distance. Different metric. [Hirche & Tomamichel, CMP (2024), Definition 2.4](https://arxiv.org/pdf/2306.12343) integrates quantum testing advantages over weights. This is relevant when more settings are available.
* Followed Kennedy's nulling receiver through [Shcherbatenko et al., PRA 101, 032306 (2020)](https://doi.org/10.1103/PhysRevA.101.032306), [Eqs. (1)–(4)](https://arxiv.org/pdf/1911.08932) including dark counts and finite extinction. The individual Poisson probabilities are established. The target here is a **joint constraint on two alternative readouts**. The source is a coherent state and the squared distance is calibrated by pulse energy and mode overlap.
* Searched related, later and citing work by names, formal equivalents and apparatus. Some searches returned unrelated results. Public abstracts and selected open texts only, no exhaustive citation index or priority inference. Queries 8–9 and 13–19 also screen a possible continuous extension.

## Fixed comparison before computing

The coherent quantum prediction and a classical field with an independently imposed Poisson receiver both give $1-(1-d)e^{-\eta(a-b)^2}$ for the click probability. No fit. A noiseless classical amplitude written onto the surface is a control that can violate the overlap budget. Main design $h=1,\eta=.8,d=.002$. Hold out high background, reversed complements, no sensitivity, unit sensitivity and a single setting. Compare the proposed optimum with numerical maximization over couplings of the two potential answers and with draws of the attaining record. Check to $10^{-7}$ in affinity and six binomial standard errors in simulation. Seed 55705.

Use 20,000 launches in each of four independent cells. Include missed pulses in the planned gates. For the single primary comparison use four exact one-sided binomial limits at .001 each, allow .002 absolute per rate for independently bounded systematic shift and take $h\le1.01$ at joint calibration failure probability at most .001. Reject only if even the most overlapping compatible common record falls below the minimum allowed wave overlap. Estimate power by direct repeated binomial trials. All parameter scans are descriptive. A failure would question a restriction on the intermediate classical representation. Quantum mechanics puts no such joint requirement on mutually alternative readouts.

## Queries

~~~text
1 classical underlying distribution Bhattacharyya overlap maximally epistemic squared overlap coherent state distinguishability two measurement choices nulling Kennedy receiver
2 site:arxiv.org quantum foundations ontological model Bhattacharyya coefficient overlap maximally psi-epistemic quantum fidelity classical distributions proof nonorthogonal states two settings
3 site:arxiv.org ontological models two pure states classical overlap quantum fidelity Hellinger distance unambiguous state exclusion distinguishability Leifer Maroney Spekkens
4 site:arxiv.org Blackwell join least informative upper bound binary experiments Lorenz curve concave envelope two channels union information Bertschinger Rauh
5 site:arxiv.org Kennedy receiver coherent nulling on off detector noncontextual inequalities two quantum states unambiguous state discrimination maximum classical overlap experiment
6 site:arxiv.org reverse test quantum binary experiment classical simulation family of quantum measurements fidelity minimal classical distribution Matsumoto reverse estimation pure states
7 site:arxiv.org classical channel simulating measurement statistics of pair pure quantum states binary experiments least upper bound Blackwell classical distributions "testing region" minimal
8 site:arxiv.org Fisher information ontological model classical simulations sharp measurements infinite Fisher information quantum foundations epistemic ontic overlap singular
9 site:arxiv.org finite fisher information hidden variables ontological quantum states differentiable distributions zero probability impossible simulation Hellinger quantum Fisher speed
10 site:arxiv.org "maximally" "Bhattacharyya" psi epistemic ontological classical fidelity quantum overlaps nonorthogonal states Born probability
11 site:arxiv.org Blackwell order least upper bound two binary input channels lattice convex hull Bertschinger Rauh theorem join statistical experiments
12 site:arxiv.org experimental generalized Kennedy receiver displaced coherent states photon counter nulling coherent states optical communication heterodyne dark count
13 site:arxiv.org coherent states Gaussian pure state homodyne photon counting ontological model Fisher hidden variables Gaussian overlap impossible vacuum tests Hellinger Rayleigh intervals
14 hidden variable classical model quantum states covariant probability exp minus squared distance state inclusion random interval independent Rayleigh radii coverage Gaussian membership possibility fuzzy set
15 random interval representation Gaussian membership function Rayleigh random fuzzy set independent endpoints Gaussian contour coverage function random sets
16 site:arxiv.org quantum foundations ontological models square root densities Hellinger distance speed logarithmic divergence Kochen Specker model Fisher information qubit
17 site:arxiv.org ontological model Fisher information divergence classical hidden variables qubit statistical distance smooth manifolds Spekkens quantum Hellinger no go
18 site:arxiv.org reverse tests testing region measured maximal f divergence classical simulation pure states Lorenz curve lower bound quantum pair testing divergences integrated hockey stick
19 site:arxiv.org 'quantum' 'hockey-stick' pure states Hellinger divergence Frenkel integral Hirche Tomamichel quantum f-divergence orthogonal states
20 site:arxiv.org Blackwell join Bertschinger Rauh least informative upper bound union information ROC curve binary decision lattice
21 site:arxiv.org Kennedy Shcherbatenko receiver optical displacement coherent 2024 2025 discrimination dark counts Kennedy probability nulling
22 site:arxiv.org classical overlap 'Bhattacharyya' quantum ontological epistemic nonorthogonal states Leifer Hellinger 2025 2026
~~~

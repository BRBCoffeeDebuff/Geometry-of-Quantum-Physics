# 51M · How often must a late answer be wrong?

30 December 2026 UTC · [Source b465e07](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b465e07b5b8fcd4d4602f43356c06d1c7f95d628) · [Plan](../RESEARCH_PLAN.md)

## Decision fixed before computation

Use the [51L clock](clocklaw-proof.md). Choose a midpoint $x$ uniformly from an interval of length $0<L\le d$, a fair sign and delay $d>0$. Freeze a single classical measurement of the state at $x\pm d/2$ before releasing $x$. Add a large known common time if necessary. Include all runs and charge every missing answer as a fair guess or worse. Give a lower bound in terms of the independently capped $g d$ alone at each $L/d$, even when the pair could be read perfectly with early disclosure. A bound for a single value of $x$ is a different target.

## Prior comparison

* [Tsang, Eqs. 2–4](https://arxiv.org/pdf/1111.3568#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.108.230401), uses shifted binary problems for estimation risk. The state trace-distance bound in Eq. 4 permits a different optimal measurement for each pair and vanishes for orthogonal pairs. [Bell–Ziv–Zakai extension](https://arxiv.org/abs/1409.7877) treats waveforms. [Gopal and Wehner](https://doi.org/10.1103/PhysRevA.82.022326) is direct prior work on the order of the question and readout.
* [Bužek, Derka and Massar, Eq. 5](https://arxiv.org/pdf/quant-ph/9808042#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.82.2207), minimize periodic clock cost for an estimated time. [A recent speed limit, Thm 2](https://arxiv.org/pdf/2608.22658#page=2) (preprint) constrains one observable change quadratically. Neither bound immediately charges a family of overlapping tests against a single classical record.
* [Sason, Prop. 1, Eq. 8](https://arxiv.org/pdf/1403.7164#page=3), [IEEE TIT](https://doi.org/10.1109/TIT.2014.2387065), gives the sharp Bhattacharyya coefficient comparison to variation distance. Use this and the standard relative entropy identity for the geometric mean. Screen limited to indexed results and accessible texts, no priority claim.

## Tests

Compare a constant kernel minorant, weighted Jensen and minimization over all conditional errors subject to a single integrated cost. Independently solve the finite convex relaxation. Check equal two-level clocks with early and late disclosure, the continuous exponential spectrum, $g=0$, $L\downarrow0$, and a long interval. Freeze $L/d=1$, $gd=\pi/2$ as the primary case, $L/d=0.37$, $gd=0.8,2.3$ as independent checks. Target $10^{-8}$ absolute error in the finite optimization and refine quadrature separately. Give an all-trial release and rejection rule. A classical clock handed the release timestamp is a control outside the premise.

## Queries

~~~text
1 quantitative Hegerfeldt time intervals discrimination delayed binary error log lower bound energy quantum clocks positive energy expectation time estimation probability exponential leakage phase binary translated states
2 site:arxiv.org energy constrained quantum clocks probability error interval discrimination timing resolution exponential phase tails confidence Gour Woods prolate energy budget positive Hamiltonian
3 site:arxiv.org quantum speed limits clock distinguishability quantum dot time translations task interval discrimination energy exponential error lower bound clock 2026 autonomous Hegerfeldt
4 site:arxiv.org quantum hypothesis testing entropy binary classical Hellinger bound Bhattacharyya relative entropy variational two measures Chernoff information minimum weighted reverse Kullback Leibler
5 site:arxiv.org quantum clock distinguishability time estimation confidence interval mean energy measurement time translation speed lower bound average error states postmeasurement information logarithmic bound 2026
6 site:arxiv.org Paley Wiener numerical constants uncertainty bound probability error probability visible times finite window semibounded spectral response positive operator decay
7 !"postmeasurement information" time shift quantum clock discrimination phase reference angular energy late choice optimal discrimination
8 site:arxiv.org distinguishing signals after measurement side information binary phase covariant mean photon number quantum time delay estimation Ziv Zakai bounds
9 site:arxiv.org quantum clocks conditional decision after measurement guessing interval continuous clock indistinguishability binary phase bandwidth energy bounds average error
10 site:arxiv.org tight bounds total variation Bhattacharyya fidelity binary testing divergences Sason Jeffreys
11 site:arxiv.org reverse radius relative entropy Chernoff point Bhattacharyya geometric mean Renyi divergences van Erven
~~~

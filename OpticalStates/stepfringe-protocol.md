# 53Y · Can a digital delay test certify a memory cost?

30 December 2026 UTC · [Source ebaa69a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ebaa69aed7849dfab56ce48d7583dec4e769501a) · [Plan](../RESEARCH_PLAN.md)

## Question

[53X](delaypolygon.md) requires a continuous uniform random delay, inaccessible on a strictly digital grid. Give the opponent **any** stochastic one-step matrix $P$, including permutations and nonembeddable rules. At uniform integer $j=0,\ldots,nK-1$ observe a bounded fixed output with conditional mean $\mu P^j b$. Test the single cosine score at $2\pi/K$ radians per step. Seek a finite bound when $K>d$ with $d$ hidden states, keeping $n$ and $K$ explicit. Determine what breaks for $K\le d$. No discard, independent reset, external repetition counter hidden from both model and reader.

## Prior work and scope

* [Mereghetti et al., Eq. (6) and Theorems 7–8](https://arxiv.org/pdf/2001.10749#page=9), [published](https://doi.org/10.1103/PhysRevResearch.2.013089), already use the rotation by $\pi/K$ and acceptance $\cos^2(\pi j/K)$ to recognize multiples in a unary language, including photonic implementation. [Higher-dimensional follow-up, pp. 3–4](https://arxiv.org/pdf/2202.04915#page=3), [published](https://doi.org/10.22331/q-2022-06-30-752). [Gainutdinova and Yakaryilmaz, §2.2 and Theorems 3–5](https://arxiv.org/pdf/1502.01462#page=6), manuscript checked, use eventual limits of accepting probabilities along residue classes and an irrational angle promise problem. These exact or infinite-word comparisons do not by themselves give a finite-duration score at fixed bias.
* [Memory cost of temporal correlations, Fig. 1](https://arxiv.org/pdf/1902.06517#page=3), [published](https://doi.org/10.1088/1367-2630/ab3cb4), and [ticking-clock comparison, p. 3](https://arxiv.org/pdf/2005.04241#page=3), [published](https://doi.org/10.1103/PhysRevResearch.3.033051), address temporal sequences with memory. Here the readout occurs only after the selected number of identical steps. See also [the preceding spectral and polygon search](delaypolygon-protocol.md) and especially Eq. (2.1) there cited. Search followed neighboring fields and later applications selectively. No priority claim.

## Checks before calculation

Primary case $K=128,\ n=16,\ d\le32$. For ordinary two-path light and an ideal path qubit, output difference $\cos(2\pi j/K)$, ideal score 0.5. Declare one all-launch score at one-sided 1%, 4,096 independent trials with 0.020 protected bias. If the proposed bound cannot separate the alternatives at those tolerances, report that failure. Include a worst-case accumulated step-error budget. Test $K=d$, $K=2$, reducible chains, almost deterministic cyclic steps, alternate wrap frequencies and the approach to the continuous bound. Hold out $K=50, 94, 126$ and odd hidden dimensions. Compare independent forward summation and matrix block powers to $10^{-8}$ absolute and bound violations to $10^{-9}$.

## Queries

~~~text
1 stochastic matrix finite number time steps periodic oscillations dimension witness hidden Markov finite clock memory repeated measurements classical quantum finite transient sharp
2 quantum finite automata distinguish MOD p unary stochastic classical approximate finite words dimension witness lower bound finite input length
3 site:arxiv.org probabilistic automata finite word length promise problems unary periods MOD p quantum classical dimension gap bounded length Markov chain lower bounds geometric
4 site:arxiv.org Markov state dimension witness finite sequences repeated stochastic matrix trigonometric rank time series quantum reconstruction temporal correlations
5 site:arxiv.org classical memory dimension witness quantum clock probabilistic automata mod k finite repeated game one output time length delay
6 site:arxiv.org finite time periodicity transient stochastic matrices oscillation Dobrushin Karpelevich eigenvalue finite nonstationary damped periodic dimension bound
7 site:arxiv.org 'Photonic Realization of a Quantum Finite Automaton' finite automata photon rotation polarization unary periodic 2026 experiment memory size
8 site:arxiv.org automated memory witness delay sequences single input stochastic matrix quantum classical temporal correlations Budroni clocks memory outputs repeated operation
9 site:arxiv.org quantum automata periodic function acceptance finite length unary stochastic approximation state complexity bounded error length modular promise problem length cutoff lower bound
10 site:arxiv.org approximate eigenvector pseudospectrum stochastic matrices invariant polygon discrete time Markov dynamics finite samples stability periodic
11 site:arxiv.org quantum advantage memory classical dynamic periodic process generation discrete time damped oscillations finite positive realization Fourier series finite data Markov dimension witness
12 site:arxiv.org unary probabilistic automata bounded length modular finite sample random access codes qubit modulo p finite state machines lower bound Davenport combinatorial geometric quantitative 2026
~~~

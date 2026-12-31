# 56X · What does feedback buy before the recording stops?

31 December 2026 UTC · [Source de4ecb4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/de4ecb42cb21e7f6c77d06e601810cf718c82b1d) · [Plan](../RESEARCH_PLAN.md)

## Question

Replace independent shifts by an adapted drift in finite-dimensional white noise. Use integrated squared drift divided by two in the same whitened units. No access to future noise. Can this attain the [56W](manymarks-proof.md) relative entropy bound for exact Poisson counts at every mean? What if the controller stops, an independent final fraction $\epsilon$ of variance enters, and a fixed detector sees only the final vector? For one event with specified blank and pulse probabilities seek the sharp cost, optimize over all terminal readers and dimensions and check the small-noise limit. The ordering variable may describe depth. No assertion that it is a physical clock.

## Known results

* [Lehec, Prop. 1 Eq. 4 and Theorem 2](https://arxiv.org/pdf/1006.3028#page=3) ([Ann. IHP](https://doi.org/10.1214/11-AIHP464)) proves drift energy bounds and Föllmer's adapted entropy representation. [Explicit endpoint drift and bridge, §3](https://arxiv.org/pdf/1903.04522#page=8) and [relative entropy supply for Gaussian transition laws](https://arxiv.org/pdf/1208.3981#page=1) connect stochastic control and prescribed terminal laws. Treat attainment via tilting a terminal partition as a direct application. Use finite entropy, check the distinction between a process in law and a finite-rate mechanism.
* [Mossel and Neeman, Theorem 1.1 quoting Borell](https://arxiv.org/pdf/1210.4126#page=3) gives the two-set Gaussian noise bound. [Eldan, Remark 15](https://arxiv.org/pdf/1307.2781#page=16) ([Inventiones](https://doi.org/10.1007/s00222-014-0556-6)) already describes the convex extension that includes an exponential moment of conditional probability. Treat half-space optimality as known. Check whether the combination yields an exact obstruction including the correction when the final noise is small. Searched feedback, entropy, bridges, chance constraints, Gaussian testing, curvature and noise stability. Partial public and indexed citation access. No priority inference.

## Comparison and negative tests

Use both a known-direction input and a high-background case. Compare direct counting, independent Gaussian writing, feedback through the turn and cessation before a terminal disturbance. Require two independent evaluations to $10^{-7}$ on a resolved grid, simulated terminal samples with separate resolution and sampling checks and a mistuned control. Try loss of terminal-only readout, zero or full final noise and a deliberately nonoptimal reader. Specify what a finite monitor can reject. Avoid reading a control law designed with the output distribution as an explanation for that distribution.

## Queries

~~~text
1 Föllmer drift relative entropy exact optimal stochastic control terminal discrete function Gaussian Brownian target measurable discontinuous density
2 site:arxiv.org Lehec representation formula relative entropy Föllmer drift terminal density Brownian entropy martingale Theorem
3 site:arxiv.org Föllmer process discontinuous terminal payoff Gaussian halfspace indicators entropy cost signal Gaussian testing
4 site:arxiv.org Gaussian feedback channel drift control terminal distribution Gaussian random noise adapted transport relative entropy Brownian causal quadratic cost
5 site:arxiv.org energy minimizing stochastic control arbitrary distribution discontinuous target Schroedinger bridge digital option drift terminal payoff singularity
6 Follmer drift photon detection Poisson counts Gaussian threshold field optical control entropy path space simulation discrete bins terminal count
7 site:arxiv.org Föllmer drift scaling final time discontinuity Gaussian density indicator step heat semigroup gradient blow up near boundary
8 site:arxiv.org feedback gaussian channel finite delay Girsanov relative entropy drift Brownian control bounded terminal discontinuity Schrödinger bridges
9 site:arxiv.org stochastic control terminal chance constraint event probability minimum energy Brownian motion probability reaching prescribed set entropy
10 site:arxiv.org minimum KL divergence chance constraints indicator Brownian Schrödinger bridge target probability linear constraints
11 site:arxiv.org Föllmer process feedback delayed filtering approximate drift sampler discretization Euler Lipschitz rough targets early stopping
12 site:arxiv.org Borell Gaussian noise stability convex function of conditional expectation integral Phi stability halfspace extremizer generalized Mossel Neeman
13 site:arxiv.org 'convex' Gaussian noise stability rearrangement half-spaces Borell maximizing entropy of smoothed indicator Kindler O'Donnell Witmer
14 site:arxiv.org small noise heat content Gaussian perimeter general nonlinear function threshold asymptotic sqrt noise Euler control
15 site:arxiv.org Schrödinger bridge optimal probability of terminal event stochastic control no actuation final interval Gaussian distribution constraints binary entropy normalized
16 site:arxiv.org Gaussian noise stability convex function OU semigroup conditional sharp dimension free Borell p norms Hellinger probability maximal leakage regression binary
17 Lehec representation formula for the entropy and functional inequalities doi annales 2013
18 site:arxiv.org Eldan q stability Borell theorem 15 convex functions later Gaussian noise maximizing exponential moment
19 site:arxiv.org entropy risk sensitive control terminal Gaussian actuator stopped final interval distribution Bernoulli noise stability
~~~

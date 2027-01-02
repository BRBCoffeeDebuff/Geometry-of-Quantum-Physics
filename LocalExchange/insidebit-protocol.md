# 65Z · How many times did the bit actually switch between readings?

31 December 2026 UTC · [Source e6fc9d14](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e6fc9d14497488da8f8cea3a972d7eb17f0a0d20) · [Plan](../RESEARCH_PLAN.md)

## Prior results and remaining comparison

Retain the full [65X](threebits.md) binary table. The [65Y comparison](laterbit-protocol.md) addresses only endpoint differences after two intervals. Test the smallest possible equilibrium mean number of display changes inside one interval of a continuous reversible model. Check if it can instead be arbitrarily large at that same table, and what can be tested without resolving every change. Distinguish the probability of no switch from both the rate and the agreement probability.

* [Aldous and Fill, §3.5 Eqs. (3.50)–(3.52) and §3.5.1](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html), spectral moments and hitting times. [Dechant, Eqs. (4)–(5) and discussion](https://arxiv.org/pdf/2306.00417#page=2), preprint version, connects high frequencies and short times to thermodynamic inference. Use the spectral derivative and killed generator as established methods.
* [Naaman and Aumentado, Eqs. (3)–(4)](https://arxiv.org/pdf/cond-mat/0511026#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.96.100201), already establish that finite response time hides switches in a Poisson two-state process. [Skinner and Dunkel](https://doi.org/10.1103/PhysRevLett.127.198101) use waiting-time data rather than a few regularly sampled bits. The comparison here fixes every bit triple and varies the hidden thermal dynamics. Later searches on activity, speed limits, dwell-time inference and dynamic heterogeneity are incomplete. No priority claim.

## Design before solution

Compare the original equilibrium table $q=.5,e=.125,z=5/64,w=1/32$ using the [65X family](threebits.md). Include the case of exactly one relaxation rate and a disconnected model. Test whether the same equilibrium law and triple can persist when every contact is shut off for the first quarter of an interval and sped up to compensate later. Set a prediction at one quarter before generating trials. Measure only binary endpoint changes on independent preparations. Treat a count of all switches as an independent diagnostic only where sufficient bandwidth is demonstrated.

Check raw transition rates, a tilted generator for change counts, survival by stopping the process on its first display change and independent stochastic paths including repeated switches. Refine the derivative increment and sampling separately. Target deterministic discrepancies below $10^{-7}$. Use 100,000 independent blocks per estimated probability, .006 combined bias and seed 65026. Set an early rejection threshold from the proof before generating simulations. Distinguish exclusion of a stationary rate model from a lower bound on heat.

## Fixed comparison after the proof and before simulation

Set $g(x)=(1-x^{1/4})/(1-x)$, $u=1/8$, $\beta=g'(u)$ and $\alpha=g(u)-(1+u)\beta$. Use independent estimates of endpoint change at a quarter, one and two intervals. Reject homogeneous continuous reversible rates for $\alpha\widehat D_1+\beta\widehat D_2-\widehat D_{1/4}>.025$. Give invalid launches the unfavorable binary value in each group and log them. Use no scans or path counts in the primary decision.

## Search log

~~~text
reversible continuous time Markov chain equilibrium persistence probability killed semigroup autocorrelation bounds mean exit time subset Aldous exponential mixture
site:arxiv.org occupation persistence Markov chain survival limited time equilibrium autocorrelation probability no change exit killed generator reversible chain subset stationary spectral bounds
site:arxiv.org activity number of jumps lower bound dynamical activity autocorrelation stationary detailed balance two time measured state reversible coarse grained Markov upper bound jump rate
site:arxiv.org minimal dynamical activity two-time measurements stationary hidden Markov chain covariance thermodynamic inference jump rate detailed balance
site:arxiv.org binary process hidden reversible continuous time Markov no flips survival observation missed excursions arbitrary fast hidden transition rare visited substate
site:arxiv.org equilibrium dynamical activity lower bound power spectrum relaxation time correlation speed limit local observables Markov jump frobenius
site:stat.berkeley.edu Aldous Fill "complete monotonicity" hitting time stationary subset killed chain mean time exit exponential
site:arxiv.org hidden Markov model missed events rate saturation under-sampling single ion channel openings missed event correction distinguishability true transition rates dead times brief events
site:arxiv.org finite sampling missed events apparent finite bandwidth rate constants two state switching Markov molecular transitions hidden fast rates
site:arxiv.org autocorrelation derivative origin dynamical activity escape rate equilibrium spectral bounds power Dechant Dirichlet form reversible Markov chains
site:arxiv.org "persistence" "exchange" times probability no jumps dynamic heterogeneity relaxation autocorrelation indicator renewal processes
site:arxiv.org Markov jump speed limit correlation time autocorrelation initial decay bound dynamical activity instantaneous reversible stochastic kinematic speed limit 2026
"equilibrium" "time-symmetric" "dynamical activity" lower bound average number of transitions observed binary sequence finite sampling visible events jump process detailed balance
"Poisson transition rates from time-domain measurements" missed events finite bandwidth 2025 arbitrary rates non Markov hidden fluctuations
site:arxiv.org Markov chain lower bound number of jumps given lagged autocorrelation and finite samples spectral moments persistence rate time reversible heterogeneous dynamical activity
~~~

# 58V · Which noise assumption prices the record?

31 December 2026 UTC · [Source 50d9a64](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/50d9a642d5d01422581a8a5de16d80361789596d) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim and comparison

Use 58R's two-arm setting with nonzero average contrast and a physical recorder of exact fractional bin means as in 58S. Ask whether the **two-time** sign correlations at every separation suffice to force growing recording action. Compare conditional calibration given earlier reported labels and present share with the stronger demand for fresh probe noise given the entire physical past. Give a counterexample if one form fails. No access to the hidden amount is assumed for the correlation or fringe measurements.

## Prior results

- [Atalaya et al., Phys. Rev. A 97 (2018), Eqs. 3 and 7](https://arxiv.org/pdf/1710.05249#page=2), [DOI](https://doi.org/10.1103/PhysRevA.97.020104) derive multi-time qubit correlators from a white noise model. [García-Pintos & Dressel (2016)](https://doi.org/10.1103/PhysRevA.94.062119) study a classical explanation of simultaneous noncommuting probes. One commuting probe is used here. The classical conditional innovation and its orthogonality to the past are standard in filtering. Compare [Guo, Shamai & Verdú, Thm. 11](https://arxiv.org/pdf/cs/0412108#page=13) on filtering with feedback in a Gaussian channel.
- [Gammelmark, Julsgaard & Mølmer, PRL 111 (2013), Eq. 2](https://arxiv.org/pdf/1305.0681#page=1) infer an unobserved result using earlier and later records. [Laverick et al., PRX Quantum 4 (2023), introduction and Eq. 1](https://arxiv.org/pdf/2305.12970) explain limits of importing classical smoothing. Use an entirely classical latent model as a control. No physical use of future information follows.
- [58T](edgecheck-proof.md) already rules out inferring a logarithmic lower bound from adjacent scores. The specific target is a bound on optical half-derivative action from separated pairs under stated noise hypotheses. Only indexed searches and accessible papers or selected passages were checked. No priority conclusion.

## Protocol

Fix $\lambda=1$ and check 0.25 and 2. Reference signs are noisy observations of one random endpoint, or the equivalent diagonal quantum instrument. A controller that knows its future noise sequence in advance challenges the freshness assumption. Require a physical recording with finite expected action for a negative result, and independent lower bounds or direct enumeration for positive results. Test all pairs and the fixed-scale primitive, keeping visibility, full label law and noise conditioning distinct. Tolerance $10^{-8}$ on overlapping finite computations. Record how the required precision changes with $n$.

## Queries

~~~text
1 site:arxiv.org hidden Markov process conditional coherence correlations lower bound quadratic variation weak measurement trajectory signal innovation martingale filtering QND
2 site:arxiv.org quantum trajectories path regularity lower bound quadratic variation conditional variance hidden state observation innovations physical dynamics continuous measurement noise qubit
3 site:arxiv.org filtering model partial observation variance innovations martingale lower bound estimation error Kalman Bucy Duncan MMSE optimal signal feedback causal measure
4 site:arxiv.org weak repeated measurement correlations Leggett Garg classical macrorealism bounded disturbance measurement interference stochastic disturbance lower bounds temporal correlations
5 site:arxiv.org continuous measurement temporal correlators qubit Bayesian correlator recipe projection Jordan Korotkov conditional disturbance quantum trajectory multi time
6 site:arxiv.org 2026 stochastic monitored qubit trajectories hidden variables classical causal model observation signal simulation feedback optimal roughness variation
7 site:arxiv.org quadratic variation lower bound martingale projection regularity covariance stochastic integration dyadic Besov norm martingale difference divergence critical sobolev signals
8 site:arxiv.org quantum state smoothing past quantum state Gammelmark conditioning all except one weak measurement hidden outcomes inference leave one out classical hidden Markov process
9 site:arxiv.org quantum trajectory smoothing past and future signals retrodicted measurements leave-one-out smoothed posterior prediction missing evidence cross validation qubit
10 site:arxiv.org causal classical measurement feedback Leggett Garg conditional white noise macrorealism detector correlator eigenvalue kick paradox Korotkov
~~~

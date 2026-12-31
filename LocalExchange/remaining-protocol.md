# 61I · How much of the response has to outlast the gate?

31 December 2026 UTC · [Source 0a6ceda1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0a6ceda10b23e514e90f557410c6f24a6a635ce5) · [Plan](../RESEARCH_PLAN.md)

## Candidate and comparison

Start with the common positive power response in [61H](memory.md). Require comparison for every input and all delays from zero to $D$, with filtered fraction at most $w<1$. Find the least possible area of a stationary unit impulse response **after** a gate of length $H$. Distinguish that tail from a receiver reset synchronized to a known schedule, and from a change in the current all-pump optical score. Compare the ordinary exponential and a stepped response. Test an unobserved change in prehistory.

## Closest precedents

* [Geng and Viswanath, Theorem 1 and §IV](https://arxiv.org/pdf/1212.1186#page=4), [ISIT 2014](https://doi.org/10.1109/ISIT.2014.6875258), reduce increasing symmetric displacement costs to staircase densities under two-sided translations. A tail indicator is such a cost. We need the one-sided causal constraint, its exact dependence on a specified horizon and the consequences for a clocked gate. See [61H](memory-protocol.md) for external positivity and the existing mean result. A mean does not give the minimum of each tail.
* [Barrett et al., PRA 66, 042111 (2002), discussion following Eq. 12 and proof for the linear statistic on p. 7](https://arxiv.org/pdf/quant-ph/0205016#page=5), [DOI](https://doi.org/10.1103/PhysRevA.66.042111), and [Larsson, §2](https://arxiv.org/pdf/1407.0363#page=13) treat memory in sequential Bell comparisons. The conditional-statistic argument is prior work. Our local null has the additional power-order premise and uses the previously fixed score in [61E](open.md).
* [Semenov et al., PRA 109, 013701 (2024), Eq. 62 and discussion on p. 10](https://arxiv.org/pdf/2303.14246#page=10), [DOI](https://doi.org/10.1103/PhysRevA.109.013701), give a multi-window photocount formula for a device with dead time and afterpulsing. Its dependence on earlier windows differs from our proposed pointwise ordering for classical powers. Neither model equates a residual electrical signal to a photon count.
* Searches through earlier and later detector work, positive systems and density optimization are limited to accessible indexed sources. No priority claim.

## Checks set before calculation

Compare the proposed floor at $w=0.98$ and 0.5 with an independent linear program for causal bin masses. Do not silently discard the infinite tail. Vary the bin grid, include exact multiples of $D$ and intermediate horizons, and require agreement within $10^{-8}$ at grid cuts. Check the least-mean kernel and an exponential, preserve incompatible optimizers if present. At $w=0.98,D=1$ ns report 100 ns and the interval needed to get below $10^{-3}$. Test direct histories at a reset synchronized to the end of the detection window, across a reset separating the two possible arrivals, and with unequal initial states. Reuse the 61E all-pump rule only if its conditional hypotheses survive. Record the actual observable and any new physical assumptions.

## Search log

~~~text
Bell experiment memory loophole conditional hidden variable sequential randomized settings apparatus recovery no reset martingale coincidence Gill Barrett
no enhancement optical Bell tests detector dead time timing gates pulses high rate postselection no enhancement resets afterpulsing optical counting Bell memory effect
positive linear systems monotone impulse response finite horizon kernel domination analytically monotone reset switched systems nonnegative transition matrix impulse response time varying
causal filters impulse response residual tail probability monotonicity decay bound geometric mean residual life survival ratios IFR exponential lattice inequality
likelihood ratio one sided bounded delay mechanism truncated distribution tail geometric lower bound minimum finite delay nonnegative impulses
optical physics photodetection detector reset pulse pileup exponential shaper gated integrator charge amplifier afterpulse deadtime detector count model 2025 2026
Geng Viswanath optimal noise adding minimum tail probability staircase supremum bounded likelihood ratio maximal concentration interval probability theorem
staircase mechanism optimal quantile maximizes probability of lying within interval monotone cost function symmetric distribution one dimensional theorem tail CDF
site:arxiv.org photodetection "dead time" afterpulses gates measurement timing statistics finite gates photocount history detector memory POVM continuous light 2025
site:arxiv.org Bell tests arbitrary trial memory valid statistics Elkouss Wehner CH martingale Lin game settings conditional probability drift 2026
~~~

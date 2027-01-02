# 79X · Can a controller act optimally on just a range of possible settings?

1 January 2027 UTC · [Source eb3dce0e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eb3dce0ea0160c451219b696f8d2bd74d6f8e8b5) · [Plan](../RESEARCH_PLAN.md)

## What remains after the prior work

Use the one-unit stores of [79W](longcross.md) over any fixed number of payments. Initially fix A's balance at .5. Announce an interval containing the threshold $t=1-q$ before the link closes. Generate $t$ from the promised law independently of the current private state given this interval. Exact settings are revealed after the link is closed, with the local fractions then available to the receivers. Both labels and settings are public after the gate. Require the conditional law of the next paid label to be the ideal one at every setting given all public history, up to null sets. Seek one controller using only one private uniform coordinate and the actual balance. Test optimality even against arbitrary extra memory and randomization. Assume exact real arithmetic for the theorem and report its price.

* [Backhoff Veraguas et al., Theorem 2.9 and Corollary 2.10](https://arxiv.org/pdf/1606.04062#page=7), [SIAM J. Optim. 2017](https://doi.org/10.1137/16M1080197), give optimal conditional quantile rearrangements for certain fixed marginals and costs, including product inputs. [Backhoff-Veraguas, Källblad and Robinson, Proposition 3.5, Eq. 3.4](https://arxiv.org/pdf/2209.03243#page=14), [Stochastic Processes Appl. 2025](https://doi.org/10.1016/j.spa.2025.104689), cover stochastically co-monotone processes under their cost hypotheses. The input and output process laws in those transport problems are specified. Our allowed reset marginals are chosen by the controller and change with history.
* [30Q](../Absorption/balance-proof.md) and [79W](longcross.md) give the pathwise projection inequality for a known correction. [79V](splitnotice.md) imposes quantile constraints for a single pair. [79U](resetprice.md) gives the expanding-rank update. All those ingredients are already available. Test whether the conditional optimum today can increase the cost tomorrow and how to represent the past without storing distributions.
* Search included causal and adapted transport, discrete and continuous monotone couplings, interval chasing, storage dispatch and information constraints. The named results and related indexed texts were checked. No formal priority or exhaustive citation claim.

## Registered attempts

Use the candidate policy that projects the old balance onto the nearest admissible interval at its conditional rank. Prove it or break it on a finite tree. Verify finite settings as well as continuous intervals and the known endpoints of hidden and fully announced splits. For a discrete menu, a rank may be permitted inside a gap between two tested thresholds. Ties must remain feasible.

Compare to an unrestricted linear program of conditional balance flows for two and three stages on a four-threshold grid, with no rank assumptions and adjustable ties. Require the objectives to agree within $10^{-7}$ for at least three partitions and two starting fills. Compare the continuous-interval rule by direct forward iteration on short trains, another method using a terminal uniform coordinate and inverse maps to avoid cumulative rounding, and at least 8,000 independent long trains of 256 gates. Seed 79024. Report errors between trains, require the hidden and exact endpoints to match 79U and 79W within .003 after allowing for startup. Test two, four and eight equal intervals as well. Break a control by discarding the conditional rank or keeping it unchanged.

A programmed comparison starts at equal reserves. Compare 32-gate mean traffic with hidden and half-interval announcements using shared initial coordinates and settings. Use a single predeclared paired test of zero savings against a difference of .02 or more, threshold .01, directional systematic allowance .002, 160,000 independent paired trains. Bound both risks by .01 or withdraw that precision claim. Compare the simulated means to the planning alternatives. These are operations of the explicitly programmed receiver. No optical departure follows.

## Search log

~~~text
site:arxiv.org online convex chasing nested intervals random one dimensional movement cost total variation task intervals greedy optimal projection
site:arxiv.org stochastic inventory control state convex piecewise optimal projection decision conditional distribution adapted waterstein dynamic programming rearrangement coupling quantile
site:arxiv.org partial information optimal stochastic inventory balancing energy storage dynamic programming greedy policy aggregated information distribution grid demand
site:arxiv.org sequential assignment threshold dynamic transport martingale process coupling optimality one dimensional conditional quantile monotone bicausal rearrangement convex costs
site:arxiv.org bicausal optimal transport Knothe Rosenblatt coupling monotone independent increments separable convex cost adapted Wasserstein theorem
site:arxiv.org optimal control measuring partial information quantile decision threshold martingale uniform distribution context random reset process feedback storage
site:arxiv.org random walk saturation triangular jumps finite grid discrete exact stationary reset cumulative rounding with revealed interval feedback
site:arxiv.org multistage distributionally robust stochastic programs adapted quantization conditional independence delayed information transport optimal coupling threshold settings
site:arxiv.org "Knothe" "bicausal" optimality monotone Markov laws transport quantile process convex cost common noise theorem Backhoff Beiglbock
site:arxiv.org "Knothe-Rosenblatt" discrete time increments Markov chains monotone bicausal quantile coupling extremality stochastic monotone
site:arxiv.org synchronous coupling optimality discrete time Wasserstein adapted distance monotone stochastic differential equations separable graph
site:arxiv.org one dimensional chasing convex bodies intervals optimum greedy projection algorithm total movement nested request segments line metrical task systems
site:arxiv.org partial information stochastic convex body chasing online intervals probability optimality quantile allocation prefix energy
site:arxiv.org quantile coupling projection costs interval constraints wasserstein distribution dynamic quantiles shooting minimal L1 path temporal stochastic decision
"partial information" "quantile" adapted wasserstein greedy online movement reserve energy storage projection quantile independent randomization 2026
site:arxiv.org maximal agreement coupling inequalities transport switching one-dimensional approximate conditional distributions partial observation dynamic programming optical thresholds
"causal transport in discrete time and applications" SIAM doi 10.1137 Backhoff stochastic analysis
site:arxiv.org "Knothe" causal quantile coupling finite support stochastically monotone optimal transport 2026
~~~

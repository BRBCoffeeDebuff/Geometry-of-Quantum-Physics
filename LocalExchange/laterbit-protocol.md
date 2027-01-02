# 65Y · What can the first three readings predict at any later delay?

31 December 2026 UTC · [Source 81d3f66a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/81d3f66ab67af35418ce5f6176a068f807d1838a) · [Plan](../RESEARCH_PLAN.md)

## Screen

Give the sharp interval for the probability of **different endpoints** at a held-out time $t\tau$, $t>2$, among all finite hidden continuous-time thermal chains matching the complete [65X](threebits.md) stationary binary triple. Can one family of actual connected devices approach the bounds for all later times, preserving even the separate 101 and 010 counts? Do not equate endpoint agreement with avoiding every intermediate error.

* [Aldous and Fill, §3.5, Eqs. (3.50)–(3.52)](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html) represent the equilibrium autocorrelation by exponentials. [Berg and Song, Proposition 1 and Theorem 1](https://arxiv.org/pdf/2207.12705#page=12), [Annals of Statistics](https://doi.org/10.1214/23-AOS2335), use the moment constraint to estimate reversible autocovariances. See also the [weighted extension](https://arxiv.org/abs/2408.03024).
* [Pinelis, Proposition 2](https://arxiv.org/pdf/1107.3493#page=4), preprint survey of classical extremal moment theory, covers the principal representations. Use the two-moment bounds as prior work. The remaining issue is **simultaneous physical realization** under the full triple constraints. The [fixed-lag and hidden-state search](threebits-protocol.md) covered neighboring work on matrix observables and binary models. Additional searches considered stochastic order, quadrature, birth–death realizations and estimation of long-time correlations. Indexing is incomplete and no priority follows.

## Design

Use the exact [65V](restingbit.md) table with $q=.5,e=.125,z=5/64,w=1/32$. Hold out twelve delays. Compare the two models of 65X, try a continuous interpolation from a slow connected model to a fast one, and test unequal occupancies, both conditional variances nonzero, equality and a frozen detector. Check full matrix exponentials against the formula to $10^{-9}$ and a separate spectral linear program as its mesh is refined. For a broken control secretly restore the initial value at the last delay while leaving the early measurements unchanged.

Use 100,000 independent launches per delay and seed 65025. Check the **lower** limit on endpoint differences with a linear inequality fixed from the design before sampling. Include invalid attempts and total adverse bias .01. Compare a standard reversible relaxation model, the two-state special case and an actively restored memory. No fit at the held-out time.

## Fixed score before sampling

Let $g(x)=1+x+\cdots+x^{11}$, $u=1/8$, $\beta=g'(u)$ and $\alpha=g(u)-(1+u)\beta$. Measure endpoint change indicators on independent blocks for waits $1,2,12$ and reject when $\alpha\widehat D_1+\beta\widehat D_2-\widehat D_{12}>.035$. Score invalid attempts against rejection, retaining all triggers. The bound is a tangent to the later prediction and remains a test of the model without assuming the exact early table.

## Search log

~~~text
site:arxiv.org reversible Markov chain spectral measure autocorrelation moments extrapolation bounds positive semidefinite Hankel long time reversible mixtures log convex memory
site:arxiv.org best bounds higher autocorrelations equilibrium reversible chains two moments mixture exponentials forecast Markov discrete time moment problem
site:arxiv.org realization arbitrary spectral distribution reversible Markov chains autocorrelation binary indicator given stationary weights eigenvalues time series hidden processes
site:arxiv.org completely monotone sequence extremal moment problem long time predicted relaxation with two observations reversible Markov process endpoints persistence
site:arxiv.org return probability Markov chain visible states two moments extrema sharp higher moments integer gaussian quadrature 3 convex order upper lower bounds fixed variance bounded support
site:arxiv.org "three" moments stationary autocorrelation function two lags return probability Markov chain spectral measure realizability birth death process Karlin McGregor
"Efficient shape-constrained inference" reversible Markov chain moment sequence autocovariance spectral representation Berg Song projection estimator theorem
"extremal distributions" "s-convex" continuous 3-convex stochastic order fixed moments on interval Denuit Lefevre theorem Chebyshev
"autocovariance" "any" reversible Markov chains realization stationary spectral measure autocovariance mixture indicator function finite birth death chains
site:arxiv.org nonparametric estimation autocovariance function reversible Markov chain Hausdorff moment bounds Berg Song 2026
site:arxiv.org completely monotone Markov autocovariance binary realizability time reversible long range correlation processes covariance sequences mixture renewals moment probability
site:arxiv.org hidden states equilibrium Markov moments "reversible realization" observation correlation functions visible autocovariance finite time constraints
~~~

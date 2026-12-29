# 41X · A fourth row is mathematically decisive and experimentally weak

[Explanation](widths.md) · [Frozen design](widths-protocol.md) · [Proof](widths-proof.md)

## Proposed receiver and failed primary

Synthesize one of the two rank-two states in the [construction](widths-proof.md) by drawing orthonormal eigenmodes with probabilities equal to their normalized eigenvalues. Use the [41W resonator](polescan-check.md) at $a=1.5,b=.8$ with physical frequencies divided by $2\tau$, a single common deadline and independent copies. Log every launch, including losses, multiple excitations and background. The stored-mode measurement has ideal one-excitation probabilities .00307660 and .00269819. Conventional propagation of the coherence matrix gives precisely these predictions.

**The proposed test fails.** With a per-source systematic allowance of .001 the probability intervals overlap. Even unlimited independent counts cannot guarantee the required decision from this statistic. The zero in the [sample column](widths-test.csv) denotes an unavailable guarantee. The [.2, .4 and .6 rows](widths-data.csv) coincide exactly for these sources. Retuning pitch to the strongest sampled point of the fourth row would still leave the gap below .00038.

For scale, setting all systematic errors to zero gives a sufficient 64,321,596 launches by the elementary midpoint Hoeffding bound. A secondary, sharper binomial Chernoff check after seeing the small probabilities gives 772,834. It uses the smaller of the two Bernoulli relative entropies from midpoint to hypothesis, requiring its product with sample size to exceed $\log100$. Both are ideal estimates. Neither repairs the failed calibration test.

An alternative **known-support** sorter projects onto the two pure modes spanning the first source. The two probabilities are 1 and 0. Under the same independent .001 additive bound on all imperfections, six or more successes in ten launches chooses the first state, with one-sided risk below .00688 by Hoeffding. This separate proposal needs an independently calibrated source library and phase-sensitive mode sorter, including a verified loss and spurious-count budget. It is a demonstration of stored information, with no test of fundamental physics. The numerical grid and zero-bias estimates do not add confirmatory variants.

## Checks

* [Sources](widths-cases.csv) are constructed by projection of the proposed kernel onto orthonormal Legendre modes through degree $4r$. Gaussian integration is polynomial-exact up to rounding. Diagonalization supplies physical positive and negative mixtures independently to the receiver. With seed 4132 for irregular decays, ranks one to four pass for both regular and irregular rows. The trace distance is one, the scan mismatch below $2.1\times10^{-14}$, and unfiltered timing differences below $3\times10^{-16}$ on the 501 sampled times. Rank threshold $10^{-10}$ relative, check tolerance $10^{-8}$.
* The receiver integrates the spectral eigenmodes directly and sums their individual probabilities. The independent prediction uses polynomial division, with $J_0=\log(1-z)-\log(-1-z)$ and $J_k=zJ_{k-1}+(1-(-1)^k)/k$ for monomials on $[-1,1]$. [Quadrature refinement](widths-grid.csv) reaches maximum error below $2.1\times10^{-14}$ at 192 nodes. Some low orders cancel exactly on blind rows. The exposed rows test accuracy separately. [Pitch refinement](widths-pitch.csv) at fixed quadrature moves the rank-two exposed maximum from .000379049 to .000379072.
* Adding .1 to the common Legendre polynomial removes the moment cancellations. It preserves time equality by parity but the rank-two scan gap reaches .0314 on a previously invisible row set. Repeating a decay creates no independent constraint.

All checks are synthetic. Run [widths.py](widths.py) and [widths_plot.py](widths_plot.py) in OpticalStates with the [pinned stack](README.md#replay). All five tables and one plot reproduced exactly in a disposable directory.

# Counting the cost of shared controls

[Finding](manyshutters.md) · [Argument](manyshutters-proof.md) · [Frozen design](manyshutters-protocol.md) · [Replay](README.md#replay)

## Independent checks and correction

[Solver](manyshutters.py) and [plot](manyshutters_plot.py) construct the measured rows and check passivity, throughput and dark outputs on [multiple sizes](manyshutters-data.csv). A .05 radian phase error in an auxiliary at $n=64,k=2$ leaves about $1.15\times10^{-6}$ of the incident power in the nominally dark port. [Unequal complex paths](manyshutters-check.csv) with seed $4508+n+k$ test the counting coefficients using an unrelated nonnegative quadratic table with constant .01.

The first derivation used the wrong blank coefficient $(n-k)(n-k-1)/[k(k-1)]$. Direct mask enumeration rejected it. Requiring the weights on a constant rate to sum to one gives $1-F+nB$ as in the proof. All exhaustive averages through 40,000 subsets now agree within $10^{-8}$. For larger cases use 16,000 independent uniform subsets with replacement. The standard error column is for the reconstructed target. At $n=256,k=3$ the absolute error is .000516 with estimated standard error .00265. No trial count is assigned to exhaustive calculations.

## Three different budgets

Measure as in [45G](doublezero-check.md) with the two auxiliary paths closed, equal targets $n=64,k=2$, known per-photon efficiency .8 and independent dark probability .002 per detector. Retain the full two-bit record, including misses. Use the same calibrated gate, recovery, purity and loss controls. If the input is a mixture with two-photon weight $r$ and otherwise one photon, for equal monitored fractions $p$ the coincidence rate is
$$
 1-2(1-d)G(p)+(1-d)^2G(2p),\quad
 G(p)=(1-r)(1-.8p)+r(1-.8p)^2.
$$
This is inclusion-exclusion on the probabilities of silence for two conventional threshold receivers. The probability of neither is $(1-d)^2G(2p)$ and each single is $(1-d)G(p)$ minus that blank.

* **Source comparison.** With all targets open [predicted rates](manyshutters-pred.csv) are .0015041 and .0297270 for $r=0,.10$. At 1,000 launches select the mixture from 16 coincidences up. [Binomial risk](manyshutters-test.csv) is below .0034 either way including .001 absolute aggregate bias per prediction. The 500-launch plan fails the miss target.
* **Ideal absence calculation.** With exactly zero background and no observed coincidences, 928,401 uniform random pair trials would put $F m_2$ below .01 at one-sided risk .01. This assumes the degree bound already holds. It gives no independent evidence of that bound.
* **Separate structural test.** For the mixture, $C(T)=.0297270$ exceeds $2016m_2+1953m_0=.0191787$ even retaining background. With independently bounded bias $10^{-7}$ per probability, the [generic Hoeffding plan](manyshutters-cost.csv) asks for 2.29 trillion launches. A more informative [binomial design](manyshutters-rare.csv) rejects the inequality only when **all** these conditions hold. Full-target coincidences exceed 5,600 in 200,000 launches. Uniform random two-target coincidences are at most 1,260 in 200 million launches. Empty-mask coincidences are at most 1,800 in 400 million launches. Under the null at least one of $C(T)\le.026$, $m_2\ge7\times10^{-6}$ or $m_0\ge5\times10^{-6}$ holds, since $.026>2016(.000007)+1953(.000005)$. The largest adverse false-positive tail is below .00056. The sum of adverse miss tails under the specified mixture is below .00057. This uses fresh independent identical launches, no choice of the best result afterwards, and stringent stability. It is a cost illustration, not a recommended experiment.

The structural comparison involves the target rate. A separate direct measurement of a small three-group third difference also contains the small coincidence it would otherwise predict. A violation with a photon pair would be familiar quantum optics. No measurement or departure from quantum mechanics is reported.

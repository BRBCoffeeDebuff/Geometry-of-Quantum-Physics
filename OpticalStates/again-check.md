# 37L · A two-probe test of random payments

[Reader's picture](again.md) · [Proof](again-proof.md) · [Protocol](again-protocol.md) · [Calculation](again.py) · [Plot](again_plot.py)

## A local comparison

Use one stored mode of angular frequency $\omega$, prepared as a phase-randomized coherent wave with mean occupation 1 in the pre-loss coordinates. Two successive, independently initialized probes of this mode report nonnegative energies relative to blank in an independently calibrated unit. Use $U=2^{-Y}$ in that unit. Compare usual nondestructive number readout with a device that reads the occupation without changing it, and independently reports zero or two per excitation with equal probability on each probe. The latter is an allowed classical postprocessing of a quantum measurement. An absorber that returns vacuum on all outcomes is a separate control.

Use a fixed delay, alternating probe order on calibration runs. Reset the electronics independently, isolate each probe and its phase reference, clear auxiliary modes, check spectra and audit any path carrying the previous response. Characterize energy calibration, dark events, capture and readout loss, drift, saturation, dead time, heating and probability of a real occupation change during the delay. Include gate and recovery overheads. A thermal jump between probes can spoil agreement even with a sharp device. Mere agreement cannot exclude hidden memory. The [splitter comparison](split-check.md) is a separate calibration over a range of coherent inputs.

## Predicted records and cost

The conventional initial occupation weights are $p_n=e^{-1}/n!$, including blank and multiple excitations. Ideal outcomes are $(n,n)$. For the independent coin model the probability of $(2j,2k)$ is $\sum_{n\ge\max(j,k)}p_n\binom nj\binom nk/4^n$. In both cases each initial occupation is preserved. Conditional on $n$, the scores have means $a^n$ and second moments $b^n$, with $(a,b)=(1/2,1/4)$ or $(5/8,17/32)$. Thus

$$
T=2(e^{b-1}-e^{a^2-1})=0\quad\text{or}\quad .16418688 .
$$

For the [primary test](again-test.csv) on all incident pulses, reject ideal in favor of independent coins if the sample average of $(U_2-U_1)^2$ exceeds .08209344 and reverse below. A tie is inconclusive. **355 independent pairs** suffice by the one-sided Hoeffding bound $\exp[-2M(.08209344-.0015)^2]$ at .01 directional risk. This is the cost to distinguish the two specified repeat models. It does not establish the continuum of splitter laws or rule out unrelated errors. Both alternatives are compatible with conventional theory. No laboratory test was run.

The budget of .0015 bounds combined adverse bias. Absolute reading errors $r_1,r_2$ change the squared difference by at most $2\log(2)(|r_1|+|r_2|)$ for valid reports. Add upper bounds on changes in state, apparatus response, actual interprobe jumps and mislabeled gates. Withdraw the nominal risks if this budget cannot be supported. Bracket a missing pair by $[0,1]$ in the repeat average and $[0,.25]$ in the informative weight $W$. Saturated or negative invalid readings can be bracketed likewise. [Missing-branch examples](again-missing.csv) keep every launch. Require both endpoints to give the same decision. No blank is classified as missing.

For a confidence bound in [Eq. 3](again-proof.md#finite-errors) at total error $\alpha$, add $\sqrt{\log(2/\alpha)/(2M)}$ to the upper estimate of $T$, subtract one quarter of that quantity from the lower estimate of $W$, and add independent adverse calibration allowances in the respective directions. Require a positive denominator. If the two operator estimates are statistical too, allocate their error probabilities separately before the run. At the primary design size the bound can be vacuous. No second significance claim is attached to any of the following controls.

## Independent calculations

* [Full distributions](again-data.csv). Sum explicit two-readout probabilities for the discrete cases, with exclusive number cutoffs 3, 6, 12, 24 and 32. For a unit-mean exponential paid per excitation the conditional total on a nonempty row has gamma density $y^{n-1}e^{-y}/(n-1)!$. Integrate it by adaptive quadrature. Independently the transform has $a=(1+s)^{-1}$ and $b=(1+2s)^{-1}$. Splitting the integral for $W$ at 1 gives a check via the regularized incomplete gamma function. Final discrepancies are under $10^{-9}$.
* The exponential model gives $T=.07587642$. A sharp destructive measurement gives .25930523. Copying the first coin answer gives zero versus a required minimum .00509647 under the fresh-device premise. Biased even rounding gives zero but fails the second split law by −.00722265 at unit brightness. All these figures are calculated, independent of any proposed sample size.
* [Best preparation among 256 occupations](again-state.csv) checks the analytic minimum against the first 256 candidates. The proof covers omitted occupations. [Superpositions](again-super.csv) use weights 70/30 on occupations 1 and 2 with four relative phases. The score errors are phase independent under the exact hypotheses. [Precision](again-precision.csv) shows the cost of operator calibration. For $W=.1,T=.0001$ and error .0001 per operator, the relative noise bound is .004 before sampling uncertainty. If $W=.00001$ the same guarantee is vacuous. The standard deviation column uses illustrative $a=.5$ for the ideal moment operators.

Run again.py and again_plot.py as in [Replay](README.md#replay). No random seed. These are deterministic sums and quadrature. The plot samples the second-state search on a finite grid and labels a lower bound proved separately.

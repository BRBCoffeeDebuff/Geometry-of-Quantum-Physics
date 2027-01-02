# 60Y · Why a dim pulse constrains two brighter directions

[Index](README.md) · [Prior work and test design](angles-filter-protocol.md) · [Program](angles-filter.py) · [Data](angles-filter-data.csv) · [Checks](angles-filter-tests.csv) · [Replay](README.md#replay)

A dimmed pulse can tell us what a brighter version would have done at a different setting. Imagine a light-sensitive switch with an unknown threshold. If even a dim beam trips it, then every brighter beam must trip it too. The geometry of three directions guarantees enough such comparisons to constrain the coincidence record. This argument tolerates small axis errors even for an abrupt switch.

For one proposed design the probabilities per scheduled pump in each measurement group are as follows.

| What the two counters watch | Transmissions A and B | Squeezed prediction for two clicks |
|---|---|---|
| Corresponding ports | 16%, 49% | 0.40654% |
| Opposite ports | 100%, 49% | 0.17265% |
| Opposite ports | 100%, 100% | 0.34157% |

The first number exceeds the second plus half the third by **0.06310 percentage points**. Under the monotone classical model it can at most equal their sum with that weighting. The [calculation](angles-filter-data.csv) predicts 99.26% power for two million pumps at nominal settings. These are design estimates. They depend on the equipment and the actual source.

![Robustness to axis errors and probability of rejecting the model at each fixed sample size](angles-filter.png)

## A proof by counting

Use the [60X notation and premises](filters.md). Randomly choose one of three axes and one of its signs, and use the corresponding or opposite port at B with the same conventions throughout. Call the three rates $p(t,u),q(1,u),q(1,1)$. For each local axis, the two port powers are proportional to $(1\pm r\cdot n_i)/2$ where $r$ is a unit-ball Stokes vector and $n_i$ a unit direction in the same coordinates. Angles here are in state space. In A put

$$
c=\max_{i\ne j}|n_i\cdot n_j|,\qquad h=\sqrt{(1+c)/2}.
$$

Use the worst ratio of dim to full intensity throughput within each lab, denoted $\bar t,\bar u$, allowing the numerator and denominator to refer to different outputs. Require

$$
\bar t\le(1-h)/(1+h),\qquad \bar u\le 1/2 .
$$

The optimal first limit for orthogonal axes is $3-2\sqrt2=0.171573\ldots$. The B axes need only have complementary outputs for the classical bound. To predict the quantum signal they should line up with the conjugate A axes.

As in 60X fix the hidden draw including any random thresholds. The six responses at each transmission are potential outcomes for the same local response law. Call an axis **double** if either choice of port at full power would click. These are separate settings. No simultaneous measurement of both ports is required.

1. If A clicks at any dim setting, at least two A axes are double at full power. To see this, sort $|r\cdot n_i|$ as $x\ge y\ge z$. By the triangle inequality on the signed axis sum and Cauchy–Schwarz, $x+y\le\sqrt{2+2c}=2h$. Since $\bar t\le1$, $\bar t x+y\le(1+\bar t)(x+y)/2\le1-\bar t$. The largest dim input $\bar t(1+x)/2$ is at most $(1-y)/2$, the weaker port on the second axis. Both outputs on the second and third axes must therefore click. Use the weakest full path as the unit of throughput.
2. If B clicks at any dim setting, **at least one** full-power output on every B axis would click. Half the total power suffices by the same comparison.
3. Count corresponding dim/dim successes among the six choices. On an A double axis every such success contributes a distinct crossed full/dim success by reversing A. There is at most one remaining axis, with at most one success. If that last success exists, step 2 and the two A doubles guarantee at least two crossed full/full successes.

Divide the counts by six, then average over hidden draws. The result is

$$
\boxed{p(t,u)\le q(1,u)+q(1,1)/2.}
$$

This narrows the simpler [60X enumeration](filters-data.csv) to just one implication at each station. It uses no spectral properties of matter and does not derive quantization. An arbitrary local instruction table could assign equal random signs on all three axes with perfect correlations at every transmission. This would defeat the inequality. The restrictive step is the order of physical inputs to the same monotone detector.

## Why these constants appear

[Explicit controls](angles-filter-tests.csv) use threshold fractions of the undimmed intensity. The three counts before dividing by six can be $(1,0,2)$ or $(3,2,2)$ at the proposed settings. The first forces the factor $1/2$, and at that factor the second forces the coefficient one. For example use a field on the first A axis, B projections $(\sqrt{0.82},0.3,0.3)$ and thresholds 0.12 and 0.4 for the first example.

Raising B transmission even slightly above half permits both fields on the first axis and a B threshold strictly between half and the dim fraction. Only the corresponding first output succeeds, with no full-power crossed event. Raising A transmission above its limit permits two A projections $(h,h)$ using the bisector of a pair with dot product $c$, with third projection zero. Set the A threshold just above $(1-h)/2$ and below the dim strong port. With B on the bisector of two orthogonal axes, threshold 0.3 and dim transmission 0.49, the counts are $(2,0,2)$. These failures establish tight individual limits in the indicated designs. Small calibration violations cannot automatically be treated as small probability errors. The program checks offsets down to $10^{-9}$ and also preserves the failure when all three directions are copies.

## A calibrated statistical test

For $c\le0.02$, the first ceiling is about 0.1668. With relative path errors bounded by 0.5%, the worst ratios $0.16(1.005/0.995)$ and $0.49(1.005/0.995)$ still fit. Independently characterize the actual complementary projectors, path gains and neutral filters in both modes. Calibration must establish common projection directions across the two transmission levels. Use blocked inputs, calibrated polarization probes and port interchanges. Check preparation independence, spectral leakage, gate length, afterpulsing and response recovery. A dark event independent of current settings fits the threshold model. A counter that reads the filter label through a side channel may not. Include uncertainty in such controls explicitly. These are requirements of the proposed experiment, not demonstrated laboratory capabilities.

Use the [fixed design](angles-filter-protocol.md). On every scheduled pulse choose the rows of the introductory table with probabilities 0.4, 0.4, 0.2. Use independent fresh random signs and axes. Score a coincidence $X=+1$ in row one, $X=-1$ in the other rows, and zero for other recorded outcomes. A missing trial receives $-1$. Do not time-match events after seeing the record. Archive all four cells and local timing at each setting. The optical calculation uses the same marginals as 60X. Check the remote-setting invariance of unconditional local outcomes at fixed local control where repeated. Separate calibration runs can vary remote settings independently.

The classical conditional mean given the past is at most zero before residual error. If the conditional upward bias is at most $b=0.00002$ on the signed score, the product

$$
L_N=\prod_{j=1}^N\frac{1+0.065X_j}{1+0.065b}
$$

is nonnegative and has expectation at most one by iterated expectation. Reject at $L_N\ge200$ for $N=2\,000\,000$. Markov's inequality gives error at most 0.005 even with past-dependent source fluctuations satisfying the same conditional assumptions. Add the probability that the calibration guarantee fails. This is one fresh test after a design search. Other chosen settings need their own error allocation.

For nominal independent pumps, summing a binomial distribution of nonzero scores and then the number of positives gives the full fixed-size power. The code truncates at tail probabilities of $10^{-13}$ on each side and compares with 40,000 multinomial simulations per case at each run length, seed 318756. Agreement is within five sampling standard errors plus 0.0002. It also tests 65,536 random geometric cases in the final batch. Nominal power at mean 0.02 exceeds 99.9% and at 0.37 is negligible. A failure to reject can reflect a bright source or misalignment. A rejection would challenge this intensity-order model and could be entirely consistent with ordinary quantum optics.

The remaining physical question is whether a realistic receiver treats a whole time history as one scalar input. A counter that requires several different parts of the pulse to be present may behave differently.

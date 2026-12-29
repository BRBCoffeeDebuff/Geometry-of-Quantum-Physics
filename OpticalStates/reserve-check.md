# 40F · How to check the budget

[Reader](reserve.md) · [Mathematical note](reserve-proof.md) · [Protocol](reserve-protocol.md) · [Replay](README.md#replay)

## Numerical and exact checks

Run [reserve.py](reserve.py), which invokes [reserve_cert.py](reserve_cert.py), then [reserve_plot.py](reserve_plot.py). The checker can run alone. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. No stochastic samples. The [table](reserve-data.csv) gives the smallest starting mean, the mean required for the largest input alone, and the least hard capacity for four radii, twelve menus and four tolerances. The net column is the ideal signed mean, including in rows that permit an approximation. The asymptotic column is the coefficient multiplying $\sqrt M$. A mean above a minimum does not alone ensure that the controller has adequate tails.

For a cutoff $K$, the terms dropped in approximating the sum of full required tails beyond $K$ are at most
$$
\frac{\exp\{r^2(e-1)+4r\sqrt M\sinh(1/2)-K\}}{e-1}.
$$
This follows by Markov's inequality at argument one and $L_n(-x)\le\sum_j(nx)^j/(j!)^2\le e^{2\sqrt{nx}}$ for $x\ge0$. The code truncates individual gains **before** computing the first $K$ tails, so also allow $K$ times this bound for those tails. The table's tail column reports the bound above, before the factor $K+1$. Positive tolerances tested exceed the tail bound. The separate [directed calculation](reserve-bound.csv) avoids this truncation in all first 80 tails.

**Primary certificate.** At radius one compute each probability as $e^{-1}$ times a rational factorial and a squared rational Laguerre sum. Use complements of the exact finite lower cumulative sums to compute $T_n(k)$ through $k=80$. Bound $e^{-1}$ by its alternating series through degrees 35 and 36. Since $2<e<3$ and $\sinh(1/2)<0.53$ by the exponential series, the series tail above for $M=16$ is below $3^{11}2^{-80}$. Take maxima after bracketing and round outwards. This gives
$$
3.279346853740\le \min\mathbb E B\le3.279346853741\quad(\epsilon=0),
$$
$$
2.790360706156\le \min\mathbb E B\le2.790360706157\quad(\epsilon=0.05).
$$
At tolerance 0.05 the ninth required tail is positive and the tenth is zero. At zero tolerance a hard cap misses part of the vacuum Poisson tail for every finite choice. Other radii in the main table are numerical estimates.

**Independent dynamics.** Exponentiate the truncated displacement generator in the number basis by a phase rotation and tridiagonal eigensolve. The [grid](reserve-grid.csv) keeps menu size separate from extra levels retained. At $M=16,r=1$ just eleven extra levels gave a 0.00322 error in an individual probability and 0.00217 error in mean stock. With 53 extra levels both errors are below $10^{-14}$. On the refined grids through $M=256$ the largest absolute errors versus the analytic probabilities and mean stock were below $4.5\,10^{-14}$ and $1.8\,10^{-13}$ respectively. The mean and variance identities in the proof were also checked. These are comparisons, without a rigorous roundoff claim for direct evolution.

**Check feasibility separately.** Starting with the finite propagated matrix, intersect the quantile intervals of the required starting stock and the trimmed output number in every row. The [joint distributions check](reserve-coupling.csv) reports the probability of assignments requiring more stock than available, errors in each marginal, total variation from the original output and a mixture of two displacement phases. The largest forbidden weight is below $2.3\,10^{-16}$, marginal error below $4.5\,10^{-16}$ and phase difference below $5.6\,10^{-17}$. With zero radius all required supplies vanish. The [primary tail table](reserve-tail.csv) records which input is binding. Merely designing for number 16 yields a mean 3.10469 at zero error. That choice underestimates the requirement at gains 1, 2, 4 and 5. The classical vector addition in the proof gives neither these discrete tails nor a phase-preserving implementation.

## One prospective capacity test

Use a single calibrated mode and a source that can supply vacuum or sixteen photons. Prepare fresh identical controllers. Randomly interleave the inputs. If checking a proposed cap, calibrate the count of **every** supply at the start, including the source of the push, other populated modes and any action drawn during the interaction. An unmonitored pump invalidates the closed-system comparison. Keep all monitor outputs, including missed launches, and allow a full recovery interval. Do not condition on a detector signal.

* Primary cohort of 1,000 nominal sixteen-photon trials. A controller with stock at most eight can never give 25 or more photons on an exact trial. The reference probability is in $[0.079071492387,0.079071492388]$. Every implementation within 0.05 total variation must give this event with probability above 0.029 before loss.
* With independent thinning and calibrated efficiency at least 0.99 per photon, registering at least 25 is then at least as likely as registering a chosen 25, giving probability greater than $0.029(0.99)^{25}$. Allow a total additive bias of 0.003 in either direction for source impurities, wrong mode, dark counts, readout failures and other residual systematics. This gives probabilities at most 0.003 under the cap and at least 0.0195568 under the comparison.
* Reject the hard-cap model on **at least nine** such launches. The [exact binomial calculation](reserve-test.csv) gives size below 0.00375 and miss probability below 0.00257 under the stated alternative. Use independent trials, known calibrations and one preregistered comparison. Insufficient counts alone do not validate the controller model.
* In an additional 1,000 vacuum launches check the fraction with at least one quantum. Before loss the target is $1-e^{-1}=0.63212$ and the analogous gain probability on input 16 is 0.53074. The vacuum control checks the availability of one quantum and the calibration of the displacement. The binomial standard error of its observed fraction is at most 0.016. This is descriptive, with no second rejection. Compare to the appropriately thinned law if the monitor is imperfect.

Preparing number 16 and counting up to 25 with this efficiency and bias is demanding. Independent evidence for a hard cap is a separate challenge. This test distinguishes two apparatus claims. It does not measure a departure from quantum mechanics, and no data have been taken.

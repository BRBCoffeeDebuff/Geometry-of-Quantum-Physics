# 88E · The cost of waiting for a clearer answer

[Index](README.md) · [Prior work and test design](zzwaiting-protocol.md) · [Program](zzwaiting.py) · [Data](zzwaiting-data.csv) · [Stopping law](zzwaiting-trials.csv) · [Sample](zzwaiting-sample.csv) · [Replay](README.md#replay)

**Wait longer when the early readings are close.** With a 70/30 device at duration 4, a staged counter requests **783 photons on average** and gets 1.011% of answers wrong. Using 4,096 photons every time with the same counter gives 1.013% wrong. The saving comes with a long tail. About 7.88% of blocks reach the 5,460-photon deadline and account for 55% of all photons.

![A falling average error with staged counting and a small fraction of blocks using most of the photons](zzwaiting.png)

There is a real distinction between two promises. A small **average** error $\delta$ costs order $1/\delta$ copies with adaptive stopping. A fixed error below half on **each** nontied launch costs infinitely many copies on average over the uniform prior. Exact answers with zero error are stronger still. Even allowing the receiver to give up, it cannot make a conclusive error-free decision on a positive fraction of launches in finite time under this model.

## Lower bounds that allow quantum memory

Use [88C's binary preparation](zzcopies.md) and count requests $M$, including all unsuccessful measurements. Assume termination almost surely for the first two claims. A procedure interrupted after $n$ requests and forced to guess uniformly when unfinished can be implemented on $n$ copies. Its error is at most $\delta+\Pr(M>n)/2$. Consequently the optimal fixed-copy risk bounds the entire delay curve,

$$
 \Pr(M>n)\ge 2(R_n-\delta)_+,\qquad
 \mathbb E M\ge2\sum_{n\ge0}(R_n-\delta)_+ .
$$

Use [88D](zzlimit.md), $R_n\sim a/\sqrt n$ with $a=C/\lambda$. Sum the lower approximation $(a-\epsilon)/\sqrt n-\delta$ up to $((a-\epsilon)/\delta)^2$ and let $\epsilon$ decrease to zero. For any family meeting the average target,

$$
 \liminf_{\delta\downarrow0}\delta\,\mathbb E M\ge 2 C^2/\lambda^2 .
$$

At the primary setting this lower coefficient is numerically .249. The explicit counter has a much larger coefficient. Rate optimality alone leaves room for an improved receiver.

For a uniform conditional error bound $\eta<1/2$ compare the two possibilities $p\pm d$ at each small $d>0$. The [88C overlap](zzcopies.md) gives an optimal paired error tending to $1/2$ when $nd^2$ tends to zero. Choose a small constant $b>0$ so that at $n=\lfloor b/d^2\rfloor$ the paired error exceeds $\eta$ by a fixed amount for all sufficiently small $d$. The same interruption argument forces a positive lower bound on the paired probability of requesting more than $n$. The conditional mean averaged over that pair is at least a constant times $d^{-2}$. Integrating near zero diverges. This persists under any joint measurement. At the tie itself an always-terminating rule with both one-sided uniform guarantees would also contradict continuity of the finite-prefix probabilities as the prefix grows.

**Zero-error attempt.** Even if failure to decide is allowed, the probability of declaring label 1 by any finite request count is the expectation of one fixed effect on $v(x)^{\otimes n}$. The programmed generator is analytic in $x$ on the connected open interval. Its convergent time-ordered solution, hence the effect probability, is real analytic there. Zero average error forces this nonnegative function to vanish throughout $x>p$. Analytic continuation forces it to vanish everywhere. Repeat for label 2 and take the countable union over $n$. This rules out any finite conclusive result. Two distinct known states do permit unambiguous stopping as in the [prior comparison](zzwaiting-protocol.md). A noiseless classical meter of a continuous fraction would also change the premise.

## Matching the rate with a simple counter

Use [88B](zerotrace.md), so for $d=|x-p|$ the correct-answer probability exceeds $1/2$ by at least $k_0d$ for a fixed $k_0>0$. Take fresh batches of $n_j=4^j$ photons, $j=1,\ldots,L$. At $j<L$ decide only if the fraction differs from half by more than $t_j=\sqrt{(L-j)\log(2)/n_j}$. Otherwise request the next batch. At $L$ use majority with a fair tie break. Discard earlier votes for the decision, while charging for all of them. Set $t_L=0$.

By Hoeffding, the probability of a wrong decision in stage $j$ is at most $\exp[-2n_j(k_0d+t_j)^2]$, since reaching that stage is independent of its batch given $x$. Integrating gives at most a constant times $2^{-j}4^{-(L-j)}$. The total is $O(2^{-L})$. To reach the next batch, either $k_0 d\le2t_j$ or the observed fraction has deviated by at least $k_0d/2$. Integrating that bound gives reach probability $O((1+\sqrt{L-j})2^{-j})$. Multiplication by $4^{j+1}$ and summation give mean cost $O(2^L)$, since $\sum_{r\ge1}(1+\sqrt r)2^{-r}$ converges. Choosing the smallest $L$ that guarantees the integrated upper error target proves $O(1/\delta)$ mean and $O(1/\delta^2)$ deadline. This is an optical instance of the [known classical small-gap mechanism](zzwaiting-protocol.md).

**Broken boundary.** Replace $L-j$ by 1 at every early stage. Four identical wrong answers now stop the first batch even when the ultimate budget grows. Near a tie that event has probability close to $1/16$, so the average error has a strictly positive floor. At $L=8$ the model gives 3.24% error versus .253% with the declining boundary.

## Checks and a clock

Run **python3 -B LocalExchange/zzwaiting.py**. Conditional on an input, multiply exact binomial deferral probabilities for independent successive batches. Weight each stopping event by the cumulative requests, check normalization and integrate on both sides of the tie. Changing the quadrature from 192 to 384 nodes per side changed reported means and probabilities by less than $4\times10^{-12}$ in relative terms. A separate 100,000-block simulation at $L=6$, seed 8805, sampled each batch and obtained $778.96\pm4.51$ mean requests and $.00981\pm.00031$ error (one standard error). [The complete stopping law](zzwaiting-trials.csv) includes deadlines and earlier wrong decisions.

A clock requires an additional physical schedule. At one fully recovered heralded gate per microsecond and negligible feedback time the primary mean is .783 ms and maximum is 5.46 ms. At uniform efficiency $\eta$ a missed gate still costs one request and is assigned a fair independent guess. Replace $q$ by $.5+\eta(q-.5)$ before the binomial calculation. Verify independence, switching time, source reproducibility and all [count patterns](onecopy.md). With 100,000 independent primary blocks use simultaneous 95% Hoeffding margins of .00469 for error and 25.61 photons for the mean, plus certified calibration uncertainty. A discrepancy outside either rejects the specified algorithm and calibrated counting model. No universal delay follows from the sweep parameter.

Each extra request supplies a new prepared photon. Reading the same physical apparatus repeatedly while retaining phase would change the available information and the action budget. That distinction is the next comparison.

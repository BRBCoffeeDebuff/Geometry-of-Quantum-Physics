# 63M · A third return resolves the mixture

[Index](README.md) · [Prior work and test design](third-protocol.md) · [Program](third.py) · [Data](third-data.csv) · [Controls](third-control.csv) · [Sampling](third-steps.csv) · [Replay](README.md#replay)

A source randomly sends either an early or a late pulse. It is early 25% of the time on one device and 75% on another. Suppose we can launch matched copies but cannot tell the reader when to start a clock.

**Look for the second and third detections both one slot later than the first.** With two copies alone, the second comes one slot later with probability 18.75% on either device. With three copies the ordered event occurs 14.06% of the time on one and 4.69% on the other. The asymmetry lost in comparing two times has come back.

![The ordered triple separates the two sources. Simulated reconstruction errors decrease with sample size but can leave the physical state space](third.png)

This reflects a sharp general result for a compact pulse. **Three independent copies per trial suffice to identify any scalar one-excitation density operator up to an overall time shift. Two cannot always do so.** It takes many trials and a continuous scan in general. A density operator encodes the observable statistics of the returning wave. It need not identify how the source made the mixture.

## Read the diagonal first

Assume an independently prepared product conditional on one common shift. Let the positive trace-one operator have a decomposition $\rho=\sum_j w_j |y_j\rangle\langle y_j|$, with all modes supported on a common finite interval. The direct arrival density is $p(t)=\sum_j w_j|y_j(t)|^2$ and its mean is $m$. Count three copies directly at times $A,B,C$. Accumulate two histograms in the variable $x=A-B$, one with unit weights, one with weights $A-C$. Their expected densities are
$$
H(x)=\int p(t)p(t-x)dt,\qquad J(x)=\int(t-m)p(t)p(t-x)dt .
$$
These are $L^1$ functions by integration of absolute values, even if $p$ itself is unbounded. The same algebra as in [63L](centroid.md) applies to **the probability density itself**. With the Fourier sign $-i\omega t$, for $P=\widehat p$ and $Q=e^{im\omega}P$,
$$
\widehat H=|P|^2,\qquad \widehat J=(iP'-mP)\overline P,\qquad iQ'/Q=\widehat J/\widehat H.
$$
Start near zero with $Q(0)=1$. The solution there fixes the entire centered transform by compact support. This is [Kotlarski's repeated-measurement idea](third-protocol.md) applied to a common random arrival measured against two independent arrivals. The full two-dimensional histogram also suffices by the cited triple-correlation theorem. Here the histogram with one extra weight suffices.

## Read the remaining matrix

For fixed delay $d\ge0$ on A use two phases in the [same interferometer](fixed.md). Keep a histogram of $A-B$ weighted by the output sign, plus $i$ times that histogram at the quarter-turn setting. B travels directly. These scans need only two copies. The expected complex histogram is
$$
L_d(x)=\int r_d(t)p(t-x)dt,\qquad
r_d(t)=\sum_j w_j y_j(t)\overline{y_j(t-d)} .
$$
Each $r_d$ is integrable with norm at most one by Cauchy–Schwarz and summation. It has compact support. Fourier transformation gives $\widehat L_d=\widehat r_d\,\overline P$. Divide near zero and use uniqueness of the entire transform again. Choosing a different origin for $p$ shifts every $r_d$ by that same amount. With the centered choice all are registered together.

For almost every $t,d$, $r_d(t)$ is the kernel $\rho(t,t-d)$. The series defines the kernel in the square-integrable sense as well, by absolute summability of the rank-one operator norms in Hilbert–Schmidt space. Hermitian symmetry supplies negative delays. This recovers the full operator up to translation. A common translation can never be identified from arrival differences. The [reversed mixture](centroid.md) proves the two-copy lower bound even for arbitrary common-shift-invariant measurements. For the upper bound, two phase settings and one path delay at a time suffice. No entangling measurement is required.

The laboratory comparison uses scalar envelopes and the usual detection law. A classical random field of unit norm with independent draws gives exactly the same correlations of normalized powers and reconstructs its ordinary coherence kernel. This is a simplification of measurement requirements inside familiar physics.

## What the instruments would report

Take slots narrower than one quarter spacing and round differences to the nearest spacing. For independent trials with early probability $p_0$, score the pair and triple events described above, per launch. The predictions are $p_0(1-p_0)$ and $p_0(1-p_0)^2$. Use 10,000 triples per source. Count every failed trial as zero. Independently check preparation weights, clock skew and drift, timing resolution, false and multiple events, recovery and detection efficiency. A deviation above 0.035 on any of the [four planned rates](third-protocol.md) with bias at most 0.01 has family sampling risk at most $8e^{-12.5}$. Calibration of interferometer contrast and delay is additionally required for the off-diagonal scan.

Two [controls](third-control.csv) localize what this identifies. A common hidden early or late draw leaves all differences at zero in slot units. It breaks independence relative to the claimed mixture. Conversely a pure early pulse with independent random one-slot jitter produces **the same effective mixed state** as the independent mixture. More trials cannot distinguish these causes without another calibration.

## Replay and failure under finite counts

Run **python3 -B third.py** here, NumPy seed 6313. For separate slots of identical shape the integer version uses the direct histogram and weighted histogram to recover the diagonal probabilities by the [coefficient identity](centroid.md). It then solves a linear convolution for each matrix diagonal. The first and last occupied slots are fixed for this calculation. Empty edges must be trimmed. The program propagates the arms and the two detectors before extracting any correlations. All seven [exact examples](third-data.csv) agree with the independent formulas and the true entries within $10^{-8}$, including a transform zero and two held-out five-slot states.

For each of two stress cases, [64 independent multinomial simulations](third-steps.csv) per sample size use fresh trials per setting. From 1,000 to one million trials per setting the median Frobenius error on the five-slot rank-two example fell from 0.216 to 0.00698. **Every one of those raw five-slot estimates had a negative eigenvalue.** The fit is an unconstrained diagnostic. Do not treat it as a physical density operator without a further estimation procedure and uncertainty analysis. The infinite-data theorem supplies neither a uniform stability bound nor a finite-copy perfect decision.

Exact finite duration was decisive. A strictly positive-frequency photon has tails in time. The next test should remove that assumption before interpreting the copy count as a physical law.

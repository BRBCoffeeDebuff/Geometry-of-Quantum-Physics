# 66J · How much energy must leave a successful detector?

[Index](README.md) · [Prior work and test design](turncost-protocol.md) · [Program](turncost.py) · [Data](turncost-data.csv) · [Linear programs](turncost-check.csv) · [Scan](turncost-scan.csv) · [Trials](turncost-trials.csv) · [Replay](README.md#replay)

Can the material keep nearly all the energy of the [incoming photon](redexit.md)? There is a restriction even if the detector never reports the time. Suppose the wave can tell apart **every** pair of launches separated by any whole number of ticks. Its spectrum must cover a complete circle of timing phases evenly.

Let the display light on 60% of trials. Think of coloring the part of that circle used by the successes. To leave the least energy outside the mark we must start at zero excess energy and color the first 60% of a turn. Those same phases predict how often the display lights when we combine two consecutive launches into a single coherent input. Changing one sign can move the success rate from **90.27% to 29.73%**.

![Selecting the low frequencies gives the minimum cost. Swapping a little weight near the edge still forces a large difference.](turncost.png)

A mark without that phase sensitivity could still be genuine. It would challenge either the small energy budget or the preparation and contact assumptions. This is a conditional prediction from ordinary wave geometry. No time-of-arrival observation or postselection of successful trials is needed for the phase test.

## The units and the circle

A tick lasts $\tau$. One energy unit is $2\pi A/\tau$, where $A$ is the independently supplied energy to angular frequency ratio. Put $u=\omega\tau/(2\pi)\ge0$. The incident action distribution $\mu$ has mass one. Input delays by $j\tau$ multiply the amplitude by $e^{2\pi i j u}$ with the chosen Fourier convention. Orthogonality of all distinct integer translates means all nonconstant integer Fourier moments vanish. Equivalently, wrapping $u$ onto $[0,1)$ gives uniform mass, by density of trigonometric polynomials. This is the [standard pulse criterion](turncost-protocol.md).

Assume a stationary spectral success probability $0\le h\le1$ and a definite marked energy $d\ge0$. No borrowing from a drive or other initial store. A successful frequency satisfies $u\ge d$. Other outputs take all remaining energy. The following are per trigger, with $R$ used locally for the energy outside the mark on successful launches, unrelated to the earlier minimum adjustment.
$$
 p=\int h\,d\mu,\quad R=\int (u-d)h\,d\mu,\quad E=\int u\,d\mu .
$$
The mean on successes alone would be $R/p$. Measure the other outputs jointly with the mark or subtract the calibrated gap on the corresponding input energies. Mean incident energy alone does not separate the failure branch.

### Sharp bounds under the spectral assumptions

Wrap $u-d$ onto $x\in[0,1)$. The wrapped successful measure is $q(x)\,dx$ with $0\le q\le1$ and mass $p$, since it is dominated by the wrapped input. Every occupied higher turn costs additional energy. Therefore
$$
 R\ge\int_0^1 xq(x)\,dx\ge p^2/2 .
$$
The second inequality follows by filling the lowest phases. In particular $R/p\ge p/2$ when $p>0$. A nonzero success rate cannot use only a zero-energy exit under these assumptions.

There is a second constraint. Write $d=m+b$ with integer $m$ and $0\le b<1$. Each incident fractional part $s$ costs at least $s$. On success it costs at least $s+m+\mathbf1_{s<b}$. At most $1-b$ of the successes can avoid that extra turn. Hence
$$
 E\ge\tfrac12+mp+(p+b-1)_+ .
$$
Both lower bounds hold with equality in the spectral relaxation. Use frequencies in $[d,d+p)$ for successes, and the remaining fractional parts in $[0,1)$ for failures, at unit density. They never overlap in phase. If $d=2.25,p=.60$ this gives $E=1.70$, $R=.18$, mean deposit 1.35 and .17 in failed outputs. The separate test below uses a whole unit band above the gap for easy calibration. It minimizes only $R$. A stationary energy-resolved isometry can route the two bands. An ideal sharp acceptance is a limiting filter. No finite causal realization is asserted.

## Predicting another experiment

Let $c=\int q(x)e^{2\pi i x}\,dx$ and $c_*=\int_0^p e^{2\pi i x}\,dx=e^{i\pi p}\sin(\pi p)/\pi$. With $q_*=\mathbf1_{[0,p)}$, subtract the common phase at $p$ inside the difference. Then
$$
 |c-c_*|\le2\pi\int |x-p|\,|q-q_*|\,dx
 =2\pi\int x(q-q_*)\,dx\le2\pi(R-p^2/2).
$$
The equality uses equal masses and opposite signs on either side of the cutoff. It also shows that moving mass $a$ from below the cutoff to above it costs at least $a^2$, by filling the two nearest strips.

Compare the two normalized inputs with amplitude multipliers $(1\pm e^{2\pi i(u-d)-i\pi p})/\sqrt2$. The common phase compensation is calibrated from $d,p$. Their signed mark difference satisfies
$$
 \Delta=2\Re(e^{-i\pi p}c)\ \ge\
 2\sin(\pi p)/\pi-4\pi(R-p^2/2).
$$
The [66I](redexit.md) upper limit is the first term. At $p=.60,R\le .19$ the predicted interval is **.47980 to .60546**, rounded. A large fringe alone cannot certify low cost. Raising all the incident frequencies by a full turn keeps the fringe identical while increasing $R$ by .60.

### Failure with only five shifts

Take equal narrow uniform bands in $u-d$ from $j/5$ to $j/5+.02$, $j=0,\ldots,4$, and accept the first three. The first four Fourier moments vanish by the sum of fifth roots of unity. Five consecutive launches are orthogonal. Yet $R=.126$, below .18. At the fifth lag the overlap magnitude is .98363. Neither the energy nor the fringe inference should be extended to a whole clock from a few shifts without further proof.

## Reproduction and decision

Run **python3 -B turncost.py**, seed 66010. Independent [linear programs](turncost-check.csv) vary the frequency and branch weights in several turns at once. They reach both optima and their sum to $10^{-8}$ on aligned meshes. Off-grid gap and acceptance edges move the optima by up to .00676 in these tests. Frequency-resolved rotations of the two input sums check energy and overlap, with a [scan](turncost-scan.csv) moving weight across the edge. Moving .08 increases the cost by .0064. The [material contrast](turncost-data.csv) falls to .53057.

Verify the clock from the folded spectrum, the gap, stationarity, the absence of an additional energy supply and the residual budget independently. Bound source tails, calibration of the two coherent states, incident number, delays, losses, reset and read errors. For an imperfect clock include the errors from the folded spectral law, phase calibration and normalization in the total difference budget. In particular replacing a law by one within total variation $\epsilon$ changes each expectation in $[0,1]$ by at most $\epsilon$. Finite overlap data alone need not control that distance.

Using [the fixed comparison](turncost-protocol.md), assign one to every valid charge and zero otherwise on 10,000 independent launches per phase. Reject the joint low-cost premises for difference below .40, with combined adverse error at most .025. Hoeffding gives false rejection below $e^{-30}$ and missed rejection for uniform .60 acceptance below $e^{-1406}$, plus calibration risks. [Simulated differences](turncost-trials.csv) were .6008 at the minimum cost, .5415 after the exchange and .0056 for the uniform control. The uniform receiver has $R=.30$. These are model checks, separate from the proposed instrument test.

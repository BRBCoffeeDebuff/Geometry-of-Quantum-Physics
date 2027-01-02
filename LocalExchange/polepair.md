# 79Q · What two pole readings restore

[Index](README.md) · [Prior work and test design](polepair-protocol.md) · [Program](polepair.py) · [Data](polepair-data.csv) · [Factors](polepair-factors.csv) · [Optimization](polepair-linear.csv) · [Samples](polepair-trials.csv) · [Test](polepair-test.csv) · [Replay](README.md#replay)

**Let the source tell the meter exactly which pulse it sent.** Give the meter a different rule for every message. Can a tilted wave now pass the [spare-input test](spareinput.md)? Try two additional settings. Point the old two-path analyzer straight along the intended direction and then straight against it.

If all four measurements give their ideal values, the wave must have been aligned every time, under two conditions. Each individual wave has a definite polarization. And given its message, the meter can only become more likely to say yes as it receives more light. The second condition matters. Removing it hides a fully reversed pulse on one launch in six.

![Bounds for three observations and a counterexample with a reversed pulse on a sixth of trials](polepair.png)

## The short exact argument

Let $B,H$ be the yes rates for random two- and three-mode analyzers. Set $K=6(B-H)$, $L=3E[z(2X-1)]$ for the random two-mode experiment, and $C$ equal to the north yes rate minus the south yes rate. Use a common distribution of instructions, fixed before the choice, as in [79P](spareinput.md). The response can depend on the input but must use only the monitored share after the choice.

Any monotone probability can be implemented by drawing a uniform level and saying yes above that level of the probability curve. At fixed instruction and level this is an upper interval in the signed share $t=2q-1$, with either convention at the boundary. Include empty and full intervals as strict or inclusive endpoint cuts. Write $y$ for the absolute cutoff, $U=r_3$ for the incoming axial component and $d=1-U$.

For a cutoff $T$ the yes rate in the two-mode experiment is $b=(1-T)/2$. With the spare input it is $b^2$ by integration of $2(1-q)$. The contribution to $K$ is $k=6b(1-b)=3(1-y^2)/2$ and that to $L$ is $Uk$ by the latitude average. Thus
$$
 K-L=E[dk]\ge0 .
$$
If $C=1$ then almost every instruction answers yes at $U$ and no at $-U$. This requires $U\ge y$. If also $K=L$, each cut either has $U=1$ or $y=1$. In the latter case $U=1$ again. No assumption on a smooth density is needed.

## A sharp bound with imperfections

For any chosen $0<x<1$ define
$$
 \alpha=\frac{x^3}{2-x-x^3},\qquad \beta=\frac{2(1-x)}{x^2+x+2}.
$$
With $A=EU$ the measured means imply
$$
 \boxed{1-A\le R=(1+\alpha)\,\frac{2(K-L)}3+
 \beta(1-2K/3)+(2-\beta)(1-C).}
$$
To prove this let $c$ denote the individual pole difference. For $c=1$, we have $0\le d\le1-y$. The right side minus $d$ at the individual instruction is linear in $d$. At zero it is $\beta y^2$. At $1-y$ it is
$$
 (y-x)^2\left[(1+\alpha)y+\alpha/x^2\right]\ge0 .
$$
For $c\le0$, allow the whole interval $0\le d\le2$. At zero it is nonnegative and at two the slack is at least $\bigl(2(1+\alpha)-\beta\bigr)(1-y^2)\ge0$. Average over the instructions. Arbitrary correlations of the cutoff with the state are allowed.

Every mixture of the following three instructions attains equality for this $x$. A fully aligned wave with a zero cutoff, a wave of height $x$ with an inclusive cutoff $x$, and a fully reversed wave that always answers no. For $x=.7$ and weights .52, .40 and .08 one obtains $K=1.086,L=.9942,C=.92$ and $1-A=R=.28$. Decreasing the last coefficient even by .01 fails on the third instruction. Sharpness here concerns supporting planes, without a claim that these planes describe every attainable moment vector.

## Two ways the explanation can fail

**Leave out the pole check.** Use aligned zero-cutoff pulses two thirds of the time. On the other third reverse the wave and report a fair coin independent of intensity. This gives $K=L=1$ with $A=1/3$. The pole contrast of $2/3$ exposes it. It also misses the full ordinary angular curve.

**Leave out monotonicity.** Let $P_3(t)=(5t^3-3t)/2$. On five sixths of launches take $U=1$ with signed response $[6t-P_3(t)]/5$. This is nondecreasing and ranges from minus one to one. On the remaining sixth take $U=-1$ with response $-P_3(t)$, which is bounded but nonmonotone. At setting $z$, the reversed pulse has $t=-z$. The two signed responses average to **exactly $z$ at every angle**. The cubic has zero linear moment because $\int_{-1}^1 tP_3(t)\,dt=0$. Both signed responses are odd, so $B=.5$ and their weighted first moments give $K=L=1$ and $H=1/3$. Also $C=1$. The true $A$ is $2/3$. These records alone cannot establish monotonicity. A full scan with the third port is a different experiment.

## Test and reproducibility

Use the [79P controls and comparators](spareinput.md), preserving every monitored gate. Randomly interleave four configurations with 125,000 independent launches apiece. For the single registered choice $x=.7$, reject the joint monotone model with $A\le.8$ when the sample score is below .15. Require independent calibration of bias in this combined score to .006 including purity, setting errors, leakage and recovery. A pole error in degrees alone is insufficient for discontinuous responses. Nominal affine probability $d_0+e q_{\rm nominal}$ gives $K=L=C=e$, hence $R\le.101443$ when $e\ge.98$. This includes the usual single-photon and linear-probability predictions at that contrast. An ordinary classical linear power measurement alone predicts fractions.

For the precision calculation let $a_1=1+\alpha$, $a_2=a_1-\beta$, $a_3=2-\beta$. Each independent group of four launches contributes
$$
 \beta +2a_2(Y_2-Y_3)-2a_1 zY_2+a_3(1-X_N+X_S)
$$
with $Y_i=2X_i-1$ for random mixer size $i$. Variance is at most $8a_2^2+4a_1^2/3+a_3^2/2$ by independence and the uniform commanded $z$. The range length is at most $8a_2+4a_1+2a_3$. Bernstein's inequality using the .006 bias allowance gives [size below .00038 and miss below .00062](polepair-test.csv), excluding calibration failure. This tests the meter and preparation assumptions together.

Run `python3 -B LocalExchange/polepair.py` with [pinned versions](README.md#replay), seed 79017. The calculation checks the polynomial coefficients in rational arithmetic at 99 points and solves 36 discrete optimizations on three resolutions, including boundary atoms. Independent simulated projections on 500,000 launches per setting per case include both failures. The broken monotonicity example gives $R=.06376$ with sampling error .00489, just as persuasive as an aligned wave if the missing premise is overlooked. Only the registered score is used for the design.

The next omission to challenge is single-pulse purity. A mixed pulse can have a smaller largest share, changing the behavior of an endpoint cutoff.

# 68N · A third filter predicts the return

[Index](README.md) · [Prior work and test design](backfilter-protocol.md) · [Program](backfilter.py) · [Data](backfilter-data.csv) · [Leakage](backfilter-angles.csv) · [Optimization](backfilter-grid.csv) · [Trials](backfilter-trials.csv) · [Replay](README.md#replay)

**What can the first pass tell you about the second?** Start with light spread equally over the directions admitted by a filter P. A second filter Q passes a quarter. Send what survives straight back through P. If every direction had the same chance, a quarter of a quarter would remain. But a small set of directions common to both filters could pass perfectly every time.

A third filter M can expose that ambiguity without seeing any internal direction. Suppose it passes 74.5% when illuminated from P and also 74.5% from Q. Then the original two-pass survival is between **6.25% and 8.3911%**. Redirecting each success into a shared direction instead can give 25% with exactly the same three initial readings.

![Finite pole leakage widens the predicted transmission. A third filter constrains the surviving power on return](backfilter.png)

## First check the imperfect pole experiment

For equal-rank projectors write $R(A,B)=\mathrm{tr}(AB)/r$. If the [68M angle bound](meridians.md) is relaxed to $L$ and total transmission from the first to the second pole is at most $\delta$, use the [known projector speed limit](backfilter-protocol.md) with fixed density equal to the second pole divided by rank. At input angle $\theta$ from the first pole, transmission into the second pole obeys
$$
 \cos^2\min\{\pi/2,L(\pi/2-\theta)\}
 \le R\le
 \cos^2\max\{0,\arccos\sqrt\delta-L\theta\}.
$$
Indeed $\arccos\sqrt R$ can change by at most the integrated projector speed from either end. A proof is to differentiate the projection probability on a purification, bounding the derivative by $2\|\dot P\|\sqrt{R(1-R)}$ using the off-diagonal blocks of $\dot P$. The inequality extends to the endpoints by continuity. For a [.001 pole leak and 1% slack](backfilter-angles.csv) at $\sin^2\theta=.30$, the range is [.29095,.33483] rounded outward. Piecewise constant rates on an individual meridian reach the tabulated endpoints by steering a line from angle $\arccos\sqrt\delta$ through the candidate angle to zero. This proves sharpness on that meridian for these examples. It need not provide a smooth extension through both poles. A speed calibration over the whole path is still required.

## Removing the continuous calibration

For the new comparison specify only three equal-rank orthogonal filters, uniform illumination on the prepared subspace, and ordinary projection on a pass with no subsequent change of state. No angular speed, sphere, winding, common response for all directions or absolute action scale is needed. Use independent preparations for
$$
 c=R(P,Q),\qquad p=R(P,M),\qquad q=R(Q,M),\qquad b=p+q-1 .
$$
The held-out signal $Y$ is the total fraction from P passing **both** Q and P, referred to the initial launch. For conventional quantum measurements use the unnormalized successful operation $\rho\mapsto Q\rho Q$ on $\rho=P/r$, followed by a P measurement. Classical projection of orthonormal waves followed by power averaging gives exactly the same expression
$$
 Y=\mathrm{tr}[(PQP)^2]/r.
$$
One can replace the apparatus after the first successful Q by an operation that prepares a common direction. That is a different instrument with the same single-pass effects. In quantum theory the new successful map can be $\rho\mapsto\mathrm{tr}(Q\rho)|v\rangle\langle v|$ with $v$ common to P and Q. A passive unitary cannot by itself merge orthogonal modes into one. A reset needs a physical record or discarded degrees of freedom.

### Sharp bound from three averages

Let $X$ be uniform over the $r$ singular values of the overlap between orthonormal frames of P and Q. These are the cosines of the principal angles. Then $0\le X\le1$, $\mathbb E X^2=c$ and $\mathbb E X^4=Y$. In each principal plane $P+Q$ has eigenvalues $1+X,1-X$, dropping a null direction for a coincident line. This follows by adding and subtracting the principal vectors. Extra ambient dimensions supply zeros. The trace on M is at most the sum of the top $r$ eigenvalues, by expanding in the eigenbasis with weights in $[0,1]$ summing to $r$. Thus
$$
 b\le\mathbb E X\le\sqrt c .
$$
The familiar triple constraint has [prior equivalents](backfilter-protocol.md). At $b=\sqrt c$ equality forces all the principal angles equal. This recovers the [common transmission hypothesis](../ProjectionGeometry/README.md) for this pair from an extremal aggregate measurement.

For $0<c<1$ put $a=\max\{0,(b-c)/(1-b)\}$. Then
$$
 \boxed{ c^2\le Y\le c-(1-c)a^2. }
$$
At $c=0,1$ necessarily $Y=c$. The lower bound is Jensen. To prove the upper one, expand $(1-x)(x-a)^2(x+1+2a)\ge0$ on $[0,1]$ and average. For **any** $a\in[0,1]$ this gives
$$
 Y\le (1+2a+3a^2)c-2a(1+a)^2 b + a^2(1+2a).
$$
With the displayed choice it simplifies to the claim. When $b\ge c$, put mass $(c-a^2)/(1-a^2)$ at one and the rest at $a$. These two points have the required first two moments and saturate the polynomial inequality. Use M along the bisectors of the principal pairs. When $b<c$ use zero and one, with M attaining at least the required sum. Equal cosines $\sqrt c$ give the lower extreme. These statements of optimality refer to $c$ and a **lower bound on the sum** $p+q$, with rational multiplicities or their limits as rank grows. They need not be optimal for an externally fixed rank and unequal individually prescribed $p,q$.

In the example $c=.25,b=.49$ the upper witness has 11 shared directions and 289 with cosine $8/17$. A bisecting M has both transmissions .745. It gives $Y=.0839100346\ldots$. The lower witness has all cosines .5 and M initially gives .75 twice. Tilting each M line toward a fresh perpendicular direction with squared cosine $.745/.75$ gives both prescribed means without changing $Y$. Thus both bounds are sharp here. Some individual directions in the upper witness always pass. The mean guarantee provides no uniform bound on such a direction.

## One test including measurement error

Use $a=.5$ in the linear inequality. This relaxes the example ceiling to .085 but lets the apparatus estimate just **one** probability. Choose fresh settings with probabilities proportional to the indicated integer weights. Do not estimate the calibration numbers and select a test on the same data.

| Weight | Preparation and path | Score one for |
|---:|---|---|
| 4 | P through Q then P | Both passes |
| 11 | P through Q | A registered rejection by Q |
| 9 | P through M | Pass |
| 9 | Q through M | Pass |

All other results including unresolved attempts score zero. Require a separate rejection output, no conditioning on survival, equal input mixtures, stable projectors and identical Q behavior in the paired and single trials. Check these, path loss, detector efficiencies, spurious counts, preparation leakage and switching on independent runs. The mean score is $[4Y+11(1-c)+9(p+q)]/33\le2/3$ before error. The reset example gives $2/3+.02$. With independently bounded unconditional bias .002, reject the ideal family if the average exceeds $2/3+.01$ on 60,000 independent launches. Each error against the specified comparator is bounded by $\exp[-2(60000)(.008)^2]<.000462$. This is the only primary statistic. Violations can reveal disturbance or faulty calibration. Agreement cannot establish a unique internal mechanism.

## Reproduction and assessment

[Direct propagation](backfilter-data.csv) checks the extreme examples, identical and orthogonal filters. Another 1,500 random examples include arbitrary third filters, complex changes of basis and a $10^{-9}$ tolerance. A distinct [linear program](backfilter-grid.csv) over the distribution of cosines has error .000748 at 20 intervals and below $1.8\cdot10^{-7}$ at 1,280. A held-out grid divisible by 17 reaches the upper witness within $10^{-9}$. [12,000 simulated experiments per condition](backfilter-trials.csv) include bias extremes and pass five-standard-error checks on grouped averages, seed 68014. Those simulated counts are independent of the deterministic grid.

**Decision.** Three ordinary intensity readings bound one future survival fraction without complete knowledge of the continuous paths. The common-response premise can be tested in aggregate. A reset can defeat the prediction while preserving single-pass data. This supplies a practical distinction between two measurement operations described by standard physics. It gives no origin for a fixed payment.

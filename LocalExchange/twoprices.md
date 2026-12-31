# 64C · Why a score and its square can both miss the error

[Index](README.md) · [Prior work and test design](twoprices-protocol.md) · [Program](twoprices.py) · [Data](twoprices-data.csv) · [Feasibility](twoprices-tests.csv) · [Curve](twoprices-series.csv) · [Certificate](checks/price_triangle.py) · [Replay](README.md#replay)

The same energy reading could come from a large payment in red light or a smaller payment in blue light. Can we test a proposed fixed amount without measuring the color on each launch?

**Yes, under [64B's model](colorcost.md), if the two scores are chosen with the spectral range in mind.** A common shortcut is to use a score and its square. On a sufficiently broad spectrum a mixture of three completely different amounts can pass both comparisons exactly. The example below has no payment anywhere near the proposed amount.

![A point on the response curve falls inside the triangle of three other payments. Changing the score ratio pushes it outside](twoprices.png)

## What is being measured?

Take a single known broadband pulse. Its normalized action spectrum $P$ is supported on $[a,b]$, $0<a\le b<\infty$. There may be gaps. The Poisson mean $\mu>0$ is independently known. For a positive inverse energy $s$, compute
$$
 T_s=\frac1\mu\log\frac{R_s}{Q_s},\qquad
 R_s=\mathbb E e^{-sE},\quad Q_s=\mathbb E[\mathbf1_{N=0}e^{-sE}].
$$
These are unconditional averages. Equation (1) of [64B](colorcost.md) gives
$$
 T_s=\mathbb E H(sJ),\qquad H(t)=\int e^{-t\omega}P(d\omega).
$$
The independent silent component cancels. Check that component separately by $Q_s=e^{-\mu}$ if all the energy must accompany marks. A zero silent response at this positive score forces its absence on the tested input. In the universal model it even forces $b(q)$ of 64B to vanish identically, since a nonzero nonnegative background has transform below one at **every** positive argument.

The mean alone, even with perfect silence calibration, fixes at most $\mathbb E J=d$ for a proposed payment $d$. Unit gain and equal draws of 0.25 and 1.75 both work. With a trusted finite mean after subtracting background, one further equality $T_s=H(sd)$ fixes $J=d$ by strict convexity. A bounded test that avoids the mean needs a different argument.

## Two finite scores

Take $r>1$ with $ra>b$. Put $X(j)=H(sj)$, $Y(j)=H(rsj)$ for $j\ge0$. Then the curve $(X,Y)$ is the graph of a strictly convex function of $X$. Indeed define $m(t)=\int\omega^2 e^{-t\omega}dP/\int\omega e^{-t\omega}dP$. Its value is between $a$ and $b$. At finite $j$ both derivatives are negative and
$$
 \frac{d}{dj}\log\frac{Y'(j)}{X'(j)}
 =s[m(sj)-r m(rsj)]<0 .
$$
Since $X$ decreases, the graph slope strictly increases with $X$. Consequently **$T_s=X(d)$ and $T_{rs}=Y(d)$ together imply $J=d$ almost surely.** The ratio condition is sufficient. Some spectra work with smaller ratios.

An explicit bound uses $k=Y'(d)/X'(d)$ and the tangent gap $G(j)=Y(j)-Y(d)-k[X(j)-X(d)]$. It is strictly decreasing up to $d$ and increasing afterward. For $0<\delta\le d$,
$$
 \Pr(|J-d|\ge\delta)\le
 \frac{T_{rs}-Y(d)-k[T_s-X(d)]}{\min(G(d-\delta),G(d+\delta))}.
$$
This is sharp if only the **single tangent gap** is retained and its mean is between zero and that denominator. Put the allowed fraction on the cheaper boundary point and the rest at $d$. Separate moment intervals could improve the bound.

## A verified failure on two broad colors

Take equal action masses uniform on $[1,1.01]$ and $[20,20.01]$, $s=0.12$, $d=1$. With $r=2$, the point for unit payment lies strictly inside the triangle for payments $0.05,0.5,40$. The weights solving the two linear equations and normalization are in
$$
 (0.092295,0.092296),\quad (0.644899,0.644900),\quad
 (0.262804,0.262805).
$$
These brackets prove **existence of an exact match**, independently of grid fitting. Run **python3 -B LocalExchange/checks/price_triangle.py**. The [rational calculation](checks/price_triangle.py) encloses the band formula $H(t)=50(e^{-t}+e^{-20t})(1-e^{-0.01t})/t$ at the relevant points. It uses alternating Taylor bounds after dividing the exponent by 256, squares eight times with outward rounding, and bounds the determinant and barycentric coordinates. All signs are strict.

There is no silent transfer in this example. The two unconditional and two quiet scores agree exactly. The mixture has mean action about **10.84**, so this counterexample fails a direct mean calibration. At $r=21$ its second transform is 0.13526 against 0.03973. This change is guaranteed to forbid every alternative by the preceding proof. The gap at radius 0.5 is only 0.00719 in that case. A strict mathematical result can require high measurement precision.

## Worked primary design

Use 64B's bands, equal masses, $\mu=1$, $s=0.25$, $r=4$, $d=1$.

| Model | $R_s$ | $Q_s$ | $R_{rs}$ | $Q_{rs}$ |
|---|---:|---:|---:|---:|
| Unit payment | 0.67465 | 0.36788 | 0.44254 | 0.36788 |
| Equally 0.25 or 1.75 | 0.70844 | 0.36788 | 0.51658 | 0.36788 |
| Unit with 0.25 silent energy | 0.63377 | 0.34559 | 0.34465 | 0.28650 |

Compute simultaneous intervals for the four means. To upper bound the gap use the largest allowed $R_{rs}/Q_{rs}$ and the smallest $R_s/Q_s$, propagating any common calibration uncertainty in $\mu,d,P$. Here $k=0.88106$ and the denominator at radius 0.5 is 0.02166. Even centered exactly on the unit model, errors of 0.01 per score and otherwise exact calibrations yield a raw bound above 4, hence no useful guarantee. At 0.001 the bound is about 0.401, and at 0.0001 about 0.0401. Rejecting a particular rival is much easier than excluding all large fluctuations.

Run **python3 -B twoprices.py**. [Predictions](twoprices-data.csv), [grid feasibility](twoprices-tests.csv) and [curves](twoprices-series.csv) include the failed shortcut and the held-out ratio. The search included amounts at cent intervals outside $(0.75,1.25)$ up to 40. Absence of a grid solution proves nothing by itself. The explicit mixture was checked to $10^{-9}$ and independently certified above.

Use an independent calorimetric readout, with spectral response, zeros, count rate, missed events and dark energy calibrated. Include every trial and use a bounded bias allowance of 0.003 for each raw score. For 160,000 independent launches and a discrepancy above 0.01 on any of four planned scores, the family sampling bound for a specified model is $8e^{-15.68}$. The usual ideal coherent-state prediction is the first row in calibrated units. Classical random gains or a silent background give the other rows. No experimental readings were made.

A simpler test could use the measured spectral shape itself. We can try it if the receiver can identify exactly one recorded count.

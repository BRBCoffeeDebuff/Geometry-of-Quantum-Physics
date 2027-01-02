# 79R · Why nearby directions tell more than the poles

[Index](README.md) · [Prior work and test design](capwindow-protocol.md) · [Program](capwindow.py) · [Data](capwindow-data.csv) · [Integration](capwindow-integration.csv) · [Scan](capwindow-scan.csv) · [Family](capwindow-curve.csv) · [Samples](capwindow-trials.csv) · [Design](capwindow-test.csv) · [Replay](README.md#replay)

**Pointing straight at the source can be misleading. Pointing nearly straight at it can be more informative.** Give the receiver the [same privileges as before](polepair.md), including a message from the source that can change the response on every launch. Also let each individual pulse contain mutually incoherent components. It may have no preferred direction at all.

One receiver now passes the previous four readings with only 76% mean axial polarization. Its exceptionally weak pulses answer yes only when the analyzer is exactly aligned. Looking just to one side reveals them. Sampling two small regions replaces the purity assumption, at a large price in precision.

![A mixed pulse exploits the endpoint test. The guaranteed deficit and an adverse example both decay as the cube root of a small contrast discrepancy.](capwindow.png)

## How the old test fails

* With probability $3/4$, send a pure aligned wave and answer yes at monitored shares of at least $1/3$.
* Otherwise send a wave polarized just 4% along the axis and use a cutoff of .52. Its available share runs from .48 to .52. It reaches .52 only at exact alignment in the ordinary analyzer.

Both instructions pass the two poles. The first contributes $2/3$ yes under a random two-mode analyzer and $4/9$ under a random three-mode analyzer with an empty last input. The second contributes zero to both averages, since one isolated point has zero area. Hence $B=1/2,H=1/3$ and the signed two-mode slope $L=1$. Nevertheless $A=.75+.25(.04)=.76$. In the top 15% of directions it misses one in four launches, compared with 7.5% in the ideal law. This counterexample concerns the four summaries. Its full angular curve is quite different.

## What measurements suffice

Prepare a two-path field of fixed positive total action, with a positive semidefinite coherence matrix of trace one in these units. Its Stokes vector is $\rho v$, $0\le\rho\le1$, $|v|=1$, $u=v_3$. Set $A=E[\rho u]$. A common complex mixer acts on every component. As in [79P](spareinput.md), only one output is monitored, the spare input is empty, and $B,H$ are yes fractions for random mixers of sizes two and three. All choices are independent of the instructions. Conditional on any instruction the probability may be any nondecreasing function of the monitored fraction, unchanged across all configurations.

Write $X$ for a yes flag. In the two-mode experiment $z=n_3$ is the height of the analyzer axis $n$. Define
$$
 K=6(B-H),\qquad L=3E_2[z(2X-1)],\qquad \Delta=K-L .
$$
Choose $0<a\le1/2$. For two more runs choose $n$ uniformly in a north cap $z\ge1-2a$ and a south cap $z\le-1+2a^2$. Let $E_N$ be the conditional probability of **no** in the north and $E_S$ that of **yes** in the south. Both are actual experimental configurations, with every launch retained. Then
$$
 \boxed{\quad \Delta\ge0,\qquad 1-A\le \frac{\Delta}{3a^2}+2(E_N+E_S).\quad}
$$
In particular, if the ordinary angular curve is ideal and $H=1/3$, then $A=1$. This forces fully polarized, perfectly aligned inputs on almost every launch, despite the arbitrary correlated instructions. No proof that the laboratory implements such an input model follows from this implication.

## Proof

Resolve a monotone probability into random upper intervals as in [79Q](polepair.md), keeping the boundary convention. For one instruction the two-mode fraction is
$$
 q=(1+\rho\, n\cdot v)/2 .
$$
For $\rho>0$ it is uniform on $[\ell,h]$ with $h=(1+\rho)/2$, $\ell=1-h$. Consider first a threshold $\ell<T<h$, with yes area $b=(h-T)/\rho$. Its contribution to $L$ is $6u b(1-b)$ by averaging each circle around $v$. The three-mode mixer gives the distribution of $cq$ with independent density $2c$ for the power transmission $c$. This decomposition of a random row works for any coherence matrix supported on the original two modes. The drop in yes rate is
$$
 b-H_{\rm instruction}
 =\frac{1}{\rho}\int_T^h (T/q)^2dq=\frac{bT}{h}.
$$
As a result the individual contribution to $\Delta$ is
$$
 g=6\left[(1-u)b(1-b)+\frac{1-\rho}{1+\rho}b^2\right]\ge0 .
$$
The first term measures direction error. The second measures unresolved polarization. Notice the square of the yes area in the second term. If $b=0$ or $1$, including the constant-share case $\rho=0$, the slope vanishes and diversion cannot increase the monitored response. Then $g\ge0$ still holds, even when the displayed equality for $g$ need not.

For each instruction, north misses are at least $(1-b/a)_+$ and south positives at least $(1-(1-b)/a^2)_+$ since the whole sphere contains only area $b$ of yes and area $1-b$ of no. This covers $b=0,1$ immediately since $1-\rho u\le2$.

For the interior put $r=\min(1,b/a,(1-b)/a^2)$. We have $2b(1-b)/a^2\ge r$. Indeed on the lower half $2b(1-b)\ge b$, and on the upper half it is at least $1-b$. Also $2b^2/[(1+\rho)a^2]\ge r^2$. Therefore
$$
 g/(3a^2)\ \ge\ \rho(1-u)r+(1-\rho)r^2 .
$$
Subtract this from $1-\rho u=\rho(1-u)+(1-\rho)$. The difference is at most $2(1-r)$, covered by twice the sum of the cap errors above. Average to finish. This argument uses no smoothness or uniform lower bound on the purity. Dropping the south term fails for a reversed pulse that always says yes.

## Why the precision gets expensive

For an ideal ordinary angular curve $E_N=a/2$, $E_S=a^2/2$. The bound becomes $\Delta/(3a^2)+a+a^2$. Letting $a$ tend to zero at $\Delta=0$ proves the exact result. For small positive $\Delta$, choosing $a=(2\Delta/3)^{1/3}$ gives an error of order $\Delta^{1/3}$. This describes a family of population bounds. Set the cap size before testing data.

**No better exponent is possible with this information.** Draw $b$ uniformly on $[0,1]$ and take $v$ along the axis. For $b<w$ set $\rho=.2$, otherwise take $\rho=1$. Choose threshold $T=h-\rho b$ for the pulse. An ordinary analyzer answers yes exactly when $b\ge(1-z)/2$, giving the entire ideal curve. But
$$
 1-A=.8w,\qquad \Delta=6(2/3)\int_0^w b^2\,db=4w^3/3.
$$
For $w=.03$, losing 2.4 percentage points of alignment shifts the extra yes rate by just **six parts per million**. The [simulation](capwindow-trials.csv) is much too small to resolve this example. The result follows from the integral. The power law concerns the ordinary curve plus the single spare-input mean. It need not apply to additional controlled measurements.

## One fixed test

Use the [same measurement controls and photon comparison](spareinput.md) with the cap choices included. Set $a=.15$ and $c_0=1/(3a^2)$. Take 15 million independent launches at each random mixer size and 200,000 per cap, with the same stationary preparation. Reject this model with $A\le2/3$ when the measured right side falls below .26. Absolute systematic error in the combined score must be bounded independently by .009. In particular a bias of .0001 in $H$ alone consumes almost all the allowance. Calibrate mixing on each active internal mode, the empty input, exposure timing, and any change in response or missed gates. Count a monitored mark on every pattern that contains one, keeping blanks and coincidences. A nominal affine response $d_0+e q_{\rm nominal}$ gives zero gap and a score $2(1-e)+e(a+a^2)\le.190775$ at contrast $e\ge.99$.

The estimator uses $3c_0[(1-z)Y_2-Y_3]$ with signed records and twice each cap error rate. Scale the sum by the 15-million sample size. Its independent summands have total variance at most $15\,000\,000(21c_0^2+150)$ since $E(1-z)^2=4/3$ and the sample size ratio is 75. Centered magnitudes are bounded by $\max(18c_0,150)$. Bernstein's inequality at deviations $1/3-.26-.009$ and $.26-.009-.190775$ gives [size below .00149 and miss below .00332](capwindow-test.csv), excluding calibration failure. This 30.4-million launch design pays for a weaker assumption. It is not a recommendation to collect these data before validating the apparatus.

## Checks and decision

Run `python3 -B LocalExchange/capwindow.py` in the [pinned environment](README.md#replay), seed 79018. The program uses complex random rows and sums two orthogonal eigenmode powers. It checks 80 adaptive integrations and 1.2 million pointwise parameter triples. The 560,000 independent launches per case per configuration check the raw probabilities. They are separate from the design budget. Omitting the south bound fails on 2,085 of the 200,000 draws at $a=.15$. The [79Q reversed nonmonotone control](polepair.md) passes the ordinary angles and the extra mean despite $A=2/3$.

**Keep the geometric implication and the counterexamples.** Ordinary optics computes the nominal answer directly. This construction constrains an extra classical receiver model and has not simplified that prediction. For an aligned pure wave with an ideal angular law, [79F](movetheanswer.md) already fixes the mean fraction that has to change pads at one third, if the final amount must all be on one pad. What would it take to move it in space and time?

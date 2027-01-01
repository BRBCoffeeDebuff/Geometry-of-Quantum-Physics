# 82K · Just add the two readings

[Index](README.md) · [Prior work and test design](justadd-protocol.md) · [Program](justadd.py) · [Data](justadd-data.csv) · [Checks](justadd-checks.csv) · [Gaussian](justadd-gaussian.csv) · [Tilt](justadd-tilt.csv) · [Trials](justadd-trials.csv) · [Replay](README.md#replay)

Take two independent readings. Keep just their sum. Nothing else needs to be added.

**If the sum preserves all information about which of two lights was used, one payment size follows under the conditions below.** At first this looks implausible. For example, whenever the evidence for brighter light multiplies by a fixed factor with each unit of reading, the sum automatically suffices. Even a continuous range of readings can work that way. The key question is whether that evidence law can come from the *same meter* measuring one contribution or two.

Suppose the full possible spread of each meter error is half a unit. A one-unit payment is just large enough. At total count three the noisy sum lies between three and four units after the error baseline is subtracted. At count four it lies between four and five. Touching at four is harmless for continuous error. Making the error a little wider introduces ambiguity. It can take a very accurate experiment to see the difference.

![Information lost by adding two readings with triangular errors, and an exact match caused by a steady payment under Gaussian errors](justadd.png)

## The ordinary sum theorem

Let $P$ be any law on finite nonnegative amounts with $0$ in its closed support. Let $Q=P*P$. The same independent additive error $J$ with density positive almost everywhere in $(0,w)$ and zero outside $[0,w]$, $w>0$, gives measured laws $A=P*J$ and $B=Q*J$. Both readings come independently from the same setting. Use the [ordinary classical affinity](equalchange.md).

Then
$$
 \rho(A*A,B*B)=\rho(A,B)^2
 \quad\Longleftrightarrow\quad
 P=\delta_0\quad\text{or}\quad P=\mathcal L(b\,\mathrm{Poisson}(\lambda)),
 \quad \lambda>0,\quad b\ge2w .
$$
There is no additional error on the sum. The two sides of the measured equality are the overlap of the totals and the overlap of the separate pairs. No samples of underlying sharp amounts, empty indicators, rate parameter fits or infinite intensity limits occur in the criterion.

## Proof

**Reduction.** By [82J, step 1](noisysum.md), valid with zero added width, $A,B$ are equivalent and $f=dB/dA$ satisfies
$$
 f(y)f(z)=H(y+z)
$$
almost everywhere on $D\times D$ in Lebesgue measure, where $S=\operatorname{supp}P$ and $D=S+(0,w)$. Each interval $x+(0,w)$ with $x\in S$ has positive density almost everywhere. We show $f$ is constant almost everywhere on each such interval. Once shown, [82J, steps 2 and 3](noisysum.md) apply directly. Indeed, write that constant as $\ell(x)$. Cancelling the common noise gives $Q=\ell P$. Averaging $H$ over the two errors gives the product condition for $\ell$ at fixed raw sum. The [exact classification](hiddencount.md) and the width $2w$ then give the result. Conversely spacing $b\ge2w$ reveals the total count and makes the pair likelihood a function of the sum.

**Case 1. Zero is isolated in $S$.** There is a dim atom $a>0$ at zero. On an initial open interval the measured density ratio is $a^2/a=a$. Fix a sufficiently small shift $h$ and compare the products at $(y+h,z)$ and $(y,z+h)$. For almost every admissible pair their right sides coincide. Taking $z,z+h$ in that initial interval gives $f(y+h)=f(y)$ almost everywhere where both points belong to $D$. This holds for every sufficiently small fixed $h$. By Fubini any subinterval of $D$ shorter than the allowed shift has equal values for almost every pair of its points. Overlapping such intervals gives the desired constancy.

**Case 2. Positive support points approach zero.** Equality of closed measured supports gives
$$
 C=S+[0,w]=S+S+[0,w]=C+S .
$$
The sums are closed because the sets are closed and nonnegative. Thus $C$ contains $[0,w]$ and all its successive translates by any fixed positive $s\in S$ smaller than $w$. It is the whole half-line. The open set $D$ misses at most countably many positive points. In fact if $y>0$ is missed, $(y-w,y)$ contains no point of $S$. For $y\ge w$ that interval must be an entire gap of length $w$ between support points, since no gap can exceed $w$. Gaps are disjoint. Points below $w$ are covered by the origin.

The product condition now gives $f(y)=L e^{cy}$ almost everywhere for constants $L>0,c\in\mathbb R$. Here is a short version of the [Cauchy–Pexider argument](justadd-protocol.md). For each $h>0$, comparing $(y+h,z)$ with $(y,z+h)$ shows the log difference at shift $h$ is constant almost everywhere. Its value is a measurable function of $h$, as seen by averaging its arctangent over $1<y<2$ and undoing the arctangent. Two successive shifts show additivity, so the value is $ch$ by the measurable Cauchy theorem. Fubini leaves $\log f(y)-cy$ constant for almost every pair of points. The bright law strictly increases some bounded increasing expectation, for instance that of $1-e^{-y}$, by adding an independent nonzero amount. An exponential tilt with $c\le0$ cannot do this by the covariance inequality. Thus $c>0$.

**A bounded error rules out that tilt.** Write $p(s)=E_P e^{-sX}$, $j(s)=E_J e^{-sZ}$. Tilting implies
$$
 p(s)^2 j(s)=L\,p(s-c)j(s-c). \tag{1}
$$
Both transforms are entire. For $j$ this follows from boundedness. For $p$ start at $s=0$ and use (1) successively at $0,-c,-2c,\ldots$ as an identity of nonnegative integrals. This gives all positive exponential moments, hence analyticity on every bounded disk. The identity extends to all complex $s$.

The bounded nonconstant error has a complex transform zero. For completeness, if it had none, $j=e^g$ with entire $g(0)=0$, by integrating $j'/j$. On $|s|=R$ the real part of $g$ is at most $wR$ and has mean zero. Its mean absolute value is therefore at most $2wR$. The Fourier coefficient of order $k\ge1$ of this real part equals half the $k$th Taylor coefficient of $g$ times $R^k$. Sending $R$ to infinity kills every coefficient of degree at least two. This contradicts $g''(0)=\operatorname{Var}Z>0$.

Take such a zero $z$. Applying (1) successively gives
$$
 p(z+kc)j(z+kc)=0\qquad k=1,2,\ldots .
$$
This is impossible. For any nonnegative law with zero in its support, reweighting by $e^{-tX}$ concentrates it at zero as $t\to\infty$. For $X\ge\epsilon$ compare its weight with that below $\epsilon/2$. Thus for each fixed real $u$, $p(t+iu)/p(t)\to1$, and the same holds for $j$. Neither factor can vanish far enough to the right at that height. This excludes case 2 and completes the proof.

## The assumptions each matter

* **Wrong intensity law.** For a bounded density $J$ write $J_c$ for its reweighting proportional to $e^{cy}$. Set $P=J_{-c}$ and $Q=J_c$, $c>0$. Then $P*J$ tilted by $c$ is $J*Q$, since tilting distributes across independent sums. These continuous laws pass the overlap test exactly. But $Q$ is supported on $[0,w]$ while the doubled dim law reaches $2w$. Check the independent relation $A*A=B*J$ as well as the overlap.
* **No error.** At $w=0$, exact counts for incommensurate payments can be recovered as in [82H](hiddencount.md). A unit Poisson step at dim rate one still gives the pair affinity $\exp[-(\sqrt2-1)^2]$. The uniqueness assertion fails.
* **No access to the bottom of the range.** The [two-point example](noisysum.md) passes with sufficiently small error and no lower edge at zero.
* **Gaussian readout.** With $J$ centered Gaussian of variance $\tau^2>0$, the positive densities give a global exponential tilt if equality holds. The same shift proof applies on the real line. Now $\log j(s)=\tau^2 s^2/2$, while $\log p(s)/s\to-\inf S$ by upper and lower exponential bounds as $s\to+\infty$. Taking logs in (1) and dividing by $s$ requires $\inf S=\tau^2 c$. Thus a nontrivial signal with zero lower edge cannot pass, even for one size. But a deterministic increment $d=\tau^2 c$ plus $b\,\mathrm{Poisson}(\lambda)$ **does** pass when $c=\log(2)/b$. Tilting the Gaussian shifts its mean by $d$ and tilting the Poisson law doubles its rate. The offset must be paid again at the bright setting. This failure combines Gaussian tails with a changed lower edge. A fixed electronic baseline common to the settings cannot do this.

## Numerical checks and the smallest control here

Run `python3 LocalExchange/justadd.py` in the [recorded environment](README.md#replay). For triangular error use spline densities for integer and half-integer payments and inclusion–exclusion for a continuous uniform input on $[0,1]$. Integrate between knots with 56 and 112 Gauss nodes. An independent grid convolution at spacing 0.0002 uses a probability recursion and direct self-convolution. The largest difference on nine checks is below $9\times10^{-9}$ against a $10^{-6}$ target. Each Poisson tail beyond count 32 is below $10^{-17}$. At $w=0.5$ the increases in overlap are zero for one size, 0.002518 for sizes 1 and 1.5 and 0.054560 for uniform input. The apparent $10^{-7}$ near the boundary at 0.52 is below the requested absolute tolerance. The analytic strict inequality decides the sign.

For the Gaussian control the grid is refined from 1/32 to 1/64 and checked against the exact exponential likelihood at the predicted offset. Instrumentally, inject independent dim pulses at calibrated mean count one, unit payment, Gaussian readout standard deviation 0.8 and independently zeroed baseline. Record every pair. A summed reading above two occurs with probability 0.477247 for zero offset and 0.672917 for $d=0.443614$. Reject zero offset above a fraction 0.575082 for this one prespecified test. With absolute bias at most 0.005 in each prediction, the bounded trial mean and Hoeffding's inequality give 268 independent dim pairs for 1% size and at least 99% power. Exact probabilities use Gaussian tails averaged over independent Poisson counts. The repeated simulations use seed 82011 and 30,000 trials per model. Bright predictions 0.804685 and 0.961285 are held out. Source power errors, baseline drift and missed pairs could imitate a steady contribution. This diagnoses the specific offset and does not establish sufficiency.

The simpler experiment has a more demanding proof. Geometrically, independent experiments multiply overlaps. Preserving that product when only a total is retained is a separate physical premise. Neither the measured comparison nor the rigidity theorem states why a source would realize it. The next question is whether an independently calibrated wave experiment forces the same equality.

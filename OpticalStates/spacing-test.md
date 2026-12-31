# 38Q · Thirteen positive inputs and one empty flag

[Reader](spacing.md) · [Theorem](spacing-proof.md) · [Precommitment](spacing-protocol.md) · [Numerical audit](spacing-check.md) · [Input weights](spacing-weights.csv) · [Decision](spacing-test.csv)

## A comparison with a fixed apparatus

Use two independently addressable modes and implement the coupling proportional to $G=n_1+s n_2$ with $s=\sqrt2$ nominal, in units of the first mode's shift. On each launch draw $|j,0\rangle$ for one of $j=1,\ldots,12$ or $|0,1\rangle$ from the specified distribution below. No superposition or label supplied to the readout. Additional calibration runs check the vacuum return. All primary inputs are nonempty. The observable is the fraction of launches reporting empty, without selection.

* An ideal two-mode vacuum projection, or swapping both modes into matched oscillators and projecting there, gives zero. A known-input classical processor could reproduce this particular rate trivially. Separate mode clocks do so too. Calibrate the vacuum response independently.
* A common static pointer in the [model](spacing-proof.md) with span at most $2\pi$ has an unavoidable positive rate. The test concerns the implementation of the empty test. A device with the assigned weights already uses two specified number operators.

## Derivation without fitting a pointer

Recenter the pointer's support within $[-\pi,\pi]$. This preserves $b(q)=|F(q)|^2$. For $1<s<2$ the cosine series on this interval is
$$
\cos(st)=c+\sum_{j=1}^\infty a_j\cos(jt),\qquad
c=\frac{\sin(\pi s)}{\pi s},\qquad
a_j=\frac{2s(-1)^j\sin(\pi s)}{\pi(s^2-j^2)} .
$$
Integrate against the cosines to get the coefficients. They are absolutely summable, so the continuous even periodic extension agrees even at the endpoints. For $K\ge1$ all omitted terms have the same sign at $\pi$. Thus their absolute tail is exactly
$$
R_K=\left|\cos(\pi s)-c-\sum_{j=1}^K(-1)^ja_j\right|.
$$
Integrate against the unknown centered pointer law and use $|\operatorname{Re}F|\le\sqrt b$. It follows that
$$
\sqrt{b(s)}+\sum_{j=1}^K |a_j|\sqrt{b(j)}\ge (|c|-R_K)_+ .
$$
Set $Z=1+\sum |a_j|$ through $K$, choose $s$ with probability $1/Z$ and $j$ with probability $|a_j|/Z$. Squaring the weighted mean and applying Cauchy–Schwarz gives the pooled false-blank floor
$$
\overline b\ge ((|c|-R_K)_+/Z)^2 .
$$
For the frozen $K=12$ we have $|c|=0.21695429\ldots$, $R_K=0.06968598\ldots$, $Z=2.61664733\ldots$ and the lower bound is $0.00316758\ldots$. The decision rounds the floor down to 0.0031. For example the conservative intervals $|c|>0.2169$, $R_K<0.0698$, $Z<2.617$ suffice. These follow by inserting $3.14159265<\pi<3.14159266$, $1.41421356<s<1.41421357$ and evaluating sine and cosine about $3\pi/2$ with the alternating terms through degree eight and next-term errors. The much tighter numerical optimization does not set the threshold. For $K=1,2,3$ this tail argument gives zero.

## Decision and calibration

Require independent preparation and randomization from the same distribution each time. Allow 0.0003 adverse probability bias per hypothesis including vacuum acceptance errors, imperfect inputs, detector errors, drift and miscalibrated phase. At 13,781 launches compare to the midpoint 0.00155. At least 22 false blanks challenge the ideal zero-error implementation. A count of 21 or fewer challenge the one-turn pointer. With $D(h\Vert p)=h\log(h/p)+(1-h)\log((1-h)/(1-p))$ the one-sided binomial Chernoff bounds are $\exp[-nD(h\Vert p)]$ at $p=0.0003,0.0028$. Both are below 0.01. The [decision table](spacing-test.csv) also records the binomial tails. Require a decision under both assignments of missing outcomes and add calibration failure probability separately. These are two benchmark exclusions, not evidence favoring one over all alternatives.

Measure conditional phase per excitation and the full supported span independently, for example by known generator control limits plus phase scans. A few successful settings alone do not certify a support bound. Include a guard band for the first shift and verify additivity through twelve. In centered units $|b'(q)|\le2\pi$ from differentiating the characteristic function. A worst-case error below $1.5\times10^{-5}$ in each realized input value costs less than 0.000095 in rate. The remaining approximately 0.0002 would have to cover all preparation, weight, projection and recovery errors. These are demanding requirements without measured feasibility. An engineered simulator could encode the stated inputs as calibrated levels. This would test the apparatus mathematics only. If unbounded extra couplings or unreliable readout cannot be excluded, the comparison is inconclusive.

The other degrees, clock sizes and ratios are diagnostic. A finite test never establishes an irrational number, exact spectral spacing or a difference from quantum mechanics.

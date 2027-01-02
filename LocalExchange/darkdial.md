# 89E · One port dark at every whole step

[Index](README.md) · [Prior work and test design](darkdial-protocol.md) · [Program](darkdial.py) · [Data](darkdial-data.csv) · [Paths](darkdial-paths.csv) · [Scan](darkdial-scan.csv) · [Controls](darkdial-trials.csv) · [Replay](README.md#replay)

**Build a port that goes dark on whole steps.** Give the same wave several paths, each with its own delay, and recombine them. Arrange cancellation at shifts of zero, one, two and three calibrated units. Five different delays suffice. Four cannot work unless the port is always dark. Once the interference is arranged correctly, the same output responds to **every** intermediate shift.

The catch is scale. With at most half a cycle of relative phase per unit, even the best five-path design responds at the middle half step on only about one launch in 2,018. A missing warning on a short run tells us little. The plot shows why the hardest gap in this design lies in the middle.

![Three gaps tested by one dark output and the decline in the best minimum probability as the cap grows](darkdial.png)

This uses a single fixed program on each fresh launch. It needs many coherent paths sharing that launch. In [89C](shortangles.md) the observer gets separate cosine probabilities on different launches. Here the amplitudes are added **before** detection, creating cross terms. That change of apparatus is essential.

## Model and results

The unknown dimensionless frequency change x lies in $[0,M]$, with integer $M\ge1$. A known scale $\Omega$ converts delay t to $\theta=\Omega t$. The experiment applies one parallel phase operation $e^{ixG}$ to any prepared state, with any fixed output measurement. The eigenvalues of G are the available dimensionless delays. Their spread is at most $W$, where $0<W<2\pi$. Common delay is unobservable, so use $[-W/2,W/2]$. A laboratory can shift these values to nonnegative waits. The phase convention changes by complex conjugation if delays use a negative exponent.

Call an output **dark** if its probability p vanishes at every integer in range. The signal and the reference paths must remain mutually coherent. Unknown paths, intermediate rotations interleaved with the shift, feed-forward from a measurement of x and nonlinear phases are outside this model.

* The minimum number of populated distinct delays for a nontrivial dark event is **M+2**, for every M. One such port detects all nonintegral shifts in the interval with positive probability.
* Let $M=2n-1$ be odd and $a=\cos(W/4)$. Define the ordinary approximation error
$$
 L=\min_{\deg Q<n}\ \max_{a\le t\le1}|1-t Q(t^2)|.
$$
Then the best possible **minimum** dark probability at the M half steps is $L^2$. An optimal design uses only M+2 delays and satisfies
$$
 p(x)\ \ge\ L^2\sin^2(\pi x)\qquad (0\le x\le M).
$$
Equality holds at the center. For a common unknown mixture, the right side averages. In particular, the mass at distance at least $\delta\in(0,1/2]$ from the nearest integer cannot exceed $\mathbb E p(X)/(L^2\sin^2(\pi\delta))$.

The minimum count and the lower envelope have different scopes. For even ceilings we give a construction and bounds below, leaving sharp sensitivity open here.

### Worked example

For M=1 approximate 1 by a multiple of t. Equal and opposite errors at a and 1 give $L=(1-a)/(1+a)=\tan^2(W/8)$. Delays are $-W/2,0,W/2$. The input path probabilities are $1/[2(1+a)],a/(1+a),1/[2(1+a)]$. Set the center path to opposite sign at readout and center the dial at $x=1/2$. The port amplitude is
$$
 \frac{\cos((x-1/2)W/2)-a}{1+a}.
$$
At $W=\pi$ the halfway probability is about .02944. This calculation is also the shortest conventional prediction for that device.

## Why fewer paths cannot work

Purify the input and absorb any ancillary systems into the probe. Write $v_x=\sum_l e^{i\theta_l x}v_l$ with mutually orthogonal populated spectral components. For an output effect $0\le E\le I$, the probability is $\|E^{1/2}v_x\|^2$. A dark event requires $E^{1/2}v_k=0$ for integers $0\le k\le M$. With at most $M+1$ distinct delays the corresponding Vandermonde columns in $z_l=e^{i\theta_l}$ are independent since the arc is shorter than one full turn. Every $E^{1/2}v_l$ must vanish. This argument counts distinct phase values, so duplicating an arm cannot help.

With $M+2$ delays equally spaced by $b=W/(M+1)$, expand the polynomial $\prod_{k=0}^M(z-e^{ibk})$ at $z=e^{ibx}$. Normalize the coefficients to have absolute sum one. Its only zeros in range are the desired integers, since $bM<2\pi$. For any complex coefficients c with $\sum|c_l|=1$, prepare amplitudes $\sqrt{|c_l|}$ and project onto a unit vector with conjugate components $\sqrt{|c_l|}e^{i\arg c_l}$. The resulting port amplitude is $\sum c_l e^{i\theta_l x}$. This realizes the polynomial up to a common phase and proves sufficiency.

## Why the odd-ceiling optimum is a familiar polynomial error

**Upper bound.** Put $h=M/2$. Subtract any linear combination of the vectors $v_k$ from $v_h$ before applying $E^{1/2}$. Its output is unchanged while $E^{1/2}$ is a contraction. By the spectral theorem,
$$
 \sqrt{p(h)}\le
 \max_{|\theta|\le W/2}\left|1-\sum_{k=0}^M b_k e^{i(k-h)\theta}\right|
$$
for any $b_k$. Taking real parts and averaging under reflection cannot increase the uniform error. The resulting basis consists of $\cos((j+1/2)\theta)$, $0\le j<n$. For $t=\cos(\theta/2)$ this is the odd Chebyshev basis $T_{2j+1}(t)$. Thus even unlimited parallel paths give at most $L^2$ at the central half step.

**Attainment at the center.** The classical sign approximation on $[-1,-a]\cup[a,1]$ is exactly this problem by odd symmetry. The weighted polynomial system is a Chebyshev system on $[a,1]$, since t is positive and $t^2$ increases. By the classical alternation theorem the optimal residual takes alternating values $\pm L$ on $n+1$ ordered points $t_i$. Both endpoints occur, since the derivative of the odd polynomial has at most $n-1$ positive roots unless constant, and the zero polynomial can be improved. There are exactly $n-1$ internal stationary points.

Choose signed weights
$$
 \lambda_i=\frac{C}{t_i\prod_{j\ne i}(t_i^2-t_j^2)}
$$
with $\sum|\lambda_i|=1$ and signs aligned with the residual. Polynomial interpolation at the $t_i^2$ gives $\sum\lambda_i t_i Q(t_i^2)=0$ for every $\deg Q<n$ by comparing leading coefficients. Consequently $\sum\lambda_i=L$. Split each weight evenly between $\theta=\pm 2\arccos(t_i)$, keeping the zero delay once. This gives $2n+1=M+2$ delays with signed coefficients $s_l$. Use the centered amplitude
$$
 F(x)=\sum_l s_l e^{i\theta_l(x-h)}.
$$
The shift by h is a fixed reference phase. The integer amplitudes vanish by the same polynomial conditions and $F(h)=L$.

**Which gap is hardest?** A useful extra step is needed because an optimum at one point need not be good at another. For any symmetric set of $M+2$ distinct delays inside $(-\pi,\pi)$ let $D(z)=\prod_l(z-z_l)$. The dark amplitude coefficients in the uncentered basis are proportional to $1/D'(z_l)$ by polynomial interpolation and the one-dimensional null space. Thus the response magnitude off the grid is proportional to
$$
 |\sin(\pi x)|\, H(x),\qquad
 H(x)=\int_0^\infty\frac{u^x}{\prod_l(u+z_l)}\,du.
$$
To see this, integrate the principal branch of $z^x/D(z)$ around a slit on the negative axis. The residues sum to $\sum_l z_l^x/D'(z_l)$. The two banks have a jump $2i\sin(\pi x)u^x$ up to orientation. The outer circle vanishes for $x<M+1$, the inner for $x>-1$. The omitted common factor in magnitude is independent of x.

Conjugate pairs make the denominator positive on $u>0$, with a factor $u+1$ if needed. The product is reciprocal, so $u\mapsto1/u$ gives $H(M-x)=H(x)$. Differentiating twice puts $(\log u)^2$ in the positive integrand, giving strict convexity. Thus H is minimized at h. In the odd case $|\sin(\pi h)|=1$. The central optimum automatically covers **all** half steps and gives the stated envelope between them. For even M the closest two half steps are weakest for symmetric minimal designs. Extending an even range by one integer gives a feasible lower bound from the odd optimum at $M+1$, while restricting to the first $M-1$ gives an upper bound. These arguments alone do not make symmetric minimal designs optimal for even M.

**Growth with range.** By [Eremenko and Yuditskii, Thm. 1](https://arxiv.org/pdf/math/0604324#page=2), J. Anal. Math. 101 (2007), for fixed $0<a<1$ and $m=n-1\to\infty$,
$$
 L^2\sim\frac{(1-a)^2}{\pi a\,m}\left(\frac{1-a}{1+a}\right)^{2m}.
$$
The exponential loss is a property of this approximation problem. Zero width leaves no signal. At a full cycle two paths separated by $2\pi$ produce $\sin^2(\pi x)$ and the shorter-arc rank argument fails. The path threshold is discontinuous there.

## What could be measured

For a first programmable check use M=3 and $W=\pi$. The [settings table](darkdial-paths.csv) gives input probabilities and readout signs. Apply the known reference phases $-\theta_l M/2$. Send one coherent probe at a time and record both the dark event and all other outcomes on every trigger. Compare unknown draws confined to integers against draws confined to halfway values. The ideal halfway floor is .00049548. At least one event in 6,045 independent launches separates the two with no ideal false alarms and under 5% worst miss probability. This is a single preselected test.

For a nonideal instrument with a certified per-launch background upper bound b under integer inputs and halfway detection lower bound s, the same rule requires $Nb\le.05$ and $(1-s)^N\le.05$. For example $s=.00045$, $b=.000005$ and $N=6700$ suffice conditional on those bounds. Estimate them on independent runs at each allowed input, including losses, phase drift and trigger errors. Split the statistical risk across calibration settings and the test if bounds are inferred. Even a single background check with zero events takes about 600,000 launches for a one-sided 95% upper bound of five per million. Treat unaccounted triggers conservatively or return inconclusive.

A .001-radian error on one heavily weighted arm gives a false rate around $2.2\times10^{-8}$ at the seven-unit ceiling and $W=\pi$, already above the ideal trial budget's background allowance. The next integer **outside** the three-unit calibration produces a warning rate around .175. The ceiling must be established independently. For continuous alternatives arbitrarily close to integers there is no uniform finite decision. No detection here establishes an action quantum.

## Checks and decision

Run **python3 -B LocalExchange/darkdial.py** in the [replay environment](README.md#replay). Deterministic. Alternation and stationary equations at 72 digits are checked against independent linear programs on 160 and 1,600 subintervals. The finer-grid amplitude discrepancy stays below $3\times10^{-8}$ for the twelve cases. Integer nulls are checked to $10^{-50}$ before conversion to double precision. A complex QR projection checks the normalized physical port and a singular-vector solve supplies the equally spaced control, including even ceilings. At seven units and half a cycle, optimization lifts the weakest half-step probability from $2.95\times10^{-8}$ to $2.29\times10^{-7}$. Grids check the calculation, and the contour argument controls the continuum.

The geometry replaces a list of separately estimated rates with destructive interference in one fixed apparatus. It pays for this with coherent paths and difficult calibration. The conventional quantum projection and normalized classical field intensity predict exactly the same curve. The binary sampling law, the delay scale and the ceiling were supplied. The experiment tests the shift spectrum in that apparatus and leaves its origin open.

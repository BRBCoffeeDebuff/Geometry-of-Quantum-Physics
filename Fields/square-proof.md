# 26S · A signed four-point rotation test

[Physical question and figure](square.md) · [Literature and design](square-protocol.md) · [Prior whole-record result](chords-proof.md)

## Assumptions and result

For a fixed event of a fixed apparatus, let $f:S^2\to[0,1]$ be Borel. Use normalized area measure on the input sphere and probability Haar measure for rotations. Assume the two private choices are truly fair and the ensuing conditional response at a point is independent of the recipe. The geometry describes coherent two-mode preparations up to overall phase, with intensity fixed. The dimensionless height $h\ge0$ below is measured along the square's own normal. It is independent of the path axis. Put $t=h^2$, $r=\sqrt{1-t}$, and use the four points

$$
a,b=(h,\pm r,0),\qquad c,d=(h,0,\pm r).
$$

Write $Df(R)=[f(Ra)+f(Rb)-f(Rc)-f(Rd)]/2$. Let $\Pi f$ be the area least-squares projection onto the constants and linear functions, with its continuous representative. The $L^2$ norms below use the probability measures just specified.

1. If $Df(R)=0$ for **every** rotation at a fixed $t\in(0,1)$ other than $1/7$ and $1/3$, then $f=\Pi f$ everywhere. Conversely affine responses give zero. At the two exceptions there are additional harmonics of degrees 4 and 5 respectively. At $t=0$ antipodal sums only test the even part. At $t=1$ the test is empty.
2. The largest constant achievable by choice of $t$ in $\|Df\|_2^2\ge \lambda\|f-\Pi f\|_2^2$ is $\lambda_*=0.309238883164\ldots$. It occurs uniquely at $t_*=0.235841660979\ldots$, the root in $(1/5,27/100)$ of $189t^3-175t^2+35t-1=0$. The optimization is over **squares** and this one loss function. It gives no optimality among all possible experiments.
3. At $t_*$, a discrepancy at most $\delta$ at **every** rotation implies $|f(u)-\Pi f(u)|\le40\delta$ at every input. This loose constant is sufficient for the exact conclusion with only measurability. An average calibration alone gives only the mean square statement.

## The rotation identity

Let $T_s$ average over the circle of points $v$ with $v\cdot u=s$, uniformly in azimuth about $u$. At $s=\pm1$ it evaluates at $\pm u$. The degree-$l$ harmonic multiplier is $P_l(s)$, with $P_l(1)=1$. Indeed, average the harmonic about $u$ first. Only its zonal component survives, and that component has value $f_l(u)P_l(s)$ on the circle. The operator is self-adjoint and contracts $L^2$ by symmetry and Jensen.

For any two fixed points with dot product $s$, the average of $f(Ra)f(Rb)$ is $\langle f,T_s f\rangle$ by conditioning on $Ra$. Opposite vertices have dot product $2t-1$ and adjacent ones $t$. Expanding the four squares and six cross terms yields

$$
\|Df\|_2^2=\sum_{l\ge0}\lambda_l(t)\|f_l\|_2^2,\qquad
\lambda_l(t)=1+P_l(2t-1)-2P_l(t).
$$

All multipliers are nonnegative, with $\lambda_0=\lambda_1=0$. The greatest possible lower bound at fixed $t$ is $\inf_{l\ge2}\lambda_l(t)$. To see sharpness add a small multiple of a single real harmonic to $1/2$, keeping the result in $[0,1]$. This is the signed preparation version of the [rotation argument of Caves et al., Eqs. 4.9–4.11](https://arxiv.org/pdf/quant-ph/0306179#page=6). A detector already described by a qubit effect satisfies $f(u)=\operatorname{tr}[E(I+u\cdot\sigma)/2]$, so all these comparisons are automatic for it.

## Classifying exact failures

The first four nontrivial multipliers are

$$
\lambda_2=3(1-t)^2,\quad \lambda_3=15t(1-t)^2,\quad
\lambda_4=\tfrac54(1-t)^2(7t-1)^2,\quad
\lambda_5=\tfrac{105}4 t(1-t)^2(3t-1)^2 .
$$

For $0<t<1$ suppose $\lambda_l=0$. Every degree-$l$ harmonic then gives zero contrast for almost all rotations and, by continuity of each harmonic, at identity. In polar coordinates about the square normal the angles are $0,\pi,\pi/2,3\pi/2$. The signed sum of azimuthal factors is nonzero whenever $m=2\bmod 4$. Thus $p_m=P_l^m(h)$ must vanish for every such order up to $l$.

Here is a short way to exclude unexamined high degrees. Set $L=l(l+1)$, $y=h/\sqrt{1-h^2}$. With the Condon–Shortley sign the associated Legendre order recurrence is

$$
p_{m+1}=-2my\,p_m-[L-m(m-1)]p_{m-1}.
$$

It follows by differentiating the Legendre equation $m-1$ times. Adjacent orders cannot both vanish in the interior, as the recurrence would give $p_l=0$ while $p_l$ is a nonzero constant times $(1-h^2)^{l/2}$. Starting at $p_2=0$ and expanding to $p_6$ gives $p_6=16y(L-30y^2-15)p_3$. Starting at $p_6=0$ gives $p_{10}=32y(L-126y^2-63)p_7$. For $l\ge10$ the two required equalities for $L$ are incompatible. For $l=6,7$ the sixth orders are proportional to $(1-h^2)^3$ and $h(1-h^2)^3$. For $l=8,9$ their only positive interior roots have $t=1/15,3/17$ respectively, from the sixth derivatives of $P_8,P_9$. Neither gives $L=30t/(1-t)+15$. This exhausts the degrees.

The exceptional responses can respect exact path calibration. Set

$$
f_l(x,y,z)=(1+z)/2+\mathrm{Re}(x+iy)^l/4,\qquad l=4,5.
$$

The extra term is harmonic as a homogeneous polynomial, vanishes at the poles and is bounded by $(1-z^2)/4\le(1-|z|)/2$. For $l=5$ at $t=1/3$ the signed sum is the all-positive sum at $a,b,-c,-d$ by oddness. Their mutual dot products are $-1/3$, exactly the tetrahedral cancellation in [Caves et al., Eq. 4.17 and following paragraph](https://arxiv.org/pdf/quant-ph/0306179#page=8). For $l=4$ the same sign change would be incorrect. Direct expansion in the displayed orientation gives contrasts $(1-t)(1-7t)/4$ and $5\sqrt t(1-t)(1-3t)/4$ respectively. The zero multipliers make the corresponding failures persist under **every** rotation.

## Global optimization with a rational certificate

On $[1/5,27/100]$ the fourth multiplier increases strictly while the fifth decreases strictly. Their difference is $-5(1-t)^2(189t^3-175t^2+35t-1)/4$. The maximum of their minimum on this interval occurs at their crossing. This supplies an upper bound even before checking the other degrees.

* Outside that interval, [17 exact rational subintervals](square-cover.csv) each have a witness degree for which the **entire** interval lies below 0.309. The [certificate script](square_certificate.py) expands each candidate polynomial after substituting $t=a+(b-a)v$. For coefficients $c_j$ in powers of $v$, the degree-$n$ Bernstein coefficients are $\sum_{j\le i}c_j\binom{i}{j}/\binom{n}{j}$. The Bernstein basis is nonnegative and sums to one on $[0,1]$, so the largest coefficient bounds the polynomial. The table reports it as a fraction. Overlap at the two endpoints is harmless.
* The same script checks derivative signs on the middle interval, bisects the cubic with rational endpoint signs and encloses the [multipliers through degree 15](square-spectrum.csv) over the entire [root interval](square-optimum.csv). Degrees 4 and 5 coincide at the root and lie between 0.30923888316 and 0.30923888317. Every other degree from 2 through 15 exceeds 0.35.
* For the two arguments $2t_*-1,t_*$, the sines of their polar angles exceed 0.84 and 0.97. [Szegő, Theorem 7.3.3](https://people.math.osu.edu/nevai.1/AT/SZEGO/szego%3Dszego1975%3Dops%3DOCR.pdf#page=174) gives $|P_l(\cos\theta)|<\sqrt{2/(\pi l\sin\theta)}$. Thus $|1-\lambda_l|<(0.88+2\cdot0.82)/\sqrt l<2.6/\sqrt l$. Every degree $l\ge16$ consequently exceeds 0.35. For any other fixed interior $t$ the same inequality with a height-dependent constant gives $\lambda_l\to1$.

The two low degrees therefore give both the upper and lower bounds. No scan resolution or truncation enters the optimality statement.

## From an average to each actual preparation

A single changed input can invalidate an everywhere claim while leaving every area integral unchanged. Choose an equatorial point missed by all finite settings and change the usual probability there from $1/2$ to $3/4$. All finite tests in the list and almost every Haar rotation pass. Some rotation taking $a$ to that point fails by $1/8$ for every nondegenerate square. This is why the following argument needs a bound at **all** rotations.

Put $g=f-\Pi f$, $A=2T_t-T_{2t-1}$. At each particular $u$, average over rotations taking $a$ to $u$ by varying the remaining twist uniformly. Twice the corresponding average of $Df$ is $e(u)=(I-A)g(u)$. Hence a uniform test gives $|e(u)|\le2\delta$ for every $u$. Iterate the **pointwise** equality

$$
g=e+Ae+A^2e+A^3g .
$$

The first three terms are bounded by $2(1+3+9)\delta$ since $\|A\|_{\infty\to\infty}\le3$ on bounded functions. The last operator is smoothing even for a measurable response. For fixed $u$ the three-step signed measure from $A^3$ has an area density with harmonic multipliers $(1-\lambda_l)^3$. Indeed, its evaluations on harmonic polynomials agree with that series by the circle identity. The addition theorem for area probability measure gives squared norm $\sum_l(2l+1)|1-\lambda_l|^6$, finite by the degree bound above. Thus the series defines an $L^2$ density. Agreement on polynomials identifies the finite measures by uniform density on the sphere. This justifies evaluation against the actual Borel function at every starting point, even if its representative was changed on an area-null set.

Since $g$ has no constant or linear part, drop degrees 0 and 1 in the last norm. Call the resulting norm $C$. At $t_*$ the script bounds its squared sum through degree 15 by 17. The rest is at most

$$
2.6^6\frac{33}{16}\sum_{l=16}^\infty l^{-2}\le2.6^6\frac{33}{16\cdot15}<43.
$$

Thus $C^2<60$. By Cauchy–Schwarz and the spectral bound,

$$
\sup_u |g(u)|\le26\delta+C\|g\|_2
\le (26+\sqrt{60/0.309})\delta<40\delta
$$

for positive $\delta$, with zero bound at zero. For every other good height the same smoothing argument has finite $C$ and a positive gap, hence gives the exact conclusion at zero. At the two exceptional interior heights one can project away the additional null degree as well before applying the zero-error argument. For $t=0$ every perpendicular pair of axes has the same antipodal average, hence so does every pair via a common perpendicular. No continuity has been assumed.

**Full records.** If the square premise bounds total variation for the whole log by $\delta$, apply the argument to each event with the same constant. For an axis $n$ and transverse $w$, $\Pi f$ obeys exactly the expansion of [26R, step 2](chords-proof.md#2-recover-the-phase-term). Replacing its three terms by the corresponding value, pole interpolation and transverse half-difference of $f$ costs at most $(2+r_{\perp})40\delta\le120\delta$, where $r_{\perp}=\sqrt{1-(n\cdot u)^2}$. Thus use $\Delta=120\delta$ in [26R, step 3](chords-proof.md#3-use-positivity-near-the-poles) for a conservative whole-record bound. This can be vacuous at practical accuracies. At zero errors it gives the exact two-pole mixture for any measurable history with a sharp final label. A single binary contrast cannot validate the premise for the whole log.

## Reproduction and error budget

From the root in the [recorded environment](README.md#reproduction), run

~~~sh
python3 -B Fields/square_certificate.py
python3 -B Fields/square.py
python3 -B Fields/square_plot.py
~~~

* The [rational certificate](square_certificate.py) uses exact fractions until display. The [scan](square-scan.csv) in the [plot](square_plot.py) checks only degrees 2–60 at 1,001 points. Exploratory scans helped identify the crossing. The exact upper certificate and the high-degree bound check it independently.
* The [simulation](square.py) forms actual rotated coordinates, evaluates the zonal event $(1+P_l(z))/2$ by a separate recurrence and normalizes its squared contrast by $1/[4(2l+1)]$. For this event only the direction of the receiver axis in square coordinates is needed for integration. The [comparison table](square-checks.csv) retains the inaccurate order-8 grid. For $l\le17$, periodic averaging at 37 azimuths integrates Fourier orders through 34. The remaining polynomial in height has degree at most 34, integrated exactly by 18 Gauss–Legendre points in exact arithmetic. The largest discrepancy at order 18 is below $7\times10^{-15}$. Order 32 also passes $10^{-10}$. Haar rotation checks (seed 261900, normalized Gaussian quaternions, nested 4,096 and 65,536 samples) are within 1.85 estimated standard errors where resolved. Shared rotations correlate rows. [Nonlinear controls](square-controls.csv) include all degeneracies and pole checks.
* [Launch draws](square-counts.csv) use seed 261901 and independent private choices. For two settings and two rates each, with independent trials and fixed systematic bias at most 0.002 per rate, a union bound gives simultaneous 99% contrast radii $2b_N$ where $b_N=\sqrt{\log(800)/(2N)}+0.002$. Reject equality for a predeclared contrast with magnitude above $2b_N$. To separate the primary gap $d=0.13567268\ldots$ even on the adverse side of this band use $4b_N<d$, sufficient at 3,281 trials per recipe. This is a precision target for the toy example. It has no bearing on the number of orientations required for an unrestricted response.
* An unseen imbalance in endpoint choices or an input-dependent change of apparatus can imitate a failure. In the fifth-degree toy model the Euclidean gradient norm on the ball is at most $1/2+5/4$. An endpoint error of 0.001 in vector norm can consume 0.00175 of the bias allowance. For an ordinary qubit effect the slope is at most $1/2$. These estimates depend on the two models. An arbitrary measurable response has no corresponding tolerance from alignment data alone. Count the coin bias and drift in the same per-rate budget or enlarge it. Only the conjunction of equal responses, correct mixtures and calibration is tested.

**Status.** Conditional geometric theorem, rational bounds and numerical controls. The optimization and classification concern the restricted preparation test. No new physical data, no priority claim, and no inference that spacetime paths minimize a distance.

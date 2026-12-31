# 66K · When five delays cost less than a whole clock

[Index](README.md) · [Prior work and test design](fewturns-protocol.md) · [Program](fewturns.py) · [Data](fewturns-data.csv) · [Checks](fewturns-check.csv) · [Mesh](fewturns-steps.csv) · [Counterexample](fewturns-irregular.csv) · [Trials](fewturns-trials.csv) · [Replay](README.md#replay)

[The last calculation](turncost.md) allowed infinitely many distinguishable delays. Try just five launches, each one tick later than the last. Make all five pulse histories perpendicular. Suppose the same detector raises a mark on three fifths of trials. How little energy could the other outputs carry on those successes?

**At least .12 units per launch**. A unit is the energy associated with one cycle per tick. The corresponding cost with unlimited distinct delays was .18. The difference matters. An experiment testing five launches can miss a repetition on the sixth.

Here is an almost optimal source. Use five very narrow equal bands at intervals of one fifth of a cycle per tick above the gap. Send the first three to the marked output. They leave roughly zero, .2 and .4 units, each on one fifth of launches. That gives .12. The proof below shows that irregular bands cannot improve this result at three fifths.

![The finite clock sits below the full sequence floor. The short curve below the capped cost certifies the value at five delays.](fewturns.png)

There is a useful exception. At **one half** activation the same five bands with a partial last acceptance cost .08. A six-band arrangement gets below .079. The easiest picture fails between exact whole fractions.

## Result with calibration errors

Follow the [units and stationary energy accounting of 66J](turncost.md). Take $N\ge2$ successive inputs delayed by $0,\tau,\ldots,(N-1)\tau$. Write $x=(u-d)\bmod 1$ in $[0,1)$, the phase in cycles above the marked gap. Let $\mu$ be the incident probability on this circle and $\nu\le\mu$ the successful part, of mass $p$. Failure includes everything else. The working observable is
$$
 R_1=\mathbb E[\mathbf1_{\rm success}\min\{u-d,1\}]\ \ge\ \int x\,d\nu .
$$
The capped score bounds the uncapped cost from below. It requires no assumption about the far upper tail. The device cannot borrow energy on a successful launch.

If $|\int e^{2\pi i j x}\,d\mu|\le\epsilon_j$ for $1\le j<N$, then for each integer $1\le k\le N$,
$$
 \boxed{ R_1\ge \frac{k-1/2}{N}p-\frac{k^2}{2N^2}
          -\frac{k^2}{N^2}\sum_{j=1}^{N-1}\epsilon_j .}
$$
Take the maximum of these lines and zero. For exact orthogonality and $p=k/N$ this gives $k(k-1)/(2N^2)$, attained by the first $k$ of $N$ equal teeth at $j/N$, $0\le j<N$. The root-of-unity sums enforce the moments. For continuous radiation replace each tooth by a short rightward band of width $w<1/N$. Orthogonality survives and cost increases by $pw/2$. Zero residual frequency need not be a propagating mode. The limit describes an infimum in the spectral model.

## Proof of a lower curve between the sampled frequencies

The finite clock fixes averages of trigonometric polynomials of degree below $N$. We need one below a ramp that levels off at $(k-1/2)/N$. A bound checked only at the $N$ teeth would be circular. The following construction proves the sign everywhere. See the [prior approximation and clock results](fewturns-protocol.md).

Write $b=k-1/2$. First work on the real line in units of one tooth spacing. Define
$$
 F(z)=(b-z)\sum_{j=0}^{k-1}(z-j)^{-2}+k/z,\qquad
 G(z)=\left(\frac{\sin\pi z}{\pi}\right)^2 F(z).
$$
Fill removable singularities in $G$ by continuity. We claim that $G$ majorizes $b-z$ on $[0,b]$ and is nonnegative everywhere else. Its values on the integers are $b-j$ for $0\le j<k$, and zero otherwise.

* For $z>b$, convexity in $t$ bounds the sum by the integral of $(z-t)^{-2}$ from $-1/2$ to $b$ by the midpoint rule. This is $k/[(z+1/2)(z-b)]$. Hence $F(z)\ge k/z-k/(z+1/2)>0$.
* For $0<z<b$ off the integers, use $\sum_{j\in\mathbb Z}(z-j)^{-2}=\pi^2/\sin^2(\pi z)$. By the same midpoint comparison the omitted terms on the two sides sum to at most $1/(z+1/2)+1/(b-z)$. Multiplying by $b-z$ gives $k/(z+1/2)<k/z$, proving the majorization.
* For $z=-r<0$, convexity gives the trapezoidal bound
$$
 \sum_{j=0}^{k-1}(r+j)^{-2}
 \ge\frac{k}{r(r+k)}+\frac12\left(\frac1{r^2}-\frac1{(r+k)^2}\right)
 \ge\frac{k}{r(r+b)} .
$$
The last inequality reduces to $(2r+k)(r+k-1/2)\ge r(r+k)$ for $k\ge1$. This proves the final sign. The endpoints follow by continuity.

Periodize $G$ at spacing $N$, setting
$$
 Q(x)=\frac1N\sum_{\ell\in\mathbb Z} G(Nx+\ell N) .
$$
The sum converges since the terms of order $1/z$ in $F$ cancel. It is nonnegative, and $Q(x)\ge(b/N-x)_+$ on $[0,1)$. Here is the bandwidth check. Expand
$$
 F(z)=\sum_{j=0}^{k-1}\left[\frac{b-j}{(z-j)^2}+\frac1z-\frac1{z-j}\right].
$$
The squared denominators periodize to squared cosecants, and the paired simple fractions to differences of cotangents, by the usual partial fractions of cotangent. After multiplication by $\sin^2(\pi Nx)$, each term is a constant times a product of two ratios of the form $\sin(\pi Nx)/\sin(\pi(x-j/N))$. Each ratio is a signed sum of $N$ exponentials at frequencies $-(N-1)/2,\ldots,(N-1)/2$ in unit steps. Products have integer degree at most $N-1$.

The mean of $Q$ is therefore its average over the $N$ teeth, $\sum_{j<k}(b-j)/N^2=k^2/(2N^2)$. As $Q$ is nonnegative, each complex Fourier coefficient has magnitude at most this mean. Finally
$$
 \int x\,d\nu\ge (b/N)p-\int Q\,d\nu\ge (b/N)p-\int Q\,d\mu .
$$
The moment error from both signs of each harmonic gives the displayed bound. This construction prices success and failure jointly. Applying an orthogonal clock bound to the successful branch alone would assume the conclusion about distinguishable outputs.

## Why the comb fails at one half

At $N=5,p=.50$ the five equally spaced teeth cost .08 when filled in order. Allowing an overall rotation does not help them. The lowest tooth can only move up from zero.

Here is a strict counterexample using elementary quadrature. Take the three roots $z_i$ of $T_3(z)-.8T_2(z)$ where $T_j(\cos t)=\cos jt$. Put $\theta_i=\arccos(z_i)/(2\pi)$ in increasing order. Use weights $w_i$ matching moments $1,0,1/2$ through degree two of the normalized arcsine measure on $[-1,1]$. The rule integrates degree four exactly. Divide the polynomial being integrated by the cubic. The quotient is linear, so its product with the cubic integrates to zero by Chebyshev orthogonality and vanishes at the nodes. The remainder has degree at most two.

Put mass $w_i/2$ at each $\theta_3\pm\theta_i$. The first four phase moments vanish by that quadrature, after removing the common rotation. Mark only the minus sign. The cost is $(\theta_3-\sum w_i\theta_i)/2<.079$. To check the strict comparison without reliance on a solver, isolate the roots by sign changes in
$$
 (.96311,.96312),\quad(.25410,.25411),\quad(-.81722,-.81721).
$$
Substitution into $w_i=(1/2+z_jz_k)/[(z_i-z_j)(z_i-z_k)]$ for the other two roots gives $w_1>.231,w_2>.377,w_3>.390$. The angles lie in $(.0433,.0434),(.2091,.2092),(.4022,.4023)$ by monotonicity of cosine on the half turn. For example, use the degree 18 Taylor polynomial there with remainder at most $\pi^{19}/19!$ and $3.1415926<\pi<3.1415927$. These intervals suffice. Narrow rightward bands of common width .001 keep orthogonality and the strict improvement. [The computed rule](fewturns-irregular.csv) gives .0780543 before widening. I have no proof that it minimizes the cost.

## Checks and decision

Run **python3 -B fewturns.py**, seed 66011. The script solves the interpolation equations separately from the proof using the values and slopes of the capped ramp at the teeth, with no slope condition at zero. It optimizes a separate grid of free source and success weights. [All 38 whole-fraction cases](fewturns-check.csv) meet the bound within $10^{-8}$. The [refinement](fewturns-steps.csv) at half activation suggests approximately .078038. The diagnostic dual lower estimates use the maximum sampled violation plus a second derivative allowance over each interval. Their floating coefficients do not constitute an exact certificate. The analytic five-delay floor at three fifths has zero gap.

With four moment magnitudes at most .002 and $p\ge .598$, use $k=3$. The resulting floor is $.5(.598)-.18-.36(4)(.002)=.11612$. Independently verify the input moments interferometrically, calibrate the gap, activation and joint success energy reading, and check for early resets, extra energy, loss and finite observation tails. Count an unclassified launch as one when testing for too little energy. Include any remaining adverse mean meter error in .004. For 20,000 independent triggers reject the premises below .09. With scores in $[0,1]$, the false rejection bound is $e^{-19.57}$ and the missed rejection bound at .06 is $e^{-27.04}$, plus calibration risk.

The [simulated means](fewturns-trials.csv) were .12773 for the five narrow bands of 66J and .05935 when launches occupied just one band with independent .60 acceptance. The latter fails the first overlap check by a wide margin. This is a negative control. A failed joint prediction does not identify which assumption broke. Can we predict a separate phase reading using just this much calibration?

# 89C · When do short waits establish integer spacing?

[Index](README.md) · [Prior work and test design](shortangles-protocol.md) · [Program](shortangles.py) · [Data](shortangles-data.csv) · [Coefficients](shortangles-coefficients.csv) · [Bumps](shortangles-bumps.csv) · [Fit](shortangles-fit.csv) · [Trials](shortangles-trials.csv) · [Replay](README.md#replay)

**A dial that can tell empty from occupied may still be unable to tell steps from a slope.** Take equal proportions of zero, one and two units. A smooth distribution with no mass at any integer can copy the warning rates at any three distinct waits within half a cycle. Keep the rates separately and add any fourth distinct positive wait in that window. Perfect agreement now forces all the original steps and their weights.

In the example below the three matches occur at .27, .69 and 1 half-cycles. At .88 the predictions separate, **36.68% versus 35.94%**. Waiting a full cycle makes the difference much larger. This is a calculation for a programmable phase probe. A unit here is a calibrated frequency increment, with no derivation of a universal unit of action.

![The continuous fit and its breakdown, alongside the launch cost for resolving half-unit shifts](shortangles.png)

The right panel asks a different question. Every integer can be displaced by half a unit and the populations rearranged so even the **best** short wait has very little sensitivity. With a ceiling of seven, one explicit pair needs at least 355 million independent launches to keep both decision errors below 5%. This is a bound for that pair with this readout.

## Measurement and sharp threshold

In [89A](delaylift.md) a control compares the orders of a delay t and a frequency translation. Suppose the two output waves coincide up to phase $e^{-i\theta X}$, $\theta=\Omega t$, for the same scalar X during one launch. The common propagation phase cancels. The minus amplitude is half the difference, so
$$
 w(\theta)=\mathbb E\,|1-e^{-i\theta X}|^2/4=(1-\mathbb E\cos(\theta X))/2 .
$$
This conventional interference calculation suffices. The quantum version uses a spectral measure and a binary control measurement. The classical version uses normalized output intensities. A stochastic binary readout of those intensities needs a sampling law. Neither calculation decides what shifts occur in nature.

**Theorem.** Let the common unknown law have support in $[0,M]$ for known integer $M\ge1$. The reference law is positive at **every** integer there and supported on them. Give the observer K distinct positive angles at most $\pi$, the exact warning probability at each, normalization, and no other moments.

* For $K<2M$ a nonnegative smooth density compactly supported in $(0,M)$ can give identical data.
* For $K\ge2M$ equality forces the reference law. This part works even with missing integers.

No minimum angle spacing is required. The [89B](finitewait.md) programs that test for occupancy use fewer angles. Even resolving each of their settings separately cannot in general validate the integer premise.

**Easy case.** Take $\theta_j=j\beta$, $j=1,\ldots,2M$ with $2M\beta\le\pi$. The variable $y=\cos(\beta x)$ decreases throughout the support. The polynomial
$$
 (1-y)(y-\cos(\beta M))\prod_{n=1}^{M-1}(y-\cos(\beta n))^2
$$
is positive between integers and zero at them. Its mean is known by expanding it in Chebyshev polynomials. A zero mean leaves no probability anywhere else. This familiar argument explains the count. Each endpoint costs one zero, each internal step costs two. Why should it survive arbitrary waits, even when a single measured cosine oscillates several times?

## Proof for arbitrary waits

Set $\theta_0=0$ for normalization and consider $F(x)=\sum_{j=0}^K c_j\cos(\theta_j x)$ with real coefficients. A nonnegative such function of zero reference mean must satisfy
$$
 F(n)=0\quad(0\le n\le M),\qquad F'(n)=0\quad(1\le n<M).
$$
At $K=2M$ there is a nonzero solution by counting unknowns. We prove it has one strict sign off the grid. We also need nonexistence for fewer settings.

**1. Move the equalities onto a half-line.** The numbers $y_j=\cos\theta_j$ are distinct. The value conditions say $\sum c_j y_j^r=0$ through degree M because $T_n(y_j)=\cos(n\theta_j)$ form the polynomial basis in question. Consequently
$$
 R(z)=\sum_j\frac{c_j}{z+y_j}=\frac{P(z)}{D(z)},\qquad
 D(z)=\prod_j(z+y_j),\qquad \deg P\le K-M-1
$$
by expansion at infinity. Nonzero coefficients give nonzero P by residues. This already excludes $K\le M$. For $t>0$ put $h(t)=\sinh t\,R(\cosh t)$. The geometric series for $\sinh t/(\cosh t+\cos\theta)$ gives
$$
 h(t)=2\sum_{k>M}(-1)^k e^{-kt}F(k).
$$
The possible term at $\theta=\pi$ gives at worst $O(1/t)$ near zero. At infinity $h=O(e^{-(M+1)t})$.

For $0<x<M$ the key identity is
$$
 F(x)=-\frac{\sin(\pi x)}{\pi} I(x),\qquad
 I(x)=\int_0^\infty h(t)\sinh(xt)\,dt.
$$
Indeed expand $\cos(x\theta)$ on $[0,\pi]$ in integer cosines. Integration of the product gives coefficient $2(-1)^{k+1}x\sin(\pi x)/[\pi(k^2-x^2)]$ for positive k and nonintegral x. The constant and first M terms vanish in the sum with weights c. The series converges absolutely, including at both endpoints. Integrating $e^{-kt}\sinh(xt)$ gives $x/(k^2-x^2)$, summable for $k>M$. This proves the identity, with continuity at internal integers. The endpoint bounds on h also justify differentiation there.

**2. Use the derivatives.** They say $I(n)=0$ for $1\le n<M$. Write $\sinh(nt)=\sinh t\,U_{n-1}(\cosh t)$ with the second-kind Chebyshev polynomials. Thus for every polynomial Q of degree at most $M-2$,
$$
 \int_0^\infty P(\cosh t)\, Q(\cosh t)
             \frac{\sinh^2 t}{D(\cosh t)}\,dt=0.
$$
The weight is positive. The preceding estimates give convergence and cover the touching endpoint $y_j=-1$. For $M<K<2M$ take $Q=P$ to get a contradiction. At $K=2M$, P has degree exactly $M-1$ and that many distinct roots in $(1,\infty)$. Otherwise use the product of the linear factors at just its sign changes as Q. The integrand then has constant sign and is nonzero almost everywhere. For $M=1$ P is a nonzero constant.

**3. Exclude extra zeros.** Write $t_1<\cdots<t_{M-1}$ for the sign changes of h. Interpolate $\sinh(xt)$ at those points by a linear combination of $\sinh(jt)$, $1\le j<M$. The interpolant integrates to zero against h. The residual is the determinant with rows indexed by $1,\ldots,M-1,x$ and columns by $t_1,\ldots,t_{M-1},t$ of the kernel $\sinh(ab)$, divided by its upper left minor.

Every such determinant with **increasing positive** row and column arguments is positive. Truncate the power series for sinh and apply Cauchy–Binet. Each term is a product of positive coefficients and two generalized Vandermonde determinants. For increasing exponents and increasing positive nodes those determinants never vanish by the positive-root bound for a polynomial with a given number of terms. Their sign is positive by taking successively widely separated nodes so the ordered pairing dominates. The first nonzero term persists in the limit.

For noninteger x and $t>t_{M-1}$ the residual therefore has sign $(-1)^{\#\{j:1\le j<M,\ j>x\}}$. It changes sign precisely when h does as t moves left. With no interpolation points take the original function. Hence $I(x)$ never vanishes between integers and reverses sign from one interval to the next. The sine prefactor reverses too. Orient c to give $F>0$ everywhere off the grid in the allowed support. This proves the certificate.

**4. Return to probabilities.** Matching the readings forces $\mathbb E F=0$ and hence integer support. The masses follow uniquely since a polynomial $\sum_{n=0}^M a_n T_n(y)$ vanishing at all $y_j$ is zero. Extra readings may be discarded.

Below the threshold the cosine curve in $\mathbb R^K$ has full affine span by linear independence (even derivatives at zero give a Vandermonde in $\theta_j^2$). A supporting plane through the reference moment would supply exactly the excluded nonzero nonnegative F. Thus the reference moment is interior. Enclose it strictly in a small simplex inside the hull, write its vertices as finite convex combinations of curve points, then replace each point by a smooth probability bump centered inside the interval. The new vertices can be made arbitrarily close. The simplex still encloses the moment, so adjusting its barycentric weights gives **exact** agreement. For $K=0$ any density works.

**Where it breaks.** If vacuum alone is allowed as the reference, a single sufficiently small positive angle with zero warnings forces vacuum. Repeating zero delay contributes no information. Allowing a full turn, $w(2\pi)=0$ forces integer support without a cap. Removing the cap and retaining an entire positive integer tail gives the opposite [85S](whenturn.md) conclusion at finitely many shorter settings. The proof uses cosine-only data and a common law independent of the dial.

## How expensive is one hard comparison?

Let $J\sim\mathrm{Binomial}(4M,1/2)$ and $X=|J-2M|/2$. Compare conditioning on even J (all integer steps) with odd J (only halfway values). Folding preserves cosine. Expanding the binomial generating function at $\pm e^{i\theta/2}$ and centering it gives
$$
 p_e=(1-c-d)/2,\qquad p_o=(1-c+d)/2,\qquad
 c=(1-u)^{2M},\quad d=u^{2M},\quad u=\sin^2(\theta/4).
$$
Over the short window the gap peaks at $D=4^{-M}$ at $\pi$. Then $p_e=1/2-D,\ p_o=1/2$. A full turn instead gives 0 and 1.

**Adaptive waits cannot help this pair.** Starting from a half-cycle bit B, report a warning with probability $b+\lambda B$, where
$$
 \lambda=d/D,\qquad b=(1-c-(1-D)\lambda)/2 .
$$
Substitution gives the right rates under both hypotheses. For $0\le u\le1/2$, $c+(1-D)\lambda$ is convex in u and equals one at either endpoint. Thus $b\ge0$. Also $c\ge d$ and $\lambda\le1$ give $b+\lambda\le1$. This exact random processing works after any previous history. With independent fresh draws one can simulate a whole adaptive experiment from half-cycle bits, including a rule stopping by launch N. The comparison counts launches and allows the same maximum delay per launch. Shorter waits could save total time.

**Trials.** For both decision errors at most .05, relative entropy between the two final decisions must be at least $.9\log 19$ by binary monotonicity. Data processing from N independent half-cycle bits requires
$$
 N\ge\frac{.9\log 19}{(1/2-D)\log(1-2D)+(1/2+D)\log(1+2D)} .
$$
For comparison the initial conservative bound in the table uses $\mathrm{KL}(p_e\Vert p_o)\le d^2/[p_o(1-p_o)]\le4u^{4M-1}\le8D^2$ since $u/2\le p_o\le1/2$, followed by the chain rule and Pinsker at total variation .9. Zero delay contributes zero. Both costs grow as $16^M$.

Classify as odd above the midpoint $1/2-D/2$ at $\pi$. Hoeffding gives sufficiency at $N\ge 2\log(20)/D^2$. With certified absolute bias at most $D/8$ on each probability replace 2 by $32/9$. For M=2 this gives 2,727 launches with bias below .0078125. At M=7 the budget is .00000763. If calibration itself can fail, split the error allowance between calibration and sampling and recompute with the reduced tail probability. These are simple hypotheses. No finite budget validates exact discreteness uniformly, since arbitrarily narrow bumps converge to atoms for all these probes.

## Instrument and independent checks

Prepare the two known randomized shifts in a blinded programmable interferometer. Use a common clock, calibrate the blank, visibility, sign, converter phase and maximum shift independently. Scan known tones to check the proportional phase and sector-independent losses. A worst-case angle error $\epsilon$ contributes at most $M\epsilon/2$ in probability. Record both ports, settings, missed and extra records per trigger. Include missing and ambiguous events in the bias budget by worst-case assignment or report inconclusive. Apply the single fixed midpoint test above only to the registered pair. A rejection challenges that preparation and phase law. The three-angle example and other caps are numerical diagnostics, with no experimental significance tests. The construction does not equate warning events with clicks of an optical counter.

Run **python3 -B LocalExchange/shortangles.py** with the [listed environment](README.md#replay). Deterministic. The direct value and derivative solve at 105 and 165 digits gives normalized coefficient changes below $5\times10^{-72}$ on twelve cases. Every off-grid mesh value was positive. At M=7 in the tight cluster the largest sampled certificate value is below $8\times10^{-36}$ after unit absolute coefficient sum. The equally spaced product checks independently. The general claim rests on the sign argument.

The first continuous fit with radius .10 and centers .11 to 1.89 in .02 steps was infeasible. On a refined 501-point grid .10 still failed, while .05, .02, .01, .005 and .002 gave feasible fits. The retained .05 fit uses four normalized bumps proportional to $\exp[-1/(1-v^2)]$ for $|v|<1$ with v the centered displacement divided by radius. Increasing quadrature order from 128 to 256 changed the probabilities by less than $10^{-15}$. The independent two-path sums and the follow-up random processing agree within $2\times10^{-15}$ over the tested settings. All grid points are calculations, with no experimental draws. The [protocol](shortangles-protocol.md) separates the follow-up from the [original registration](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/99b3ff5278ef03c065ed4d87fb001b472a082ddc).

**Assessment.** One unknown distribution, an independently calibrated scale, a ceiling, a common phase law and a specified readout enter. Interference supplies one real expectation per wait. The convex geometry explains which observations can identify spacing under those assumptions. It supplies neither the ceiling nor the spectrum. The usual two-amplitude calculation remains the shorter physical prediction.

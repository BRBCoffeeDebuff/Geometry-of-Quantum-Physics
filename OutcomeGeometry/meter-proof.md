# 35P · Two measurements in units of action

[Reader's version](meter.md) · [Search, prior work and frozen comparison](meter-protocol.md) · [Replay](README.md#replay)

## Drop, sensitivity and noise

Take a finite set of preparations $j$ with fixed positive weights $w_j$. Use different trials for each preparation and depth $u\in[0,T]$. Label each distribution separately. Pool the **integrals** below. Mixing the readings first can lose information. The variable $X\ge0$ is energy in joules including genuine zeros. A frequency-dependent filter multiplies the wave amplitude at angular frequency $\omega>0$ by $e^{-\omega u}$. Depth is measured in seconds. It labels the harmonic extension of the [boundary signal](../ActionScale/boundary.md). Controlled attenuation suffices for the proposed energy measurements. No trajectory of the light through the interior is assumed.

Write $P_{ju}$ for the law of $X$, $m_j(u)$ for its mean and $f_{ju}=\sqrt{dP_{ju}/d\nu_j}$ for its nonnegative square root relative to a fixed dominating measure. Require absolute continuity of each path in $L^2$, finite means, bounded means on the interval and finite integrals below. Define

$$
D=\sum_j w_j[m_j(0)-m_j(T)]>0,\quad
I=\sum_j w_j\int_0^T\|f'_{ju}\|^2du,\quad
V=\sum_j w_j\int_0^T\operatorname{Var}_{ju} X\,du .
$$

$I$ is integrated statistical speed squared, one quarter of integrated Fisher information under usual regularity. $\|f\|=1$ gives $\langle f',f\rangle=0$. Differentiate the mean of $X\wedge M$ first and integrate. Take $M\to\infty$ by dominated convergence at the endpoints and square integrability of $Xf$ against depth and reference measure for the integral. Thus

$$
 D=-2\sum_j w_j\int_0^T\langle f'_{ju},(X-m_j)f_{ju}\rangle du\le2\sqrt{IV}.
$$

This is a direct integrated version of the [known speed inequality](meter-protocol.md#closest-results). In joules, seconds and radians treated as dimensionless, $D$ is energy, $I$ is inverse time, $V$ is energy squared times time. Hence

$$
 a_{\rm sensitivity}=\frac{D}{2I}\ \le\ \frac{2V}{D}=a_{\rm noise}.
$$

Both have units of action. For **every** positive action $a$ the discrepancy in joules is

$$
 \Delta_a=aI+V/a-D
  = a\sum_j w_j\int_0^T\|f'_{ju}+(X-m_j)f_{ju}/a\|^2du.
$$

The minimizing $a$ is $\sqrt{V/I}$. The two readings coincide exactly when the minimum is zero. That forces a single value of $a$ across all preparations and almost all depths, with $f'=-(X-m)f/a$. Equality in the separate local speed inequalities permits a different multiplier at every depth. A vacuum family has $D=I=V=0$ and cannot calibrate anything. A constant nonzero or growing mean also falls outside the positive-drop inference.

## What the boundary fixes

For a given preparation integrate the linear equation on bounded energy sets and exhaust the energy axis. The law at depth $v$ obeys

$$
 dP_v(X)=\exp\left[\frac{2}{a}\int_0^v m(u)\,du-\frac{2vX}{a}\right]dP_0(X).
$$

Normalization gives the initial Laplace transform at $s=2v/a$. Now require the independent wave calibration, including inside the interval,

$$
 m(u)=\int_{(0,\infty)}e^{-2\omega u}\mu(d\omega).
$$

Here $\mu$ is absorbed mean energy per spectral set at the boundary. It is finite. Assume finite wave action $\int\mu(d\omega)/\omega$ and finite $\int\omega\mu(d\omega)$ to stay within a finite second moment at the boundary. We obtain

$$
 L_0(s)=\mathbb E_0 e^{-sX}
 =\exp\left[\int\big(e^{-sa\omega}-1\big)\frac{\mu(d\omega)}{a\omega}\right].
$$

The last expression is the transform of a Poisson sum. Draw a Poisson number with mean total wave action divided by $a$, draw that many independent frequencies from the normalized action measure, then add $a\omega$ for each draw. This follows by expanding the outer exponential. For a zero measure the result is zero energy surely. Equality on any nontrivial interval fixes the law by analyticity on $\mathrm{Re}\,s>0$ and uniqueness of Laplace transforms. Analytic continuation here proves uniqueness and supplies no stable numerical extrapolation. At depth $v$ replace $\mu$ by $e^{-2\omega v}\mu$. Conversely these laws realize equality by the tilt formula for **any** $a>0$. For a single tone, readings are multiples of $a\omega$. For a continuous spectrum the positive readings can have a continuous density. A representation by a sum does not identify its microscopic summands, their recipients or whether a detector supplied the energy.

## A finite falsification bound

For fixed $0<v\le T$, omit index $j$, write $e=f'+(X-m)f/a$, $h_u=\exp[-2(v-u)X/a]$ and $F(u)=\mathbb E_u h_u$. Product differentiation, first on bounded energies and then by the same integrability estimate, gives

$$
 F'(u)=2m(u)F(u)/a+2\langle e,h_u f\rangle .
$$

Since $e\perp f$ and $0\le h_u\le1$, the second term has magnitude at most $2\|e\|\sqrt{\operatorname{Var}_u h_u}\le\|e\|$. Integrate with the decreasing factor $\exp[-(2/a)\int_0^u m]$ and $F(v)=1$. Thus

$$
 \left|\mathbb E_0e^{-2vX/a}-\exp[-(2/a)\int_0^v m(u)du]\right|
 \le\sqrt{\frac{v\Delta_a}{a w_j}} .
$$

This is a lower bound on discrepancy from **one** bounded score and a calibrated mean integral. For several sources, add the separate $a w_j/v$ times squared residuals using each source once. For a monotone mean sampled at spacing $h$, the difference of left and right integral brackets is at most $h[m(0)-m(v)]$. Expand for calibration errors, using at most $2/a$ times the integrated absolute mean error on nonnegative curves. Use the distance between confidence intervals, zero if they overlap. A measured discrepancy rules against the specified $a$. A positive lower bound uniform over a reference range is needed to reject that range. A finite collection of chords underestimates $I$ by Cauchy–Schwarz. Passing a finite test cannot establish equality, especially if rare large energies or fine changes are unresolved.

## Attempts to break the conclusion

* For a Poisson law in steps $A\omega$ at a single frequency, $I=D/(2A)$ and $V=DA/2$. This follows by differentiating the mass function, whose score is $-2\omega(n-\mathbb E n)$. Different actions in separate preparations give drop-weighted harmonic and arithmetic means. At a common $A$ the joint score for two independent colors depends only on their sum in joules, so erasing colors preserves equality. For different actions an unresolved sum can reduce $I$. [Direct calculation](meter-data.csv) includes both cases. Neither case tests independence of hidden partitions.
* For a single photon incident through a calibrated loss channel, the energies are zero and $b$, with probability $p(u)=p_0e^{-2\omega u}$ for the latter. Every interior local inequality is tight with inferred action $b(1-p)/\omega$. Over a finite interval, setting $q=p(T)$ gives $D=b(p_0-q)$,
$$
 I=\frac{\omega}{2}\log\frac{1-q}{1-p_0},\qquad
 V=\frac{b^2}{2\omega}(p_0-q)[1-(p_0+q)/2].
$$
For $0<p_0<1$ the multiplier varies, so pooled equality fails. At $p_0=1$ the speed integral diverges at zero. By contrast constant passive loss before a coherent pulse reduces the calibrated mean while preserving the common scale. The held-out .35 comparison uses identical means at every depth.
* With **only endpoint calibration**, a gamma density of shape $k=2Tm_0/[a(e^{2\omega T}-1)]$ and rate $k/m_0+2u/a$ passes the tilt at the same $a$ and has the required two endpoint means. Its intermediate mean is $k/(k/m_0+2u/a)$, below the required curve inside by strict convexity of the exponential for the inverse mean. It has no discrete mass. See [false endpoint passes](meter-gamma.csv).
* An energy gain $g$ multiplying all records and their inferred means sends $I$ to $I$, $V$ to $g^2 V$, $D$ to $gD$. The resulting scale changes by $g$. Independent calorimetric and timing calibration is essential. Color-dependent gain can imitate a failure. A classical Poisson device can pass the full law using a local power supply. A noiseless classical absorber returns a moving point mass, which fails the continuous square-root path assumption. Equality gives neither a universal constant nor a proof that a report equals lost field energy.

## Test, comparator and verification

Fix a scale of one by independent reference calibration. For the second color with $\omega=3$ and mean 3 at zero, record $Z=e^{-X/3}$ in the chosen numerical units ($v=1/6$). A coherent mode and ideal complete energy absorption with action one give $\exp(e^{-1}-1)=.531464$. A programmed counter paying six with half the expected number of payments gives $\exp[(e^{-2}-1)/2]=.648994$ at the same mean. The noiseless classical intensity score is $e^{-1}$. Only the first pair is assigned a test. The exact doubled alternative forces $\Delta_1\ge .08288$ to the shown rounding by the finite bound, against actual .71266.

Keep every trigger. Use fixed integration windows, separated launches, blank and gain references, control of background, missed events, saturation, frequency, attenuation and recovery. Include scale calibration and mean uncertainty in the .003 total adverse score allowance per model. For example a bound on mean absolute per-trial energy error contributes at most one third of that bound here. Withdraw the guarantee if this budget fails. Choose the doubled alternative above the [midpoint](meter-test.csv) .590228624 and the unit alternative otherwise. With 741 independent launches, each directional error is bounded by $\exp[-2n((.64899364236-.53146360539)/2-.003)^2]<.01$ by Hoeffding. Calibration data are extra. Other controls are numerical, with no claim of experimental confidence. This distinguishes two specified readouts given their mean curves, without identifying which part of the apparatus supplied them.

[Code](meter.py) differentiates probability masses and convolves before resolving the sum. It checks the analytic integrals against adaptive quadrature and recomputes bounded scores by finite matrix displacement of vacuum or direct survival. [Steps](meter-steps.csv) vary support, integration tolerance and chord spacing separately. The reference uses 32 levels per wave and tolerance $10^{-12}$, the 24-level checks agree within $10^{-9}$ and 512 intervals within $10^{-4}$. [Independent scores](meter-score.csv) agree to $10^{-9}$. No random samples or new lab data.

# 35N · From two metric bounds to a complete energy histogram

[Reader note](ramp.md) · [Literature and design](ramp-protocol.md)

## Assumptions

Let $P_r$ be the law of the nonnegative real reading $X$ at amplitude $0\le r\le R$, with $P_0=\delta_0$. The action of a fixed, single-frequency waveform in calibrated units is $r^2$. Energy is measured in units of that action calibration times the angular frequency. No lattice is given. Write $m(r)=\mathbb E_r X$. Assume

1. The square roots $f_r=\sqrt{dP_r/d\nu}$ form an absolutely continuous $L^2$ curve with $\|\dot f_r\|_2\le1$ almost everywhere. The norm is the unscaled Hellinger chord, with squared value $2(1-\text{affinity})$ for differences. Equivalently, impose the associated unit Lipschitz bound in amplitude. A common dominating measure then exists by mixing a dense countable set of the laws and using continuity in total variation. A Lipschitz Hilbert-space curve has the stated derivative almost everywhere.
2. The variance is finite and $\operatorname{Var}_r X\le r^2$ along the path. This is the **total** analog of the single-arm calibration of [35M](local-proof.md). The ruler for changing phase has speed $r$, and a unitary phase comparison bounds the variance if its generator is the measured energy in the stated units. This is a separate hypothesis about a meter.
3. Only the endpoint mean is calibrated, $m(R)=R^2$. For the stability result replace equality by a measured shortfall.

These assumptions are operational inequalities on records. A sufficient quantum implementation of the first is a pure-state speed bound along the whole path with a fixed measurement, since measurement cannot decrease the affinity below the magnitude of the overlap. Conversely the distributional assumptions alone do not construct ray dynamics.

## Mean bound and equality

The square-root curve consists of unit vectors, so $\langle f,\dot f\rangle=0$ almost everywhere. For $X_B=\min(X,B)$, the derivative of its mean is $2\langle (X_B-\mathbb E X_B)f,\dot f\rangle$. Its absolute value is at most $2r$ because truncation contracts variance (compare two independent draws). Integrate and pass to the limit by monotone convergence of the means and dominated convergence of the derivatives. This justifies the otherwise formal step for an unbounded reading,

$$
 m'=2\langle(X-m)f,\dot f\rangle\le2\sqrt{\operatorname{Var}X}\,\|\dot f\|\le2r .
$$

In particular $d(r)=r^2-m(r)$ is nonnegative and nondecreasing. One saturated endpoint forces $m(r)=r^2$ throughout. For $r>0$ define the discrepancy in $L^2$ by $e_r=\dot f_r-(X-m(r))f_r/r$. Then

$$
 r\|e_r\|^2=r\|\dot f_r\|^2+\operatorname{Var}_r X/r-m'(r)
 \le 2r-m'(r)=d'(r). \tag{1}
$$

At saturation $e=0$ almost everywhere. This is the [classical efficient-score equality](ramp-protocol.md). It is enough to use a bounded, backward exponential test to identify the endpoint law.

## Stability at a finite setting

Fix $0<s<R$ and, for $s\le r\le R$, put
$$
 F(r)=\mathbb E_r[(s/r)^{2X}],\qquad
 F'(r)=-\frac{2m(r)}rF(r)+2\langle (s/r)^{2X} f_r,e_r\rangle .
$$

Indeed differentiating the weight cancels the term containing $X$. This is legitimate on compact subintervals of $s<r\le R$ since the weight and its derivative are bounded there. Continue to $s$ by continuity and the integrable bounds below, with $F(s)=1$. The second term has magnitude at most $\|e_r\|$, since $e_r\perp f_r$ and the standard deviation of a variable in $[0,1]$ is at most $1/2$. The integrating factor propagating from $r$ to $R$ is at most one by nonnegative energy. With $\epsilon=R^2-m(R)$, (1) and Cauchy–Schwarz give
$$
 \int_s^R \|e_r\|\,dr\le\sqrt{\epsilon\log(R/s)}=b.
$$
Since $0\le d(r)\le\epsilon$, for $q=(s/R)^2$ this gives the population interval

$$
 \boxed{ e^{R^2(q-1)}-b
 \ \le \mathbb E_R q^X\le\
 e^{R^2(q-1)}q^{-\epsilon}+b,\qquad
 b=\sqrt{(\epsilon/2)\log(1/q)} .} \tag{2}
$$

At zero deficit this holds with equality for all $q\in(0,1)$. Expanding the exponential gives exactly the Laplace transform of a Poisson law of mean $R^2$. Uniqueness on nonnegative real energies follows, for example, from polynomial approximation on $[0,1]$ applied to $e^{-X}$. The same argument works up to every intermediate radius. Conversely the Poisson square roots have derivative $(X-r^2) f_r/r$ of norm one at positive radii and extend continuously to the vacuum. The one-unit probability $R^2e^{-R^2}$ peaks at $R=1$.

For $\epsilon>0$, (2) controls bounded measurements and does not imply proximity in total variation to the exact lattice. Take $X=(1-\epsilon)N$ at $R=1$ on the ordinary Poisson path, with $N$ of mean $r^2$ at each radius. The relabeling preserves statistical speed and decreases variance. For $0<\epsilon<1/2$ there is no atom at one. The [near-equality table](ramp-near.csv) checks the interval separately from the exact event.

## Controls on the assumptions

* **Speed alone.** The unit sphere arc from the blank to $f_R$ is at most $R$, hence $P_R(X>0)\le\sin^2 R$ for $R\le\pi/2$. A binary law with parameter $\sin^2 r$ attains it and obeys the variance bound up to $R=1$, but falls short of the mean. A sure single at $R=1$ already fails the angle bound. A single photon with amplitude transmission $r$ has Bernoulli parameter $r^2$, correct mean and variance $r^2(1-r^2)$. Its statistical speed is $1/\sqrt{1-r^2}$. In a full passive rotation the physical angle is $\arcsin r$. Excluding the reflected channel from the label can understate the control distance.
* **Drop variance.** For $0\le r\le1$ let the reading be 100 with probability $r^2/100$, zero otherwise. The mean is correct and speed $1/\sqrt{100-r^2}$ is small. The variance is $r^2(100-r^2)$. A deterministic continuous reading $X=r^2$ has zero variance but distinct nonzero amplitudes give mutually singular distributions, violating the speed assumption.
* **Boundary moments alone.** At $R=1$ use the three values $0,1,100$ with probabilities $.01,1-1/99,1/(100\cdot99)$. Both mean and variance equal one. The probability of any energy exceeds the angle bound. [Endpoint cases](ramp-controls.csv).
* **Do not infer independent outputs from one knob.** Use the Poisson total at every radius. Given total $n$, split independently except at $n=3$, where the [35M parity control](local-proof.md) replaces the split. The conditional distribution for each total is independent of $r$, so the square-root speed of the whole record equals that of the total. Both individual means and variances still equal $r^2/2$, but the joint law is different. [Enumeration](ramp-joint.csv).
* **Independent controls suffice with separate mean calibrations.** On a box of output amplitudes $\vec r$, assume the joint records have the unit speed bound along each coordinate and $\mathbb E X_i=r_i^2$, $\operatorname{Var}X_i\le r_i^2$ at every setting. Apply the equality proof with $r_i$ alone varying. The full joint square-root law obeys the same derivative with $X_i$ on that line. For a bounded statistic $h$ of all *other* outputs this gives
  $$
   \mathbb E_{\vec r}[q^{X_i}h]=e^{r_i^2(q-1)}
       \mathbb E_{(r_i\sqrt q,\vec r_{-i})}h .
  $$
  This identity first lowers one knob *and* inserts its exponential factor. Iterate it for all coordinates with $h$ the product of the remaining exponential factors. The last expectation is one, so the joint transform factors into independent Poisson laws. The extra calibrations across the box are essential to this proof. No minimality of the set of controls is claimed.

## Direct check and decision

[Mode evolution](ramp.py) exponentiates a finite antisymmetric matrix for a resonantly displaced oscillator starting at vacuum. Its entries are the square-root ladder couplings of conventional optics. It never uses Poisson probabilities to drive the state. [Cutoff study](ramp-data.csv) compares distributions including omitted mass for 8 through 64 levels, with mean, variance, transform and total variation errors below $10^{-9}$ at 64, including the held-out radius 1.25. The [step study](ramp-steps.csv) compares centered square-root chord speeds to the exact chord formula $\sqrt{(1-e^{-2h^2})/(2h^2)}$. The [plot data](ramp-curve.csv) are deterministic.

Measure calibrated absorbed energy on every clocked launch at unit radius, including blanks. Calibrate gain, background, spectral purity, efficiency, readiness, gate acceptance and the actual amplitude coordinate separately. In standard optics the ordinary coherent input and the sure single have the same mean and different distributions. A detector that reports only thresholds cannot return the exponential statistic without further assumptions. With verified path bounds and endpoint deficit at most .0001, (2) at $q=.5$ gives a lower bound .6006436096 versus .5 for a sure single. For [1,029 independent launches](ramp-test.csv) choose the near-saturating prediction above the midpoint .5503218048 and the specified single alternative otherwise. Hoeffding with .003 adverse absolute systematic bias on the score gives directional risk at most .01. Missing scores lie in $[0,1]$ and must be included in that budget. The error guarantee is conditional on calibration. It is not a test that proves the whole amplitude path by sampling its endpoint, and no evidence here distinguishes the comparison from quantum optics.

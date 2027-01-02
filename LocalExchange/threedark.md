# 89G · Two gaps need changing control

[Index](README.md) · [Prior work and test design](threedark-protocol.md) · [Program](threedark.py) · [Data](threedark-data.csv) · [Linear programs](threedark-lp.csv) · [Controls](threedark-controls.csv) · [Scan](threedark-scan.csv) · [Budget](threedark-trials.csv) · [Replay](README.md#replay)

**The simple triangle breaks at the third step.** Require a detector to stay silent for shifts of zero, one and two units. The optimal [two-zero drive](mixeddial.md) has its strongest signal at the middle of its own interval. A new constant drive can give all three zeros, but no constant two-state generator can give the best curve throughout both gaps below one full turn.

**Two states still suffice.** The coupling direction can change during a launch. A sequence of eight controlled rotations already improves on the constant example below. With sufficiently many rotations we can approach the best allowed curve in both gaps simultaneously. An ideal measurable control attains it. This last statement gives no guarantee of a simple finite pulse schedule.

![A single probe distinguishes both gaps and finite bounds close in at half a cycle](threedark.png)

At a half-cycle of sensitivity per unit shift the best midpoint warning probability lies numerically between **0.943% and 0.951%**. The two midpoints have the same optimum. A warning is a chosen probe output. A normalized classical pair of waves gives the same power fraction. Neither calculation fixes a unit of action.

## Apparatus and comparison

On each launch keep a scalar x fixed. The probe starts independently of x, evolves under $H_0(t)+xB(t)$ and has a fixed output event with probability p. Generators are integrable Hermitian matrices in angular frequency units. The probe may have any finite dimension. Include all auxiliary systems in the total width
$$
 \int(\lambda_{\max}(B)-\lambda_{\min}(B))\,dt\le W .
$$
Reference drives and switching are unrestricted. Put $a=W/2$, $z=a(x-1)$. Work first with $0<a<\pi$. The dark constraints are $p(0)=p(1)=p(2)=0$ in x. In the z coordinate these are $-a,0,a$.

**Conventional two-level comparator.** In unit time take $H=\sqrt{\pi^2-a^2}\,\sigma_x+z\sigma_z$. Start in the positive eigenstate of $\sigma_x$ and detect the orthogonal state. Exponentiation gives
$$
 p_{\rm fixed}(x)=z^2\left(\frac{\sin r}{r}\right)^2,\qquad r=\sqrt{\pi^2-a^2+z^2}.
$$
The sine kills both ends, the factor z kills the middle. This is a feasible baseline. We make no claim that it optimizes an isolated point within the class of constant drives.

| Half-cycle design | Predicted warning at $x=.5$ or $1.5$ |
|---|---:|
| Four rotations | 0.6243% |
| Constant example | 0.7150% |
| Eight rotations | 0.8612% |
| Thirty-two rotations | 0.9383% |
| 128 rotations, computed polynomial | 0.9432% |

The four-rotation attempt loses to the baseline. The step count matters. The shift is the same during all rotations on a launch.

## Proof of the simultaneous optimum

### 1. A finite interpolation problem

Fix $n\ge2$ and put $u=z/n$, $\alpha=a/n$. We first maximize the absolute value of a degree n trigonometric polynomial bounded by one on the real line and zero at $-\alpha,0,\alpha$. An optimizing polynomial is
$$
 G_n(u)=C\sin u\,(\cos u-\cos\alpha) R_{n-2}(\cos u).
$$
Here R is the monic polynomial of degree $n-2$ minimizing its weighted supremum on $[-1,\cos\alpha]$ with weight $\sqrt{1-y^2}(\cos\alpha-y)$. Normalize C so that the peak magnitude on $[\alpha,\pi]$ is one.

Weighted Chebyshev alternation gives $n-1$ alternating unit peaks strictly inside that exterior interval. The standard proof works with the vanishing endpoint weights. The norm is positive and attained away from the ends. Without enough alternations a polynomial of degree at most $n-3$ changing sign between successive groups of extrema would reduce it under a small perturbation. With alternation the leading-coefficient minimizer is unique by interpolation at the alternating nodes. For $n=2$ the monic polynomial is just one. Its role here is to give the optimally spaced exterior peaks, without prescribing their positions in advance.

**Check the untested gap.** There is an additional critical point in $(0,\alpha)$ by Rolle. The derivative is a polynomial of degree n in $\cos u$, so the indicated n critical points exhaust the positive half-period. The interior peak magnitude is below one. Indeed it tends to zero as $\alpha$ tends to zero. The weighted minimizer depends continuously on $\alpha$ by uniqueness and compactness of its coefficients, bounded using any fixed inner subinterval locally in $\alpha$. If the peak reached one before $\alpha=\pi/n$, there would be n alternating equal peaks on $(0,\pi)$. The gap has opposite sign to the first exterior lobe since R has all its roots between exterior extrema. Uniqueness for the weight $\sqrt{1-y^2}$ on the full interval would then give $\pm\sin(nu)$, whose first positive zero is $\pi/n$. This contradiction proves global feasibility.

**Why this odd design bounds even an asymmetric competitor.** Use the three zeros and the reflected exterior extrema, $2n+1$ distinct interpolation nodes in $(-\pi,\pi)$. For the node s the cardinal function is
$$
 \ell_s(u)=\prod_{v\ne s}\frac{\sin((u-v)/2)}{\sin((s-v)/2)} .
$$
It has degree n and takes the required values, proving the interpolation formula by uniqueness. For $0<u<\alpha$ the sign of each exterior coefficient is $(-1)^k$ with k the number of other nodes strictly between u and s. The nearest right peak has negative coefficient and the nearest left one positive. Successive signs alternate on both sides, precisely matching the relative peak signs of $G_n$. The three other samples vanish. Thus every competitor, even complex, has modulus at most $\sum_{\rm peaks}|\ell_s(u)|=|G_n(u)|$. Reflection covers the other gap. This is a **pointwise** comparison, stronger than optimizing one average.

### 2. Pass from arbitrary probes to these finite bounds

As in [89F](mixeddial.md), purify the state, remove the scalar center of B and project the event amplitude onto its unit direction at any target. This gives an entire scalar f, zero at $-a,0,a$, with $|f(z)|\le e^{|\operatorname{Im}z|}$ and target modulus equal to the square root of the event probability. The variable z in this argument is the scaled frequency coordinate. The physical probability remains a function of x.

Use the [classical Levitan approximation](threedark-protocol.md), with $\operatorname{sinc}(v)=\sin(v)/v$,
$$
 H_n(z)=\sum_{k\in\mathbb Z}f(z+2\pi nk)\operatorname{sinc}^2((z+2\pi nk)/(2n)).
$$
On the real line the weights sum to one by the partial fractions of $\csc^2$. Thus $|H_n|\le1$, $H_n(0)=0$ and $|H_n(z)-f(z)|\le z^2/(6n^2)$ for $|z|\le a$, by bounding twice the weight outside the central term. This is a degree at most n trigonometric polynomial in $z/n$. Indeed multiplying by the squared sinc gives an integrable entire function of type at most $1+1/n$. By Paley–Wiener its continuous Fourier transform vanishes outside that band **and at the endpoints**. Periodization samples this transform at multiples of $1/n$, so even the putative $(n+1)$st harmonic is zero.

Repair the two small residuals at $\pm a$. Write $e_\pm=H_n(\pm a)$, $\beta=\lceil n/2\rceil/n$ and subtract
$$
 \frac{e_+-e_-}{2}\frac{\sin(\beta z)}{\sin(\beta a)}
 +\frac{e_++e_-}{2}\frac{1-\cos z}{1-\cos a}.
$$
This preserves zero at the center and uses only existing harmonics. It costs at most
$$
 C_n=\frac{a^2}{6n^2}\left(\frac1{\sin(\beta a)}+\frac2{1-\cos a}\right)
$$
in global supremum. Divide the repaired polynomial by $1+C_n$. Hence an upper bound on **any** amplitude in the gaps is
$$
 (1+C_n)|G_n(z/n)|+C_n+z^2/(6n^2).
$$
Cap at one before squaring. This upper estimate requires no numerical optimization of an infinite control.

### 3. Attain the lower curve

Multiply $G_n(u)$ by $e^{inu}$ to obtain a polynomial of degree at most $2n$ in $e^{iu}$. Factor the complementary nonnegative trigonometric polynomial $1-|G_n|^2$ by Fejér–Riesz. The two polynomial amplitudes form a unit column. As in the [finite synthesis theorem and construction](numberturn.md), its leading and constant coefficient vectors are orthogonal. Removing the leading direction one power at a time, then reversing, gives at most $2n$ projectors P with phase factors
$$
 I-P+e^{iz/n}P .
$$
Each consumes width $a/n$ in x, giving total at most $2a=W$. This proves attainability of $|G_n(z/n)|^2$ with a two-state probe. The upper estimate differs in amplitude by $O_a(n^{-2})$ uniformly on the two gaps. Thus these same finite programs approach the pointwise optimum everywhere there.

For exact attainment in the allowed measurable class, center each projector by subtracting $I/2$, removing only an overall phase. Use $2n$ slots of duration $1/n$ on a common interval of length two, padding if necessary. The coefficient matrices of z have norm at most $1/2$. Take a weak-star subsequence in that bounded ball, a convergent subsequence of initial states and uniform propagator limits in time at a countable dense set of real z by equicontinuity. The integral equation passes to the limit as in [85Q](numberturn.md). Continuity extends agreement from the dense set. The limit remains a two-state control of width at most W. This argument does not promise a finite number of switches or resolve the cost of generating the waveform.

### 4. A constant two-state drive cannot attain that whole curve

The first positive exterior peak in scaled z is bounded above by $2\pi$. Indeed there are $n-1$ exterior peaks before $n\pi$, separated by at least $\pi$ by [Bernstein's difference bound (5.2)](https://arxiv.org/pdf/1003.3982#page=17) for functions of type one reaching opposite unit values. By reflection and a subsequence the limit therefore reaches probability one at two distinct real coordinates $\pm r$ outside the gaps. Bounded control gives equicontinuity in z even at these moving points. Any simultaneous optimizer agrees there too, because real probabilities are real analytic on the whole line and agree on an open interval. The extrapolation uses the model's linear Hermitian coupling at every real input. It requires no physical out-of-range experiment.

Suppose one constant qubit generator does this. Absorb fixed rotations into preparation and readout. Hitting probabilities zero and one forces pure input and a rank-one projector. Write its integrated traceless generator as $(u+zv)\cdot\sigma$ for real three-vectors u and v with $|v|\le1$. Denote the input Bloch vector by r and the unit output direction by s. At two distinct bright points the rotation takes r to s. A rotation preserves the component along its axis, so u and v are perpendicular to $r-s$. Two distinct dark points similarly force both perpendicular to $r+s$.

If u and v are independent, r and s are both normal to their plane. They coincide or are opposite. The response is then $\cos^2|u+zv|$ or $\sin^2|u+zv|$. At the three dark coordinates $-a,0,a$ the radii must coincide, since adjacent radii differ by at most $a<\pi$ and zeros are spaced by $\pi$. The quadratic $|u+zv|^2$ cannot have the same value three times for $v\ne0$. If the axes are collinear there is a single rotation axis. To return to the same dark direction at adjacent settings requires a rotation difference of a whole turn or an invariant input. The difference is at most $2a<2\pi$, leaving only a constant probability. Both cases contradict the bright points.

At $W=0$ darkness anywhere forces an identically zero response. At $W=2\pi$ the simple response $\sin^2(\pi x)$ attains the gap envelope by the same finite interpolation and limiting argument with $G_n=\pm\sin(nu)$. This is why strict inequality in the constant-drive obstruction matters.

## Reproduction and a possible test

Run **python3 -B LocalExchange/threedark.py** in the [replay environment](README.md#replay). Deterministic. Continue the zeros from a full turn and solve alternating peak heights, locating all extrema independently from the derivative roots. The degree-64 half-cycle calculation gives the midpoint probability bracket .00943177 to .00950985 up to rounding. This is a floating-point evaluation of analytic bounds. The linear programs retain both sine and cosine coefficients. Refinement from 64 to 256 mesh intervals per degree gives fine-grid amplitude discrepancies below .000025. Grids are numerical diagnostics.

For degrees 2 through 16 at the half-cycle the implementation factors the complement and strips actual projectors. It then propagates the initial state through them across a complete period. Probability errors stay below $2\times10^{-13}$. In the [controls](threedark-controls.csv) step zero is the initial density matrix, positive steps specify the projector by its first row, Hermiticity and trace one. Each uses $u=\pi(x-1)/(2n)$. A 2% gain error on the first rotation at degree four produces dark-setting leakage up to .0000127. The eight-rotation response repeats every 16 input units. Do not infer the true input range from it.

For a single blinded comparison use the eight-rotation program or the specified constant drive at $x=.5$, $W=\pi$. Calibrate phase slope, signs, endpoints, coherence and readout separately. Keep every trigger and count loss or uncertainty against the total probability bias budget .0005. Classify as the pulse sequence above the exact midpoint .0078807121 (rounded). With independent launches the binomial Chernoff bound at the two closest biased rates gives **893,645** sufficient trials for 5% errors conditional on calibration. The table uses $\lceil\log(20)/\min D_{\rm KL}(\text{threshold}\Vert p_{\rm biased})\rceil$ and includes the more conservative Hoeffding count. Reserve part of the error probability for uncertain calibration in a real design. Other widths and degrees are numerical stress tests. A failed contrast challenges the apparatus predictions. It does not reject every constant drive by one measurement.

**Decision.** State dimension stays small while control complexity grows. The geometric proof explains why three dark settings constrain the whole curve. Usual spin evolution already gives the finite predictions. A change in the assigned action per frequency step leaves every calculation here unchanged. A separate physical interaction with a calibrated energy store is needed to test that link.

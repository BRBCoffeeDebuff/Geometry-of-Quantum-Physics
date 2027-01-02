# 91J · The shortest train for many phase patterns

[Index](README.md) · [Prior work and test design](manyflashes-protocol.md) · [Program](manyflashes.py) · [Data](manyflashes-data.csv) · [Optimization](manyflashes-mesh.csv) · [Integrals](manyflashes-checks.csv) · [Power](manyflashes-power.csv) · [Replay](README.md#replay)

**To send three reliably distinguishable phase patterns, send three equal flashes.** Start them a third of a clock cycle apart. On the first pattern the three arrows point the same way. On the second they turn once around an equilateral triangle. On the third they visit the triangle in reverse order. Subtract the phases of any two patterns and the three arrows cancel.

If delivering the pulse takes at least .60 cycles at full brightness, each flash lasts .20 cycles. The last starts at two thirds of a cycle and finishes at .8667. **Even a clock allowed to wait or reverse cannot finish earlier** under the common clock assumptions below. Seven patterns at a different peak requiring .41 cycles take at least .915714 cycles.

![Two, three and five equal flashes, and how their shortest duration changes with peak brightness](manyflashes.png)

An important price is visible in the construction. The fifth pattern uses four times the base phase. More labels require more available harmonics. This result does not compare arbitrary encodings at a fixed maximum frequency for the hardware.

## Claim

Let $m\ge2$ be the number of possible signals. Use the shortest cycle of the base clock as the time unit. Its unwrapped phase in cycles is an absolutely continuous real path $x(t)$ with $|\dot x|\le1$ even in darkness. During $0\le t\le T$ prepare one of the normalized modes
$$
 u_j(t)=\sqrt{p(t)}e^{2\pi i j x(t)},\qquad j=0,\ldots,m-1,
 \quad 0\le p\le 1/A,\quad \int_0^T p\,dt=1,\quad A>0 .
$$
Any phase common to every mode cancels. The clock, support window and intensity are shared. The only code is the indicated integer multiplier. An error-free certain receiver for a single photon exists exactly when these modes are orthogonal. The optical conditions are
$$
 M_k=\int_0^T p(t)e^{2\pi i k x(t)}dt=0,\qquad 1\le k<m .
$$
This is ordinary orthogonal mode sorting. A coherent receiver may wait until the end of the signal and need extra time to report. Exact time limitation is an ideal envelope model as in [91I](fastphase.md). The minimum **signal duration** is
$$
 \boxed{T_*=\max\{A,\ 1-(1-A)/m\}.}
$$
In seconds, for minimum on-time $a$ and base cycle $C$, this is $\max\{a,[(m-1)C+a]/m\}$.

**Attainment.** For $A\le1$ take $x(t)=t$ and illuminate at density $1/A$ on $[j/m,j/m+A/m]$ for $0\le j<m$. In each moment the integral over one flash is multiplied by a vanishing geometric sum. For $A\ge1$ take $T=A$, constant density $1/A$ and $x(t)=t/A$. No shorter delivery is possible. The earlier two-label answer is recovered exactly.

## Proof that no clock can do better

The key distinction is between **time spent at a phase** and **light sent there**. A slow clock can give one angle a lot of weight. It must still traverse every intervening angle, even if the light is off.

### 1. The established gap before accounting for brightness

Take $0<A<1$, since the other case is settled. We only need to consider $T<1$. Translate the range of the unwrapped clock to $[-b/2,b/2]$, where its span $b$ satisfies $b\le T$. Translation preserves the zeros. Write $\theta=2\pi x$ and $b_0=1-1/m$. The [known support bound](manyflashes-protocol.md) requires $b\ge b_0$.

For a short verification use [89B's argument](finitewait.md). Put $v_j=(-1)^j\sin((j+1)\pi/m)$ for $j=0,\ldots,m-2$ and $Q=\sum_j v_j e^{ij\theta}$. Averaging against $p\,dt$ and using the vanished moments gives
$$
 \frac{\mathbb E[\cos\theta\,|Q|^2]}{\mathbb E |Q|^2}
 =\frac{\sum_{j=0}^{m-3}v_jv_{j+1}}{\sum_{j=0}^{m-2}v_j^2}
 =-\cos(\pi/m).
$$
The last equality is the sine addition rule with zero boundary values. A shorter span has all cosines strictly higher. At equality $b=b_0$, light must be supported on the endpoints and the finitely many roots of $Q$. The clock has to spend at least $A$ time at these isolated angles and at least $b_0$ traversing between extremes. To see the latter, the time measure on the phase range dominates ordinary length, as proved in step 3. Thus this degenerate case is slower than $T_*$.

### 2. A test function that counts the illuminated portion of an arc

Take $b_0<b<1$, put $\alpha=\pi b$ and $a_b=mb-(m-1)\in(0,1)$. On the phase interval use
$$
 f(\theta)=(-1)^{m-1}\frac{\cos(m\theta)-\cos(m\alpha)}
                                  {\cos\theta-\cos\alpha}.
$$
The removable endpoint values are filled in by continuity. The identity $\cos(m\theta)=T_m(\cos\theta)$ with the Chebyshev polynomial shows that $f$ has degree $m-1$ in the cosine. More explicitly,
$$
 f=c_0+\sum_{k=1}^{m-1}c_k\cos(k\theta),\qquad
 c_0=(-1)^{m-1}\frac{\sin(m\alpha)}{\sin\alpha}>0,\qquad
 c_k=2(-1)^{m-1}\frac{\sin((m-k)\alpha)}{\sin\alpha}.
$$
Multiplication by the denominator verifies this by cancellation. We need precisely two facts, writing $f_+=\max(f,0)$.

* **Area.** In cycles, the positive regions are $m$ intervals of length $a_b/m$ centered at $(j-(m-1)/2)/m$ for $j=0,\ldots,m-1$. This follows by reading the numerator's sign between its zeros. They fit from $-b/2$ to $b/2$. Their integrals of every harmonic $1,\ldots,m-1$ vanish in sum by the regular polygon identity. Consequently
$$
 \int_{-b/2}^{b/2} f_+(2\pi x)\,dx=a_b c_0.
$$
* **Height.** The largest value is $m c_0$, attained only at the endpoints. To check it, write $y=\cos\theta$, $q=\cos\alpha$ and $P(y)=(-1)^{m-1}T_m(y)$. Then $f$ is the secant slope from $q$ to $y$. Between $q$ and $y_0=-\cos(\pi/m)$, $P'(y)=m\sin(ms)/\sin s$ for $y=-\cos s$, $0<s\le\pi/m$. This is strictly decreasing in $s$, since $u\cot u$ decreases on $(0,\pi)$. Hence each nontrivial secant there lies below $P'(q)=m c_0$. Beyond $y_0$, the numerator cannot exceed its value at $y_0$ because $P(y_0)=1$, and the denominator only increases.

### 3. Charging a stop or reversal to the clock

Let $\nu$ be the time measure mapped to phase, so $\int g\,d\nu=\int_0^T g(x(t))dt$. It dominates ordinary length $dx$ on the range. For any continuous $g\ge0$ integrate between times that achieve the two extremes. The absolute change of a primitive of $g$ is the integral over the range. It cannot exceed $\int g(x(t))|\dot x|dt\le\int g\,d\nu$. Therefore $\nu=dx+\eta$ on this interval with $\eta\ge0$ of mass $T-b$. This permits an atom during a pause and counts revisits.

The vanishing moments give $\int p f\,dt=c_0$. Now the peak, area and height give
$$
 A c_0\le\int_0^T f_+(2\pi x(t))\,dt
       \le [a_b+m(T-b)]c_0=[mT-(m-1)]c_0.
$$
Dividing by $c_0$ proves the lower bound. No angular density limit was silently imposed.

**Equality for $0<A<1$.** All excess time must be at phase endpoints, and all positive regions of the ordinary traversal must be fully lit. The negative regions must be dark. Any extra time at the endpoints must also be fully lit. The ordinary illuminated part already cancels the first moment. A positive combination of the two endpoint phasors cannot vanish since $1/2<b<1$. Hence $T=b$ and the clock traverses at full speed with one sign. The flash pattern is forced up to translation, orientation and null sets. The proof makes no uniqueness assertion in the delivery-limited regime.

## A laboratory inequality allowing imperfect overlaps

The identical argument without setting $M_k$ to zero yields
$$
 -\sum_{k=1}^{m-1}c_k\Re M_k
 \ \ge\ c_0\left[1-\frac{mT-(m-1)}{A}\right]
$$
for the calibrated centered arc $b_0<b<1$. In the three-label example take $A=.60$ but cut the available window and actual span to .75. Then $f=1-2\sqrt2\cos\theta+2\cos(2\theta)$. This forces
$$
 S=\frac{2\sqrt2\,\Re M_1-2\,\Re M_2}{2\sqrt2+2}\ge .12081229\ldots .
$$
An independently calibrated phase origin matters for the real parts. For a signed binary measurement, draw harmonic 1 or 2 with probabilities proportional to $2\sqrt2$ and 2. Split one photon into balanced paths, apply the selected phase program to one path, then recombine. Assign $+1,-1$ to the sum and difference exits. Reverse the signs for harmonic 2. The mean is $S$. Ordinary classical interference gives the same expression for the signed normalized intensity difference. A known single photon gives no ideal blanks or coincidences.

Count silence, double detections and uncertain gates as $+1$ for this lower-tail challenge, retaining every launch. With 20000 independent trials reject the joint clock, preparation and readout premises only for a mean below
$$
 .120812289-.025-\sqrt{2\log(200)/20000}=.0727942\ldots .
$$
The one-sided risk is .005 if the adverse shift in the score is at most .025. Verify center and angular excursion, global speed through darkness, peak, amplitude matching, splitter imbalance, unintended modes, gate recovery, dark signals and extra photons independently. Equal efficiency $\eta$ alone gives probabilities $\eta(1\pm S)/2$ for the two signs and $1-\eta$ silent after relabeling, with zero doubles. The [power calculation](manyflashes-power.csv) allows losses this way. If a fraction $\epsilon$ of gates is arbitrarily contaminated, its additional adverse contribution is at most $2\epsilon$ and must fit the allowance.

A broken clock can reset to three cube roots of unity in separate windows instead of physically sweeping through them. Both moments vanish. At .95 efficiency that control is detected with probability .99936 by a binomial sum. For the allowed calibrated span the numerical minimum of the score on 12000 midpoint cells is .20348. The sufficient experimental inequality is intentionally weaker than the optimal score at this shorter duration. A failure of the test could reflect loss of visibility. No comparison here predicts a conflict with ordinary quantum optics.

## Reproduction and limits

Run **python3 -B LocalExchange/manyflashes.py** in the [pinned environment](README.md#replay), seed 91010. Direct integration checks all moments of the proposed schedules. The [independent programs](manyflashes-mesh.csv) allocate light to a grid with trapezoidal traversal capacities, then buy extra dwell at arbitrary nodes. They impose all real and imaginary moment equations and minimize extra time. There are 150 cases with primal and dual checks at $10^{-8}$. These grid solutions allow atoms for the approximated traversal and incur a separate quadrature error. The table reports a lower-bound allowance from replacing the positive-area integral with its grid sum. At the minimal arc the separate check counts capacity on polygon nodes exactly. For seven labels and .41 on-time, reducing span to .886429 needed .035249 extra cycles on 768 intervals. The resulting .921677 exceeds the optimum .915714. [Area and height checks](manyflashes-checks.csv) use numerical integration. The 30000 repetitions per statistical setting have no role in the proof.

**Decision.** The finite-peak correction follows from a phase arc, a peak bound and one polynomial. The polygon and unlimited-peak gap were already known. This explains the shortest duration for a specified family of records. It does not explain the physical origin of the harmonics, the peak, an action unit or an individual measurement.

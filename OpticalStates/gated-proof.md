# 37X · A finite-span obstruction for the optical area

[Reader note](gated.md) · [Literature and controls](gated-protocol.md) · [Numerics](gated-check.md)

## 1. The simple exact meter

Let $f,g$ be real smooth compact primitives of two signed power-normalized fields. Allow continuous compact piecewise smooth examples in $H^1$ as well. Use $\|f\|_A=\sqrt{\mathcal A(f)}$ from [33G](../ActionScale/boundary-proof.md). Time units and power calibration are fixed. The gate $\chi$ is real and dimensionless. Define
$$
Z_\chi(f,g)=\frac12\int\chi(t)\,[f(t)g'(t)-g(t)f'(t)]dt .
$$
Both factors in each product are available from the fields and running integrals from the initial zero. For the whole trace,
$$
Z_1(f,g)=\int f g'=\sigma(f,g),\qquad
|Z_1(f,g)|\le\|f\|_A\|g\|_A .
$$
Integration by parts and the Fourier Cauchy–Schwarz inequality give these statements. This has units of action. It is the **negative** of the imaginary part in [37T](turning-proof.md). It is additive in gate weights. Its signed accumulated value need not increase. A dimensionless loop phase requires a physical calibration and a loop operation.

## 2. No action bound for an unanchored finite gate

Let $\chi$ be any nonzero smooth compact gate. Choose a fixed smooth compact $g$ with $\int\chi g'\ne0$, for instance $g=\chi'$ in numerical units. Fix an interval $[-a,a]$, $a>0$, containing both supports. In the auxiliary upper half-plane of 33G, take the radial trial surface
$$
F(r)=M
\begin{cases}
1,&r\le a,\\
1-\log(r/a)/L,&a<r<a e^L,\\
0,&r\ge a e^L ,
\end{cases}
\qquad r=\sqrt{t^2+y^2},\quad L>0 .
$$
Its trace $f_L$ is compact with the baseline fixed to zero at both infinities. The principle of least squared slope gives
$$
\|f_L\|_A^2\le\pi\int_a^{a e^L} \frac{M^2}{r^2 L^2}r\,dr=\frac{\pi M^2}{L},\qquad
\int|f_L'|^2dt=\frac{2M^2}{aL^2}(1-e^{-L}) .
$$
This is the critical logarithmic cutoff of the [existing Sobolev result](gated-protocol.md) in the project's sheet convention. Smooth the trace by a compact nonnegative unit mollifier with support within the spare margin to keep a flat core. Convolution cannot increase either quadratic norm. Since $Z_\chi(f_L,g)=M\int\chi g'/2$, fixed $M\ne0$ disproves action continuity even at $(0,g)$. With $M=\sqrt{L/\pi}$ in the specified units the action stays at most one and the reading diverges. The field energy even tends to zero. Meanwhile $Z_1=0$ because the second trace returns to zero inside the flat core.

A smooth switch from an early constant to a late constant with nonzero derivative somewhere admits the same example localized around that change. A sharp stop inside a constant part of $f_L$ with $g(T)\ne0$ yields $M g(T)/2$ for compact $g$ supported inside the core. Full cancellation is recovered only after the remaining part. The origin is operationally fixed at the remote start, so the failure is possible even before quotienting by constants.

## 3. Why a better local reading cannot simply be added

**Claim.** For arbitrary pulse durations there is no collection of continuous local contributions with a common finite upper bound $H$ on their time spans whose ordinary sum or integral equals $Z_1$ on every pair of smooth compact primitives. Continuity here means in the two action norms for each contribution. Local means it depends only on the two traces in its own predetermined time interval, of length at most $H$. Assume the claimed sum or integral exists for each input with the same summation rule. A single common reference transmitted from earlier times, adaptive intervals carrying earlier data or nonlinear processing of the collection are outside the premise.

Indeed, on any one such interval a fixed shift of $f$ can be produced by adding a translated flat cutoff with fixed $M$ from §2. Its norm tends to zero. All these inputs look identical on that interval after the shift. By continuity the local contribution is independent of either local constant. This conclusion needs no uniform bound on the sensitivities of different intervals.

Now move along the four sides of a unit square by smooth ramps of the two coordinates, separating the ramp supports by gaps longer than $H$. Start and end at the origin. On each allowed interval at least one coordinate is constant. For each local contribution $D$, invariance then forces
$$
D(f,g)-D(f,0)-D(0,g)+D(0,0)=0 .
$$
The same identity survives summing or integrating. For the desired area the left side is one. This contradiction covers nonlinear $D$ as well. If only the two **fields** are available locally, one vanishes on each interval and the same mixed difference argument needs no continuity. Finite-dimensional storage with an unlimited retention time is a different premise.

## 4. A local repair and its limitation

For a fixed compact Lipschitz gate and bounded nonnegative compactly supported density $\phi$ of integral one, let $m_f=\int\phi f$ and replace the traces by $f-m_f,g-m_g$. The reference can lie just before the gate. Put $F=f-m_f$, $G=g-m_g$. The new reading is
$$
Z_\chi(F,G)=\tfrac12\{\sigma(\chi F,g)+\sigma(f,\chi G)\}.
$$
For the second term integrate by parts against compact $\chi G$. To see boundedness define
$$
w(y)=\int\frac{|\chi(x)-\chi(y)|^2}{(x-y)^2}\,dx\le\frac{C_\chi}{1+y^2}
$$
in fixed time units, by the Lipschitz bound near the diagonal and compact support at infinity. Splitting the difference of a product in the [33G double integral](../ActionScale/boundary-proof.md) gives
$$
\|\chi F\|_A^2\le 2\|\chi\|_\infty^2\|f\|_A^2+\frac1\pi\int w(y)|F(y)|^2dy .
$$
Jensen gives $|F(y)|^2\le\int\phi(x)|f(y)-f(x)|^2dx$. The quantity $w(y)\phi(x)|x-y|^2$ is bounded, so the last integral is controlled by a constant times $\|f\|_A^2$. Apply the same argument to $g$ and §1. This explains the need for an averaged reference. A point value on the critical action space is not a continuous anchor.

Another repair restricts the inputs to $|\omega|\ge\lambda>0$. Then $\|f\|_2^2\le\mathcal A(f)/\lambda$ so the product estimate works with the original zero reference. The constants deteriorate as $\lambda\downarrow0$. A strict spectral gap excludes nonzero compact pulses. A fixed common duration bound also works for smooth gates. For a primitive supported in an interval of length $D$, the cross integral in 33G with the exterior of the interval gives $\mathcal A(f)\ge4\|f\|_2^2/(\pi D)$ by integrating $1/(x-y)^2$ outside. Neither repair meets §3's arbitrary duration premise.

With a new origin at each interval start, the missing correction for a piece of displacement $(\Delta f,\Delta g)$ starting at $(f_0,g_0)$ is $(f_0\Delta g-g_0\Delta f)/2$. This is the second-level concatenation term of [Chen's identity](gated-protocol.md). It needs information beyond an independent local sum.

## 5. A stable causal alternative with unlimited memory

Use the causal isometry $W$ and log-rate rotation $K$ of [37V](mixer-proof.md) with constant oriented fraction $c>0$. Then
$$
Y_\chi(f,g)=-c^{-1}\int\chi(t)\langle Wf(t),KWg(t)\rangle_{dk}\,dt,\qquad
|Y_\chi|\le c^{-1}\|\chi\|_\infty\|f\|_A\|g\|_A .
$$
This is additive, stable even on sharp gates, and $Y_1=Z_1$ for every pair. Its local readings can differ from $Z_\chi$. It requires unbounded temporal reach and an explicit gain $1/c$, equal to $\pi/2$ for the first design. The gain can approach one by the [37W cascades](deadline-proof.md), with a timing cost. The construction disproves any blanket claim that causality forbids signed area accumulation.

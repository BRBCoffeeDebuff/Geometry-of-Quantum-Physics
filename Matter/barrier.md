# 25C · How much can a forbidden distance explain?

28 December 2026 · [Research record](README.md) · [Literature and frozen comparisons](barrier-protocol.md) · [From shortest times to wave histories](../TemporalPaths/minimum.md)

Imagine a wave meeting a hill too high for a classical particle to cross. Inside the hill, waves can fade exponentially. Give each thin slice a score equal to its thickness times the local rate of fading. Add up those scores to make a dimensionless distance.

**For one uninterrupted hill the distance puts a ceiling on transmission.** An exact wave calculation gives a further penalty if the local rates depart from the particular rate that makes the hill easiest to cross at that distance. This gives us a way to infer something about the hill from the outgoing wave.

Now cut the hill into two identical slabs. Slide the second along an otherwise empty track, keeping the source and detector fixed. The amount of forbidden material stays the same. How different could the measured results be?

![Changing the gap between identical slabs at fixed external length. The two resonance peaks have different slopes of phase against frequency.](barrier.png)

In this example **7.07%** gets through when the slabs touch and **100%** at the first peak. Reflections in the gap can cancel the wave reflected straight back at the source. Each individual slab reflects about 58% of the incident power. The pair can be transparent.

There is a further surprise. At the two peaks drawn here even the phase of the transmitted wave agrees. Vary the source frequency a little, keeping the hardware still. At the second peak the outgoing phase turns substantially faster. The two slopes correspond to 17.88 and 26.55 units of time. A phase slope is a response to changing the frequency. Assigning it to an individual particle's time inside a barrier would require a clock model.

**Verdict on the time-space idea.** A positive sum over forbidden slices gives useful information for one hill. It fails as a general routing or transmission law. The geometry that composes correctly is the familiar one for reflected and transmitted waves, where two changes can cancel. Neither observation implies a shorter physical trip or an extra time dimension. No measurements of real particles were made.

## Two quantities an experiment could compare

At a fixed energy measure the fraction of incident flux transmitted, $T$, including every launch in the denominator. Separately measure phase relative to a free calibrated arm at nearby frequencies. Specify reference planes, since moving a plane adds free propagation time. Use an incident wave narrow enough that averaging over the resonance is controlled. Monitor the reflected wave and lost power too.

| Single slab at the same forbidden distance 1 | Transmission | Ceiling with shape information |
|---|---:|---:|
| Matched rectangle | 41.997% | 41.997% |
| Two equal layers with decay rates 0.4 and 1.6 | 32.599% | 35.254% |
| Smooth interior with rate $1+0.8\cos(2\pi x)$ for $0\le x\le1$ | 32.973% | 35.936% |
| Thin rectangle of rate 16 and width 1/16 | 1.110% | 1.463% |

[Data including reversals, permutations and simulated stacks](slabs.csv). Exact textbook scattering gives each result directly. A blunt exponential estimate $e^{-2}$ would give 13.534% in every row. Its usual use is as a leading estimate under semiclassical conditions. The abrupt interfaces and moderate distances here do not meet those conditions.

## Technical appendix

### 1. Define the geometry and comparison

Assume the steady, scalar, one-dimensional Schrödinger equation, constant positive mass $m$, action calibration $\kappa$, real local potential $V$, fixed energy $E>0$, free identical leads, no absorption or extra modes. Use $e^{-iEt/\kappa}$, and reference amplitudes at the bounding planes. The free wave number and speed are $k=\sqrt{2mE}/\kappa$ and $v=\kappa k/m$. On a finite interval $[0,L]$ suppose $V\ge E$ almost everywhere and integrable. Define

$$
 b(x)=\sqrt{2m(V-E)}/\kappa,\quad
 A=\int_0^L b\,dx,\qquad
 J_b=\int_0^L\frac{(b-k)^2}{2k}\,dx .
$$

Both integrals are dimensionless. $J_b$ is a profile mismatch, unrelated to the phase rotation $J$ of the earlier notes. Threshold regions $b=0$ are included. On a line $A$ is just the integrated forbidden part of the semiclassical action divided by $\kappa$. A path crossing every slice once minimizes this nonnegative cost, with no unique route selected on zero-cost portions.

For $y=(\psi,\psi'/k)^t$ the equation on this interval is

$$
 y'=H(x)y,\qquad H(x)=
 \begin{pmatrix}0&k\\ b(x)^2/k&0\end{pmatrix}.
$$

The real transfer matrix $M$ takes $y(0)$ to $y(L)$ and has determinant one by zero trace. In traveling components, $W=B^{-1}MB$, where $B$ has columns $(1,i)^t,(1,-i)^t$. Imposing $(t,0)^t=W(1,r)^t$ gives $t=1/W_{22}$, $r=-W_{21}/W_{22}$. With equal leads this conserves flux $T=|t|^2=1-|r|^2$. Direct substitution gives

$$
\frac{1}{T}-1=\frac{(M_{11}-M_{22})^2+(M_{12}+M_{21})^2}{4}.
$$

The singular values of $M$ are $e^u,e^{-u}$ with $u\ge0$. Using $\det M=1$ in the same expression gives $\sinh^2 u=1/T-1$, or $T=\mathrm{sech}^2 u$. This is the known [hyperbolic transfer distance](barrier-protocol.md), recoverable from one measured intensity ratio. A total distance obtained only after measuring $T$ does not explain it. The predictive question is what can be inferred beforehand from $b$.

### 2. A quantitative penalty for one uninterrupted hill

Under these assumptions,

$$
 \mathrm{sech}^2(A+J_b)\ \le\ T\
 \le\ \frac{1}{1+(\sinh A+J_b)^2}
 \ \le\ \mathrm{sech}^2 A .
$$

**Outer bounds already available.** The left side is [Visser Eq. 46](barrier-protocol.md), since $(k^2+b^2)/(2k)=mV/(\kappa^2 k)$. Equivalently the largest eigenvalue of the symmetric part of $H$ bounds instantaneous log norm growth by this integrand. For the rightmost ceiling, start at $y=(1,1)^t$. Positive components stay positive and $(\log(y_1 y_2))'=k y_2/y_1+(b^2/k)y_1/y_2\ge2b$. Thus the norm grows at least by $e^A$ by the arithmetic–geometric mean inequality. This is precisely the two-component implication of [Mierczyński Prop. 1.1](barrier-protocol.md).

**Keeping the first mismatch term.** Expand $M$ as the ordered integral series of products $H(x_n)\cdots H(x_1)$, $0<x_1<\cdots<x_n<L$. The norm series is bounded by $\exp\int\|H\|$, justifying summation. Even terms are diagonal. Each odd term before integration is off diagonal with nonnegative entries whose product equals $\prod_j b(x_j)^2$ by the determinant. Half their sum is at least $\prod_j b(x_j)$. Its integral over the ordered simplex is at least $A^n/n!$. For $n=1$ keep the exact value $A+J_b$. Therefore

$$
 \sinh u\ \ge\ (M_{12}+M_{21})/2
 \ \ge\ \sinh A+J_b .
$$

This yields the middle ceiling and a directly usable inverse estimate

$$
\int_0^L(b-k)^2 dx
\ \le\ 2k\left(\sqrt{T^{-1}-1}-\sinh A\right).
$$

Use a lower confidence limit on $T$ and a lower bound on $A$ for this upper estimate at fixed $k$. A significantly negative right side indicates a failed premise, calibration or model. Reaching the simple ceiling requires $b=k$ almost everywhere. The matched rectangular solution attains it at any chosen $A$ by setting $L=A/k$, $V=2E$. A threshold slab $b=0$ has $M_{12}=kL$, $M_{21}=0$ and $T=1/[1+(kL/2)^2]$. This saturates the strengthened ceiling and rules out a uniformly larger multiplier of $J_b$ with no further restrictions. Strictly forbidden constants approaching zero give the same limiting obstruction.

**What is lost by integration?** For constant $b>0$, direct propagation gives $\sinh u=(b/k+k/b)\sinh A/2$. With $A>0$ fixed and width $A/b$ there is no positive transmission floor from $A$ alone as $b$ grows. Even knowing $A,J_b$ does not generally specify $T$. Permuting the same three equal layers of rates $0.2,1,1.8$ gives transmissions 0.310231, 0.311839 and 0.306477 in the first three orders in the table. Full reversal preserves $t$ by reciprocity. Other permutations need not. A completely empty interval has $A=J_b=0$ and unit transmission. An extended free gap has $V=0<E$ and falls outside the positivity proof.

### 3. A gap can undo the attenuation

Use an arbitrary such slab and its spatial reverse, with single-slab transmission $S=|t_s|^2$. Write $r_c$ for reflection from the inner side, the same complex amplitude on both inner faces by mirror symmetry. Then $|r_c|^2=1-S$. Let $d$ be the free gap. Include free space outside so that the free length $D$ and total distance between reference planes $2L+D$ stay fixed. Summing round trips, or multiplying the three matrices, gives

$$
t_d(k)=\frac{t_s(k)^2 e^{ikD}}{1-r_c(k)^2 e^{2ikd}} .
$$

At the carrier $k_0$ resonance occurs at $k_0d+\arg r_c=0$ modulo $\pi$. At such a gap $T=1$. This rules out the single-hill ceiling applied to the sum of the two forbidden integrals. The free transfer is a rotation with a negative off-diagonal entry for small positive gaps. The positive-product proof no longer applies. In the matched rectangular case $k_0=1$, $b=1$, $L=1$, $r_c=-i\tanh1$ and $t_s=\mathrm{sech}\,1$. Thus the touching value is $\mathrm{sech}^2 2$, the first resonances are at $\pi/2$ and $3\pi/2$.

**A delay difference that survives the cancellation.** Compare adjacent resonances $d$ and $d+\pi/k_0$ at fixed $D$. Their entire complex transmissions agree at $k_0$. Scan a narrow range of $k$ with $V$, each gap and the reference planes held fixed. Define $\tau_d=\partial_\omega\arg t_d$ with $\omega=E/\kappa$. Subtracting an empty-reference phase would change both slopes by the same amount. Only the explicit $d$ in the derivative of the denominator differs at the common carrier. The derivative of the unknown single-mirror phase cancels. Thus for $0<S<1$,

$$
 \tau_{d+\pi/k_0}-\tau_d
 =\frac{2\pi}{k_0 v_0}\frac{1-S}{S}
 \ \ge\ \frac{2\pi}{k_0 v_0}(\sinh A+J_b)^2 .
$$

The distance has regained a predictive role for this *difference*, despite both peak transmissions being one. The equality on the left is ordinary cavity physics. The [rectangular phase-time expression](barrier-protocol.md) is prior work. The inequality on the right uses each uninterrupted mirror's shape. It requires no estimate of how long a particle privately spends in either slab.

**Independent identity for the check.** At perfect transmission, differentiate the physical wave equation with respect to $k$ at fixed potential, denoting the derivative by a dot. The derivative in space of $\psi^*\dot\psi'-\psi'^*\dot\psi$ is $-2k|\psi|^2$. With incoming amplitude one and zero reflection at the carrier, the boundary values are $i$ on the left and $i+2ik\,t^*\dot t$ on the right. Contributions from the derivative of the reflection amplitude cancel. Consequently $\partial_k\arg t=\int |\psi|^2 dx$ over the complete interval. Divide by $v_0$ to recover the phase slope. This identity at a transmission peak cannot be used without the reflection terms off resonance.

## Calculations and prospective test

The [simulation](barrier.py) uses $\kappa=m=k_0=1$, so that speed is one and the unit of time is $1/(k_0 v_0)$. It integrates backwards from a purely outgoing wave, normalizes by the incoming flux and integrates the density. Independent layer matrices use elementary functions. For the smooth slab the decay rate at the carrier varies as $1+0.8\cos(2\pi x)$ inside the slab. During a frequency scan the **potential** stays fixed at $(1+b(x)^2)/2$ in these units.

| Slab mirrored about the gap | Short resonant gap | Change in phase slope from the integrated density | Lower bound from $A,J_b$ |
|---|---:|---:|---:|
| Flat matched | 1.570796 | 8.677694 | 8.677694 |
| Two steps | 1.896972 | 12.991244 | 11.539511 |
| Smooth interior | 1.734746 | 12.772089 | 11.201425 |

[Full gap scan](resonance.csv) · [Phase step and control data](phase-delay.csv) · [Integration and layer refinements](barrier-checks.csv). Among the flat, stepped and smooth pairs the largest discrepancy in the final phase-slope changes was below $10^{-7}$. The coarse phase step 0.01 missed the flat short peak slope by 0.045. For smooth mirrors the midpoint layers at the final resolution give complex amplitude errors below $5\times10^{-10}$. The [single slabs](slabs.csv) include 256 random profiles and 18 deterministic controls. Maximum flux error was below $2\times10^{-14}$. Evaluating the weakest lower bound by directly squaring a hyperbolic cosine overflowed for the highest thin slab. The code now records its logarithm too. A displayed zero there is numerical underflow in a rigorous positive lower bound. These are convergence checks, without certified rounding enclosures.

**A broken prediction.** Shorten the second flat mirror from 1 to 0.7 and compensate with external free space. At the old short gap the peak reaches only 91.51%. Detuning the matched gap by 0.04 gives 97.94%. A coherent stack must be calibrated for both mirror balance and separation.

**Bandwidth.** With Gaussian incident wave-number density and standard deviation 0.001, integrating the scattered power gives 0.070651 at contact and 0.999874 at the first resonance. With spread 0.05 the values are 0.071949 and 0.817079. The latter resonance misses the preselected 0.02 bias allowance by a wide margin. The long peak drops further to 0.623261. [Quadrature refinement and reflected power](bandwidth.csv) use a ten-standard-deviation window, omitting less than $2\times10^{-23}$ input weight. This is a flux fraction integrated over the complete packet. A time gate that discards the late part changes the measurement.

**Primary experimental comparison.** Independently prepare a very dilute, narrow-band packet or program an equivalent one-dimensional scalar wave line. Use an empty-track calibration for $k_0,v_0$ and the propagation phase, independent potential and thickness measurements for $b$, and single-mirror tests for balance. Monitor background, both output fluxes, lost particles, detector saturation, spectral tails and drift. Randomize the contact and first-peak settings. Use the total launched population as denominator in each. Missing trials must be registered and included in the bias budget. A wave bench requires the actual mode equation and calibrated power fractions. Ordinary dielectric interfaces or a photon click by themselves need not implement this equation or readout.

At 4,000 independent readings in $[0,1]$ per setting, Hoeffding and a union bound on the two means give simultaneous 95% half-width $\sqrt{\log(80)/(2\cdot4000)}=0.02341$ rounded upward. Add at most 0.02 absolute systematic error per setting. Reject equality from a forbidden-distance-only prediction if the measured difference exceeds 0.08682 in absolute value. The ideal expected difference is 0.92935. If the small bias budget is unverified, the comparison is inconclusive. A null contrast at this precision would challenge the calibrated coherent implementation. The measured contrast would challenge equality for the tested preparations, without distinguishing quantum and classical linear waves. For the secondary phase readout a combined slope error below one scaled time unit would resolve the predicted difference 8.68. This requires independent phase references and control of spectral curvature. No extra statistical tests are assigned to the other profiles or gaps.

**Simplicity check.** The ordinary calculation needs one complex reflection amplitude and one transmission amplitude for a mirror, its separation and the free propagation phase. It predicts the full interference pattern. A positive distance uses one real integral and gives only a ceiling. The mismatch adds one real integral and improves the estimate, including a bound on a change in phase slope without solving the internal wave. Neither integral replaces phase-sensitive composition. The geometric insight survives as a constraint on scattering. A local shortest route cannot account for all of these data.

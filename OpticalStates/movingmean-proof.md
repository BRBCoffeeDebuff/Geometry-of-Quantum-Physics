# Two moving receivers with only a mean bound on a conserved total

[Guide](movingmean.md) · [Screen](movingmean-protocol.md) · [Checks](movingmean-check.md)

## 1. Stronger and weaker premises

Use [46S's three unconditional optical tests](selfreference-proof.md). The calibrated quarter phase at the target energy $E$ is $q=\pi/2$. Storage need not be stationary. Assume a nonnegative total $H$ including unobserved spill, initially in an arbitrary spectral law on each captured input $v_j$. For the equal mixture of those two inputs assume only
$$
 \mathbb E(H/E)\le1+\delta .
$$
No upper support bound or level spacing is imposed. However, the whole evolution including the interventions must preserve each spectral sector of $H$. In the interaction picture of the common unperturbed motion, at sector $H/E=\lambda$ let $P_1(s),P_2(s)$ be nonnegative local fractions with sum at most $I$, $0\le s\le1$. Assume commutation at the same time for joint probabilities. For the estimates only the operator inequalities are needed. Set the local energies to zero in the zero sector. The fractions at different times may fail to commute. The controlled propagators on this sector satisfy
$$
 \partial_u U_i(u,s)=it P_i(u)U_i(u,s),\qquad t=q\lambda .
$$
Here $t$ is an angle budget, not physical time. Assume measurable bounded fractions on each sector and the associated unitary propagators. Use the direct integral over $\lambda$ for a continuous spectrum. Unitarity and finite first moment suffice for the integrations below. No classical probability distribution over many times is assumed.

**Claim.** At $\delta=0$ and perfect optical tests, the total equals $E$ with certainty on each input and the unperturbed storage is whole on the named body almost everywhere in time. This combines the conclusions of [46Q](during-proof.md) and [46S](selfreference-proof.md) without assuming a common known total per launch. It does require a conserved total. This is not a general speed limit for time-dependent Hamiltonians.

## 2. What the light bounds

Fix one input label. Write A for its intended receiver and B for the other. For a normalized component $v$ at fixed $\lambda$ put
$$
 z_i=\langle v|U_i(1,0)|v\rangle,\quad b=q-1,\quad R=\sqrt{1+b^2},
$$
$$
 G=1-\Re z_A+b\Im z_A + b(1-\Re z_B)-\Im z_B.
$$
Averages $\mathbb E$ below include the two labels with weight one half and their respective spectral laws. In the average, regroup terms by **physical receiver**, once as A and once as B. On each row $k$ the integrated own and other overlaps satisfy $|z_{\rm own}-i z_{\rm other}|\le r_k=2(\sqrt{e_0}+\sqrt{e_k})$ by [46S §1](selfreference-proof.md), where $e_i$ are the optical failure probabilities. This identity uses only isometry and the Choi target, so it still holds for ordered propagators. Thus
$$
 |\mathbb E G-q|\le R\bar r,\qquad \bar r=(r_1+r_2)/2 .
$$
There is no need to resolve sectors in the laboratory. The observable estimate is on the **average**, not on an individual $G$.

## 3. A sector inequality

Let $m_i=\int_0^1\langle v|P_i(s)|v\rangle\,ds$, $m=m_A$, so $m_B\le1-m$. We prove
$$
 \boxed{G\le t,\qquad t-G\ge .005\,t(1-m).} \tag{1}
$$
Equality in the first inequality requires $t=0$ or $t=q$ with $m=1$.

For a real angle $c$ form the curve $p(s)=e^{ic(1-s)}U_i(1,s)v$. Its endpoint is $v$. Differentiating the **start time** gives squared speed $\|(c+tP_i(s))v\|^2$. Since $P_i^2\le P_i$, the squared length is at most $c^2+(t^2+2ct)m_i$. Comparison with the shortest arc of the real unit sphere in the complex Hilbert space gives
$$
 \Re(e^{ic}z_i)\ge C(c^2+(t^2+2ct)m_i),\qquad
 C(x)=\cos(\min(\pi,\sqrt x)).
$$
$C$ is decreasing up to $\pi^2$ and convex on $[0,\infty)$ since $\sin u-u\cos u\ge0$ on $[0,\pi]$ and the constant extension has matching slope. The changes of frame $c$ here are algebra, with no extra hardware. Put $\gamma=\arctan b$, $\alpha=q-\gamma$. Using $c=\gamma$ for A and $c=-\alpha$ for B yields
$$
 G\le q-R[C(\gamma^2+t(t+2\gamma)m)+C(\alpha^2+t(t-2\alpha)m_B)] . \tag{2}
$$

**Small totals, $0\le t\le 2\alpha$.** The B coefficient of $m_B$ is nonpositive, so B contributes at most $b-R\cos\alpha=0$. The A term is at most
$$
 F(t)=1-R\cos(\gamma+t)=1-\cos t+b\sin t\le t .
$$
Here $\gamma+2\alpha=\pi-\gamma<\pi$, and the last inequality with equality only at 0 and $q$ is the [stationary tangent bound](selfreference-proof.md). Moreover replacing $m$ by one loosened the A estimate by at least
$$
 R\frac{\sin(\pi-\gamma)}{2(\pi-\gamma)}t(t+2\gamma)(1-m)
 \ge \frac{b\gamma}{\pi-\gamma}t(1-m)>.1\,t(1-m)
$$
whenever the final factor is positive. This follows by convexity of $C$ or monotonicity of $\sin u/u$. On $[q,2\alpha]$ we also have $t-F(t)\ge b(t-q)^2/2$ since $-\cos t+b\sin t\ge b$ there.

**Large totals, $t\ge3.9$.** The trivial bound $G\le q+2R<3.875$ gives $t-G\ge .005 t$.

**Middle totals, $2\alpha\le t\le3.9$.** Both coefficients are nonnegative, so replace $m_B$ by $1-m$. For $r=5/2$ and $s=3/2$ bound $-C$ by its tangents
$$
 L_r(x)=-\cos r+\frac{\sin r}{2r}(x-r^2).
$$
Then $G-t$ is at most
$$
 B(t,m)=q-t+R[L_r(\gamma^2+t(t+2\gamma)m)+L_s(\alpha^2+t(t-2\alpha)(1-m))].
$$
This is affine in $m$ and convex in $t$. It suffices to bound this **polynomial** on the slightly larger rectangle $[2.1,3.9]\times[0,1]$ at its four corners. The substitution for $m_B$ is used only in the original range.

| $t$ | $m$ | Certified lower bound on $-B(t,m)$ |
|---|---|---|
| 2.1 | 0 | .952 |
| 2.1 | 1 | .0408 |
| 3.9 | 0 | .065 |
| 3.9 | 1 | .094 |

These are rational inequalities. The [short certificate](movingmean.py) encloses $\pi$ by Machin's formula and alternating series, $.518<\gamma<.519$, $1.051<\alpha<1.053$, $1.151<R<1.152$, and uses Taylor polynomials for sine and cosine with remainders below $10^{-9}$. The [unrounded enclosures](movingmean-corners.csv) imply $t-G>.04$ throughout the middle range. This completes (1).

## 4. Consequences and stability

For perfect data $\mathbb E G=q$ and $\mathbb E t\le q$. Equality in (1) must hold almost surely, leaving only $0,q$. The mean then excludes zero. Both labels thus have $m=1$ at total one. Nonnegativity forces the unperturbed vector to lie in the full local eigenspace almost everywhere. Take a common full-measure set for the two columns. Every superposition there has the two whole energy outcomes with its squared path weights by the Born rule. This is a family of single-time statements.

More quantitatively put $L=q\delta+R\bar r$. Then $\mathbb E(t-G)\le L$, $\mathbb E[t(1-m)]\le200L$. Below $2\alpha$ the positive part of $t-q$ averages to at most $\sqrt{2L/b}$ by the quadratic estimate, while the higher range contributes at most $200L$. Since $\mathbb E t\ge q-R\bar r$,
$$
 \mathbb E|t-q|\le2\sqrt{2L/b}+400L+R\bar r .
$$
Divide by $q$ for relative total-energy error. Add $400L/q$ to that bound to control the average sum of absolute local errors including spill on the two basis inputs, integrated over time. Indeed in a given sector a missing fraction can cost at most twice its amount in that sum beyond the total-energy error. These constants are weak. At zero mean slack and small common failure $e$, the unintended mean scales at most as $\sqrt e$ and the absolute error as $e^{1/4}$. The stationary [46S example](selfreference-proof.md) is inside this model and shows both orders are necessary. The finite bound cannot exclude a brief excursion at one instant.

## 5. Exact failure without conservation during the intervention

In a two-level tagged space per input, set $0<f<1$, $x=qf$, $y=2q-x$, $c=\sqrt{(2\pi)^2-(x-q)^2}$, $z=c^2/x$, $\omega=z-y$. Write
$$
 K=\begin{pmatrix}x&c\\c&z\end{pmatrix},\quad Q=|1\rangle\langle1|,\quad D(s)=e^{i\omega sQ}.
$$
Drive the intended local comparison with generator $iD(s)KD(s)^\dagger$ over the unit interval and the other with zero. $K\ge0$ has determinant zero. On undriven input $|0\rangle$ the mean local energy in target units is $x/q=f$ at every time. But the shifted solution is
$$
 D(s)e^{is(K-\omega Q)}|0\rangle .
$$
The constant matrix has eigenvalues $q\pm2\pi$, so the final vector is $i|0\rangle$. Interchange the controls on the other tag and retrieve both labels. The three optical tests are perfect for arbitrarily small $f$. The instantaneous mean during the perturbed evolution is
$$
 f+(\omega/q)\frac{c^2}{(2\pi)^2}\sin^2(2\pi s).
$$
It returns to $f$ at the end after a large excursion. This violates the common invariant-sector hypothesis. Nonnegative generators and a small undisturbed mean alone do not replace it. This explicit two-control example is consistent with [known time-dependent speed-limit failures](movingmean-protocol.md).

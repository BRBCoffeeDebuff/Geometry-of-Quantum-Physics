# Discrete response energy from two interference measurements

[Reader](twosteps.md) · [Checks](twosteps-check.md) · [Literature and protocol](twosteps-protocol.md)

## Main result

Use the [55G apparatus and definitions](sparefringe-proof.md) for one fixed sorted triple $0\le x\le y\le z$, $x+y+z=1$. Write $a=y-x$, $b=z-y$, and $V_1=|C_{xy}|$, $V_2=|C_{yz}|$ for the magnitudes of the **averaged complex** spare responses. The normalized ray distance and measured energy are

$$
u(v)=\tfrac2\pi\arccos v,\qquad
K=\frac{u(V_1)^2}{a}+\frac{u(V_2)^2}{b}.
$$

An identical input has identical control, $V=1$. Omit that zero-width term. If all three inputs coincide a perfect result is impossible. There is no premise about smooth interpolation. This $K$ is dimensionless and uses a prescribed partition. It is unrelated to the value of a mechanical Hamiltonian.

Let $p$ be the error probability of zero or multiple active reports and put $\delta=p+\sqrt{18p(1-p)}$. Then

$$
\boxed{K(z-x)\ge (1-\delta)_+^2.}
$$

In particular, at zero error $K\ge1$. If $K=1$, then $z-x=1$, forcing $(0,0,1)$. The identical empty settings have contrast one, hence [55G](sparefringe-proof.md) forces the full input to report. The blank qubit $(\cos(\pi t/2),\sin(\pi t/2))$ at input $t$, read on the second axis, attains equality. For arbitrary $m\ge4$ the derivation uses the uniform spare and no worst-case speed.

**Proof.** For the two selected pairs [55G](sparefringe-proof.md) gives $V_1+V_2\le1+p+\sqrt{18p(1-p)}$. By concavity of cosine on the first quadrant $u(v)\ge1-v$. Thus the two distances sum to at least $(1-\delta)_+$. Cauchy–Schwarz with weights $a,b$ gives the boxed bound. For $K>0$ let $d=(1-\delta)_+^2/K$. The same bound implies $z\ge d$ and $a\le1-d$. Hence $V_1\ge\cos[(\pi/2)\min(1,\sqrt{K(1-d)})]$. The unconditional probability of a unique report on the largest slot is at least $V_1-\delta$. Scoring failed launches as zero gives the mean receipt bound

$$
EL\ \ge\ d\left(\cos\left[\tfrac\pi2\min(1,\sqrt{K(1-d)})\right]-\delta\right)_+ .
$$

If a putative $d>1$ the data are incompatible. $K=0$ requires $\delta\ge1$. The bounds apply to a fixed triple, or separately conditional on a programmed triple. Measuring $K$ already requires knowing the input gaps. This is a consistency and optimization result, not an independent way to find hidden fractions.

## Sharp fixed-input minimum at zero error

For $a,b>0$ let $f(v)=u(v)^2$. Perfect counts give $V_1\le P_z$, $V_2\le P_x$ where $P_j$ is the probability the corresponding input reports. The cost decreases with both contrasts. The exact minimum is

$$
\min_{0\le r\le1} f(r)/a+f(1-r)/b .
$$

Indeed use the shared instruction "recognize largest" with probability $r$, "recognize smallest" otherwise. The two unrecognized values leave an identical blank. This saturates both limits. Any allocation to the middle instead could only decrease the available contrast. The same construction is allowed within quantum theory, using a classical mixture of local rotations.

The derivative $f'(v)=-(8/\pi^2)\arccos(v)/\sqrt{1-v^2}$ extends at 1. Its magnitude strictly decreases from $4/\pi$ to $8/\pi^2$ since $\theta/\sin\theta$ increases for $0\le\theta\le\pi/2$. The optimum is $r=0$ for $a/b\ge\pi/2$, $r=1$ for $b/a\ge\pi/2$, and otherwise the unique zero of $f'(r)/a-f'(1-r)/b$. Equal gaps give $r=1/2$. If one gap vanishes, only the isolated value can report, with cost the reciprocal of the remaining gap.

## How much does continuous interpolation add?

For this comparison suppose that every spare response can be run over the whole interval with an absolutely continuous purified curve. In a direct sum over spare sites with square-root uniform weights, apply $U_l(t)$ to a purification of each marginal. The resulting unit vector $\Psi(t)$ has inner products exactly $C_{vw}$. Charge

$$
K_\infty=\frac4{\pi^2}\int_0^1
(\|\dot\Psi\|^2-|\langle\Psi,\dot\Psi\rangle|^2)\,dt .
$$

For finite-dimensional piecewise smooth controls all steps are immediate, and the same proof holds with square-integrable derivatives. Ray distance is bounded by length, so Cauchy–Schwarz gives $K_\infty\ge K$ and monotonicity of sampled costs under refinement. Finite samples give no general upper bound.

There is a stronger lower bound at perfect counts. Resolve the spare marginal into the ensemble conditioned on assignment and original triple outcomes. Those probabilities are independent of the choice of spare input. A purification by the corresponding direct sum has the same inner products. Its squared ray speed is at least the average squared conditional speed, since the norm-squared derivative averages exactly and the squared mean phase speed is at most the mean squared phase speed. In each conditional component the input that reported gives yes with certainty on the spare and the two others give no. Thus the responses at endpoints of any gap where that answer changes are orthogonal. Squared speed integrated over that gap costs at least its reciprocal in the chosen units. Therefore, when both gaps are positive,

$$
K_\infty\ \ge\ (P_x+P_y)/a+(P_z+P_y)/b\ \ge\ 1/\max(a,b).
$$

This is sharp. Choose the isolated extreme across the larger gap, with a constant-speed real quarter-turn only across that gap. More generally mix three shared instructions with the specified probabilities and use real quarter-turns exactly when their answers change. All phase velocities vanish in that representation, giving equality in the first bound. For a repeated input use the remaining interval. In the example $(0,1/3,2/3)$ the continuous minimum is 3 and the sampled minimum is $8/3$. A single endpoint test is even weaker. If only the middle reports, the two extremes can be identical and give zero endpoint distance while the two-step cost is 6.

## Simplicity and missing premise

Compared to [55F](litshare-proof.md), two measurable contrasts replace an operator bound and no global smoothness is needed for the sampled result. The price is knowledge of the three fractions, a functional choosing squared angle per gap, and the same local response during calibration and operation. A length alone cannot select whole transfer. Neither the measured angles nor their squares postulate a conversion from a phase order to a physical amount of action.

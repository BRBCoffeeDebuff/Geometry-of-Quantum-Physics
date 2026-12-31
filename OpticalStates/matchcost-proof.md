# A pair of differences sets the monitor efficiency

[Picture](matchcost.md) · [Prior results](matchcost-protocol.md) · [Numerics](matchcost-check.md)

## Assumptions

A classical label $\lambda$ is drawn before and independently of the route. Conditional on that label use the same incident coherent history on all routes. Include any classical source data accessible to both receivers in $\lambda$. Each receiver applies a fixed local quantum effect to its probe and its memory, with arbitrary shared state $\rho_\lambda$ independent of the probes conditional on $\lambda$. No communication or additional route clues. Keep the full singles, balanced doubles and monitor clicks on **all** launches in their respective settings. There is no upper bound on brightness and no deliberate phase averaging.

For each label write $f_L,f_R$ for the local coherent amplitudes at the two full settings and $h_L,h_R$ at balance. The optical probes at balance are a product. Write $\|\cdot\|_a^2=\mathcal A(\cdot)/a$ with action scale $a$ and the [time-boundary minimum](clock-proof.md). Equivalently use the ordinary one-particle norm of coherent amplitudes. The required monitor premise at fixed label is
$$
 m_\lambda\ \ge\ 1-\exp(-K_\lambda),\qquad
 K_\lambda=\|f_L-h_L\|_a^2+\|f_R-h_R\|_a^2 .
$$
It suffices for the monitor to be a trusted threshold detector with independent dark noise and effective transmitted amplitude $W u$ on incident history $u$, where $\|W u\|_a^2\ge K_\lambda$. This follows from the coherent vacuum probability $\exp(-\|W u\|_a^2)$. Here the subscript $a$ includes the same calibration on all paths. A single efficiency near the carrier may not cover other modes.

For linear wave maps $F_i,H_i$ to the full and balanced branches this comparison holds on a prescribed input space if
$$
 \sum_i(F_i-H_i)^\dagger(F_i-H_i)\preceq W^\dagger W
$$
in the action inner product. The scale cancels from this calibration. Coupling to the main receivers can be included either in the wave maps or in the fixed local effects consistently. A common local unitary applied on both routes preserves the difference norm. Different phase or time origins on the two routes generally do not.

## The square

For unit full gains and balanced amplitudes $\sqrt p e^{i\theta_L}$ and $\sqrt{1-p}e^{i\theta_R}$ relative to the two full probes, $K=\kappa\|u\|_a^2$, with
$$
 \kappa=3-2(\sqrt p\cos\theta_L+\sqrt{1-p}\cos\theta_R).
$$
At alignment the minimum in $p$ occurs at $1/2$ by Cauchy–Schwarz, giving $\kappa=3-2\sqrt2$. A 70/30 splitter requires about .231235. Sending all the power to one side requires 1. The minimization is over how we choose the comparison setting. It gives no trajectory for the light. At equal split and both phase errors bounded by $\theta$, .18 efficiency covers $\theta\le\arccos(2.82/(2\sqrt2))\simeq .0772$ radians if nothing else changes. A cost ratio greater than one cannot be covered by passive transmission of the original pulse alone.

## One measurement of two possible pairs

Fix the label and purify the shared memory. Consider the joint click effect $E_L\otimes E_R$ on the actual balanced probe and the hypothetical product of the two full probes. The latter has marginals giving exactly the two full singles, since summing over all outcomes on one side acts by identity. No simultaneous full pulse measurement or copying operation is assumed. Call the mean of the two full probabilities $r_\lambda$ and write $D_\lambda$ for the hypothetical probability of both clicking and $c_\lambda$ for the actual balanced probability. Positivity of the neither event gives $2r_\lambda-1\le D_\lambda$.

Let $F,H$ now denote the unit **state vectors** for these complete joint preparations including the same memory. Standard coherent-state overlap gives $|\langle H|F\rangle|^2=e^{-K_\lambda}\ge1-m_\lambda$. This is the one link from the boundary distance to operational distinguishability. It is not an assertion about an arbitrary field of the same mean action.

**Short bound.** Resolve $F$ into its component along $H$ and a remainder of norm at most $\sqrt{m_\lambda}$. Apply the square root of the joint click effect, a contraction. Thus
$$
 2r_\lambda-1\le D_\lambda\le
 (\sqrt{c_\lambda}+\sqrt{m_\lambda})^2\le2(c_\lambda+m_\lambda).
$$
Taking expectations gives $r-C-M\le1/2$. The constant is attained at zero input with one permanently on receiver and one permanently off, and a quiet monitor. Both disabled give zero on all routes under exact darkness. This line need not be sharp at fixed nonzero rates.

**Binary angle refinement.** For unit vectors and any binary effect $E$, splitting the inner product into $E$ and $I-E$ and applying Cauchy–Schwarz gives
$$
 \sqrt{D_\lambda c_\lambda}+\sqrt{(1-D_\lambda)(1-c_\lambda)}
 \ge\sqrt{1-m_\lambda}.
$$
Parametrize a probability $p$ by angle $\arcsin\sqrt p$. The two angles differ by at most $\arcsin\sqrt{m_\lambda}$. The [known two-state bound](matchcost-protocol.md) therefore gives $D_\lambda\le G(c_\lambda,m_\lambda)$, with
$$
 G(c,m)=
 \begin{cases}
 (\sqrt{c(1-m)}+\sqrt{m(1-c)})^2,&c+m\le1,\\
 1,&c+m>1 .
 \end{cases}
$$
To average the bound one needs **joint** concavity. Write $u=\sqrt{c(1-c)},v=\sqrt{m(1-m)}$. On the open lower triangle,
$$
 G_{cc}=-v/(2u^3),\quad G_{mm}=-u/(2v^3),\quad
 G_{cm}=\frac{(1-2c)(1-2m)-4uv}{2uv}.
$$
The numerator of the mixed derivative is the cosine of twice the sum of the probability angles. The Hessian determinant is therefore nonnegative. The first derivatives vanish along the interior join $c+m=1$. Restricting to lines and using continuity at the edges proves concavity on the whole square. The function is nondecreasing in each argument. Jensen now gives
$$
 \boxed{2r-1\ \le\ \mathbb E D_\lambda\ \le\ G(C,M)} .
$$
At $C=0$ this gives $2r\le1+M$. This is also immediate from the short argument before its final factor of two. The binary angle inequality is tight for an unrestricted binary test between two given pure states. We do not claim tightness for a product of effects with additional marginal constraints.

## Where the proof stops

The same implications apply whenever a common pair experiment and the displayed conditional probability-overlap inequality are justified. Separate averaged singles do not imply it. For a split single photon the full marginals at the illuminated ports are pure one-photon states. Their only common extension is the product with two photons. It is orthogonal to the actual split one-photon state on the arms. The monitor would need $m_\lambda=1$ to cover that distance. At efficiency .18 it cannot. Treating the field amplitude of a single photon as a definite coherent amplitude would insert exactly the hypothesis being tested.

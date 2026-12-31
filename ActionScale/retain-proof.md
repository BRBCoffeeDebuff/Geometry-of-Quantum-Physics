# 33L · Two local sensitivity limits on one retained record

[Physical explanation](retain.md) · [Search and prespecified cases](retain-protocol.md) · [One-deadline calculation](overlap-proof.md)

## Statement

Use the real action coordinate $q$ of 33K in square-root $\hbar$ units with complex structure $J$. For two deadlines $T_1<T_2$ let $P_j$ project onto times before $T_j$. Displace a coherent field by $\theta b$ with one real amplitude $\theta$. Put $a_j=\|P_j b\|>0$ and $g_j=P_jb/a_j$. By 33K the separate Fisher limits are $4a_j^2$. Consider a **single** experiment with a classical record by $T_1$ retained as part of the record at $T_2$. No separate copy or correlated label is available. No assumption of an early destructive measurement is required.

Assume that record probabilities at each deadline are causal on the whole family of coherent displacements, including variations off the specified one-parameter path. Use a common quantum instrument, with any independent private state or quantum memory. Evaluate ordinary classical Fisher information at a regular reference value, using square-integrable scores. Take the origin without loss of generality by conjugating the experiment by the known reference displacement. This changes no equality between laws with matching pasts. Singular parameter points with probability appearing on an initially null set are outside this score statement.

Denote the early and total late Fisher informations by $I_1,I_2$. Set
$$
r_j=\frac{\sqrt{I_j}}{2a_j},\qquad c=|(Jg_1,g_2)|,\qquad S=\|P_2Jg_1\|^2 .
$$
Here $(\cdot,\cdot)$ is the real inner product, and $r_j^2$ is the fraction of the separate optimum. In particular, $I_2$ **includes** $I_1$. The extra conditional information is $I_2-I_1$ by the chain rule. Then

* $0\le r_j\le1$ and $\arccos r_1+\arccos r_2\ge\arcsin c$.
* If $S>0$, a stronger late bound is
$$
r_2\le\cos\left(\left[\arcsin\left(\frac{c}{\sqrt S}\right)
-\arcsin\left(\min\left\{1,\frac{\sqrt{1-r_1^2}}{\sqrt S}\right\}\right)\right]_+\right).
$$
* At $r_1=1$ the sharp fraction of late information is **$1-c^2/S$**. If $S=0$, then $c=0$ and both separate limits can be attained. More generally $c=0$ is necessary and sufficient for simultaneous attainment, in the ideal quadrature model.

The first tradeoff is the [Lu–Wang relation, Eqs. (5)–(6)](retain-protocol.md) after identifying two local directions, despite the single physical parameter. The extra projection into the later past is essential for the second statement. Only the endpoint and the commuting case are claimed sharp here.

## From classical records to real vectors

A common retained record defines a joint positive operator valued measure. Use a Naimark isometry $V$ representing it by commuting multiplication operators on a larger space. For the initial vacuum write $\Psi=V\Omega$. Identify the one-particle space with its image under $V$. In the chosen normalization the derivative of the coherent ket $|t h\rangle$ at zero is the one-particle vector $h$ with norm $\|h\|$. On this complex space $ih=Jh$ in real coordinates. This identification is an isometry, and preserves real and imaginary inner products.

Let $L_j$ be the classical score of the record through $T_j$ at zero, lifted to a function of the full record. For positive $I_j$ set
$$
v_j=L_j\Psi/\sqrt{I_j}.
$$
These are unit vectors. Their complex inner product is real, since it is the expectation of a product of real functions. For bounded real test statistics $Y$ the derivative of their expectation in a displacement direction $h$ is $2\operatorname{Re}\langle Vh,Y\Psi\rangle$. By applying this to bounded truncations of the score and passing to the $L^2$ limit one obtains
$$
2(Vb,v_j)=\sqrt{I_j},\qquad (Vh,v_j)=0\quad(P_jh=0).
$$
The first identity uses the score derivative relation $\partial_\theta\mathbb E_\theta Y=\mathbb E_0(Y L_j)$ at zero, with $Y$ held fixed. The second follows directly from causality for every bounded test. Smooth future displacements suffice by density. Thus the real projection $k_j$ of $v_j$ onto the one-particle space lies in $P_j L^2$. In particular $(Vg_j,v_j)=(g_j,k_j)=r_j$. Cauchy–Schwarz proves the separate limits. If a score vanishes the general upper bounds with zero response are trivial.

## The obstruction and its sharp endpoint

Suppress $V$ in the notation. As $(iv_1,v_2)=0$, the spherical distance between $iv_1$ and $v_2$ in the enlarged real space is $\pi/2$. The triangle inequality for spherical distance, used in both directions, gives
$$
|\pi/2-\arccos(Jg_1,g_2)|\le \arccos r_1+\arccos r_2 .
$$
This proves the first inequality. Equivalently, if $e_j=\sqrt{1-r_j^2}$, then $e_1^2+e_2^2+2\sqrt{1-c^2}\,e_1e_2\ge c^2$. This form can also be obtained by considering the two artificial displacement parameters along $g_1,g_2$, applying the established joint-measurement bound and using that the early record is a marginal.

For the refinement, the component of $ig_1$ perpendicular to $iv_1$ has length $\sqrt{1-r_1^2}$. As $v_2$ is perpendicular to $iv_1$,
$$
|(P_2Jg_1,k_2)|=|(ig_1,v_2)|\le\sqrt{1-r_1^2}.
$$
Choose the sign of the unit vector $w=P_2Jg_1/\sqrt S$ so that $(w,g_2)=c/\sqrt S$. To maximize $(g_2,k_2)$ within the unit ball with this slab constraint, resolve both vectors along $w$ and its orthogonal complement. The transverse components should be parallel. The unconstrained choice $k_2=g_2$ is optimal if allowed. Otherwise use the greatest allowed component along $w$ and the full remaining transverse norm. This is the second bound. It can only strengthen the first since $\arcsin(c/u)-\arcsin(e_1/u)$ increases as $u$ decreases from 1 to $\sqrt S$ when $e_1<c$.

If $r_1=1$, the vector $v_1$ equals $g_1$. The best allowed later direction is
$$
h=\frac{g_2-(Jg_1,g_2)\,P_2Jg_1/S}{\sqrt{1-c^2/S}} .
$$
The denominator is positive since $(g_1,g_2)=a_1/a_2>0$ and $(g_1,Jg_1)=0$. The quadratures $X(g_1)$ and $X(h)$ commute strongly by the Weyl relations, since $(Jg_1,h)=0$. Each is accessible by its deadline in the ideal closure of [33K](overlap-proof.md). Their joint spectral measure has the prescribed causal first marginal, and the entire law through the later deadline depends only on its past. One may first retain finite bins of the early observable by its spectral projections. These projections commute with the later measurement, so the late marginal survives. Refining the bins approaches the continuous early information. Exact sharp continuous readout is an idealization. A finite-energy implementation of the required operations has not been established.

The second quadrature on its own has unit variance and mean derivative $2a_2\sqrt{1-c^2/S}$. It saturates the joint ceiling. The first reading adds no further information when this second one is known, because the derivative of its conditional normal mean vanishes. The later reading **does** add information given the early one. This asymmetry is consistent with the chain rule. For $c=0$ just use $g_1,g_2$ themselves. If they are identical, retaining one result suffices.

## Explicit pulse and checks

The signed **action coordinate**, not the voltage, is
$$
b=\alpha g_-+\beta g_+,\qquad
g_\pm(t)=g(\pm t),\qquad
g(x)=\sqrt{30}x(1-x)\mathbf1_{(0,1)}(x),
\quad\alpha^2+\beta^2=1.
$$
The two lobes have unit norm on disjoint intervals. This continuous piecewise polynomial lies in $H^1$, hence its inverse half derivative gives a finite-energy mean field. That field need not stop at time 1. At deadlines 0 and 1 the normalized directions are $g_1=g_-$ and $g_2=b$. Integrate the Hilbert kernel, using a principal value inside the first lobe,
$$
(Jg_-)(t)=\frac{\sqrt{30}}{\pi}\left[\frac12+t-t(1+t)\log\left|1+\frac1t\right|\right].
$$
Indeed $x(1-x)/(t+x)=1+t-x-t(1+t)/(t+x)$. Thus
$$
d=(Jg_-,g_+)=\frac{13/2-8\log 2}{\pi},\quad
c=\beta d,\quad
S=1-\int_1^\infty |Jg_-(t)|^2\,dt .
$$
For $d$ integrate $(x^2-x^4)\log(1+1/x)$ by parts on $(0,1)$, with antiderivative $x^3/3-x^5/5$ for the polynomial. For $S$ substitute $t=1/z$. The integral removed from one becomes
$\int_0^1[\int_0^1 g(u)/(\pi(1+zu))\,du]^2dz$.
This is regular even at $z=0$ and avoids cancellation in the far tail.

The [independent midpoint grid](retain-grid.csv) evaluates the double kernel for $d$ and the reciprocal tail for $S$, without the analytic formula for the Hilbert transform. At 2,048 points each differs from the primary result by less than $1.2\times10^{-7}$. A direct cutoff has a much slower [tail error](retain-tail.csv). The constrained [optimization](retain.py) in the real span of the two lobes and $P_2Jg_1$ checks the compatible late mode without using the projection answer. Orthogonal directions add no response or cancellation. Its [normalized weights](retain-mode.csv) and joint Gaussian Fisher calculation agree to $10^{-6}$. The two-lobe plot [samples](retain-wave.csv) are for illustration only.

Put the second lobe in an independent physical channel. Then $J$ acts separately on each and $c=0$. A separate whole fresh copy similarly removes the joint-measurement restriction but doubles the preparation resource. In a classical model with a single real white Gaussian fluctuation field in the action coordinate, all projected real values can coexist. Its best two nested matched filters attain both limits with covariance $\alpha$. These three controls in the [table](retain-data.csv) are analytic. Observing two separate optima on different copies could not establish the existence of the classical joint record.

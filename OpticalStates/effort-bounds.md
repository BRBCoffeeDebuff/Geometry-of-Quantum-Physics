# 39R · Limiting costs and bounds that include every time weight

[Reader](effort.md) · [Information theorem](effort-proof.md) · [Checker](effort_cert.py) · [Trial data](effort-trial.csv) · [Bounds](effort-bounds.csv)

## 1. What happens near zero and infinite energy?

Take the exact interval $I=(0,1)$ and $A_0=\log(2)/\pi$. The fraction $r_E$ increases strictly from zero to $1/(2\log2)$. Indeed a nonzero maximizer strictly improves as the derivative price falls. The ideal limiting weight can be approximated in the half-derivative form by smooth functions, or by the explicit cutoff below. The approach is asymmetric,
$$
r_E=\frac{E}{12A_0}+O(E^2)\quad(E\downarrow0),\qquad
\frac1{2\log2}-r_E=\frac{\log(4E)}{2\pi\log(2)\,E}+O(E^{-1})\quad(E\to\infty).
$$

For the weak reading set $g=h'$ with zero integral and $p(s)=\min(s,1-s)$. Then $\int f h=\int p g$. The supremum of $M^2/D$ equals $\|p-\bar p\|^2=1/48$. Dropping $V$ bounds $r_E$ from above. Using $g=p-\bar p$ in the actual quotient proves the expansion from below.

For a strong reading let $h_*$ be the ideal [closed form](gatecost-proof.md) and $\lambda=1/(4E)$. By completion of the square the information deficit times $A_0$ is
$$
\inf_{h\in H^1_0(I)}\{V(h-h_*)+\lambda D(h)\}.
$$
The edge behavior of $h_*$ is $-2\sqrt{s}/\pi+O(s^{3/2})$ on the left and $2\sqrt{1-s}/\pi+O((1-s)^{3/2})$ on the right, with termwise differentiable expansions. At the center its slope has only a logarithmic singularity. Interpolate linearly from each endpoint to the weight a distance $\lambda$ inside. The two straight pieces have bounded derivative energy in total. The unmodified interior contributes $(2/\pi^2)\log(1/\lambda)+O(1)$ to $D$. The change has $V=O(\lambda)$. Indeed rescaling each short piece to unit length leaves the half-derivative energy scale invariant, with amplitude $O(\sqrt\lambda)$. The leading profile $\sqrt u-u$ extended by zero has finite half-derivative energy by the difference quotient $1/(\sqrt u+\sqrt v)$ for $\sqrt u$ and the integrable exterior terms. The higher terms after rescaling have uniformly bounded first derivatives and vanish at both ends. This proves the upper bound.

For the lower bound discard the support constraint and minimize each Fourier component separately. With nonunitary transform $\widehat h(\omega)=\int e^{-i\omega s}h(s)\,ds$ the result is at least
$$
\frac{\lambda}{2\pi}\int_{\mathbb R}\frac{|\widehat{h_*'}(\omega)|^2}{1+\lambda|\omega|}\,d\omega .
$$
For $\omega\ge1$, the two edges give
$$
\widehat{h_*'}(\omega)=
-\frac{e^{-i\pi/4}+e^{-i\omega}e^{i\pi/4}}{\sqrt{\pi\omega}}
+O\!\left(\frac{1+\log\omega}{\omega}\right).
$$
To verify the remainder, cut off the two $s^{-1/2}$ profiles smoothly, use the damped gamma integral and integrate their tails by parts. The edge remainders have integrable derivative. In a distance $1/\omega$ about the center bound the logarithm directly and integrate by parts outside that distance. The remainder and its cross terms in the squared modulus are integrable. The oscillatory product of the two edges contributes only a bounded integral by Dirichlet's test. The two diagonal terms on both frequency signs give $(2/\pi^2)\lambda\log(1/\lambda)+O(\lambda)$, proving the claimed coefficient. The ideal exact weight has infinite derivative energy. An arbitrary finite approximation need not.

## 2. Enclosing the optimum at a prescribed energy

Include an early start $a$ by taking $I=(-a,1)$ and extending the triangular function $p$ by zero before zero. Integration by parts gives $M=\int pg$ and $V=\langle g,Kg\rangle$ for the raw log kernel $K(s,u)=-\log|s-u|/\pi$. Zero integral of $g$ ensures positivity even for intervals longer than one. For any such trial $g$, put
$$
F=2\langle p,g\rangle-\langle g,Kg\rangle-\lambda\|g\|^2,\qquad
r=p-Kg-\lambda g-c .
$$
The arbitrary scalar $c$ disappears against any difference of two trials. Completing the square and dropping the nonnegative log energy of that difference gives
$$
F\le A_0 r_E\le F+\|r\|^2/\lambda .
$$
Thus a good trial at high energy proves sufficiency and a small residual at low energy proves impossibility at the **specified Fisher precision**. The energy thresholds refer to $mr_E=10.8$. They bracket the infinite-dimensional optimum, irrespective of whether the solver found optimal grid weights.

## 3. Arithmetic and subcell verification

Each trial in the [array](effort-trial.csv) uses node units $2^{-25}$ and slope and offset units $10^{-9}$. Use the left endpoint's slope in each cell. Remove the exact interval mean of the slopes. Take $h=0$ at the first endpoint and integrate. The checker works in eighths of a node unit. The time knots include the start, middle and end of the pulse. With slope jumps $d_j$ (right minus left, zero on the exterior), exact integration gives
$$
V=\frac1\pi\sum_{ij}d_i d_j F_2(s_i-s_j),\qquad
Kg(x)=-\frac1\pi\sum_j d_j F_1(x-s_j)
$$
where $F_2(u)=u^2(\log|u|/2-3/4)$ and $F_1(u)=u(\log|u|-1)$, both zero at the origin. Loads and squared slopes use rational cell integrals.

For each subcell of width $w$, linearly interpolate the residual using its two **inside** endpoint values. Only $F_1$ is nonlinear there. A node at distance $d>0$ from the closed subcell contributes at most $w^2/(8d)$ before multiplication by $|d_j|/\pi$, by $|F_1''(u)|=1/|u|$. A touching node contributes at most $w/e<0.37w$ by maximizing $-u\log(u/w)$. Add all allowances to the larger absolute endpoint value. Round that bound up to units of $10^{-14}$, square and integrate. This includes unresolved structure and discontinuities between adjacent slope cells.

The [checker](effort_cert.py) uses integer logarithms at scale $10^{21}$. For positive integer $k$ put $j=\lfloor\log_2 k\rfloor$, $b=\lfloor256 k/2^j\rfloor$. Then $\log(k/2^{28})=(j-28)\log 2+\log(b/256)+\log(1+y)$ with $0\le y=256k/(b2^j)-1<1/256$. The two fixed logs use correctly rounded 55-digit Decimal calculations truncated to the integer scale. Eight alternating terms for the last log leave error at most $(1/256)^9/9$. Each scaled multiplication and integer division contributes under one unit at that operation, and the recursion contracts by $1/256$. Thus total absolute log error is below $10^{-18}$. The value of $\pi$ uses the [previously bounded digits](afford-proof.md). With distances at most five and verified $\sum|d_i|<1000$, the added $10^{-9}$ for the quadratic and $10^{-10}$ for each potential exceed the propagated errors. The final comparisons are rational. The lower-energy rows of the [certificate](effort-bounds.csv) supply upper bounds below 10.8. At the higher energies both the variational gain and the actual Gaussian quotient clear 10.8.

These bounds refer to an ideal endpoint coupling with externally programmed weight. A detector of finite contact width must check its actual effective weight and correct any extra shear, as in [38K](meter-proof.md). They say nothing by themselves about an autonomous mechanism for the record.

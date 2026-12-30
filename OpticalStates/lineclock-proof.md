# 44W · Continuous detunings, causal transmission and the cost of a deadline

[Explanation](lineclock.md) · [Sources](lineclock-protocol.md) · [Checks](lineclock-check.md)

## What is varied?

Use a complex envelope with frequency convention $e^{-i\omega t}$. Let $x=(\omega-\omega_0)/\Omega$ denote detuning in units of positive angular frequency $\Omega$. Study finite vector columns $h$ bounded by one in the upper half-plane, analytic across each designated frequency $x_j$ on the real line. Let $h(x_j)=u_j$ be orthonormal. Write $d_j=\Im[u_j^\dagger h'(x_j)]$, so physical group delay is $d_j/\Omega$. The nodes are chosen in the envelope model. A negative detuning is consistent with positive carrier frequency. The ideal analytic continuation over the whole line is an assumption. Causality and passivity in a measured finite band alone would not establish it.

### Fixed-frequency theorem

For positive dimensionless charges $w_j$ minimize $T_w=\sum w_j d_j$. The minimum column is unique for fixed complex endpoints. Its power fractions at real $x$ are
$$
 \boxed{\quad p_j(x)=\frac{w_j/(x-x_j)^2}{\sum_k w_k/(x-x_k)^2} .\quad} \tag{1}
$$
Take limits at nodes. For this column $h_*$ and optimum $T_*$ the exact deficit of every admissible competitor is
$$
 T_w-T_*=\int_{\mathbb R}\left(\sum_j\frac{w_j}{(x-x_j)^2}\right)
 [\|h(x)-h_*(x)\|^2+1-\|h(x)\|^2]\,\frac{dx}{2\pi}. \tag{2}
$$

**Reason.** Use the Cayley map $s(x)=(x-ig)/(x+ig)$ with $g>0$. On the real axis its phase derivative is $J(x)=2g/(x^2+g^2)$ and
$$
 |s(x)-s(y)|^2=J(x)J(y)(x-y)^2.
$$
In a disk coordinate each physical delay in dimensionless units is its angular derivative multiplied by $J(x_j)$. Use prices $w_j J(x_j)$ in [44V, Eqs. (1) and (4)](fastring-proof.md). The common factor $1/J(x)$ cancels from the fractions and cancels the angular integration Jacobian in the deficit. This proves (1) and (2) independently of $g$.

Only local analyticity near the nodes is needed in the disk Gram proof. A bounded analytic function has almost-everywhere boundary values and obeys the Poisson and Cauchy formulas for them. At the finitely many nodes local continuation gives exactly the dominating bounds used in 44V. Elsewhere the denominators are bounded away from zero. Thus an arbitrary behavior at the image of infinity, including that of a finite delay, causes no additional term. Uniqueness from equal boundary data follows by the Poisson formula.

**Explicit solution.** Put $P(x)=\prod_j(x-x_j)$, $L_j=P/(x-x_j)$. Choose the polynomial $R$ with zeros only in the lower half-plane and $|R(x)|^2=\sum w_j L_j(x)^2$ for real $x$. Existence follows by pairing nonreal conjugate roots of this positive polynomial. With $a_j=R(x_j)/L_j(x_j)$, the minimizing column is
$$
 h_*(x)=\frac{\sum_j a_j L_j(x)u_j}{R(x)},\qquad
 d_j=-\Im[R'(x_j)/R(x_j)] .
$$
Indeed substituting the Cayley coordinate in the disk formula and clearing $(x+ig)^{N-1}$ gives precisely this zero-free spectral factor up to a common scalar. The nonvanishing numerator at node $j$ has logarithmic derivative $L'_j/L_j$ real there. Thus the pole formula gives its group delay. A circuit realization follows from [44V](fastring-proof.md) by replacing each disk step with a stable all-pass section $s(x)$. This is ideal passive envelope synthesis. A purely geometrical flight through an extra axis has not been assumed.

## Two tones and two notions of time

Take $x_j=-1,1$ with equal charges one. Use the single pole $\phi(x)=(x-i)/(x+i)$ and the two output amplitudes
$$
 h_*=\tfrac12(1-i\phi,1+i\phi)^T .
$$
This is the explicit solution with endpoints the two coordinate vectors. It gives $p_1=1/2-x/(1+x^2)$ and group delay $1/(1+x^2)$ in dimensionless units. The minimum endpoint sum is **one**, or $1/\Omega$ seconds. By contrast, the shortest simple two-path sorter uses $\phi_{\rm path}=-\exp(i\pi x/2)$ in the same formula, producing $p_1=(1-\sin(\pi x/2))/2$. The delay sum is $\pi/2$ in the same units. At $x=-1/2$ the two probabilities are .9 and $(1+1/\sqrt2)/2$.

With a mandatory common front delay $t_f$ and a residual passive causal transfer, multiplication by $e^{i\Omega t_f x}$ adds $\Omega t_f$ to every $d_j$. Adjust constant port phases as necessary. The optimum powers are unchanged. Measuring a smaller number by subtracting an unverified common propagation time can violate causality of the residual transfer.

At any positive slack there can still be a large pointwise error. Multiply the resonant arm by $(c+z)/(1+cz)$ with $z=e^{2\pi i(x+1)}$, $0<c<1$. Both node values stay fixed. The additional sum is $2\pi(1-c)/(1+c)$, which tends to zero. At the held-out $x=-1/2$ the extra factor is −1 and the answer flips from .9 to .1. This is why a point test compares two specified devices and cannot certify all near minimizers.

### A finite last arrival costs time

Suppose the entire impulse response is supported on $0\le u\le B$ with $u=\Omega t_{\rm lab}$, allowing ideal taps. Use finite vector measures for this claim. For each $s=\pm1$, set $G_s(x)=(h(x)-h_*(x))/(x-s)$. It is square integrable by (2). Inverse transform with basis $e^{-ixu}$ and measure $dx/(2\pi)$. The contribution $(h(x)-h(s))/(x-s)$ is supported in $[0,B]$ by
$$
 (e^{ixu}-e^{isu})/(x-s)=i\int_0^u e^{ixv}e^{is(u-v)}dv .
$$
The optimal column consists of a constant plus $(-1,1)^T/(x+i)$. Its divided difference about $s$ is $-(-1,1)^T/[(s+i)(x+i)]$. Its inverse transform has norm $e^{-u}$ for $u>0$ since $\|(-1,1)\|=|s+i|=\sqrt2$. Beyond $B$ this is exactly the norm of the remaining difference. Sum the two Parseval lower bounds and drop nonnegative missing power in (2) to obtain
$$
 \boxed{d_-+d_+\ge 1+e^{-2B}.}
$$
This is a necessary bound, with no assertion of sharpness at finite $B$. In particular exact optimality requires an unbounded tail. The group-delay objective does not minimize the last arrival.

## Placement in a fixed band

Allow distinct nodes in $[-1,1]$, equal prices and a common fixed frequency unit. Translation is immaterial and dilating the node set by a factor $r>1$ divides the optimum by $r$. Hence a minimizing configuration spans the band. Without a bandwidth constraint the infimum is zero by scaling. For two nodes the full width is optimal.

### Three nodes

The real-line Gram matrix has diagonal $d_j$ and off-diagonal $i/(x_j-x_i)$ at row $i$, column $j$. This follows by conjugating the disk matrix by the diagonal with entries $\sqrt{2g}/(x_j+ig)$. For nodes $(-1,t,1)$ evaluate the positive form on $(e^{-i\alpha},1,e^{i\alpha})$ with $\cos\alpha=(\sqrt3-1)/2$ and $\sin\alpha>0$. This gives
$$
 T\ge 2\sin\alpha[(1+t)^{-1}+(1-t)^{-1}]+\sin 2\alpha
 \ge4\sin\alpha+\sin 2\alpha.
$$
At $t=0$ take $R=\sqrt3(x^2+i\sqrt{2/\sqrt3}\,x-1/\sqrt3)$, of squared magnitude $3x^4+1$. Substitution into the derivative formula gives exactly the rightmost bound. Thus the middle point is uniquely optimal.

### Four nodes break equal spacing

Take $(-1,-a,a,1)$. Write $b=1+a^2,\ c=a^2$ so $P=x^4-bx^2+c$. Then
$$
 \sum L_j^2=(P')^2-PP''=4x^6-2b x^4+(2b^2-12c)x^2+2bc .
$$
Set $R=2(x^3+iA x^2-B x-iC)$ with
$$
 C=\sqrt{bc/2},\quad B=(A^2+b/2)/2,\qquad B^2-2AC=b^2/2-3c.
$$
For the positive brackets below $AB>C$, so the cubic $y^3+A y^2+B y+C$ is Hurwitz by the cubic Routh criterion. Substituting $x=iy$ thus places all zeros of $R$ below the real axis. Coefficient comparison verifies the factor. Each derivative is
$$
 d_j=\frac{A x_j^4+(AB-3C)x_j^2+BC}{P'(x_j)^2/4}.
$$

| $a$ | Bracket for $A$ | Certified sum |
|---|---|---|
| $1/3$ | (1.1337790, 1.1337791) | greater than 10.4878 |
| $7/20$ | (1.1366322, 1.1366323) | less than 10.4813 |

The [rational check](lineclock.py) brackets $C$ by integer square roots to $10^{-14}$, checks opposite signs of the scalar equation at the two rational endpoints, verifies $AB>C$ and bounds each term of the displayed fraction outward. The required root exists by continuity. The better example is enough to disprove universal equal spacing. A [numerical search](lineclock-settings.csv) reports a still better choice. Its global optimality remains unproved.

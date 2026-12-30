# A direct displacement witness and two different rates of contrast loss

[Explanation](thinfringe.md) · [Literature](thinfringe-protocol.md) · [Checks](thinfringe-check.md)

## 1. Assumptions and bound

Use [47H's depth definition](depth-proof.md) and axes with $[Q_j,P_l]=i\delta_{jl}$. Assume a fresh preparation independent of the source, depth at most $k$, and
$$
 \frac{1}{N}\sum_j 2\operatorname{Var}Q_j\le x .
$$
The two branches differ by a product translation $U=\prod_j e^{-i\sqrt{2b_0}P_j}$ with $b_0=rx>0$. The ideal contrast is $V=|\operatorname{Tr}\rho U|$. In this section $r$ is the calibrated squared displacement divided by the noise budget. At non-Gaussian marginals it need not specify any particular receiver error.

Set $n=N/(2k)$ and $f(t)=(t/(t+r))^n$. Then
$$
 \boxed{ V\le f(t_*)/t_*,\qquad t_*=\max(1,(n-1)r). } \tag{1}
$$
This bound uses neither global Gaussianity nor a restriction on the conjugate budget. Fixed contrast and fixed positive $r$ require $k$ to grow proportionally to $N$.

To prove it, decompose the preparation into products over groups $B$ of size at most $k$, as in 47H. In one component let $v_B=\langle U_B\rangle$ and $m_j=2\langle (Q_j-\bar Q_j)^2\rangle/x$, subtracting the **overall** local mean. For any member $j$ of $B$,
$$
 \sqrt{2b_0}|v_B|=|\langle[Q_j,U_B]\rangle|
 \le2\sqrt{\operatorname{Var}(Q_j)(1-|v_B|^2)}
 \quad\Longrightarrow\quad |v_B|\le (1+r/m_j)^{-1/2}.
$$
This is the [standard unitary uncertainty argument](thinfringe-protocol.md) by centering and applying Cauchy–Schwarz on both sides. The component variance is bounded by $xm_j/2$. Apply this bound to each member, take the geometric mean, and relax $1/|B|$ to $1/k$. Multiplication over groups and convexity of $\log(1+r/t)$ give
$$
 \prod_B|v_B|\le \exp[-(2k)^{-1}\sum_j\log(1+r/m_j)]\le f(M),
 \qquad M=N^{-1}\sum_j m_j .
$$
The overall visibility is at most $\mathbb E f(M)$ with $\mathbb E M\le1$. Mixtures need not factorize after averaging.

For $n\le1$, $f$ is concave. For $n>1$, $f(t)/t$ peaks at $t_0=(n-1)r$ and $f$ is concave for $t\ge t_0$ as seen by differentiation. Replace $f$ below $t_0$ by its line from the origin tangent there. This is an increasing concave majorant, giving (1) by Jensen. It is optimal for this scalar relaxation. The preceding operator inequalities need not be sharp.

For fixed $r$ the upper bound is asymptotic to $1/(e n r)$. The order cannot improve just from a position variance budget. For $x>1,N>x$ with probability $(x-1)/(N-1)$ put **every** receiver in a pure squeezed state of relative variances $(N,1/N)$ and otherwise use vacuum everywhere. A separable mixture with average local position variance $x$ in vacuum units gives
$$
 V=\frac{x-1}{N-1}e^{-b_0/2}+\frac{N-x}{N-1}e^{-Nb_0/2}.
$$
The rare event is shared. Independent switches would multiply individual averages instead.

## 2. Exact local thermal tails

Suppose every marginal is Gibbs at relative variance $x$. For $0<s<1/2$, two Jensen inequalities, first across sites and then in each local spectral measure, give
$$
 \mathbb E e^{sM}\le \frac1N\sum_j\mathbb E\langle e^{2sQ_j^2/x}\rangle=(1-2s)^{-1/2}.
$$
Only the local Gaussian position laws are needed here. Bound $f(M)$ by $e^{sM}\sup_{t>0}f(t)e^{-st}$. Choose
$$
 m=\frac{1-r+\sqrt{(1+r)^2+8nr}}{2},\qquad s=\frac{1-1/m}{2}.
$$
The maximizing $t$ is $m$ since $nr/[m(m+r)]=s$. Hence
$$
 V\le \sqrt m\,e^{-(m-1)/2}f(m),\qquad
 \log V\le-\sqrt{2nr}+\tfrac14\log n+O_r(1). \tag{2}
$$
Use the smaller of (1) and (2). The thermal bound can be weaker at small $n$. A pure vacuum marginal forces a product vacuum. The following lower construction needs $x>1$.

## 3. A separable construction with exact Gibbs marginals

Put $\eta=(x-1)/(x+1)$, $\tau=(1-\eta)\sum_{j\ge0}\eta^j|j\rangle\langle j|$. For an integer $l\ge1$ let the even packet $\psi_l$ have real amplitudes proportional to
$$
 a_{2j}=(l+1-j)\sqrt{c_j},\quad c_j=\binom{2j}{j}4^{-j},\quad 0\le j\le l.
$$
Its ordinary momentum variance is exactly $5/(8l+10)$. Indeed the recurrence $\sqrt{(2j+2)c_{j+1}}=\sqrt{(2j+1)c_j}$ makes adjacent terms in $P=(a-a^\dagger)/(i\sqrt2)$ cancel except for the taper difference. The squared norm after applying $P$ before normalization is $\tfrac12\sum_{j=0}^l(2j+1)c_j$. The normalization is $\sum_{j=0}^l(l+1-j)^2c_j$. These are respectively coefficients of $u^l$ in $(1-u)^{-5/2}/2$ and $(1+u)(1-u)^{-7/2}$. Their ratio gives the claim. The overlap $z_l$ with its translation is real and at least $1-b_0\,5/(8l+10)$ by $\cos v\ge1-v^2/2$.

With $w=(1-\eta)\eta^{2l}$, the thermal operator dominates $w|\psi_l\rangle\langle\psi_l|$ by its smallest eigenvalue on that subspace. Hence
$$
 \sigma=\frac{\tau-w|\psi_l\rangle\langle\psi_l|}{1-w}
$$
is a state. Prepare $|\psi_l\rangle$ at all sites with probability $w$, otherwise $\sigma$ at all sites. The mixture is separable and every marginal is exactly $\tau$. Its contrast is
$$
 \left|wz_l^N+(1-w)\left(\frac{e^{-b_0x/2}-wz_l}{1-w}\right)^N\right|.
$$
For $l$ of order $\sqrt N$ both terms are positive eventually and the first is at least $\exp[-O_{x,r}(\sqrt N)]$. Together with (2), this proves that the negative log of the **supremal** separable visibility is of order $\sqrt N$ at fixed $x>1,r>0$. The same order holds for any fixed maximum group size. It invalidates any universal exponential-in-$N$ contrast penalty at these marginals. The leading constant remains open here. Standard quantum dynamics and calibrated local constraints are still inputs.

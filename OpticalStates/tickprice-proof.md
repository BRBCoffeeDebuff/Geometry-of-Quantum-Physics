# 59U · A sharp cost for the scalar continuation and a failed clock interpretation

[Reader](tickprice.md) · [Checks](tickprice-check.md) · [Literature and protocol](tickprice-protocol.md)

### Exact scope

Let $h=L/N$, $\gamma>0$, $r=e^{-\gamma h/2}$, $a=r e^{-i\phi}$. In a closed system use $U=e^{-ihG}$ where $G\ge0$ is the angular generator above a floor. Require a unit vector $v$ with $\langle v,U^k v\rangle=a^k$ for $k=1,\ldots,N$. This is the returning amplitude of a one-dimensional silent sector. It follows for a scalar continuing amplitude with no returns from earlier reports during the run. It is stronger than prescribing only a probability at a single stop. Allow the common phase $\phi$ to be chosen freely. The minimum launch mean obeys
$$
\inf\langle G\rangle=(2+o(1))\sqrt{\gamma/h}\quad(h\downarrow0,\ L,\gamma\ \text{fixed}).
$$
A construction attaining the asymptotic cost preserves the **age** of each branch through the horizon. A permanent absolute date is a different constraint.

### Circle problem

Folding $hG$ modulo $2\pi$ into $[0,2\pi)$ preserves the measured moments and can only reduce cost. Conversely any probability on this circle gives a generator by multiplication by $x/h$ and vector 1. Thus minimize $\int x\,d\mu$ with moments $\int e^{-ikx}d\mu=a^k$. Matching all orders gives uniquely the Poisson density
$$
p(x)=\frac{1-r^2}{2\pi |e^{-ix}-a|^2}
$$
by the geometric series and density of trigonometric polynomials. The mean angle is
$$
C(\phi)=\pi-2\sum_{k\ge1}\frac{r^k\sin(k\phi)}k
=\pi-2\arctan\frac{r\sin\phi}{1-r\cos\phi}.
$$
The sum follows by integrating the Fourier series for the density. Its minimum, by tangency from the origin to the circle of radius $r$ about 1, is $2\arccos r$ at $\phi=\arccos r$. For zero phase the all-orders price is $\pi$ for any $r<1$. This is a discrete sequence at one spacing. Exact continuous Markov decay of a regular closed system is already obstructed by [prior work](tickprice-protocol.md).

### Why a finite list has the same leading minimum

Write $f(x)=x\bmod 2\pi$. Use a nonnegative integral-one trigonometric kernel proportional to $|\sum_{j=0}^{m-1}e^{iju}|^4$ on $[-\pi,\pi]$, $m=\lfloor N/2\rfloor+1$. It has degree at most $N$. Its mean before normalization is $m(2m^2+1)/3$ by counting pairs of differences. Its probability outside $|u|\le d$ is $O(m^{-3}d^{-3})$ since the sum has modulus at most $\pi/|u|$.

Average $f(x+d+u)$ against this kernel. The result is a trigonometric polynomial of degree at most $N$, so it has exactly the same expectation under any admissible measure as under $p$. On the latter it averages rotated Poisson means, each at least $2\arccos r$. On the former the integrand is bounded by $x+2d$ on the good set and by $2\pi$ elsewhere. Taking $d=N^{-3/4}$ gives
$$
2\arccos r-O(N^{-3/4})\le\inf_{\phi,\mu}\int x\,d\mu\le2\arccos r.
$$
Since $\arccos r\sim\sqrt{\gamma h}$ this proves the leading constant. The one-sided shift of the kernel accounts for atoms at the zero angle.

### Exact finite minimum at a specified phase

Set $b=\sqrt{1-r^2}$ and $\zeta=(1-a)/(1-\bar a)$. On the orthonormal vectors $e_0,\ldots,e_N$ take
$$
Ue_0=a e_0+b e_1,\quad Ue_j=e_{j+1}\ (1\le j<N),\quad
Ue_N=\zeta(b e_0-\bar a e_1).
$$
The columns are orthonormal. Through step $k\le N$ the live amplitude is $a^k$ and position $j=1,\ldots,k$ has amplitude $b a^{k-j}$. The last column matters first at $N+1$. This is a [finite power dilation](tickprice-protocol.md) with a chosen closing phase. Use the folded logarithm of $U$ for $hG$. The eigenvalues $\lambda=e^{-ix}$ solve
$$
\lambda^N(\lambda-a)=\zeta(1-\bar a\lambda),\qquad
w(x)=\left(1+N|\lambda-a|^2/b^2\right)^{-1}.
$$
The first row fixes the last component relative to the zeroth and all the intervening components have the same modulus as the last. This gives the weight $w$ at $e_0$. The $N+1$ phases are simple because the boundary argument winds with speed $N+2\pi p(x)>0$. One node is zero by the choice of $\zeta$.

To prove minimality, interpolate $x$ by a real trigonometric polynomial $T$ of degree at most $N$, matching values at all nodes and first derivatives at the $N$ interior nodes. Uniqueness and existence follow from the zero count $2N$ for nonzero trigonometric polynomials. The derivative of $x-T(x)$ has a zero at each interior node and between every successive pair of nodes by Rolle. Those $2N$ zeros exhaust its degree and are simple. The error has double interior zeros and stays positive on the last interval since it ends at $2\pi$. It is therefore nonnegative throughout, with no additional zeros by Rolle. Every competing measure integrates $T$ identically and the constructed one integrates it as $x$. The exact fixed-phase minimum is $\sum_x xw(x)/h$. We have not optimized the finite phase numerically over a continuous range.

### Failure of the absolute-date requirement

A check at step $k$ decodes first event $k-j+1$ from age $j$. Every newly emerging branch is the same $e_1$. In any single-live-vector implementation with a fixed step the conditional new branch is always proportional to the same vector $(I-|v\rangle\langle v|)Uv$. It cannot occupy orthogonal sectors for two distinct absolute dates. This excludes a fixed, immediately readable date in the scalar model for $N\ge2$ and $0<r<1$. At zero rate no reports occur and a stationary vector suffices. Unobserved returns, extra live memory or an external counter change the question.

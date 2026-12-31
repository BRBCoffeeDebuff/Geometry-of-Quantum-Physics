# A sharp gap on a triangular lattice

[Reader](threereaders.md) · [Checks](threereaders-check.md) · [Literature and protocol](threereaders-protocol.md)

## Assumptions and result

Take one potentially populated input mode and two vacuum modes. Use a trusted passive unitary with its relevant column drawn uniformly from the complex unit sphere. Three fixed readers act independently with the same local diagonal binary effect $f(j)\in[0,1]$ for occupation $j$. The response has no access to the splitter setting, other modes or other sites. A common classical random choice of identical response curves before the independent splitter draw is harmless if outcomes are conditionally independent. Allow any input number distribution $p_n$. Off-diagonal number coherences do not enter.

For $C$ the number reporting,

$$
 E(C-1)^2\ge \frac{1-p_1}{10}.
$$

The constant cannot increase. Equality at $p_1=0$ occurs for $n=3$, $f(0)=f(1)=0$, $f(2)=f(3)=1$. The statement does not assert tightness at every intermediate $p_1$ under a single fixed response.

## Turn optical mixing into counting

Given number $n$, condition on the three squared column magnitudes $x,y,1-x-y$. The standard creation-operator expansion gives the multinomial distribution on $(i,j,k)$, $i+j+k=n$. The simplex density is two. Integrating the monomial with its multinomial coefficient gives $2n!/(n+2)!$, independent of the allocation. This is [known uniform bosonic averaging](threereaders-protocol.md). It also follows by throwing distinguishable independent particles with these same random weights.

Set $N=n+1$, $m=\lceil N/2\rceil$, $\ell=\lfloor N/2\rfloor$, $T=N(N+1)/2$. Write $f_i=f(i)$ and let $L=T E[(C-1)^2\mid n]$. The identity $(C-1)^2=1-C+2{C\choose2}$ and conditional independence give

$$
L=T-3\sum_{i=0}^{n}(N-i)f_i+
6\sum_{i+j\le n}f_i f_j .
$$

The last sum is over ordered pairs. The first $m$ indices, starting with zero, all fit together in pairs. No pair of the remaining $\ell$ indices fits. Define $S_j=\sum_{i=0}^{j-1}f_i$, $q=S_m$. A high index $N-j$ pairs precisely with the first $j$ indices. Its coefficient in $L$ is $12S_j-3j$. Minimizing over the high responses gives

$$
L\ge T-3mq+6q^2-3\sum_{j=1}^{\ell}\max(S_j,j-3S_j).
$$

This eliminates half the unknowns with no regularity assumption.

## A single scalar controls the rest

Let $\epsilon=1$ for $N=2m$ and $-1$ for $N=2m-1$, so $T=m(2m+\epsilon)$. Each summand is $j-\min(j-S_j,3S_j)$. Put $t=m-j$. Since $q-t\le S_j\le q$, the minimum is at least $3(u-t)_+$ where $u=\min(q,(m-q)/3)$. Indeed both terms are nonnegative, $3S_j\ge3q-3t$ and $j-S_j\ge m-q-t$. Summing over $t=0,\ldots,m-1$ or $1,\ldots,m-1$ gives at least $3u(u+\epsilon)/2$ by adding the arithmetic progression (the discarded correction is $3\{u\}(1-\{u\})/2$). Thus

$$
L\ge \frac{m^2-\epsilon m}{2}-3mq+6q^2+\frac92 u(u+\epsilon).
$$

For $q\le m/4$ insert $u=q$ and complete the square to get $L\ge T/7-27/56$. For $q\ge m/4$ insert $u=(m-q)/3$ and get

$$
L\ge m^2+\epsilon m-(4m+3\epsilon/2)^2/26 .
$$

Both are at least $T/10$ for $m\ge3$. For the first use $T\ge15$. For the second multiply the excess by 130 to get $24m^2+57\epsilon m-45/4>0$.

For $n=0$ minimize $1-3f_0+6f_0^2$, giving $5/8$. Number one needs only nonnegativity. For $n=2$ discard the nonnegative minima, giving $L\ge3-6q+6q^2\ge1.5$. For $n=3$ keep just the $j=2$ minimum to obtain

$$
L\ge1-6q+6q^2+3\min(2-q,3q)\ge1
$$

by splitting at $q=1/2$. Divide by $T$ and average over the input. This also covers mixtures with unbounded occupation.

## What the symmetry buys

For an equal fixed split and independent common responses a positive gap already follows by specializing [55A](blindtriple-proof.md). Use the scalar conditional expectation $f(K)$ in the binomial expansion there, supplementing its variance by $E f(K)(1-f(K))$ per site. There is no site-to-site term. The degree-one scalar coefficient is bounded by $E|Z|/2$ just as in 55A, so the same proof gives its corrected score with $\lambda=3/4$. That suffices for identifiability. Here the random splitter makes the allocations uniform, yielding an exact best constant for the plain squared error. We do not claim the random design is statistically optimal.

If one site alone responds to any nonzero signal, the chance of silence after the uniform split is $2/(n+2)$, going to zero for a completely wrong bright source. Secretly selecting that one site using shared memory reproduces identical *marginal* calibration at all readers. This is why independence and common conditional response matter.

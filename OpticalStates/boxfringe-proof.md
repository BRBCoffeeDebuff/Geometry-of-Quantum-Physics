# Exact leading visibility cost for locally thermal arrays

[Explanation](boxfringe.md) · [Prior results](boxfringe-protocol.md) · [Checks](boxfringe-check.md)

## Theorem

Use $[Q_j,P_l]=i\delta_{jl}$, $\hat n=(Q^2+P^2-1)/2$ and a common thermal marginal
$$
 \tau=(1-e^{-g})e^{-g\hat n},\qquad 0<g=\hbar\omega/(k_{\rm B}\Theta)<\infty .
$$
On every site the two paths differ by the same unitary translation $U_j=\exp(-i\sqrt{2b_0}P_j)$ with $b_0>0$ fixed. Write $V_{N,k}$ for the supremum of $|\operatorname{Tr}(\rho\bigotimes_j U_j)|$ over states with these **exact** marginals and depth at most $k$ in the [mixture sense of 47H](depth-proof.md). No Gaussian or permutation restriction. Define
$$
 G=N/k,\quad a=\pi^2 b_0/8 .
$$
As $G\to\infty$ with $\log k=o(\sqrt G)$, in particular at any fixed depth,
$$
 \boxed{\lim\frac{-\log V_{N,k}}{\sqrt G}=2\sqrt{ag}
       =\pi\sqrt{\frac{b_0\hbar\omega}{2k_{\rm B}\Theta}} .} \tag{1}
$$
The lower bound on the log penalty needs only $G\to\infty$. The construction for the reverse bound uses the stated growth restriction. All variables in the exponent are dimensionless. $E_\Delta=b_0\hbar\omega$ is the local difference energy. No uniformity is claimed near vacuum, zero displacement or infinite temperature.

## 1. How much overlap can a translation keep under an occupation cutoff?

We first prove an upper bound valid even with extra systems. Suppose the oscillator is supported on number levels $0,\ldots,L$. For any fixed $\delta>0$ it is exponentially concentrated in
$$
 |Q|\le R=(1+\delta)\sqrt{2L}.
$$
Indeed if $\phi_l$ are the normalized oscillator functions, the marginal density is bounded by $\sum_{l\le L}|\phi_l(q)|^2$. By the [Mehler formula](https://dlmf.nist.gov/18.18.E28) this is at most
$$
 \frac{\exp(tL-q^2\tanh(t/2))}{\sqrt{\pi(1-e^{-2t})}} .
$$
Choose $t>0$ small enough that $2(1+\delta)^2\tanh(t/2)>t$ and integrate outside. Projecting onto the interval and normalizing changes any unitary expectation by at most twice the square root of the discarded probability. This follows by projecting a purification and taking the trace distance.

Let $d=\sqrt{2b_0}$. On this interval, the translation by $d$ tensored with any unitary on the remaining systems has expectation of modulus at most
$$
 \cos\!\left(\frac{\pi}{\lceil2R/d\rceil+1}\right)
 =1-\frac{a}{(1+\delta)^2 L}+o(L^{-1}).
$$
In fact split $q$ into its remainder modulo $d$ and an integer step index. Almost every chain has at most $\lceil 2R/d\rceil$ sites. On each chain the overlap is bounded by the sum of adjacent products of lengths of the vector-valued wave amplitudes. The largest eigenvalue of the tridiagonal matrix with off-diagonal entries $1/2$ is the displayed cosine for the longest chain, by its sine eigenvectors. Integrate over remainders. This is a direct case of the [nilpotent contraction bound](boxfringe-protocol.md). The upper bound holds for a mixed state by purification. The asymptotic coefficient can be made arbitrarily close to $a$.

## 2. From thermal tails to arbitrary mixtures of groups

Fix $0<\gamma<g$. In a product component of any allowed mixture write $B_j=\langle e^{\gamma\hat n_j}\rangle\ge1$. These quantities are finite almost surely since
$$
 \mathbb E B_j=(1-e^{-g})/(1-e^{-(g-\gamma)}).
$$
For any group containing site $j$ let $z$ be the modulus of its translation expectation. For every $0<c<a\gamma$ there is a finite constant $C>0$ independent of group size such that
$$
 -\log z\ \ge\ \frac{c}{C+\log B_j}. \tag{2}
$$
To see this, cut site $j$ at $L=\lceil (1+\epsilon)\log B_j/\gamma\rceil$. Discarded probability is at most $B_j^{-\epsilon}$. The projection estimate and §1 give $\liminf_{\log B_j\to\infty}(-\log z)\log B_j\ge a\gamma/[(1+\epsilon)(1+\delta)^2]$ uniformly in the other systems. Choose small $\epsilon,\delta$. For bounded $B_j$ use one sufficiently large fixed $L$. Both tail errors then decay exponentially with $L$, whereas the confined loss is of order $1/L$. This leaves a uniform positive loss, absorbed by increasing $C$.

In each group average (2) over members and use group size at most $k$. Add the resulting inequalities across independent groups in that component. For $B=N^{-1}\sum_j B_j$, convexity of the reciprocal and concavity of log imply
$$
 \prod_{\rm groups} z\le \exp[-cG/(C+\log B)]
 \le e^C B\,e^{-2\sqrt{cG}} .
$$
The last step uses $y+cG/y\ge2\sqrt{cG}$ with $y=C+\log B$. Average over all components by the triangle inequality. The mean of $B$ stays bounded independently of array size. First send $G$ to infinity, then $c\uparrow a\gamma$ and $\gamma\uparrow g$. This proves the required lower bound on minus log visibility. No independence of the classical mixture choices was used.

## 3. A packet reaching the local coefficient

For an even occupation cutoff $T=2m$, minimize ordinary $\langle P^2\rangle$ in the even subspace through $T$. In the momentum representation the states are polynomials in $u=P^2$ of degree at most $m$ times the ground Gaussian. The measure for their squared norm is proportional to $u^{-1/2}e^{-u}du$. Multiplication by $u$ compressed to this polynomial space has eigenvalues the zeros of $L_{m+1}^{-1/2}$. Indeed for an eigenpolynomial $F$, $(u-\lambda)F$ must be orthogonal to every degree through $m$ and hence proportional to that Laguerre polynomial, and conversely one can divide at each zero.

By [Mehler–Heine](https://dlmf.nist.gov/18.11.E6) the rescaled polynomial near the origin converges locally uniformly, after normalization, to $\cos(2\sqrt u)$ when its argument is $u/(m+1)$. The first zero of the limit is simple at $\pi^2/16$. Positivity away from that root on smaller compact real intervals and change of sign there give
$$
 \min\langle P^2\rangle=\frac{\pi^2}{8T}(1+o(1)).
$$
Choose a real even minimizing packet. Its real translation expectation is at least $1-b_0\langle P^2\rangle$ by the cosine inequality. This matches the upper coefficient of §1. The compression of $P^2$ must include the raising step out of the subspace and back.

## 4. Spending the local budget once per group

Partition into $\lceil G\rceil$ groups of size $s\le k$, filling groups to capacity apart from a possible remainder. Choose an integer local cutoff $L\sim\sqrt{aG/g}$. For each group place the packet of §3 in its normalized sum mode, with largest even $T\le (1-\delta)sL$ and fixed $0<\delta<1$. Use vacuum in orthogonal modes and rotate back. Its translation acts only on the sum with squared displacement $s b_0$. Thus the real overlap is at least
$$
 1-\frac{a}{(1-\delta)L}(1+o(1)),
$$
uniformly in $s$ because every $T$ tends to infinity at least proportionally to $L$.

Project onto occupation at most $L$ **at each site** and normalize. Given total number $t\le T$, each local count under the passive mixer is binomial $(t,1/s)$ by the multinomial expansion of a uniform creation operator. The probability is an ordinary mixture over $t$ since the cutoff commutes with total number. Each tail above $L$ is at most $e^{-c_\delta L}$ by the exponential Markov bound, for some $c_\delta>0$ independent of $s$ since its mean is at most $(1-\delta)L$. The discarded probability is at most $k e^{-c_\delta L}$ by the union bound. Under the growth condition, even its square root is $o(1/L)$. The real overlap estimate survives. The projection preserves total parity, so that each local displacement characteristic is real as well. This projection defines a state mathematically. It is not postselection on the proposed interference data.

Call the resulting product of group states $\rho_*$ with marginals $\sigma_j$. Since $\sigma_j$ is supported through $L$ and bounded by the identity there, $\tau\ge w\sigma_j$ for $w=(1-e^{-g})e^{-gL}$. The mixture
$$
 \rho=w\rho_*+(1-w)\bigotimes_j\frac{\tau-w\sigma_j}{1-w}
$$
has exactly the desired marginals and allowed depth. For large $L$ every complementary factor has positive real overlap since the thermal characteristic is strictly positive and $w$ vanishes. The rare term alone lower bounds visibility. Therefore
$$
 -\log V_{N,k}
 \le gL+O_g(1)+\frac{\lceil G\rceil a}{(1-\delta)L}(1+o(1)).
$$
Divide by $\sqrt G$ and then let $\delta\downarrow0$. This proves (1). The same construction permits a slowly decreasing margin if $L\delta^2$ dominates $\log k+\log L$. The theorem concerns existence at fixed marginal states. It does not require that the extremizing correlations arise in an unprepared environment.

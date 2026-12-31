# 32T · How small must the vacancy probability be?

[Reader's experiment](vacancy.md) · [Frozen comparison](vacancy-protocol.md) · [Energy-constrained gate](energygate-proof.md)

## Domain and finite bound

Use the full charge-one Hilbert space. $P$ projects onto states with the original sea completely occupied. Its range consists of the one-extra-electron orbitals of [32Q](orbital-proof.md). $Q=I-P$ records at least one missing electron below level zero. These projections commute with the grade operator $H$ in spacing units. Put $\epsilon$ for an upper bound on $\operatorname{Tr}Q\rho$, $B$ for an upper bound on $\operatorname{Tr}H\rho$, and $a$ for the time-gate fraction. Keep the same faithful single-quantum projection and covariant time readout, together forming an effect $0\le E\le I$. Include all records. Denote $p=\operatorname{Tr}E\rho$.

For a pure input write $x=\sqrt E P\psi$ and $y=\sqrt E Q\psi$. A prior binary Lüders measurement with outcomes retained but ignored for scoring changes $\|x+y\|^2$ into $\|x\|^2+\|y\|^2$. For mixed inputs, stack these vectors with the square roots of their mixture weights. By [32S](energygate-proof.md), applied to the unnormalized $P$ part, $\|x\|^2\le a\,C(B)$ since both its mean energy contribution and its norm squared are bounded by $B$ and 1 respectively. Also $\|y\|^2\le\epsilon$. Therefore

$$
p\le(\sqrt{a C(B)}+\sqrt\epsilon)^2,\qquad
p_{\rm checked}\le a C(B)+\epsilon,\qquad
|p-p_{\rm checked}|\le2\sqrt{a C(B)\epsilon}.
$$

For an actual excess, this gives the useful necessary condition $\epsilon\ge(\sqrt p-\sqrt{a C(B)})_+^2$. It requires unconditional probabilities corrected conservatively for bias. This is a bound on population in a subspace, not a count of which runs would simultaneously have passed two incompatible tests. A classical block mixture obeys the checked bound even without the check. The measurement-independent coherence estimate in Wood and Gambetta Proposition 1 also gives $|p-p_{\rm checked}|\le\sqrt{q(1-q)}$ with actual vacancy probability $q$.

## A state with interference between the two subspaces

For each harmonic $m$, the one-boson state $|1_m\rangle$ has no-hole fraction $1/m$ by [32Q](orbital-proof.md). Within its grade there is only one single-quantum state. Thus for an input single wave with amplitudes $f_m$, the two projected contributions back into the single sector have amplitudes

$$
g_m=f_m/m,\qquad h_m=f_m(1-1/m).
$$

The probabilities of the two branches *before* number selection are $\sum |f_m|^2/m$ and $q=\sum |f_m|^2(1-1/m)$. Their single probabilities afterwards are $\sum|g_m|^2$ and $\sum|h_m|^2$. They add to less than one in general. Missing probability has moved to the multiple-quantum sector at the same energy. Even an ideal energy-preserving check can do that.

Use $a=1/M$, $s=2/(M+1)$, $f_1=\sqrt{1-s}$ and $f_m=\sqrt{s/M}$ for $2\le m\le M+1$. The mean grade is $1+s(M+1)/2=2$ exactly. With $H_j=\sum_{k=1}^j 1/k$, $q=s(1-(H_{M+1}-1)/M)\sim2a$. In the gate write $\theta=2\pi x/M$ for $-1/2\le x\le1/2$, removing the fundamental phase. The wave for $g$ tends uniformly to 1 since its extra amplitudes sum to $O((\log M)/M)$. The wave for $h$ tends by uniform Riemann sums to $\sqrt2\,u(x)$ with

$$
u(x)=\int_0^1 e^{-2\pi i tx}dt=e^{-\pi ix}\frac{\sin(\pi x)}{\pi x}.
$$

Writing the integrals over this unit interval, the ratios $p/a$ for intact, checked and reversed-tail inputs converge to

$$
1+2\int |u|^2dx+2\sqrt2\operatorname{Re}\int u\,dx,\quad
1+2\int |u|^2dx,\quad
1+2\int |u|^2dx-2\sqrt2\operatorname{Re}\int u\,dx.
$$

The values are about 4.215, 2.547 and .880. These ratios refer to **different preparations or interventions**. The unnormalized probabilities all vanish. The real integral is $\mathrm{Si}(\pi)/\pi$ and the squared integral is $2\mathrm{Si}(\pi)/\pi-4/\pi^2$ by integration by parts, where $\mathrm{Si}(z)=\int_0^z\sin t/t\,dt$.

## When even a vanishing vacancy allowance is too large

Let $B>0$ be fixed. Let $F$ be the supremum of $p/a$ over all allowed preparations and covariant clocks, using the **upper allowance** $\epsilon\in[0,1]$. The same statement holds if the check is compulsory.

* If $\epsilon=O(a)$ the ratio is bounded. If $\epsilon=o(a)$ its excess over the no-hole optimum tends to zero, by the finite bound and attainability in 32S.
* If $r=\epsilon/a\to\infty$ as $a\to0$, then
  $$F=B\log r+O_B(\sqrt{\log r}).$$

For the upper estimate set $K=\lceil1/\epsilon\rceil$, $N=\lfloor1/a\rfloor$. Decompose the one-quantum projection of the $Q$ component into harmonics below $K$, $K$ to $N$, and above $N$. Its total squared norm is bounded by $\epsilon$ and mean grade contribution by $B$, since this projection preserves grade and is contractive. For each part bound its amplitude in the time window, with norm divided by $\sqrt a$.

1. Below $K$, Cauchy–Schwarz gives at most $\sqrt{(K-1)\epsilon}\le1$.
2. In the middle it gives $\sqrt{B\sum_{m=K}^N1/m}$.
3. Above $N$, use the whole-circle probability bound $B/(N+1)$ and divide its square root by $\sqrt a$. This gives at most $\sqrt B$.

The $P$ component contributes at most $\sqrt{C(B)}$. These bounds work for stacked vectors and the general clock. The middle sum is $\log r+O(1)$. Adding norms and squaring proves the upper estimate.

For the lower estimate use $K=\max(2,\lceil1/\epsilon\rceil)$, the same $N$, and $J=\sum_{m=K}^N1/m$. On the $Q$ subspace take the unnormalized vector

$$
\chi=\sqrt{\frac BJ}\sum_{m=K}^N\frac1m
\frac{Q|1_m\rangle}{\sqrt{1-1/m}}.
$$

Distinct grades are orthogonal. The mean grade contribution is $B$, and the norm squared is at most $B/[J(K-1)]\le 2B\epsilon/J\le\epsilon$ eventually. Complete the density matrix with an **incoherent silent complement**, $(1-\|\chi\|^2)|F_1\rangle\langle F_1|+|\chi\rangle\langle\chi|$. This state is unchanged by the vacancy check. In the canonical gate its single amplitude is

$$
\sqrt{B/J}\sum_{m=K}^N\frac{\sqrt{1-1/m}}m e^{-im\theta}.
$$

Uniformly for $|\theta|\le\pi a$, replacing the square root by 1 costs at most $\sum 1/m^2$ inside the sum. Replacing the exponentials by 1 costs at most $N\pi a$. Thus the amplitude is $\sqrt{B/J}(J+O(1))$, giving $B\log r+O_B(1)$ for the ratio. This proves matching leading order without coherence between vacancy sectors. The rare branch can carry high energy conditional on its occurrence. With a hard maximum grade the number of possible harmonics is bounded, and Cauchy–Schwarz instead bounds the ratio by that maximum.

This is a timing-density result for an ideal model with arbitrary charge-one preparation subject to the two mean constraints. It gives no procedure to prepare $\chi$ with a simple voltage drive. For a small but shrinking error tolerance, its **size relative to the gate** can be more informative than its absolute size.

# 43M · Two mean energies can replace a maximum pulse speed

[Guide](foldenergy.md) · [Prior results](foldenergy-protocol.md) · [Checks](foldenergy-check.md)

## 1. A uniform bound

In [43L](foldbound-proof.md) keep degree $d>0$, $q$ internal species and the smooth template $U:S^1\to SU(q)$. Use the mean excitation energy **per copy** $E$ of $U$ and the mean excitation energy $F$ of the actual operation $U\circ B$. In level-spacing units,
$$
 S=\sum_n n^2\|U_n\|_F^2=2E,\qquad \sum_n n^2\|(U\circ B)_n\|_F^2=2F
$$
by [40Y §2](chargecost-proof.md). These energies are integrated squared speeds, not the harmonic action. If $0<\Delta<2$ is the excess of the measured clock cost over degree, put
$$
 \epsilon=\sqrt{\frac{2\Delta}{1+\sqrt{1-\Delta/2}}}.
$$
For the joint law of total particles and holes above the blank,
$$
 d_{\rm TV}\le\min\left\{1,\ (2+\sqrt2)\sqrt{6S\epsilon}\,
             \sqrt{2q}\,(\sqrt F+d\sqrt E)\right\}. \tag{1}
$$
This gives continuity of order at least $\Delta^{1/4}$ for fixed upper bounds on both energies, fixed $q$ and fixed $d$. We make no optimal exponent or constant claim. The upper estimate can be vacuous at ordinary precision. Both energies are needed in the sense of §§4–5. At $\Delta=0$ the distributions agree by [43K](foldcopies-proof.md).

## 2. An estimate on the first few crossing amplitudes

Use the repaired unitary $W'$ of [43L §2](foldbound-proof.md) with $\|W-W'\|_2\le\epsilon$ for multiplication $W$ by $B$. Write $s_i,t_i$, in decreasing order with zeros appended, for singular values of $PU(W)Q, PU(W')Q$ respectively. The latter list consists of $d$ repetitions of the template list, after sorting, because the extra sector has no crossings. A Laurent truncation $U^{(M)}$ to $|n|\le M$ has
$$
 \|U-U^{(M)}\|_\infty\le\sqrt{2S/M},\qquad
 \mathrm{Lip}_{\rm chord}(U^{(M)})\le\sqrt{2MS}
$$
by Cauchy–Schwarz with the Fourier coefficients. The first bound uses the operator norm (bounded by Frobenius). The second uses the Frobenius difference divided by the chord length. The truncations need not be unitary.

At either endpoint replacing the template by this polynomial moves each crossing singular value by at most the first bound by the min-max principle. For the difference of the two truncated lists the full $\ell^2$ distance is at most $\sqrt{2MS}\,\epsilon$ by [43L §3](foldbound-proof.md) and the singular value inequality. For the latter inequality expand the Hilbert–Schmidt squared norm of a difference of compact operators. The real trace of their cross product is at most the scalar product of the sorted singular values by the trace rearrangement inequality, first in finite rank and then by approximation. Thus
$$
 \left(\sum_{i\le k}(s_i-t_i)^2\right)^{1/2}
 \le 2\sqrt{2Sk/M}+\sqrt{2MS}\,\epsilon
 \le (2+\sqrt2)\sqrt{2S\epsilon}\,k^{1/4},
$$
using $M=\lceil 2\sqrt k/\epsilon\rceil\le4\sqrt k/\epsilon$ since $\epsilon\le2$. This is the elementary truncation version of the [operator perturbation estimate](foldenergy-protocol.md). Summation by parts with weights $1/i$ gives
$$
 \sum_i(s_i-t_i)^2/i\le 6(2+\sqrt2)^2 S\epsilon ,
$$
since $\sum_{k\ge1}\sqrt k/[k(k+1)]\le\sum k^{-3/2}\le3$.

## 3. Put the energy back into the tail

The particle part of the energy is the trace of the positive ladder energy times the positive-level occupation matrix. Its eigenvalues in occupation are $s_i^2$. Filling lower energies first minimizes that trace. Indeed the sum of diagonal occupations in the first $k$ slots is at most the sum of the first $k$ eigenvalues by the variational principle. Summation over the energy gaps proves the assertion including the infinite tail by monotone convergence. The $i$th cheapest level has energy $\lfloor(i-1)/q\rfloor+1/2\ge i/(2q)$. Hence
$$
 \sum i\,s_i^2\le2qF,\qquad
 \sum i\,t_i^2\le 2q d^2 E .
$$
For the second inequality, **use the physical copy basis**, with $dq$ species and energy $dE$. No physical energy bound on the auxiliary change of basis in §2 has been assumed.

The particle count of a Slater state is a sum of independent Bernoulli variables of parameters $s_i^2$, by diagonalizing its covariance on the positive levels. Total holes equal total particles by neutrality. Couple the two sorted parameter lists with one common uniform random number at each index. The probability of any mismatch is at most
$$
 \sum |s_i^2-t_i^2|
 \le \left(\sum (s_i-t_i)^2/i\right)^{1/2}
     \left(\sum i(s_i+t_i)^2\right)^{1/2}.
$$
Use Minkowski on the second factor. This proves (1). There is no inference to the distribution of *which* frequencies were occupied.

## 4. A bounded folded energy alone fails

Take $d=1$ and a fixed smooth increasing clock $\psi(t)=t+c(\sin2t-2\sin t)$ with sufficiently small $c\ne0$. In particular $\psi(t)=t+O(t^3)$ at zero. Put $M_a(z)=(z-a)/(1-az)$, $a\uparrow1$, and $B_a=M_a(e^{-i\psi(t)})$. Its excess tends to zero. To see this subtract the analytic minimum $M_a(e^{-it})$. The difference tends pointwise to zero away from zero. Its first derivative is bounded there uniformly, and near zero it is bounded by a constant times
$$
 (1-a)\left[\frac{t^2}{(1-a+|t|)^2}
              +\frac{|t|^3}{(1-a+|t|)^3}\right]
$$
by the first two angular derivatives of $M_a$ and the mean value theorem. Thus convergence holds even in $H^1$. The negative frequencies of the analytic comparator vanish.

Choose template spin angle $2\Re M_a^{-1}(z)$. The template blank probability is exactly $e^{-1/2}$ by [43K](foldcopies-proof.md). Its rotated profile is concentrated near one point and its physical energy diverges. For example the angular derivative of the inverse disk automorphism has magnitude of order $(1-a)^{-1}$ on an interval of length comparable to $1-a$ where the cosine slope is bounded away from zero. The folded angle is simply $2\cos\psi(t)$, so $F$ is fixed. At small $c$, this profile has first cosine coefficient $2-c+O(c^2)$ in the real cosine convention, plus other harmonics of order $c$. Its variance is $1/2-c/2+O(c^2)$. Thus a nonzero fixed blank error survives a vanishing $\Delta$ with bounded $F$.

## 5. A bounded template energy alone also fails

Use a smooth nonnegative even bump $\chi$ supported in $(-1,1)$ with integral $2\pi$. On $(-\pi,\pi)$ define the odd periodic function $g_\eta$ by $g_\eta(0)=0$ and $g_\eta'=\eta^{-1}\chi(t/\eta)-1$. For $\eta\le |t|\le\pi$ it equals $\pi\,\mathrm{sgn}(t)-t$. Put
$$
 \phi(t)=t+\lambda g_\eta(t),\quad B=e^{-i\phi(t)},\quad
 \eta=e^{-C/\lambda},\qquad C>0,\quad \lambda\downarrow0 .
$$
This is a smooth increasing degree-one clock since $\phi'\ge1-\lambda$. Its negative-frequency cost is small. Multiplying by $z$ shifts all indices by one and cannot increase the negative tail. The harmonic seminorm squared of $e^{-i\lambda g_\eta}$ is at most $\lambda^2$ times that of $g_\eta$ by the double difference representation. Integration by parts gives $|(g_\eta)_n|\le\min(1/|n|,C_\chi/(\eta n^2))$ for $n\ne0$. Splitting the sum at $1/\eta$ gives
$$
 \Delta=O(\lambda^2(1+|\log\eta|))=O(\lambda).
$$

Choose template angle $h_\lambda(t)=\sqrt{\lambda}\,h(t/\lambda)$ periodically extended, for $h$ smooth supported in $(1,5)$ and equal to one near $[\pi,\pi+.2]$. Its integrated squared derivative is constant. Its harmonic variance tends to zero by Cauchy–Schwarz between the $L^2$ and derivative norms. The template therefore returns the blank with probability tending to one.

Over $[\eta,.2\lambda]$ the actual angle is $\sqrt\lambda$, and on the reflected interval it vanishes. In the circle expression for $A$ retain only these two cross rectangles. Using $2|\sin((x+y)/2)|\le x+y$ gives
$$
 A(h_\lambda\circ\phi)
 \ \ge\ \frac{\lambda}{\pi}
 \int_\eta^{.2\lambda}\!\!\int_\eta^{.2\lambda}\frac{dx\,dy}{(x+y)^2}
 =\frac{\lambda}{\pi}\log\frac{(\eta+.2\lambda)^2}{.8\lambda\eta}
 \longrightarrow C/\pi .
$$
This is a lower bound on the limiting inferior. The folded blank is at most $\exp(-C/(8\pi^2))$ in the limiting superior. The folded energy diverges at least as a constant times $\lambda/\eta$ by the change across $[-\eta,\eta]$. Neither example uses backward time, an unspecified loss mechanism or discrete jumps. The increasingly extreme time resolution is a physical resource.

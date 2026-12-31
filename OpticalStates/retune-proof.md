# 39Z · Fixed modes, bounded frequency and a counterexample by retuning

[Reader](retune.md) · [Closest results](retune-protocol.md) · [Numerics and proposed test](retune-check.md)

## 1. How far can just one new weight take us?

Keep the photon $X_e\Omega$ of [39W](twoaxis-proof.md) and $p,d,F$ of [39Y](alarms-proof.md). Changing the sign of a quadrature is free. Fix $X_e$ in the measured plane and let the other real weight be arbitrary in the same interval. Remove its symmetric vacuum covariance with the first by real orthogonalization. This does not change the algebra or the commutator. At unit vacuum variances the largest possible oriented area is
$$
r_*^2=\frac1A\sup_\eta\frac{\langle f,\eta\rangle^2}{V(\eta)}
=\frac2{\pi A}\sum_{j\ge1}\frac{b_j^2}{j},
\quad b_j=\int_0^1 f(t)\sin(j\theta(t))\,dt,\qquad
t=(1+\cos\theta)/2 .
$$
Here $V(\eta)=\|D_-\eta\|^2$, $A=35/(48\pi)$ and $f=\sqrt{210}\,t(1-t)(2t-1)$. Use the commutator $\int g_1\eta'=\langle f,\eta\rangle/\sqrt A$ and [39Q §2](gatecost-proof.md#2-solve-the-exact-gate). Orthogonalization leaves the numerator unchanged, and the optimal odd weight is already orthogonal to the even primitive $g_1$. The transformed load is $\sqrt{210}\sin^3\theta\cos\theta/8$. Thus $b_2=\sqrt{210}\pi/64$ and $b_4=-b_2/2$ are its only nonzero coefficients. This gives
$$
r_*=9\pi/32=0.88357293\ldots,\qquad
\kappa_{r_*}=0.06791851\ldots .
$$
The maximizing weight is proportional to $4\sin(2\theta)-\sin(4\theta)$ by equality in weighted Cauchy–Schwarz. It rises as a square root at the ends. It is in the finite action closure of the real weights, with infinite ordinary derivative energy. Smooth interior approximants converge in the action norm. For instance trimming a square-root end with a smooth cutoff on scale $h$ costs $O(h)$ in squared half-derivative norm by rescaling the trimmed profile, whose difference quotient integral and exterior term are finite. This proves the supremum for finite derivative weights too.

**A uniform finite comparison.** At any smaller $r$, append an independent vacuum oscillator with phase coordinate $Y'$ to the $r_*$ instrument. Replace its second quadrature by $(r/r_*)Y_*+\sqrt{1-(r/r_*)^2}\,Y'$. It has the same joint vacuum correlations with $X_e$ as the smaller pair. Equivalently rotate its orthogonal component among the spectator vacuum modes by a passive unitary fixing $e$. This simulates the smaller pair on the same photon and blank, including the enlarged vacuum projection. Discarding the appended oscillator can only increase the original field's vacuum probability. Thus the [39Y §1 inequality](alarms-proof.md#1-keep-both-preparations) evaluated at $r_*$ is necessary for **every** pair containing $X_e$, including a commuting second reading. This avoids assuming monotonicity of the finite formula outside its useful range.

## 2. Why a fixed bank cannot evade every floor

Now drop the requirement to contain $X_e$. Take a fixed finite, nondegenerate canonical span of real interval smearings and allow arbitrary yes operations in its algebra with independent equipment. As in [26F §1](../Fields/fixed-proof.md#1-reduction-and-claim), the accessible vacuum is a thermal product $\rho$ with ratios $0<q_j<1$ in Williamson coordinates $a_j$. Exact purity of a canonical mode would permit a nonzero positive projection silent on vacuum and is excluded by separation. Resolve any normalized one-photon input as
$$
\Psi=D\Omega+\Psi_\perp,\qquad
D=\sum_j\sqrt{1-q_j}\left(u_j a_j^\dagger+v_j a_j/\sqrt{q_j}\right).
$$
The sum of $|u_j|^2+|v_j|^2$ is at most one. $\Psi_\perp$ is a photon in independent physical spectator modes, so no operation on this bank has a vacuum transition amplitude from it.

For a yes Kraus operator $M$, expand the thermal trace in number states. The finite sum of linear ladder operators has finite weighted moments, so the following products define Hilbert–Schmidt pairings:
$$
\langle\Omega,M\Psi\rangle=\mathrm{tr}(M D\rho)
=\mathrm{tr}[(M\sqrt\rho)(\rho^{-1/2}D\rho)] .
$$
The last factor is defined by the ladder matrix elements on number states. Moving the weights multiplies creation by $q_j^{-1/2}$ and annihilation by $q_j^{1/2}$. Independent thermal moments give
$$
\|\rho^{-1/2}D\rho\|_{\rm HS}^2
=\sum_j\left(|u_j|^2/q_j+q_j|v_j|^2\right).
$$
Cauchy–Schwarz and summation over yes outcomes now give
$$
pF\le d\sum_j\left(|u_j|^2/q_j+q_j|v_j|^2\right)\le d/\min_j q_j .
$$
This short argument works at fixed $p>0$ and in the rare-success limit. It is weaker than 39Y where the latter applies. A finite degenerate set can be extended to a finite canonical span. After splitting off its nondegenerate part, pair the remaining independent commuting directions with dual test smears, subtracting their components along the split part. Such duals exist because a local real weight with zero pairing $\int f h'$ against every test smear must be constant in the interval, and a nonzero constant cut off at the ends has infinite action norm. This yields the same qualitative result for a fixed finite collection.

**A frequency restriction.** In the normalized balanced coordinates of each mode let $\bar\omega_j$ be the physical mean angular frequency of its unit raising excitation. By [26G §2](../Fields/quiet-proof.md#2-a-finite-bound-without-a-modular-domain-assumption), with half-duration $R$, $R\bar\omega_j\ge2\mathbb E W(k)\ge2\mathbb E k$, where $W(k)=k/(1-e^{-2\pi k})$ and $\mathbb E e^{-2\pi k}=q_j$. Jensen gives $q_j\ge e^{-\pi R\bar\omega_j}$. Hence if every balanced mode satisfies $\bar\omega_j\le\Lambda$, then $d/p\ge F e^{-\pi R\Lambda}$. The bound also holds when the finite bank varies subject to this same cap. A bandwidth assigned to unbalanced drives before arbitrary linear recombination need not imply this cap. No claim is made for the cost of an arbitrary nonlinear local apparatus.

## 3. Retune both weights, with no change in photon

Use the [26G current convention](../Fields/quiet-proof.md). Scale time to $(0,1)$ and write $s=\log(t/(1-t))$. A complex raw weight $g(s)$ represents **two real smearings**. In the convention $G(k)=\int e^{iks}g(s)\,ds$ the raising vector $J(g)\Omega$ has squared norm $\int W(k)|G(k)|^2dk$, with $W(0)=1/(2\pi)$. Here $J$ denotes the current. It differs by an overall scale from the 39W raw quadrature, which cancels upon normalization. The same photon comes from the real weight $H(t)=t^2(1-t)^2$, since $-f$ is a positive multiple of its derivative. Its stretched transform is
$$
H_k=B(2+ik,2-ik)=\frac{\pi k(1+k^2)}{6\sinh\pi k},\qquad
N_H=\int W H_k^2\,dk=\frac1{72}.
$$
Substitution of $dt=t(1-t)ds$ gives the beta integral. The normalization also follows from $\pi V(H)=4\pi A/210$, using the full Fourier norm of a real weight.

Choose $G(k)=e^{-(k-K)^2/2}$, $G_-(k)=G(-k)$, $K>0$. This is the transform of $e^{-s^2/2-iKs}/\sqrt{2\pi}$. Extended by zero in physical time, both real components are smooth with all derivatives vanishing at the two ends. Use the real weighted inner product with density $W$. Put $a=\|G\|^2$, $b=\|G_-\|^2$, $h=\langle G,G_-\rangle$ and
$$
z=\frac{2h}{a+b+\sqrt{(a+b)^2-4h^2}},\quad
P=G-zG_-,\quad Q=G_--zG .
$$
Now $\langle P,Q\rangle=0$, $A_+=\|P\|^2>A_-=\|Q\|^2>0$. Indeed $a-b=\sqrt\pi K$ by $W(k)-W(-k)=k$, and $A_+-A_-=(1-z^2)(a-b)$. This change of coordinates preserves the real span of the smears. Divide the balanced raising operator by $\sqrt{A_+-A_-}$ to obtain a canonical creation operator. Define
$$
q=A_-/A_+,\quad x=\frac{|\langle H,P\rangle|^2}{N_H A_+},\quad
y=\frac{|\langle H,Q\rangle|^2}{N_H A_-},\quad w=1-x-y.
$$
Thus $x,y$ are the squared overlaps with the *normalized* raising and lowering vacuum excitations, and $w$ is the probability weight of independent spectators.

Choose the bounded yes contraction $M=|0\rangle\langle1|$ on this oscillator, identity elsewhere. Complete it with the projection on all other levels for no. These are in the interval algebra by the canonical pair construction. The physical vacuum on the oscillator and its partner is $\sqrt{1-q}\sum_{j\ge0}q^{j/2}|j,j\rangle$. On the normalized raising excitation only $j=0$ contributes to yes, giving $(1-q)|0,0\rangle$. On the normalized lowering excitation the corresponding successor is $(1-q)\sqrt{2q}|0,2\rangle$ by the paired expansion. The spectator contributes with an independent photon. Hence
$$
d=q(1-q),\quad p=(1-q)^2(x+2qy)+d w,\quad
pF=(1-q)^3 x.
$$
The last factor $1-q$ is critical. Ground state of the measured oscillator does not imply global vacuum. The yes and no branches together preserve total probability. No energy conservation of the measurement hardware is postulated.

## 4. How the two errors vanish

All limits in this section are for $K\to\infty$ at fixed unit interval, width and incoming photon. The product of the two Gaussians gives $h=O(e^{-K^2})$, so $z=O(e^{-K^2}/K)$. Replacing the two weights by their balanced versions leaves the leading asymptotics below unchanged. Completing squares gives
$$
A_+\sim\sqrt\pi K,\qquad A_-\sim\sqrt\pi K e^{-2\pi K+\pi^2},
\qquad q\sim e^{-2\pi K+\pi^2}.
$$
Indeed the unbalanced integrands after writing $b=\int e^{-2\pi k}W(k)G(k)^2\,dk$ are Gaussians centered at $K$ and $K-\pi$ times $W$. Center each Gaussian, divide the linear weight by $K$ and use dominated convergence. The weight grows at most linearly and tends to $k$ at large positive $k$.

Next $W(k)H_k\sim(\pi/3) k^4 e^{-\pi k}$ at large positive $k$. The function $e^{\pi k} W(k)H_k$ is bounded by a constant times $1+|k|^4$ on the whole line. Shifting the unit-width Gaussian again proves
$$
\langle H,P\rangle\sim\frac\pi3\sqrt{2\pi}\,K^4 e^{-\pi K+\pi^2/2},\qquad
x\sim16\pi^{5/2} K^7 e^{-2\pi K+\pi^2}.
$$
The $Q$ excitation has $y\to0$. Its squared normalized weight escapes to negative $k$ near $-K+\pi$ by the same shift used for $b$. Its inner product with a fixed normalized $H$ therefore vanishes by splitting at a large finite cutoff. The balanced correction has vanishing relative norm on both signs. Consequently $w\to1$, $p\sim x$ and
$$
\boxed{\displaystyle d/p\sim 1-F\sim\frac1{16\pi^{5/2} K^7}.}
$$
In detail $p(1-F)=q(1-q)^2(x+2y)+dw$. Global emptiness and input discrimination improve together in this family at exponentially declining signal rate. This proves an infimum of zero for the relative blank ratio at arbitrarily high conditional vacuum probability over the interval algebra. It does not state that this family is rate-optimal.

**Why the signal must vanish in any such sequence.** If $d/p\to0$ then $d\to0$. By exterior cyclicity, for any $\delta>0$ choose a bounded commuting $C$ with $\|\Psi-C\Omega\|<\delta$. For the yes effect $E$, $\sqrt p\le\delta+\|C\|\sqrt d$ by commutation, the [prior local measurement bound](retune-protocol.md). Thus $p\to0$. Also, even ignoring blank rates, if $F\to1$ with $p$ bounded below along a subsequence, compress the apparatus as in [39W §3](twoaxis-proof.md#3-why-no-bounded-interval-instrument-can-do-it-exactly). The resulting local contractions send $\Psi$ within $\sqrt{p(1-F)}$ of $\sqrt{pF}\,\Omega$. Take a further subsequence with convergent $p$ and a weak operator cluster point in the weakly compact unit ball of the interval algebra. It maps $\Psi$ to a nonzero multiple of $\Omega$, contradicting 39W. This step uses the particular incident photon. It never assumes that finite success follows from convergence of normalized states.

## 5. Physical price of the weights

By Parseval, for the raw balanced weight $g$ of transform $P$, the combined frequency cost is
$$
\mathcal E=\frac{E_++E_-}{A_+}=\frac{2\pi}{A_+}\int_0^1 |g'(t)|^2\,dt
=\frac{2}{A_+}\int_{\mathbb R}(1+\cosh s)e^{-s^2}
\left|(s+iK)e^{-iKs}-z(s-iK)e^{iKs}\right|^2 ds .
$$
Here $dt/ds=1/[2(1+\cosh s)]$. The $z$ terms are negligible at large $K$. Gaussian integration gives $\mathcal E\sim2(1+e^{1/4})K$. This is a sum of two spectral energy moments divided by the raising norm, in units of $1/\tau$. The normalized creation frequency itself diverges by §2, since $R=1/2$ in pulse units. Every finite member has finite derivative energy despite oscillating all the way to the edges. This cost does not include implementing the oscillator projection, controlling its phase or resetting a physical memory.

An independent fixed dark probability $u>0$ forcing a yes takes $p,d$ to $u+(1-u)p,u+(1-u)d$ respectively, so the observed ratio then tends to one. A detector with finite switching resolution also cannot realize arbitrary carriers. No evidence here favors a new time dimension or a departure from standard quantum theory.

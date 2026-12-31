# 40D · A sharp joint limit for blanks and energy

[Reader](faint.md) · [Prior work and protocol](faint-protocol.md) · [Check](faint-check.md)

## 1. Two different limits on the same interaction

Fix the cubic photon $\Psi$, blank $\Omega$, unit window and displacement interaction of [40C §1](adjust-proof.md#1-a-norm-budget-for-every-bank). The finite bank of real controls has weights in $H^1_0(0,1)$. The apparatus starts independently and its conserved momenta commute. No feedback or outgoing field measurement can contribute to deciding yes. Write $d$ for the maximum allowed blank yes probability and $J$ for the probability of yes and global vacuum on $\Psi$.

In a joint momentum fiber the control has real weight $h$ and field displacement label $z$. Time is in pulse durations $\tau$ and energy in $\hbar/\tau$. With the unitary physical Fourier transform,
$$
V(h)=\|z\|^2=\int|\omega|\,|\widehat h(\omega)|^2d\omega,\qquad
D(h)=\int_0^1|h'|^2dt .
$$
These are the added mean occupation and free energy on a blank by [38K](meter-cost.md). The same increments hold on a number state because it has zero field mean. Write $J_{\rm av}(d,E)$ for the supremum under $\mathbb E_{\rm in}D(h)\le E$ over the initial momentum distribution. Write $J_{\rm each}$ for the stricter $D(h)\le E$ on its support. Even the latter is a limit on displacements. The distribution of energy measurements on a nonzero coherent state has unbounded support.

For $E>0$ let $m=x e^{-x}$ where $x=\min(E/\pi,1)$. Then
$$
\boxed{J_{\rm each}\le J_{\rm av}\le m U(d/m)\le m\le E/\pi,}
$$
where $U$ is the [40C spectral envelope](adjust-proof.md), equal to one for argument at least one. At $E=0$ all displacements are zero almost surely and $J=0$. At $d=0$ separation of the local vacuum gives the same result.

**Proof.** The zero extension, Fourier Cauchy–Schwarz and the Dirichlet Poincaré inequality give $V(h)\le\|h\|_2\|h'\|_2\le D(h)/\pi$. Purify the probes and compress the selected output along the vector of vacuum transitions, giving the contraction $M$ of 40C. Write $\psi,\chi$ for the input and pulled-back output probe vectors in momentum fibers, with integrated squared norms one and at most one. The norm of $\phi=P_1 M^\dagger\Omega$ satisfies
$$
\|\phi\|\le\int\|\psi(p)\|\|\chi(p)\|\sqrt{V(h_p)}e^{-V(h_p)/2}dp
\le\sqrt{\mathbb E_{\rm in} V(h)e^{-V(h)}} .
$$
Here $dp$ denotes the spectral base measure, with auxiliary spaces kept inside the fiber norms. Only after this Cauchy–Schwarz step does the **input** distribution enter. The function $y e^{-y}$ has a concave nondecreasing majorant equal to itself up to one and constant thereafter. Jensen gives $\|\phi\|^2\le m$. Combine with $\int e^{-x}|\phi(x)|^2dx\le d$ in signed stretched frequency as in [40A §1](budgetline-proof.md#1-a-bound-on-every-local-operation). The first factor of the weighted bound becomes $m+\lambda d$, proving the claim.

## 2. A finite range of momenta suffices

Use the two real weights of [40A](budgetline-proof.md) with smoothing exponent $1/2$ at raw ratio $t$. The balanced oscillator has thermal ratio $q\le t$, photon squared overlap $u$ with its raising direction, and combined frequency $\mathcal E$ as in [40A's cost calculation](budgetline-cost.md). For $C=1/(256\pi^6)$, as $t\downarrow0$,
$$
q\sim t,\qquad u\sim C t\log^8(1/t),\qquad \mathcal E\sim(4/\pi)\log(1/t).
$$

Let $g=(1+q)/(1-q)$ and use a uniform angle $\theta$ and squared oscillator displacement radius $R^2=S y/g$, where $S>0$ is the mean added occupation. Take
$$
P(y)=\tfrac{15}{8}[1-4(y-1)^2]^2,\qquad \tfrac12\le y\le\tfrac32 .
$$
This probability density has mean one. In momentum coordinates prepare the square root of the induced plane density and select the bra with extra multiplier $\sqrt y e^{i\theta}$. Both vectors have unit norm and finite position variance, since the annulus avoids zero and the amplitudes vanish linearly on its edges. Absorb the known momentum phase in the bra. This uses interference of the momenta in a joint probe measurement. Measuring and sorting momenta first loses that interference.

The physical displacement is $(R e^{i\theta}v-\sqrt q R e^{-i\theta}w)/\sqrt{1-q}$ for the orthonormal directions of [40B §4](drive-proof.md#4-global-vacuum-on-an-incident-photon). Its squared norm is $S y$. Angular averaging removes the cross term in the free energy norm, giving mean energy $S\mathcal E/(1+q)$. At fixed angle the squared energy norm of the sum is at most twice the sum of the squared energy norms. Since $y\le3/2$, every setting costs at most $3S\mathcal E/(1+q)$.

The radial formula in 40B gives
$$
J=\frac{u S}{1+q}\left(\mathbb E[y e^{-S y/2}]\right)^2 .
$$
To check the blank constraint, integrate the number-basis displacements. The angle enforces lowering by one. Up to a common phase the surviving coefficients are
$$
c_n=\sqrt{S/g}\,\mathbb E\!\left[
y e^{-Sy/(2g)}L^{(1)}_{n-1}(Sy/g)/\sqrt n\right],\qquad n\ge1 .
$$
The Laguerre identity $L^{(1)}_{n-1}=\sum_{j=0}^{n-1}L_j$ follows by summing the ordinary generating series. Each $e^{-x/2}L_j(x)$ is a diagonal entry of a unitary displacement for $x\ge0$. Thus $|c_n|^2\le nS/g$ and
$$
d_{\rm act}=(1-q)\sum_{n\ge1}q^n|c_n|^2
\le S q/(1+q)\le S t .
$$
The same rate formulas and blank bound hold with $P(y)=e^{-y}$ on the positive half-line, the two Gaussian probes at $k^2=S/(2g)$. The factor in parentheses squared is then $(1+S/2)^{-4}$. This Gaussian version has only the mean guarantee.

## 3. Match the upper bound

Put $B=\min(E,1)$ and $\ell=\log(B/d)$. Along any sequence $d\downarrow0$ with $B/d\to\infty$,
$$
\boxed{J_{\rm each}(d,E)\sim J_{\rm av}(d,E)\sim C d\ell^8 .}
$$
Indeed $m/B$ stays between positive constants so the [40A asymptotic](budgetline-proof.md#2-a-sharp-law-for-the-whole-interval) for $m U(d/m)$ gives the upper side. For the lower side choose
$$
S=B/(5\ell),\qquad t=d/S .
$$
Then $S,t\to0$, $\log(1/t)=\ell-\log(5\ell)\sim\ell$, and every setting costs at most $(12/(5\pi)+o(1))B<E$ eventually. The blank probability is at most $d$ and the exact expression gives $J\sim S u\sim C d\ell^8$. The conditional vacuum probability also tends to one. In the [thermal expansion](drive.py) the raising component contributes $u(1-q)^2|c_1|^2\sim uS$ from level one. Its higher levels and all terms from the other two components contribute $O(Sq)=o(Su)$ by the bound on $c_n$. This checks the unconditional versus conditional distinction.

Even $S=B/(5\ell^2)$ works by the same estimates, making every displacement's energy tend to zero. For fixed positive $E$ either choice recovers the leading law with no energy constraint. For $E=d^\gamma$, $0<\gamma<1$, the ratio to that law tends to $(1-\gamma)^8$. When $0<E\le Kd$ for a fixed $K$, the correct order is instead $\Theta_K(E)$. The upper bound is $E/\pi$. Fix $t=0.1$ and take $S=cE$ with a positive constant satisfying $ctK\le1$ and $3c\mathcal E\le1+q$. The lower formula is asymptotic to $Ecu/(1+q)>0$ relative to this scale. Its best coefficient remains open.

## 4. A cost that cannot stay bounded

Use the **actual mean** added energy $e$ as the budget. If $J/d\to\infty$, then $e/d\to\infty$ by §1. Since $m\le e/\pi$, the upper bound gives
$$
J/e \le (C+o(1))\frac{d}{e}\log^8(\min(e,1)/d)\longrightarrow 0 .
$$
Thus even keeping *any* fixed positive fraction of the full leading law forces $e/J\to\infty$. Conversely, a uniformly bounded cost per joint success implies $J=O(d)$ by passing to subsequences. This is a statement about all single simultaneous displacement interactions under the given source and support assumptions. The quotient spreads the unsorted field disturbance across all joint successes. No work bound for an arbitrary local instrument, the probe memory or an entire detector follows.

# 38S · Live rotor, actuator work and exact versus asymptotic transfer

[Reader](moving.md) · [Screen](moving-protocol.md) · [Tests](moving-check.md)

## A general work bound

Use $E_0=\hbar^2/(2I)$ for energy and $\hbar/E_0$ for time. Let $P=-i\partial_\theta$ with integer spectrum on a periodic rotor initially in $|0\rangle$. On an input sector $n\ge0$ take
$$
H_n(t)=P^2+nV(\theta,t)
$$
in these units. Assume a bounded real potential, smooth in angle and piecewise $C^1$ in time with integrable supremum norm of its time derivative, finitely many jumps and zero before and after the experiment. The assumptions justify the energy identity on each smooth interval, with unchanged state at sudden switches. The input's own free Hamiltonian commutes with $n$. It is subtracted here. A sufficiently large positive free energy per photon keeps the total Hamiltonian lower bounded if $V$ takes negative values.

Inside the pulse,
$$
\frac d{dt}\langle H_n\rangle=n\langle\partial_t V\rangle,\qquad
\frac d{dt}\langle P\rangle=-n\langle\partial_\theta V\rangle .
$$
The first equality follows by Schrödinger evolution, the second by the commutator. A switch costs $n\langle\Delta V\rangle$, with no instantaneous momentum change. Thus
$$
K_f=\langle P^2\rangle_f\le n B,\qquad
B=\int\|\partial_t V\|_\infty dt+\sum_{\rm jumps}\|\Delta V\|_\infty .
$$
All terms are in energy units $E_0$ per input unit. A known scalar offset can be removed from $V$ before estimating $B$. In particular $\Pr(P=n)\le B/n$ for $n\ge1$ and $|\langle P\rangle|\le\sqrt{nB}$. No one fixed drive with finite $B$ can record the full unbounded number as its signed momentum with uniformly high probability. The argument puts no analogous large-number obstacle on the binary assignment $n>0\mapsto1$. The strength $B$ measures a bound on the work, distinct from the accumulated phase span in [38Q](spacing-proof.md). A complete actuator could consume more than the rotor gains.

## A torque that actually operates

Let $V=-2g\cos(\theta-vt)$ for $0<t<T$, $g>0$. The two jumps count. Then $B=4g+2g|v|T$. In particular $v=1,\ T=\pi/(2g)$ gives $B=4g+\pi$. Holding the pulse area fixed as $g$ tends to zero keeps this budget finite and takes infinite time. The smooth part of the power is bounded by $2ng|v|$ in dimensionless units. Ideal jumps have no bounded peak power. Rounding the jumps with total integrated potential error $\delta$ changes the state in norm by at most $n\delta$ by Duhamel on a fixed interval. This bound on amplitudes alone need not control all kinetic moments.

Set $S|k\rangle=|k+1\rangle$, $\lambda=ng$. Transform by $\psi(t)=e^{-ivtP}\phi(t)$. The exact rotating-frame Hamiltonian and its conserved expectation are
$$
H=P^2-vP-\lambda(S+S^\dagger),\qquad
\langle H\rangle=0 .
$$
The initial uniform state makes the work at switch-on zero. Since $\partial_t V=-v\partial_\theta V$, the sweep work is $v\langle P\rangle_T$. The switch-off work is $2\lambda\operatorname{Re}\langle S\rangle_{\phi(T)}$. The sum is exactly $K_f$. Reversal $v\mapsto-v$ exchanges momenta of opposite sign. At $v=0$ reflection forces the mean to vanish. A wave of fixed uniform density would also give zero torque. With the kinetic term suppressed the potential commutes with itself at all times. For $v=1$ the total imprint has sinusoidal amplitude $4\lambda\sin(T/2)$, up to a shift of origin, so $\Pr(P=1)=J_1(4\lambda\sin(T/2))^2$. At $T=4\pi$ it vanishes.

## Accuracy and the second-input failure

Take $v=1$ and $D=P(P-1)$. The resonant subspace $R$ is spanned by $|0\rangle,|1\rangle$. Its complement $Q$ starts at $D=2$. Use the same letters for orthogonal projections. At all times
$$
\|D\phi\|\le\|H\phi\|+2\lambda=(\sqrt2+2)\lambda=:c\lambda,\qquad
\|Q\phi\|\le c\lambda/2.
$$
Here $\|H\phi\|=\|H|0\rangle\|$ by unitary evolution. The projected Hamiltonian is $-\lambda\sigma_x$ with off-block norm $\|RHQ\|=\lambda$. Variation of constants gives
$$
\left\|R\phi(t)-e^{it\lambda\sigma_x}|0\rangle\right\|\le c\lambda^2t/2 .
$$
At $T=\pi/(2g)$, for each **fixed** integer $n$, the two-state model ends in $|1\rangle$ for odd $n$ and $|0\rangle$ for even $n$, up to phase. The actual probability outside that target is at most $(c\lambda/2)^2+(c\lambda^2T/2)^2=O_n(g^2)$. There is no uniform conclusion as $n$ grows. For $k\notin\{0,1\}$ both $|k|$ and $k^2$ are at most $2k(k-1)$. Also $\langle D\rangle\le\|Q\phi\|\|D\phi\|$. Thus the corrections to the limiting mean signed momentum and kinetic energy are $O_n(g^2)$ as well. The one-input work tends to one. The blank probability on two inputs tends to one.

This is a direct estimate for the [known Bragg resonance](moving-protocol.md). The finite-time reference calculation uses all momentum modes up to a checked numerical cutoff.

## Why perfect transfer fails for every finite square pulse of this form

Keep $v=1$ and $\lambda>0$ fixed. Suppose $e^{-iTH}|0\rangle=z|1\rangle$ at finite $T$, $|z|=1$. Reflection $k\mapsto1-k$ commutes with $H$. It follows that $|1\rangle$ goes to $z|0\rangle$. The symmetric and antisymmetric boundary vectors $(|0\rangle\pm|1\rangle)/\sqrt2$ therefore return with phases $z$ and $-z$.

In the bases $(|-j\rangle\pm|j+1\rangle)/\sqrt2$, $j\ge0$, the half-line operators $H_\pm$ have diagonal $j(j+1)$, off-diagonal $-\lambda$, and an extra diagonal entry $\mp\lambda$ at $j=0$. Each boundary vector is cyclic since repeated applications of its Jacobi operator reach every finitely supported vector by induction. The propagator commutes with its generator and all these applications. Thus $e^{-iTH_+}=zI$ and $e^{-iTH_-}=-zI$ on the respective halves.

Identify the two halves by their $j$ labels. Their generators differ by a rank-one operator of trace norm $2\lambda$. Duhamel's formula
$$
e^{-iTH_+}-e^{-iTH_-}
=-i\int_0^T e^{-i(T-s)H_+}(H_+-H_-)e^{-isH_-}ds
$$
has trace norm at most $2\lambda T$. The integrand is trace-norm continuous since it is an outer product of strongly continuous vectors. The alleged difference $2zI$ cannot be trace class on an infinite half-line. This contradiction holds no matter how tiny the leakage. It does not forbid shaped pulses, other Hamiltonians, a correct bit with multiple accepting states, or a limit through increasing duration.

For comparison on a symmetric cutoff with $d$ sites per half this argument only gives $\lambda T\ge d$ for exact transfer. The finite-chain parity spacing argument in [the prior work](moving-protocol.md) yields a sharper finite bound when full mirroring is required. Keeping just the central pair loses the entire infinite-dimensional obstruction.

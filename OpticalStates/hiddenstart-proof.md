# 59R · A vanishing fast component and a persistent timing contrast

[Reader](hiddenstart.md) · [Checks](hiddenstart-check.md) · [Literature and protocol](hiddenstart-protocol.md)

### Claim refuted

In the [59Q model](selftimer-proof.md), even total variation convergence of the **unmarked** record including silence to a fixed rate-one experiment cannot replace the initial activity assumption. The Hamiltonian can be identical on both paths with initial energy exactly zero. The arm-resolved record needs ever finer resolution as the generators change.

### Three levels

Let $L=1$, $\omega=2\pi n$, $B=\sqrt n$, $\Gamma=16\pi^2 n^5$, $0<\nu<1$, and use basis vectors $|0\rangle,|1\rangle,|2\rangle$. Put
$$
v=|1\rangle+B|2\rangle,\qquad H=\omega vv^\dagger,\qquad
D_s=I+s\nu(|0\rangle\langle1|+|1\rangle\langle0|)+\Gamma|2\rangle\langle2|,\quad s=\pm1 .
$$
The common unit state is
$$
\chi=2^{-1/2}(|0\rangle+(B|1\rangle-|2\rangle)/\sqrt{1+B^2}).
$$
$H\chi=0$, $D_s\ge(1-\nu)I$, and the initial path-averaged rate is $1+\Gamma/[2(1+n)]$. The fast channel is an observed jump, with the same arm mark as the slower channels. There is no selection on which jump occurred.

### Uniform comparison with the projected dynamics

Write the two slow coordinates of $y_s=e^{-t(D_s/2+iH)}\chi$ as $x_s$ and the fast coordinate as $z_s$. Let $b=\omega B$, $d=(1+\Gamma)/2$. The initial fast amplitude has size $O(n^{-1/2})$. Variation of constants in the last coordinate, with $\|y_s\|\le1$, gives
$$
|z_s(t)|\le |z_s(0)|e^{-dt}+b/d,\qquad
b\int_0^1 |z_s|\le b(|z_s(0)|+b)/d=O(n^{-2}) .
$$
Also $(1+\Gamma)\int|z_s|^2=O(1/n)$ by squaring the two terms. The isolated slow block is contractive. Thus the uniform error in $x_s$ upon dropping the last-coordinate drive is at most $b\int|z_s|$.

In that block remove the scalar decay and the free rotation $\operatorname{diag}(1,e^{-i\omega t})$. The remaining equation couples the two entries by $-s\nu e^{\pm i\omega t}/2$. The entries and their derivatives are uniformly bounded on this interval, so integration by parts gives a uniform $O(1/\omega)$ change from the initial vector. Replacing its second coordinate by $1/\sqrt2$ also costs $O(1/n)$. Consequently
$$
x_s(t)=e^{-t/2}(1,e^{-i\omega t})/\sqrt2+O(n^{-1}) .
$$
The initial fast terms are equal on both arms, so their difference is bounded by $2b/d$. This proves $\eta=\frac14\int\|y_+-y_-\|^2=O(n^{-2})$.

### Whole laws and energy

From the rate matrices and the fast integral estimate,
$$
g_s=y_s^\dagger D_s y_s=e^{-t}(1+s\nu\cos\omega t)+O_{L^1}(1/n).
$$
The averaged density approaches $e^{-t}$ in $L^1$, and conservation bounds the error on the final atom at $e^{-1}$. Meanwhile
$$
V=\tfrac14\int|g_+-g_-|\to\nu(1-e^{-1})/\pi,\qquad
\tfrac12\int\cos(\omega t)(g_+-g_-)\to\nu(1-e^{-1})/2.
$$
The second expression is the observable all-launch sign score. Both limits follow by period averaging. Fixed timing blur can erase them as in [59M](timeblur-proof.md).

Finally $Bz_s\to0$ in $L^2$ by the fast-coordinate estimate. The mean time integral of the energy carried by the silent launches, divided by $\omega$, is therefore
$$
\frac12\sum_s\int_0^1|\langle1|y_s\rangle+B z_s|^2dt\ \longrightarrow\ (1-e^{-1})/2 .
$$
A small change in state norm can produce a large change in energy for a growing spectrum. The rate and Hamiltonian do not commute. No passive, energy-conserving implementation with bounded resources is implied. A measurement apparatus would have to account for this excitation.

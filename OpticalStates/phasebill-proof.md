# 43P · Fourier shifts, optimal discrimination and a minimum over lifts

[Guide](phasebill.md) · [Screen](phasebill-protocol.md) · [Checks](phasebill-check.md)

## 1. Physical model and sign

Use a periodic meter with coordinate $t$ and dimensionless momentum $L=-i\partial_t$, initially in its uniform zero mode with measure $dt/(2\pi)$. At each $t$ apply $\exp(irH_t)$ to a fixed blank, $H_t=P\cos t+Q\sin t$. A suitable interaction Hamiltonian is $-\hbar\dot r H_t$ with free evolution removed or negligible during the pulse. It implements a known controlled family. Specifying a list of uncontrolled channels would not fix their relative phases. A finite register uses $t_j=2\pi j/d$ and equal path amplitudes.

Suppose $H_t=e^{-itG}Pe^{itG}$ for integer system charge $G$ and $G\Omega=0$. This holds in [43O §1](phasepair-proof.md) with label $+1$ for each flipped positive spin and $-1$ for the opposite spin. Write
$$
 \psi(t)=\sum_k e^{-ikt}v_k,\qquad
 v_k=\Pi_k e^{irP}\Omega,\qquad p_k=\|v_k\|^2.
$$
The $\Pi_k$ are orthogonal charge projectors. The controlled pulse conserves $L+G$ since $[L,H_t]=-[G,H_t]$. The system gains $k$ and the meter receives **$-k$**. Report the port label $k$ with this sign reversal understood. For a finite register only the residue modulo $d$ is recorded. The orthogonality of the $v_k$ makes the probabilities add within each residue.

The unread meter dephases the system between resolved sectors. Within an unresolved residue the system retains coherence. At a definite residue the finite register separates from the system. Angular momentum conservation does not imply energy conservation for the two subsystems alone. A free mechanical rotor of inertia $I$ would store $\hbar^2\mathbb E k^2/(2I)$ after the ideal pulse. An external drive must cover changes in free energy. A finite-time pulse with appreciable uncompensated free rotation is a different model. A three-level path analyzer has no automatic kinetic energy interpretation.

## 2. One-use optimum for the mirrors

Use exactly the unscaled spin pair of 43O. Set $a=\sin^2(r/2)$. The spin-one sector is two independently rotated factors with weight $1/3$, the other sector a single opposite rotation with weight $2/3$. Thus A has
$$
 p_2=a^2/3,\quad p_1=2a(1-a)/3,\quad p_{-1}=2a/3,\quad
 p_0=1-(4a-a^2)/3.
$$
All other masses vanish. B reflects the signs. The mean vanishes for both. Their total variation distance is $a^2$. Reduction modulo three preserves it because $+2,-1$ have positive A minus B differences, and $-2,+1$ have negative differences. Reduction modulo four loses the $\pm2$ difference. Two opposite settings give no difference.

**Optimality.** Use any initial meter and auxiliary state independent of the given system blank. Allow one controlled operation at a fixed strength with any angles, discard the system and measure the remaining registers. Tracing out the orthogonal $v_k$ gives the mixture
$$
 \rho\longmapsto \sum_k p_k (D_k\otimes I)\rho(D_k^\dagger\otimes I),
 \qquad D_k|j\rangle=e^{-ikt_j}|j\rangle .
$$
For B only the weights change. Every outcome distribution is a stochastic processing of these weights. No auxiliary system, choice of input or readout can exceed $a^2$ in total variation. Equal coherent paths at three equispaced settings attain it. This bound excludes repeated queries and access to the target or to a different dilation of the gate.

For two arbitrary settings it suffices to purify the input. The two path components including the auxiliary system are orthogonal by the path label. Let their squared lengths be $u,1-u$. Only the off-diagonal block differs. The trace distance between the meter outputs equals
$$
 \sqrt{u(1-u)}\left|\sum_k(p_k-p_{-k})e^{ikt}\right|
 =\sqrt{u(1-u)}\frac{4a^2}{3}|\sin t|(1-\cos t)
 \le\frac{\sqrt3}{2}a^2
$$
for angle separation $t$. Equality holds at equal weights and $\cos t=-1/2$ with the optimal binary readout. Thus three angular values are necessary to attain the one-use optimum when $a>0$. At $r=\pi$ it equals one. This is deliberate grouping for discrimination. To resolve **both** signed second harmonics separately, the uniform weak-signal filter of [43O](phasepair-proof.md) still uses at least five settings.

## 3. The same harmonic filling with a different boundary

For a vector or Hilbert–Schmidt matrix loop $f(t)=\sum f_n e^{-int}$ define a dimensionless cost
$$
 \mathcal D(f)=\min_{F|_{\partial\mathbb D}=f}
 \frac1{2\pi}\int_{\mathbb D}\|\nabla F\|^2\,d^2x
 =\sum_n |n|\|f_n\|^2
 =\int\!\!\int \frac{\|f(t)-f(u)\|^2}{4\sin^2((t-u)/2)}\frac{dt\,du}{(2\pi)^2}.
$$
The extension is into the ambient linear space, without an interior norm constraint. Each harmonic has radial dependence $s^{|n|}$ at radius $s$ and its cross term with a zero-boundary variation vanishes by parts. Orthogonality and the integrated squared finite geometric series give the last identity. Approximation extends it to finite cost. This is the [33G construction](../ActionScale/boundary-proof.md) in circle units. Here $t$ is a **control angle**, not a measured travel time.

For the chosen lift $\psi$ it gives $\mathbb E|K|$ where $K$ has law $p$. For another lift $g(t)\psi(t)$ with scalar phase $|g|=1$, the Fourier weight at $n$ is $\sum_k p_k|g_{n-k}|^2$ by orthogonality. Therefore
$$
 \boxed{\inf_{|g|=1}\mathcal D(g\psi)
 =\min_{m\in\mathbb Z}\mathbb E|K-m|.}
$$
Indeed the cost is an average over integer offsets with weights $|g_{-m}|^2$ by Parseval. The forward difference of the scalar cost is $2\Pr(K\le m)-1$, so any integer median minimizes it. A single winding $e^{imt}$ attains the bound. For finite first moment every minimizing phase must have Fourier support inside the finite set of minimizing offsets with signs reversed. A finite unimodular Laurent polynomial has just one term, since otherwise the extreme nonzero lag of its autocorrelation cannot vanish. These are all minimizers up to a constant phase, even with a median tie. For nonorthogonal Fourier components this proof fails at the convolution step.

In comparison the projector $R(t)=|\psi(t)\rangle\langle\psi(t)|$ gives
$$
 \mathcal D(R)=\sum_{k,l}|k-l|p_k p_l=\mathbb E|K-K'|
$$
for independent $K,K'$. The rank-one Fourier contributions $v_kv_l^\dagger$ are mutually orthogonal in Hilbert–Schmidt norm. Moreover $\|R(t)-R(u)\|^2=2(1-|\langle\psi(t),\psi(u)\rangle|^2)$, so distances determine this cost. It lies between the minimum lift cost and twice that cost by conditioning on $K'$ and by the triangle inequality. An extra scalar phase leaves $R$ unchanged while modifying the **physical** controlled operation.

## 4. Even the minimum is not determined by distances

Take independent $X,Y$ taking values $-1,2$ with probabilities $2/3,1/3$. Compare charge orbits with spectral laws of $X+Y$ and $X-Y$. They have zero mean and identical absolute characteristic functions by factor reversal. Every pairwise fidelity on the circle and the connection in these lifts therefore agree.

| Law | Charge values | Probabilities in ninths | Median | Minimum cost |
|---|---|---|---|---|
| Sum | $-2,1,4$ | $4,4,1$ | $1$ | $5/3$ |
| Difference | $-3,0,3$ | $2,5,2$ | $0$ | $4/3$ |

Both projector costs are $56/27$. A further check takes equal weight at $-1,2$. Every integer from $-1$ through $2$ minimizes the cost at $3/2$. These are general covariant loops and need not be two-knob spin exponentials.

## 5. What was assumed

The angle register uses a periodic **quantum wavefunction** and the representation of rotations by translations. Its Fourier differences are integers. A common boundary twist $e^{2\pi i\alpha}$ changes the momentum origin to $\alpha$ and leaves step differences integral, by multiplying periodic functions by $e^{i\alpha t}$. The scale converting an integer to action is an independent calibration. A classical rotor with compact coordinate can carry continuous momentum. A classical multicomponent wave with the same interferometer produces the same port intensity fractions. Reading an integer label as a quantized deposit, or a calculated probability as an irreversible event, would add physical assumptions. No law of propagation along a shorter path in spacetime follows.

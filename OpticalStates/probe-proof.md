# 36C · Optimal comparison with a fixed finite-energy reference

[Physical question](probe.md) · [Literature and frozen criterion](probe-protocol.md) · [Finite checks](probe-check.md)

## Problem and result

Let the signal be $d\ge1$ identical-frequency optical modes with total occupation $N$. An index $i$ denotes an entire occupation list and $n_i$ its total. There is one vacuum. Energies above vacuum are in units of $a\omega$, using the earlier action calibration. Restrict only the mean of the arm entering the device. Any reference space and any joint probe state $\Omega$ are permitted, with $\mathrm{Tr}(N\Omega_A)\le B$, $0<B<\infty$. The source is fixed **before** choosing the pair of devices or the signal test.

Consider any two quantum channels $\Phi,\Psi$ with a common output space allowing at least two perfectly distinguishable records. Include classical instrument labels as orthogonal output flags. For $\Delta=\Phi-\Psi$ use
$$
 \delta_\Omega=\tfrac12\|(\Delta\otimes I)(\Omega)\|_1,\qquad
 D_E=\sup_{\rho:\mathrm{Tr}(N\rho_A)\le E}\tfrac12\|(\Delta\otimes I)(\rho)\|_1,
$$
where $I$ is the identity channel on whatever spectator is used. The supremum allows arbitrary spectators. This is half the energy-constrained diamond norm of a difference of channels. We seek a **single** constant $C$ in
$$
 D_E\le C(1+E)\delta_\Omega^\theta \tag{1}
$$
for every pair and every $E\ge0$. The factor $1+E$ is a stated scoring choice. Neither the factor nor its additive unit is a derived law of dynamics.

**Theorem.** For $0<\theta\le1$ put $s=1/\theta$ and
$$
 Z=\sum_i(1+n_i)^{-s},\qquad M=\sum_i n_i(1+n_i)^{-s}.
$$
The least possible constant, optimized over **all** probes of budget $B$, is
$$
 \boxed{C_*=\max\{Z,M/B\}^{\theta}.} \tag{2}
$$
A divergent sum means no finite constant. When finite, set $a_*=\min\{1/Z,B/M\}$. Use the pure pair
$$
 |\Omega_*\rangle=\sum_i\sqrt{p_i}|i,i\rangle,\qquad
 p_i=a_*(1+n_i)^{-s}+(1-a_* Z)1_{\{n_i=0\}}.
$$
Both arms then have mean $a_*M\le B$. The letter $a_*$ is dimensionless and unrelated to the action unit. There are $\binom{n+d-1}{d-1}$ lists at total $n$. Thus $C_*<\infty$ exactly for $\theta<1/(d+1)$. The same threshold is necessary even for one fixed $E>0$, though (2) optimizes the **simultaneous** criterion and need not optimize that single energy.

## Necessary cost, including mixed probes

Write $p_i=\langle i|\Omega_A|i\rangle$. Compare two channels. One always returns a blank flag. The other measures the two effects $|i\rangle\langle i|$ and its complement and raises a flag only for the former. On the probe their difference has two orthogonal flag blocks $\pm\langle i|\Omega|i\rangle$, so $\delta_\Omega=p_i$ exactly, including for correlated mixed probes. On input $|i\rangle$ they are perfectly distinguishable, $D_{n_i}=1$. Therefore (1) implies
$$
 p_i\ge C^{-1/\theta}(1+n_i)^{-s}.
$$
Sum once without weights and once with $n_i$ to obtain (2) as a lower bound. No choice of phases, basis of the reference or mixed-state encoding evades these tests.

For fixed $E>0$ use a mixture of vacuum and the tested nonzero level with weight $\min(1,E/n_i)$ there. A bound $D_E\le K_E\delta^\theta$ forces $p_i\ge K_E^{-1/\theta}\min(1,E/n_i)^s$. Its mean cost diverges for $s\le d+1$, including logarithmic divergence at equality. For $E=0$ only vacuum needs to be tested. If the optical space has a hard occupation cutoff, the same sums are finite and (2) holds up to and including $\theta=1$ on that restricted domain.

## Sufficiency by interpolation

The following estimate is the essential step. For any faithful diagonal pure pair with weights $p_i$ and any signal plus spectator state $\rho$ with occupation probabilities $q_i$, one has
$$
 \tfrac12\|(\Delta\otimes I)(\rho)\|_1
 \ \le\ \delta_\Omega^\theta\sum_i q_i p_i^{-\theta}. \tag{3}
$$
Use it when the sum is finite. It interpolates a trivial contraction with the familiar inverse-weight filter bound. A direct truncation estimate such as [36B, Eq. 2](device-proof.md#exact-reach-and-failure-at-finite-precision) loses powers here.

First purify the signal and spectator. A further partial trace cannot increase distance and leaves $q_i$ unchanged. Consider a finite signal expansion $v=\sum_i |i\rangle v_i$ with arbitrary spectator columns $v_i$, $\|v_i\|^2=q_i$. No orthogonality is needed. On $0\le\mathrm{Re}\,z\le1$ define the operator polynomial in exponentials
$$
 X(z)=\sum_{ij}(p_i p_j)^{(z-\theta)/2}|i\rangle\langle j|\otimes|v_i\rangle\langle v_j|,\qquad
 S=\sum_i q_i p_i^{-\theta}.
$$
The same complex exponent occurs on **both** sides, so the function is analytic. At $z=\theta$ it is the desired pure input. Apply the scalar [three-lines lemma](probe-protocol.md) to
$$
 f(z)=\tfrac12\mathrm{Tr}\big[L(\Delta\otimes I)(X(z))\big]
$$
for any output contraction $L$. Finite sums ensure boundedness and continuity on the closed strip.

* At $z=it$, $X$ is a dyad of two columns of squared norm $S$, with opposite phases on the two columns before taking the adjoint. Its trace norm is $S$. Each channel contracts the trace norm even on non-Hermitian inputs. For instance use its isometric dilation and duality for partial trace. Thus $|f(it)|\le S$.
* At $z=1+it$, define $R_\pm |i\rangle=p_i^{(-\theta\pm it)/2}v_i$ on the finite support and zero elsewhere. Both squared Hilbert–Schmidt norms are $S$, so both operator norms are at most $\sqrt S$. Then
$$
 X(1+it)=(I\otimes R_+)|\Omega\rangle\langle\Omega|(I\otimes R_-^\dagger).
$$
The filters commute with the signal channel. Trace-norm submultiplicativity gives $|f(1+it)|\le S\delta_\Omega$.

Interpolation gives $|f(\theta)|\le S\delta_\Omega^\theta$, also by a limit for zero distance. Supremizing over $L$ proves (3). At $\theta=1$ use the second boundary directly. Normalized finite truncations converge in trace norm and their weighted sums converge to the finite moment, proving the infinite statement.

Finally $p_i^{-\theta}\le a_*^{-\theta}(1+n_i)$ for the proposed pair. Substitute in (3) for (1), attaining the lower bound. The proof allows infinite-dimensional outputs and uses only the usual channel properties. The endpoint obstruction comes from the mean cost of covering all levels. A source can approach the endpoint with a succession of exponents but no single finite-budget source attains it.

## What has and has not been optimized

For one mode $Z=\zeta(s)$ and $M=\zeta(s-1)-\zeta(s)$. For two modes $Z=\zeta(s-1)$ and $M=\zeta(s-2)-\zeta(s-1)$. The [table](probe-limits.csv) gives $C_*=1.45229527$ for one mode at $B=.5$, $\theta=.4$. Any nonzero level in the proposed distribution saturates the common constant on its own flag comparison at $E=n_i$. That verifies sharpness by physical channel pairs, without fitting a random maximum. A geometric tail fails every positive exponent on the unbounded space, as the flag probabilities decrease exponentially and the allowed signal mass only algebraically.

The optimization concerns access to the **full joint output distance**. It does not minimize trials, circuit complexity, maximum energy, clock time or the cost of measuring a continuum of possible outputs. Extra restrictions on the allowed devices, such as Gaussianity or a fixed conservation law without a reservoir, change the class of adversaries and can change the optimum. The classical flags in the lower bound already suffice. The upper bound requires a coherent source. This theorem compares devices within quantum mechanics. It leaves the existence of counts unexplained.

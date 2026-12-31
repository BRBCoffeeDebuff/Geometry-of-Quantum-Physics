# 34G · A condition at one bias that fixes a whole ladder

[Physical experiment](dark.md) · [Closest theorems](dark-protocol.md) · [Code](dark.py)

## 1. Force spectroscopy and the metric

Use energy divided by a fixed action and free angular frequency as the dimensionless energy. For a simple isolated lowest eigenvector $\psi$ of $H(z)$ and a Hermitian linear force component $V$, write $Q=I-|\psi\rangle\langle\psi|$. Let $dS_V$ be the spectral measure of $H(z)-e(z)$ in $QV\psi$. A sum over excited states below stands for the corresponding integral when needed. For a perturbation $H(z)-hV$,
$$
-\tfrac12 e''(0)=\int \omega^{-1}dS_V,\qquad
\|Q\partial_h\psi\|^2=\int\omega^{-2}dS_V .
$$
Derivatives here are with respect to $h$ at zero. Project the differentiated eigenvector equation and invert the positive excitation operator on the complement. Substitution into the second energy derivative gives the first identity. These are [standard spectral moments](dark-protocol.md). The metric is the squared infinitesimal chord per squared force change.

If each unit direction has $-e''/2\le1$ and the transitions of that component are supported at $\omega\ge1$, its squared speed is at most one. Integrate along segments to recover [34A's distance premise](clock-proof.md). A full unit spectral gap is unnecessary. An isolated ground at each point suffices for regularity here under the relative bounds below. Together with exact quadratic response and covariance this already gives the usual kernel. Very low frequencies matter. A spectral weight $\eta^2$ at frequency $\eta$ contributes $\eta$ to the static sum but one to the metric. This is a [sensitivity example for positive measures](dark-missed.csv), without a claim that an arbitrary measure realizes the full source.

## 2. One direction and one steady setting

Let $N\ge0$ be self-adjoint with a unique normalized vacuum $\Omega$ and unrestricted remaining spectrum. Let $B$ raise free frequency by one. Precisely, $e^{-itN}B e^{itN}=e^{-it}B$ on $\operatorname{Dom}\sqrt{N+1}$, with $B$ and $B^\dagger$ bounded from this form domain with its graph norm to the Hilbert space. Assume $\|B\Omega\|^2=\lambda>0$. Put
$$
H(z)=N-zB-\bar z B^\dagger.
$$
These perturbations have relative operator bound zero on $\operatorname{Dom}N$, so the sum is self-adjoint there. Covariance implies the spectral shift rule $B E_N(S)v=E_N(S+1)Bv$ on the form domain. Indeed $B(N+1)^{-1/2}$ is bounded and intertwines the free unitary groups with a fixed phase, so the spectral theorem applies. The adjoint lowers by one. In particular $B^\dagger\Omega=0$.

Fix $z\ne0$ with a simple normalized ground $\psi$ having $\langle\Omega,\psi\rangle\ne0$. The positive-frequency strength of the lowering probe is
$$
D=\|Q B^\dagger\psi\|^2.
$$
To see the orientation, use $z(t)=z+\epsilon e^{+i\omega t}$. The perturbation term with time factor $e^{-i\omega t}$ is $-\epsilon B^\dagger$. First order time-dependent perturbation gives the squared modulus of a finite time integral at each detuning. In the weak-probe rate limit that squared integral divided by time tends to $2\pi$ times the resonance delta function. The opposite term oscillates at the sum of two positive frequencies. Thus integrating all positive-frequency transition lines and dividing by $2\pi\epsilon^2$ gives $D$ for an isolated ground. Use the coefficient in the weak-probe expansion before taking long times. The theorem below needs only the spectral definition of $D$, with the elastic ground line removed.

**Claim.** If $D=0$, the closed subspace generated from $\Omega$ by the links has an orthonormal basis $e_n$ with
$$
N e_n=n e_n,\quad B e_n=\sqrt{\lambda(n+1)}\,e_{n+1},\quad
B^\dagger e_{n+1}=\sqrt{\lambda(n+1)}\,e_n.
$$
It reduces the driven Hamiltonians. The specified state is the ordinary coherent state at amplitude $\sqrt\lambda z$ there. Wherever the simple ground continues on this branch, the energy is $-\lambda|w|^2$ for any force $w$ and the vacuum-gauge kernel is
$$
K(x,y)=\exp\left[\lambda\left(\bar x y-\frac{|x|^2+|y|^2}{2}\right)\right].
$$
An independently calibrated $\lambda=1$ is needed for the unit bound in the original force coordinates.

**Proof.** Darkness gives $B^\dagger\psi=b\psi$. The stationary equation becomes
$$
(N-zB)\psi=(e+\bar z b)\psi .
$$
Project onto the vacuum. The left side vanishes there, so $e=-\bar z b$ and $N\psi=z B\psi$. No integer spectrum was assumed. On $(0,1)$ the right side has no support. On $(1,2)$ it can only come from $(0,1)$, and so on. Thus $\psi$ is supported on free integers, with components
$$
\psi_n=\psi_0^{\rm amp} z^n f_n,\qquad
f_0=\Omega,\qquad n f_n=B f_{n-1},\qquad
\psi_0^{\rm amp}=\langle\Omega,\psi\rangle .
$$
All these finite-energy vectors are in the required domains. Project the lowering equation onto energy $n$ to obtain $B^\dagger f_{n+1}=(b/z) f_n$. At zero $b/z=\lambda$. Taking inner products yields $(n+1)\|f_{n+1}\|^2=\lambda\|f_n\|^2$. None vanish and their squared norms are $\lambda^n/n!$. Normalize each to obtain the displayed basis. Both links preserve its finite span, in the sense of finite linear combinations. Projection onto its closure commutes with $N$ and both links on finite spectral cutoffs by adjunction. Approximate in the graph norm to extend the commutation to $\operatorname{Dom}N$. The subspace therefore reduces $H(w)$. Completing the square on it gives the asserted energy and kernel. A norm-continuous simple ground projector on a connected region containing the tested bias cannot switch between the reducing subspaces, since its weight in either is zero or one. This proves the claim.

## 3. Removing assumptions

* At zero force every coupled vacuum passes, including [the repeated ladder](ladder-proof.md). An eigenstate of a deformed lowering operator alone also need not be coherent. The same links in the settling and probing operators were essential. An exact raising rule is stronger than simply observing rotation of a mean.
* Without vacuum overlap, a second oscillator block at offset $c>0$ and larger coupling $\lambda_2>\lambda_1$ wins at $|z|^2>c/(\lambda_2-\lambda_1)$. Both blocks have zero lowering strength in their own ground. The crossing is degenerate. Even with a successful test below the crossing one cannot extrapolate the ground through it. An inaccessible spectator can have arbitrarily low excitation cost without changing any of the tested lines.
* A single zero at the free resonance gives no guarantee about the integral. Positive and negative rotations are inequivalent. In the ordinary source $D=0$ but the raising strength is $\lambda$. The classical equation $\dot b=-i(b-z(t))$ similarly resonates for $z(t)\propto e^{-it}$, while $e^{it}$ has no positive-frequency resonance under this convention. Classical response alone does not supply a Hilbert-space spectral weight or vacuum probability.

## 4. Checks on the two competing sources

For the [34F source](ladder-proof.md), $u=|z|^2$, $F=1+u+u^2 e^u/2$. In its unnormalized state $f$, $(B^\dagger-z)f$ has only two nonzero coordinates, $z^2/\sqrt2$ on $b_1$ and $-z^3/\sqrt2$ on $c$. It is orthogonal to $f$. Hence
$$
D=\frac{u^2(1+u)}{2F}.
$$
The ordinary source has $D=0$. No assumption about visibility at the free line was made.

[Diagonalization](dark-data.csv) uses the [34F matrices](ladder.py) directly, transforms each probe into the driven energy basis and omits the ground. Unweighted sums agree with residual norms to $10^{-10}$. At force 0.5 the repeated source has radial and orthogonal linear inverse-first moments both one, but inverse-second moments 1.157764 and 0.951555. The latter is the free variance divided by $u$ from rotating the force. The difference of the two circular inverse-second moments is one, consistent with the calibrated mean. Algebraically, the static radial mean derivative $d\langle N\rangle/dr=2r$ fixes twice the imaginary part of the inner product of radial and orthogonal ray derivatives to 2 in the stated convention. The circular combinations take one half their sum and difference with a factor of $i$, giving this unit difference. The individual moments need not be zero and one.

The [line list](dark-lines.csv) shows subunit radial absorption. At 0.3 the lowering strength is 0.0040336, at 1 it is 0.297695, and at $0.5i$ it agrees with the real result. [Cutoff refinement](dark-cutoff.csv) passes $10^{-8}$ at 42. [Finite differences](dark-step.csv) rediagonalize opposite nearby forces and project off the original vector before taking norms, separately checking both inverse-second moments to $10^{-8}$. These deterministic checks say nothing about experimental uncertainty.

For the [proposed decision](dark-test.csv), an independent full-scan error $X$ after its mean is removed must satisfy $\mathbb E e^{tX}\le e^{t^2\sigma^2/2}$ for all real $t$, with $\sigma=0.1$. With total bias $\le\Delta/4$ and a separation $\Delta$ in strength, one-sided Chernoff gives error $\le\exp[-n(\Delta/4)^2/(2\sigma^2)]$. The scan budget is conditional on that calibration, including line broadening and coverage. The [instrument description](dark.md) distinguishes scans from bins. Nothing in this test by itself establishes exact zero.

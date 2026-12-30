# 43B · Energy of a mean signal and the vacuum law

[Physical picture](meanpower.md) · [Prior results and protocol](meanpower-protocol.md) · [Checks](meanpower-check.md)

## 1. Conditional theorem

Use the centered single Hermitian field $J$ on a line of [42Z §1](shortcomm-proof.md), with positive translations $U(t)=e^{itP}$, unique invariant cyclic vacuum $\Omega$, tempered Wightman distributions and disjoint-support commutation on the common polynomial domain. Drop the short-probe assumption (1) there. Give the observed real field units of square root of power. Let $a>0$ have units of action so $H=aP$ measures excitation energy. Define $\mathcal V_2$ to be the complex linear span of
$$
 \Omega,\qquad J(h)\Omega,\qquad J(g)J(h)\Omega,
$$
with Schwartz functions of compact Fourier support. Suppose that for **every** unit $\psi\in\mathcal V_2$ the mean field obeys
$$
 \int_{\mathbb R}|\langle\psi,J(t)\psi\rangle|^2dt
 \le a\langle\psi,P\psi\rangle. \tag{1}
$$
Equivalently demand the following for every real Schwartz $g$ and arbitrary $\xi\in\mathcal V_2$ by duality,
$$
 |\langle\xi,J(g)\xi\rangle|
 \le\sqrt a\,\|g\|_2\|\xi\|\|P^{1/2}\xi\|. \tag{2}
$$

**Then** the commutator is $2i\gamma\int gh'\,I$, all ordered vacuum correlations obey Wick's rule, and the variance is $\gamma A(g)$ with $A(g)=\int |\omega||\widehat g(\omega)|^2d\omega/(2\pi)$ the [minimum filling cost](../ActionScale/boundary-proof.md). The sharp range is $0\le4\gamma\le a$. Sharpness refers to the least admissible coefficient in (1) for a specified field. There need be no state with positive excitation that attains it in $\mathcal V_2$.

This assumes neither a dilation formula nor affiliation with a half-line algebra. It requires a strong set of possible superpositions, including ones with different numbers of insertions. Measurements on a family of laser pulses alone do not verify it.

## 2. A cutoff on words

Define $\mathcal V_k(B)$ by the same prescription through length $k$, with each word having the sum of its Fourier radii at most $B$. The cap is on each word separately, even when terms cancel. These subspaces need not be closed. All their vectors have spectral support in $[0,B]$ for $P$. Indeed, translating a whole word translates every test. The Fourier transform in the common translation therefore has support in the sum of the frequency intervals, contained in $[-B,B]$. This follows by pairing the tempered vector distribution with the product of Fourier tests multiplied by a test of the sum frequency. Translation covariance and the spectral theorem remove the negative half. There is no insertion of an energy projection between unbounded fields.

For real $g$ of radius $b$ and $\xi\in\mathcal V_1(B)$ take $\mathcal S=\mathcal V_2(B+b)$. Both $\xi$ and $J(g)\xi$ belong to $\mathcal S$. By (2), on $\mathcal S$ the Hermitian form of $J(g)$ is bounded on unit diagonals by $\sqrt{a(B+b)}\|g\|_2$. Compress the form to the at most two-dimensional span of the two vectors just named. Its Hermitian matrix has norm bounded by that same number, since its eigenvalues are unit diagonals. The image of $\xi$ already belongs to the span. Hence
$$
 \|J(g)\xi\|\le\sqrt{a(B+b)}\|g\|_2\|\xi\|. \tag{3}
$$
In particular, for real $g,h$ of respective radii $b,c$,
$$
 \|J(g)J(h)\Omega\|\le a\sqrt{(b+c)c}\,\|g\|_2\|h\|_2.
$$
The first insertion used (3) at $B=0$. This argument would leave an uncontrolled orthogonal component if (1) were checked only on zero- and one-insertion superpositions.

## 3. Passage to short compact probes

For real compact smooth $f,h$, decompose $f=\sum_{i\ge0} f_i$ and $h=\sum_{j\ge0}h_j$ by a smooth even dyadic partition in frequency. For example use the low pass $\chi(\omega)$ equal to one on $[-1,1]$, zero outside $[-2,2]$, then consecutive differences $\chi(2^{-i}\omega)-\chi(2^{1-i}\omega)$. Radii are at most $b_i=2^{i+1}$ in fixed units. Both series converge in Schwartz space and the $L^2$ norms decay faster than any inverse power of $b_i$.

For $D_rf(t)=f(t/r)$ the radii change by $1/r$ and the norms by $\sqrt r$. Thus
$$
 \|J(D_rf)J(D_rh)\Omega\|
 \le a\sum_{i,j}\sqrt{(b_i+b_j)b_j}\ \|f_i\|_2\|h_j\|_2<\infty
$$
uniformly in $r>0$. Four-point continuity identifies the vector limit. Choose $h=f'$ before dilation and repeat in reverse order. The commutator norm is bounded, so multiplying by $r$ gives zero in the limit. [42Z §§2–5](shortcomm-proof.md) now prove the conclusion on the full polynomial domain. In particular the passage from a two-point spectrum to the complete law used more than a vacuum energy expectation.

## 4. The constant and equality

For $\gamma>0$ the conclusion identifies the cyclic space with the free current in symmetric Fock space over $L^2(\mathbb R_+,d\mu)$, $d\mu=\gamma p\,dp/\pi$, one-particle vector $\widehat h(-p)$ and $P=d\Gamma(p)$. The vacuum Gram matrices also intertwine translations. Write $b(p)$ for annihilation in this measure. For a unit state of finite energy set $\alpha(p)=\langle\psi,b(p)\psi\rangle$. In particle coordinates $(b(p)\psi)_n=\sqrt{n+1}\psi_{n+1}(p,\cdot)$. Then
$$
 \langle P\rangle=\int p\|b(p)\psi\|^2d\mu,\quad
 m(t)=2\operatorname{Re}\int e^{-ipt}\alpha(p)d\mu,
$$
in the sense of forms and real $L^2$ functions. Positive and negative frequencies are disjoint. Parseval gives
$$
 \int m^2 dt=4\gamma\int p|\alpha(p)|^2d\mu\ \le\ 4\gamma\langle P\rangle .
$$
The shortfall after division by $4\gamma$ is $\int p\|(b(p)-\alpha(p))\psi\|^2 d\mu$. Equality requires $b(p)\psi=\alpha(p)\psi$ almost everywhere. The particle recursion gives a nonzero vacuum coefficient and $\psi_n=\psi_0\alpha^{\otimes n}/\sqrt{n!}$, hence exactly a coherent state, including vacuum. There is no zero mode in this space. Mixed states obey the inequality by convexity.

Even restricting (1) to the stipulated domain gives the sharp bound. For any normalized band-limited one-particle vector $v$ obtained from a test, set $\psi=\sqrt{1-u}\,\Omega+\sqrt u\,v$, $0<u<1$. Then $\alpha=\sqrt{u(1-u)}\,v$ and the ratio of integrated mean power to $\langle P\rangle$ is $4\gamma(1-u)$. Take $u\downarrow0$. Conversely every $0<4\gamma\le a$ works. The zero field fulfills (1) trivially. Thus only additional calibration, e.g. a nonzero saturating coherent signal in the larger space, fixes $4\gamma=a$. Even then $a$ itself has to be supplied.

## 5. Attempts to break the result

* A spectral mask can satisfy the energy inequality even with equality for every coherent signal in its band. Its vacuum commutator has support away from zero unless the density on positive frequencies is the restriction of an odd polynomial. A nontrivial band gap contradicts that requirement for a nonzero field. See [42X](samefield-proof.md).
* Differentiating a free current preserves line locality. The integrated mean acquires a factor $p^2$ in the energy integral. Vacuum plus one-particle packets at arbitrarily large $p$ violate any fixed finite budget. Small rescalings of the undifferentiated current instead leave arbitrary slack.
* A mixture of two strength sectors with both $4\gamma_i\le a$ respects the budget by convexity. Its invariant subspace is degenerate, and its vacuum law need not be Gaussian [42Z §6](shortcomm-proof.md).
* Classical random waves obey the inequality when energy is mean squared amplitude integrated over time. The generator on random variables does not generally have one-sided spectrum. No classical-to-quantum inference follows from the budget in isolation.

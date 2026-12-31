# The coherent dimension required by a rectangle

[Guide](turnmemory.md) · [Comparison and prior work](turnmemory-protocol.md) · [Checks](turnmemory-check.md)

## Scope

Retain the [three equal histories of 48E](turnerase-proof.md) with one inaccessible oscillator. The alternatives apply $I,U=e^{-iaP},V=e^{ibQ}$ to that oscillator alone, with $UV=\omega VU$ and $\omega=e^{-iab}$. Everything kept can undergo a common instrument before correction. It outputs unlimited classical data and a coherent memory of dimension at most $d$. Conditioned on the data, the source controls one of three arbitrary **unitaries on that memory** including phases. Discard the memory and test the source in its original uniform superposition. No additional entangled link bypasses the message. Count all starts. This model keeps path populations unchanged and does not allow a replacement of the input.

**Claim.** The supremal return is one exactly when the order of $\omega$ is at most $d$. Thus for $ab/(2\pi)=p/q$ reduced the minimum coherent dimension is $q$. For irrational ratios no fixed finite $d$ suffices. This concerns arbitrarily close approximation with unbounded preparation, not perfect return at finite energy. For classical messages only $d=1$, agreeing with [48E](turnerase.md).

## 1 · Reduce to two approximate symmetries

As before, condition on the outcome of the common instrument on the blank. The lost mode and message have a joint state independent of the path before its shift. Factor out the identity path's final unitary. The other two are $R,S$ on the message. The return on a pure component $\psi$ is

$$
F=\|(I+U\otimes R+V\otimes S)\psi\|^2/9 .
$$

Mixed components and outcomes average linearly. The sum of squared distances between the three unit vectors in the numerator is $9(1-F)$. In particular each of the two product unitaries changes $\psi$ by at most $e=3\sqrt{1-F}$.

Conversely, the [48E joint quadrature readout](turnerase-proof.md) applies to every finite-energy target $\psi$ entangled between a local test oscillator and a $d$-level memory. Send the memory intact, along with both commuting readouts. The required displacement of the lost state is again only a calculation. Conjugating $U,V$ by this displacement multiplies $R,S$ by known phases. The resulting return is exactly the expectation above with the test oscillator blurred by the same Gaussian, leaving its correlations with the memory otherwise intact. This follows by including arbitrary memory matrix elements in the characteristic function calculation. At high squeezing one approaches the expression above. The reachable supremum thus equals the supremum over those two finite unitaries and one vector.

## 2 · Why a smaller message fails

A determinant argument for two exactly twisted finite matrices is insufficient. The approximate relations apply only on $\psi$. Here is a state-dependent bound using the [Welch inequality](turnmemory-protocol.md).

Let $\chi=\min_{1\le k\le d}|1-\omega^k|>0$, $K=(d+1)^2$. For $0\le r,s\le d$ form the $K$ unit vectors $w_{rs}=(U^rV^s\otimes I)\psi$. An off-diagonal inner product is, up to phase, the expectation of $U^hV^k$ for $|h|,|k|\le d$ with at least one nonzero exponent. Conjugation by one of $U\otimes R,V\otimes S$ rotates that expectation by a phase separated from unity by at least $\chi$. Its change is bounded by $2e$ because that unitary moves $\psi$ by at most $e$. Hence all off-diagonal magnitudes are bounded by $2e/\chi$.

The product $(U\otimes R)^r(V\otimes S)^s$ moves $\psi$ by at most $(r+s)e$ by telescoping. Thus $w_{rs}$ is within $2de$ of $(I\otimes (R^rS^s)^\dagger)\psi$. These latter unit vectors span dimension at most $d^2$, the dimension of the space of message matrices. Their maximum off-diagonal magnitude is at least

$$
W=\sqrt{\frac{K-d^2}{d^2(K-1)}} .
$$

Indeed the Gram matrix has trace $K$ and rank at most $d^2$, so the sum of squares of its entries is at least $K^2/d^2$. On the other hand the maximum is at most $2e/\chi+4de$. It follows even after averaging that

$$
1-F\ge \left(\frac{W\chi}{3(2+4d\chi)}\right)^2 .
$$

The bound is conservative. At half turn and $d=1$ the sharper miss probability is $1/3$ by 48E. Positivity of this weaker bound suffices for the dimension condition. It does not depend on oscillator energy, instrument complexity or number of outcomes.

## 3 · A finite wave and a coherent residue

For positive sides with $ab=2\pi p/q$, choose a compact normalized peak $\phi$ of half width $wa<a/2$. For integer $-J\le m\le J$ let

$$
c_m=(J+1)^{-1/2}\cos[\pi m/(2J+2)],\qquad
\psi(x)=\sum_m c_m\phi(x-ma)|m\bmod q\rangle .
$$

Choose $R|j\rangle=|j+1\bmod q\rangle$ and $S|j\rangle=e^{-2\pi i pj/q}|j\rangle$. Translating position by $a$ and advancing the residue together gives overlap $\sum_m c_{m-1}c_m=\cos[\pi/(2J+2)]$, with missing coefficients zero. The other combined shift acts only by $e^{ib(x-ma)}$ within each peak. Its deviation from identity is bounded in norm on this vector by $ab w$. Let $J$ grow, $w$ shrink and squeezing increase. Both errors vanish. One unused block extends this correction to $d>q$. Negative sides are handled by reflecting the shifts or reversing the residue phases. With a vanishing side only one shift remains.

This construction also preserves **every** superposition of these paths in the limit. The mean squared changes of the two branch vectors after alignment tend to zero, so the corresponding controlled isometry on the three orthogonal labels approaches one with a common environment. Equivalently the corrected multiplier on every matrix entry tends to one and there are only nine entries.

## 4 · A finite allowance and its limits

Take half transmission, $n=20$ excitations per original entangled mode, $a=\sqrt\pi$, $ab=\pi+\Delta$, $|\Delta|\le.01$, $J=8$, $w=.04$. Let $u=\cos[\pi/(2J+2)]$, $h=\cos[J(.01)+(\pi+.01)w]$. The three real cross terms before blurring are bounded below by $u,h,uh$ in order $01,02,12$ because all coefficients are nonnegative and the residual phase in every peak is at most the angle used in $h$. Multiply them respectively by $e^{-\nu a^2/2},e^{-\nu b_{\max}^2/2},e^{-\nu(a^2+b_{\max}^2)/2}$, where $\nu=(\sqrt{11}-\sqrt{10})^2$ and $b_{\max}=(\pi+.01)/a$. Adding three diagonal ones and twice the sum of these products, divided by nine, gives **at least .95234**.

For a normalized cosine peak vanishing at the two walls the test oscillator costs

$$
\tfrac12\left[a^2\sum m^2c_m^2+(wa)^2(1/3-2/\pi^2)+\pi^2/(4w^2a^2)-1\right]
$$

mean excitations, about 261.56 before counting the initial two-mode seed, readout, controlled corrections or resets. No action is supplied by the source labels in this construction.

At any fixed finite precision the return of a finite wave changes continuously under detuning. A large denominator or irrational ratio arbitrarily close to a small rational cannot be identified by a finite-resolution observation of near-success. For a fixed nonzero small detuning the phase winds over a long set of peaks. Taking the length to infinity at that fixed detuning destroys the extra coherence of the uncompensated residue choice, as the two cross terms involving $V$ average to zero by geometric summation against the slowly varying weights. This does not exclude changing the correction or using a different rational approximation at every target precision.

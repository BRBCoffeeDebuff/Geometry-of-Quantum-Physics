# 37K · The energy laws that survive a single splitter

[First picture](split.md) · [Literature and comparison](split-protocol.md) · [Numerical tests](split-check.md)

## Statement

Use one mode in the calibrated [optical representation](latent.md) and the [measurement assumptions](mixing.md), or ordinary quantum mechanics. One fixed normalized positive operator measure $E(dy)$ on the optical input space reports a nonnegative finite reading $Y$ in external energy units above blank. Vacuum reports zero with certainty. The apparatus can be duplicated. On product inputs its two copies act independently. One balanced, lossless splitter sends $|z\rangle|0\rangle$ to $|z/\sqrt2\rangle|z/\sqrt2\rangle$ with the phases adjusted in the stated reference. There is no classical route flag at the meter.

Pick **one** $s>0$ in reciprocal reading units. Test, on ordinary coherent inputs in any complex neighborhood of zero,

$$
\mathbb E_z e^{-sY}=\mathbb E_{\mathrm{split},z} e^{-s(Y_1+Y_2)}. \tag{1}
$$

This tests a distributional property. Mean energy balance does not imply it.

* If $E$ is sharp on this input space, (1) implies that its observable is $cN$ with $c\ge0$, where $N$ is the ordinary number operator. Thus a single nonzero mean calibration fixes the step. Neither full phase invariance nor a moment bound on a bright mixture is required.
* For general $E$, if (1) holds for all $s>0$, the exact possibilities are number measurement followed by adding an independent random amount per excitation, in law. The amount may be continuous, zero or random. Only the report probabilities are classified. No particular sequence of internal physical events follows.

## Short proof

[26M §1](../Fields/energy-proof.md#1-what-does-a-passive-splitter-conserve) already gives the scalar argument after imposing stationarity. The additional step here is to obtain the diagonal score operator from vacuum and split data.

Let $B_s=\int e^{-sy}E(dy)$, a positive contraction. It fixes vacuum because $\langle0|(I-B_s)|0\rangle=0$. In particular all its vacuum cross terms vanish. Put $a_s=\langle1|B_s|1\rangle\in(0,1]$ and $f(z)=\langle z|B_s|z\rangle$. The coherent expansion gives

$$
f(z)=1-(1-a_s)|z|^2+O(|z|^3).
$$

The term of degree two has no preferred direction. Terms joining vacuum to excitation two are exactly zero. Independence turns (1) into $f(z)=f(z/\sqrt2)^2$. Iterate to obtain

$$
f(z)=\lim_{k\to\infty}\left(1-\frac{(1-a_s)|z|^2}{2^k}
+O(2^{-3k/2}|z|^3)\right)^{2^k}
=e^{-(1-a_s)|z|^2}.
$$

The iteration is mathematical. It requires no apparatus with infinitely many copies. Multiply by $e^{|z|^2}$ and compare the coefficients of $\bar z^m z^n$. Both power series converge absolutely on compact sets since $B_s$ is bounded. Equivalently use angular Fourier series and then radial powers. It follows that

$$
B_s=\sum_{n\ge0}a_s^n |n\rangle\langle n|. \tag{2}
$$

The reverse substitution proves sufficiency. This is the balanced Gaussian fixed point argument in the [screen](split-protocol.md) applied to an effect. It does not require the effect to have finite trace. In operator notation, the splitting isometry $V$ gives $B_s=V^\dagger(B_s\otimes B_s)V$.

For a sharp spectral measurement of positive $H$, $B_s=e^{-sH}$. Spectral inversion of this bounded injective function gives $H=-(\log a_s)N/s$ with its full spectral domain for $a_s<1$ and zero on the entire space for $a_s=1$. A zero in the continuous spectrum of the exponential poses no ambiguity. It has zero spectral projection there. This avoids the unbounded form-domain problem of [37J](forms-proof.md).

For arbitrary $E$, $a_s$ is the Laplace transform of the actual one-excitation law $\nu$. If every $s$ passes, (2) and uniqueness of Laplace transforms give

$$
E(A)=\sum_{n\ge0}\nu^{*n}(A)|n\rangle\langle n|,\qquad \nu^{*0}=\delta_0 .
$$

For off-diagonal entries use polarization of finite scalar measures. Equivalently push the measures forward by $y\mapsto e^{-y}$ and use polynomial density on $[0,1]$ with normalization and the integer rates. On a coherent input, the result is the familiar compound Poisson distribution with parameter $|z|^2$ and marks $\nu$. Conversely every such law passes, including when $\nu$ has infinite variance. A single rate only fixes the corresponding transform of each row. Inverting it as an operator logarithm in the unsharp case is unjustified.

## Where the assumptions matter

* **Optical states and effects.** A classical rule can take a Poisson number of marks with mean count $|z|^2$ and choose a different unit-mean mark distribution according to $\arg z$. It passes the same-phase split and has the correct mean. Its leading score can depend on angle, which contradicts the vacuum property of a single optical effect. A noiseless classical intensity meter passes too. Its score law for all rates would require $a_s=1-s$ for unit gain, impossible for $s>1$.
* **Hidden modes.** Map $|n\rangle$ isometrically to $|n\rangle$ together with $n$ independent internal coins. Read an energy equal to twice the number of heads by a sharp measurement on this larger space. The induced input measure is unsharp. The mean is $n$ and the split passes. Copying the very same random gain to both split arms can even pass when the two local responses would fail as independent copies.
* **More than one meter.** In the same units, if direct meter A is compared to a split with A and B and each obeys its own test, (2) implies $1-a_A=[(1-a_A)+(1-a_B)]/2$. Thus $a_A=a_B$ at that rate. For sharp meters this equates their steps wherever such comparisons connect them. For general meters comparison at all rates equates their mark laws. Separate matched tests alone impose no cross-device equality.
* **Different frequencies.** Passive splitting at one frequency does not compare it with another. Applying the construction independently at frequencies $\omega$ and $2\omega$ allows steps $c$ and $3c$, inconsistent with a common action. A physical conversion rule or separately supplied scale relation is needed.
* **Finite data.** One rate means one number averaged at each of a continuum of probe settings. Even exact agreement for a single chosen input is insufficient. For example choose a unitary on the complement of the span of blank, that coherent input and its attenuated version. Conjugating the number operator by a noncommuting such unitary changes the observable while passing those probes at every rate. This works for any finite collection after including all attenuated partners.

The argument explains a conditional energy ladder through a consistency of wave splitting. It assumes an optical measurement representation. It supplies no universal conversion to joules, absorption dynamics, stable record or selection of one outcome.

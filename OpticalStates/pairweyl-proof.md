# 42R · No positive commutator scale for a fixed nonzero jump

[Guide](pairweyl.md) · [Prior inequalities](pairweyl-protocol.md) · [Checks](pairweyl-check.md)

## 1. Precise comparison

Let $\sigma(h,g)=\int h g'$ for real tests on the time line, with minimum norm $A$ from [33G](../ActionScale/boundary-proof.md). For every jump size $a>0$ the [paired process of 42P](chords-proof.md) predicts
$$
 \chi_a(h)=\mathbb E e^{iY_a(h)}
 =\exp[-A(e^{iah}-1)/(2a^2)],\qquad \mathbb E Y_a(h)^2=A(h).
$$
Extend $A$ to complex functions by adding the costs of the real and imaginary parts. Tests and amplitudes are in fixed reciprocal units making the phase dimensionless. Suppose all these characteristic values are expectations of $W(h)=e^{ij(h)}$ in a single state, for linear current readings with Weyl relations
$$
 W(h)W(g)=e^{-i\kappa\sigma(h,g)}W(h+g).
$$
Thus the commutator in regular representations is $2i\kappa\sigma(h,g)I$. The reference vacuum in 42M has $\kappa=1$. The assertion here fails for **every** $\kappa>0$, even allowing arbitrary excited states, ancillas and mixing. Negative scales are equivalent by reversal.

At the reference scale there is a short check. A unit-cost mode and its Hilbert transform have vacuum variances one each. Their mean number is $(\langle Q^2+P^2\rangle-2)/4=0$. Positivity then forces vacuum in this mode, in conflict with the nonzero fourth cumulant. Below we use only bounded scores, with compact tests and no need to assume that the commutator scale is fixed by the variance.

## 2. Two unitary observables

For $U=W(h)$, $V=W(g)$ put $C=(U+U^\dagger)/2$, $D=(V+V^\dagger)/2$. These Hermitian contractions are the two cosine scores. Writing $\phi=\kappa\sigma(h,g)$, all four anticommutators of $U^{\pm1}$ and $V^{\pm1}$ have norm $2|\cos\phi|$, by the Weyl relations. Consequently $\|\{C,D\}\|\le2|\cos\phi|$. For real $u^2+v^2=1$,
$$
 \langle u C+v D\rangle^2\le\langle(uC+vD)^2\rangle
 \le1+|\cos\phi|.
$$
Maximization gives $\langle C\rangle^2+\langle D\rangle^2\le1+|\cos\phi|$. At $\phi=\pm\pi/2$ this is the familiar [anticommuting case](pairweyl-protocol.md). In particular the equal random menu has mean at most $\sqrt{(1+|\cos\phi|)/2}$. The two settings need never be measured on the same copy. They must access the same state, with no dependence of preparation on the menu choice.

## 3. Two opposite turns on a finite line segment

Take $R>1$, centers $-2R,2R$ and a ramp $r(t)$ zero below $-1$, one above 1 and linear between. Put
$$
 h(t)=\frac{2\pi}a [r(t+2R)-r(t-2R)] .
$$
The compact phase $e^{iah}-1$ is zero outside the two ramps, including on the long plateau. Each ramp alone costs
$$
 E_*=\frac2\pi\int_0^1(1-\cos 2\pi t)(t^{-2}+t^{-1})\,dt
 = 7.22446465\ldots
$$
after rescaling one ramp to $[0,1]$. In the ordered-pair energy formula the interior gives $(1-t)/t^2$ and the two exterior rays together give $2/t$ inside this integrand. The triangle inequality for $\sqrt A$ gives $A(e^{iah}-1)\le4 E_*$. Hence $\chi_a(h)\ge m=\exp(-2E_*/a^2)>0$ independently of $R$.

Use the logarithmic cap of [40T §2](lightline-proof.md#2-the-geometric-step-needed-to-recover-intervals), $b_R(t)=1$ for $|t|\le1$, zero for $|t|\ge R$, and $\log(R/|t|)/\log R$ in between. Take
$$
 g(t)=\frac a{8\kappa}\,[b_R(t+2R)-b_R(t-2R)].
$$
Since $g$ is constant of opposite signs across the ramps,
$$
 \sigma(h,g)=-\int h'g=-\frac{\pi}{2\kappa}.
$$
Extending each cap radially in the upper half-plane costs $\pi/\log R$. The two half disks are disjoint. The minimizing extension therefore gives
$$
 A(g)\le\frac{2\pi}{\log R}\left(\frac a{8\kappa}\right)^2 .
$$
Now $\chi_a(g)\ge1-A(g)/2$ by the ordinary cosine bound. Choose
$$
 \log R>2\pi\left(\frac a{8\kappa}\right)^2 e^{4E_*/a^2}.
$$
Then $A(g)<m^2\le1$, so $\chi_a(h)^2+\chi_a(g)^2\ge m^2+1-A(g)>1$. This contradicts section 2. Both profiles are continuous and piecewise smooth. If tests are required to be smooth, approximate in $H^1$ with compact support. $A$, $\sigma$ and the predicted characteristic values are continuous there, the latter by the variance bound on the difference. The inequality including the phase error remains strictly violated.

At $\kappa=0$ the random field itself gives a commuting representation. At $a=0$ the limiting characteristic function is Gaussian with compatible vacuum at unit scale. The support bound diverges in both limits. It is sufficient and far from an optimal resource estimate. Inputs with some other additional noise are a different hypothesis.

## 4. A shorter illustration for larger jumps

On one circle take $h=b\cos\theta$, $g=b\sin\theta$ with $b=1/\sqrt2$. Each costs $\pi b^2$ and $\sigma=\pi b^2=\pi/2$. Such profiles describe one Fourier mode, or the compactification $\theta=2\arctan t$ of a time line. In the latter case add the harmless constant $b$ to the cosine. The characteristic value in either setting is
$$
 q(a,b)=\exp\left[-\frac{2\pi}{a^2}\sum_{n\ge1} n J_n(ab)^2\right].
$$
Use $e^{iab\cos\theta}=\sum_n i^n J_n(ab)e^{in\theta}$ and the disk form $A=2\pi\sum|n||f_n|^2$. By Parseval the squared Bessel coefficients are probabilities on all integer $n$ with second moment $(ab)^2/2$. Thus $q\ge e^{-\pi b/(\sqrt2 a)}$. Already this shows a violation at unit scale for $a>\pi/\log 2$. The Gaussian limit gives $e^{-\pi b^2/2}$. For the specified attenuated classical forecast the output cosine mean is $q(a,b\sqrt\eta)e^{-(1-\eta)\pi b^2/2}$ with an independent calibrated vacuum-noise input. For ordinary quantum attenuation the outgoing mode obeys the same Weyl relations as the incoming mode, via the canonical spare port. No deconvolution is necessary.

## 5. Finite time on the open line

The complex shorthand for the two real profiles after constant adjustment is $w=2b/(1-it)$. Taper both by the same real $\lambda_R$, equal to one for $|t|\le R$, linear to zero by $2R$ and zero beyond. Since $|w|\le2b/|t|$ and $|w'|\le2b/t^2$, the error $d=(1-\lambda_R)w$ obeys
$$
 A(d)\le\|d\|_2\|d'\|_2\le 8b^2(1+1/\sqrt3)/R^2 .
$$
Use Cauchy–Schwarz on the Fourier integral, and bound the derivative by the sum of the tail derivative norm and $1/R$ times the tail norm. Each alternative mean changes by at most $\sqrt{A(d)}$ via the Lipschitz cosine and the signal variance including the independent noise. For the pair of profiles the symplectic area is $\frac12\int\operatorname{Im}(\bar w w')$. The tapered area has an extra $\lambda_R^2$ under the integral. Its loss is at most $4b^2/(3R^3)$ since the integrand before tapering is $2b^2/(1+t^2)^2$. This gives a controlled finite-line interpretation. Frequency-band limitations and errors in the real wave coupling still require calibration.

# 41W · Exact recovery and failure of uniform recovery

[Explanation](polescan.md) · [Literature checkpoint](polescan-protocol.md) · [Tests](polescan-check.md)

## What the resonator measures

Take $\mathcal H=L^2(0,\infty)$ with the [41U Fourier convention](twogates-proof.md). The time signal is $F(s)$, unit norm for one excitation. A finite trace positive operator $\rho$ gives a mixture, normalized to trace one here. Set the deadline at zero by a common translation. In dimensionless units a lossless single-port resonator with amplitude decay $b>0$ and pitch $a>0$ obeys

$$
 A'=-(b+ia)A+\sqrt{2b}F,\qquad F_{\rm out}=F-\sqrt{2b}A.
$$

It starts empty in the remote past. The balance $(|A|^2)'=|F|^2-|F_{\rm out}|^2$ follows on expansion. The transfer multiplier at frequency $x$ is $(x-a-ib)/(x-a+ib)$, of unit modulus and causal with this Fourier sign. The stored fraction at zero equals the difference of the two cumulative fluxes, as in [41U](twogates-proof.md). Write $z=a+ib$ and $k_z(x)=1/(x-z)$. For a pure pulse $f$,

$$
 A(0)=\sqrt{2b}\int_{-\infty}^0 e^{(b+ia)s}F(s)\,ds
 =i\sqrt{b/\pi}\int_0^\infty\frac{f(x)}{x-\bar z}\,dx,\qquad
 Q_\rho(a,b)=\frac b\pi\langle k_z,\rho k_z\rangle.
$$

The first equality is time integration and the second uses the Fourier isometry, initially on smooth test functions and then by continuity. The last expression is the squared modulus extended linearly to mixtures. It is a valid two-outcome effect since its maximum is

$$
 \frac b\pi\int_0^\infty\frac{dx}{(x-a)^2+b^2}
 =\frac12+\pi^{-1}\arctan(a/b)<1.
$$

The ideal time-domain memory is a linear envelope model. Restricting its input to positive frequency compresses its effect. This does not assert an exact microscopic Markov cavity Hamiltonian with strictly positive bath frequencies. Pulse norm means excitation probability in the one-particle model or normalized squared signal in a classical emulator. A broadband electromagnetic energy meter can weight frequencies differently.

## Why any open patch suffices in exact arithmetic

**Totality.** For $g\in\mathcal H$ let $L_g(w)=\int_0^\infty g(x)/(x-w)\,dx$. This is analytic on the connected slit plane $\Omega=\mathbb C\setminus[0,\infty)$ by local $L^2$ bounds for the kernel and its derivatives. If it vanishes on any open patch, it vanishes on $\Omega$. Its jump between $t+i\epsilon$ and $t-i\epsilon$, divided by $2\pi i$, is the Poisson convolution of $g$ extended by zero. That converges in $L^2$ to $g$ by the approximate identity theorem. Thus the $k_z$ from any open patch have dense span. The spectral lower bound is essential to this argument.

**Recovering off-diagonal entries.** Suppose two states have the same scan on that patch and write $D$ for their difference. In a small disc around $z_0$ expand $k_{z_0+h}$ in norm as $\sum_{j\ge0}h^j(x-z_0)^{-j-1}$. The real-analytic function $\langle k_{z_0+h},Dk_{z_0+h}\rangle$ vanishes. Applying derivatives in $h,\bar h$ shows that all matrix elements between the expansion coefficients vanish. These coefficients span all the kernels in that disc after closure. Totality and boundedness imply $D=0$. This is the [standard analytic diagonal argument](polescan-protocol.md) applied to the projected receiver. It requires no mode count and gives no finite precision guarantee.

## Three ways to break an overstatement

1. With both signs of frequency allowed, two orthogonal time waves supported entirely after zero give identically zero storage for every setting. An arbitrary hidden channel also escapes a one-channel receiver.
2. Any finite list of settings has a joint orthogonal complement of infinite dimension. Pick two orthogonal unit vectors there. Their stored fractions all vanish. Finite grids become informative only with additional restrictions.
3. Even on positive frequencies let $f_L(x)=e^{iLx}f(x)$ delay a unit pulse by $L$. By Cauchy–Schwarz and unit norm of the backward exponential,

$$
 0\le Q_{f_L}(a,b)\le \int_{-\infty}^{-L}|F(s)|^2ds\longrightarrow 0
$$

uniformly in both knobs. Delay any orthogonal pair together. Their trace distance remains one and the sup norm of their scan difference tends to zero. Hence there is no uniform inverse modulus of continuity on all states. This is a worst-case obstruction to a fixed finite accuracy guarantee. It leaves room for a useful test on a specified input family.

Even a complete density matrix specifies only operational probabilities in this setting. There is no recovery of which preparation decomposition occurred on a particular trial, nor any explanation yet of why a detector leaves one mark.

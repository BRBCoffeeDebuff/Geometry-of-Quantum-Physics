# 38L · Sharp bounds with a fixed quadrature law

[Reader](payment.md) · [Sources](payment-protocol.md) · [Direct counting calculation](payment-check.md)

## 1. Preserve the observable and vary the instrument

Use the normalized component $X=a+a^\dagger$ of a single complex field mode with $[a,a^\dagger]=1$. All occupations refer to this same output mode unless stated. On a line complete the mode to an orthogonal family, with all other inputs initially in vacuum. Keep all reports. The target coherent blank probability for every input label $q$ is $2^{-1/2}\exp[-(u,q)^2]$, with $u$ the real unit label of $X$. By [38D](filters-proof.md) this fixes the blank effect $b(X)$, where
$$
b(x)=e^{-x^2/2},\qquad s(x)=1-b(x).
$$
Coherent input means, the spectral value $x$, and an actual probe report are different objects. The coherent probability results from integrating $b$ over quantum fluctuations.

Require that forgetting the bit preserve all spectral probabilities of $X$ for every input. Thus for each spectral projection $E$ the normal channel with Kraus operators $K_{y,j}$ obeys
$$
\sum_{y,j} K_{y,j}^\dagger E K_{y,j}=E,\qquad y\in\{B,S\}.
$$
Apply this equation to any vector in the kernel of $E$. Each squared norm $\|E K_{y,j}\psi\|^2$ must vanish. Apply the same argument to $1-E$ to obtain commutation of every Kraus operator with every $E$. This is the [fixed projection argument](payment-protocol.md). It also works for maps into a larger output with the corresponding projection there.

In the multiplicity-one spectral representation the operators are multiplication by functions. With other modes retained, apply them to an input with the other modes in vacuum. Collect their values and the Kraus index in vectors $v_y(x)$ in an auxiliary Hilbert space including any unobserved outputs. This multiplication representation also follows by acting first on the nonvanishing vacuum vector and then on all bounded simple multiples, a dense set. The effects fix $\|v_B(x)\|^2=b(x)$ and $\|v_S(x)\|^2=s(x)$ almost everywhere. Conversely any such scalar pair gives a valid single-mode nondemolition instrument. Extra output components can be implemented by a corresponding isometry. No assertion of finite-time local realization follows.

Write $\varphi(x)=e^{-x^2/2}/\sqrt{2\pi}$, $\psi_0=\sqrt\varphi$, $\psi_1=x\psi_0$ and $d\gamma=\varphi dx$. The unnormalized conditional outgoing wave on vacuum, including the auxiliary label, is $\psi_0(x)v_y(x)$. The blank and signal masses are $B=1/\sqrt2$ and $S=1-B$.

## 2. The most one excitation can explain

The joint probability of signal and exactly one in the matched mode satisfies
$$
P(S,1)=\left\|\int x\,v_S(x)\,d\gamma\right\|^2
\le\left(\int |x|\sqrt{s(x)}\,d\gamma\right)^2
=\frac{8}{9\pi}. \tag{1}
$$
Indeed put $t=e^{-x^2/2}$ on $x>0$. The unsquared integral is $\sqrt{2/\pi}\int_0^1\sqrt{1-t}\,dt$. This is the [classical overlap bound on quantum fidelity](payment-protocol.md), attained by $v_S=\operatorname{sgn}(x)\sqrt{s(x)}$ and $v_B=\sqrt{b(x)}$. The conditional maximum is $8/(9\pi S)=.966024827\ldots$. With the positive square root for both outcomes the signal state is even, so the one-excitation fraction vanishes. Both instruments have exactly the same effects on **all** inputs.

A related blank constraint is $P(B,0)\le(\int\sqrt b\,d\gamma)^2=2/3<B$. Vacuum is impossible as the sole blank output. These bounds apply to the measured mode even if other modes change. If the **entire line** instead had exactly one excitation whenever the signal occurred, the reduced quadrature density on that event would be $\varphi(x)[c+(1-c)x^2]$, $0\le c\le1$, after tracing over orthogonal modes. The two sectors have orthogonal states outside the measured mode, so no cross term survives. This cannot equal $\varphi(x)s(x)/S$. Thus moving the other fraction to different modes cannot give total number one with certainty. The numerical .96602 bound in (1) refers only to the matched mode.

## 3. Least mean occupation

The annihilation operator is $\partial_x+x/2$ in these units. Its action on $\psi_0 v_y$ is $\psi_0 v_y'$. Therefore
$$
\mathbb E[N\,1_y]=\int\|v_y'\|^2d\gamma\ \ge\
\int |(\sqrt{p_y})'|^2 d\gamma,\qquad p_B=b,\quad p_S=s . \tag{2}
$$
Use the closed number form, with weak derivatives. Finite occupation gives local $H^1$ regularity of the components after dividing by the smooth nonvanishing vacuum. The norm derivative inequality follows from the reverse triangle inequality or Cauchy–Schwarz. Infinite occupation cannot improve the minimum. This specializes the [density-gradient bound](payment-protocol.md). For a single line mode populated with all orthogonal modes in vacuum, energy is $\hbar\bar\omega$ times the mean number. With other modes populated, (2) still bounds the matched occupation and hence total occupation from below. It does not imply the same energy bound in a continuum with arbitrarily low frequencies and possible mode coherences.

The blank contribution is $\int x^2 b\,d\gamma/4=1/(8\sqrt2)$. Adding the signal contribution gives
$$
\boxed{\mathbb E N\ \ge\
\int\frac{x^2}{4(e^{x^2/2}-1)}\,d\gamma
=\frac14\sum_{k=1}^\infty(1+k)^{-3/2}
=\frac{\zeta(3/2)-1}{4}=.403093837\ldots.} \tag{3}
$$
The integrand tends to $1/2$ at zero. The series follows by monotone convergence of the positive geometric expansion. In particular the minimum conditional means are $1/8$ on blanks and about $1.07447$ on signals. They are simultaneously attainable. The corresponding bound at gain $g>0$ with $b=e^{-g^2x^2/2}$ is $(g^4/4)\sum_{k\ge1}(1+kg^2)^{-3/2}$. At zero gain the identity operation and certain blank have zero cost. An absent signal has no conditional law.

**Geometry and nonuniqueness.** For scalar real positive roots put $\cos\theta=\sqrt b$, $\sin\theta=\sqrt s$. Equation (3) is $\int|\theta'|^2d\gamma$, one quarter of the averaged Fisher information of this Bernoulli law in $x$. For vector amplitudes equality in (2) requires constant unit direction on each connected interval of positive norm. Indeed resolving a vector into its length times a unit vector splits its squared derivative into squared length derivative and length squared times squared directional derivative. The blank amplitude never vanishes at finite $x$. The signal has a single zero. Either half-axis can have an independent constant phase, since $\sqrt s\sim |x|/\sqrt2$ and the glued function still has a square-integrable first derivative. For a relative phase $\chi$ the one-excitation probability is the bound in (1) multiplied by $\sin^2(\chi/2)$. The odd fraction on signals is exactly $\sin^2(\chi/2)$ by reflection. For a continuously differentiable minimizer the left and right derivatives at zero must agree, selecting opposite directions there. This is an additional regularity condition. Finite mean occupation alone permits a cusp.

**Remove preservation.** The measure-and-prepare instrument
$$
\rho\longmapsto\operatorname{tr}[p_y(X)\rho]\,|n_y\rangle\langle n_y|,
\quad n_B=0,\quad n_S=1
$$
has the same rates and certain one on signals. It changes even the vacuum quadrature distribution when outcomes are ignored. A vacuum replacement on both outcomes would cost zero outgoing occupation. Neither rule accounts for reset, state preparation or apparatus energy. The information in the calibration and the information in a payment rule are logically separate.

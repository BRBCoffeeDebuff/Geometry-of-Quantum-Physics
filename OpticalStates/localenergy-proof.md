# 42I · Connected interval entropy and the minimum of a harmonic filling

[Reader's guide](localenergy.md) · [Prior results](localenergy-protocol.md) · [Numerical and instrumental checks](localenergy-check.md)

## Two different quadratic forms

Use a free chiral $U(1)$ current in its vacuum representation and a real coherent displacement labeled by a real primitive $f\in H^1(\mathbb R)$, $v=f'$. Fix the current normalization of [Garbarz and Palau, Eqs. (28)–(30) and (43)](https://arxiv.org/pdf/2209.00035#page=9). With $\widehat f(\omega)=\int e^{-i\omega t} f(t)\,dt$, the one-particle squared norm and vacuum relative entropy on each bounded connected interval are

$$
 A(f)=\int |\omega|\,|\widehat f(\omega)|^2\,\frac{d\omega}{2\pi},
 \qquad S_{a,b}(f)=2\pi\int_a^b \frac{(t-a)(b-t)}{b-a}\,v(t)^2\,dt .
$$

The latter is the comparison of the restricted vacuum with the restricted coherent state in the order used in Eq. (43). In this family it depends quadratically on the difference of labels. It is neither the entanglement entropy nor the state on the interval. $A$ equals the [minimum squared-gradient cost of a half-plane filling](../ActionScale/boundary-proof.md#a-minimum-and-its-conjugate). These are dimensionless in field-theory units. In the power convention $\int v^2 dt$ is energy, $A$ is action, and the entropy expression then requires division by the calibrated action unit. That scale is assumed throughout.

Smooth compact approximations in $H^1$ converge in the one-particle norm by $A(f)\le\|f\|_2\|v\|_2$. They are Cauchy in each entropy form because the weight is bounded by $(b-a)/4$. [Bostelmann et al., Lemma 2.12(i) and Theorem 2.13](https://arxiv.org/pdf/2012.14401#page=7) give the closed positive form and its identification with coherent relative entropy. Thus the identities extend from test functions to these $H^1$ labels. Only one finite interval at a time is needed in this argument.

## What all connected intervals fix

For $a=x,b=x+\ell$, divide by $\ell^2$ and let $\ell\downarrow0$. The result is $\pi v(x)^2/3$ at every Lebesgue point of $v^2$, since $\int_0^1 u(1-u)\,du=1/6$. Hence the entire family is equivalent to $v^2$ almost everywhere. If the data give energy $E$ supported in a length $L$, then $f$ is zero outside the supporting interval by square integrability. Poincaré and Cauchy–Schwarz yield

$$
 A(f)\le \|f\|_2\|v\|_2\le LE/\pi .
$$

A positive lower bound need not hold even for one fixed nonzero data set. Take $L=E=1$. On the $2m$ equal bins of $[0,1]$ let $v_m=(-1)^j$ in bin $j$ starting at zero, and zero outside. Each primitive $f_m$ starts and ends at zero. Every $S_{a,b}$ is independent of $m$. Yet

$$
 \|f_m\|_2^2=1/(12m^2),\qquad
 0<A(f_m)\le1/(\sqrt{12}\,m),\qquad A(f_1)=\log(2)/\pi .
$$

For the last equality integrate the logarithmic kernel in the [checks](localenergy-check.md). These are finite positive actions tending to zero. No positive multiplicative approximation to $A$ from this one data set works uniformly. Smoothness alone still allows arbitrarily large ratios between two waves with matching data. At any fixed $m$ replace their common unit magnitude on each fine bin by a smooth symmetric nonnegative bump tending in $L^2$ to one and flat at the ends. Use identical scaled copies in all bins. Both signed integrals still vanish. Their primitives converge in $H^1$, so their actions approach the respective values. The common squared profile now depends on $m$ and the smoothing.

## Exact analytic recovery and its instability

Assume an upper angular frequency cutoff $B>0$ for $v$. Its extension is entire by Fourier inversion on a finite band. If two real profiles give identical data, continuity yields $v^2=w^2$ everywhere. The entire product $(v-w)(v+w)$ vanishes identically, hence one factor vanishes identically. A common sign does not affect action.

**Stability fails even for the supremum over all connected intervals.** Choose two smooth compact examples above of energy one with a nonzero action gap. Multiply their transforms by the same real even smooth cutoff, one near zero and zero for $|\omega|\ge R$, obtained by scaling a fixed function. Restore each energy to one by its own normalization factor. Denote a result by $v_R$. This preserves realness and zero integral. The normalized primitives converge in $H^1$. Since the starting transforms are Schwartz and the cutoff differs from one only outside a growing central band, $\|t(v_R-v)\|_2=O(R^{-p})$ for every positive $p$, by differentiating in frequency.

Extend each parabolic weight by zero. It is 1-Lipschitz independent of the interval. Subtract its value at zero using equal total energies to obtain

$$
 \sup_{a<b}|S_{a,b}(f_R)-S_{a,b}(f)|
 \le 2\pi\int |t|\,|v_R^2-v^2|\,dt
 \le4\pi\|t(v_R-v)\|_2 .
$$

Thus the two approximants' **absolute** interval discrepancy decays faster than any power. This estimate also works around any common time origin. To fix the same upper band edge $B$ use $c=R/B$ and replace $v_R(t)$ by $c^{-1/2}v_R(t/c)$. Energy stays one. Action and each interval entropy, at the correspondingly rescaled endpoints, multiply by $c$. Hence at one fixed energy and upper cutoff the uniform data discrepancy still tends to zero while the action gap grows without bound. The duration grows and the spectrum approaches zero. This construction respects neither a fixed lower frequency nor a fixed duration cap.

Alternatively use $c^{-1}v_R(t/c)$, keeping both actions and the supremum discrepancy unchanged. Energy then falls as $1/c$. This is the dilation used in the [numerical illustration](localenergy-cut.csv), which starts from square waves and needs only convergence of the weighted error. These failures are about uniform inference. They do not contradict exact uniqueness at each finite bandwidth.

## Interpretation

For compact support and zero mean the nonlocal frequency weighting in $A$ keeps track of signs at separated times. The single-interval vacuum score is local in $v^2$. The difference comes from restricting what is reported about each region. The calculation presupposes a quantized field, coherent states, a vacuum and the chosen action normalization. It supplies neither a gravitational dual nor an explanation for the action unit.

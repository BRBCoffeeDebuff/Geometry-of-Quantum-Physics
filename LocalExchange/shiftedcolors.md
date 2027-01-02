# 83Y · A hidden background can match every accepted energy

[Index](README.md) · [Prior work and test design](shiftedcolors-protocol.md) · [Program](shiftedcolors.py) · [Data](shiftedcolors-data.csv) · [Trials](shiftedcolors-trials.csv) · [Alternative sources](shiftedcolors-checks.csv) · [Zero tracking](shiftedcolors-residues.csv) · [Replay](README.md#replay)

**A different energy price at each color can fool every comparison of accepted energies.** Start with two independent colors drawn from a wave. Reduce each one's energy by 0.2 in the chosen meter units. Add a background carrying exactly 0.4 in every pulse. It may be spread over many colors. The energy of the whole pulse is unchanged. Filtering can change the chance that the background gets through, but on every accepted pulse it contributes exactly the missing 0.4.

There is a way to see the trick. Count all the launches. With a half-transmitting gray filter the ordinary two-packet model succeeds a quarter of the time. One version of the imitation succeeds about **19.82%** of the time. A calibrated absolute rate matters even when the energy histograms and average spectrum are perfect.

![Accepted energies coincide for every delay. The rate relative to an ordinary two-packet source drops with attenuation in both imitations.](shiftedcolors.png)

Under the assumptions below, this example describes the entire ambiguity. The background can be random in color, but its energy has to be constant. The energy per unit of the filter exponent must lie on a straight line against frequency. Only a downward shift is possible. One gray setting can test that shift once a number has been inferred from the fluctuations in energy.

## What is tested and what is unknown

Take $K=\operatorname{supp}\mu$, a compact set of dimensionless frequencies $x=\omega/\omega_*$ with endpoints $0<l<u$. The wave's normalized action spectrum is $\mu$. Use an independently calibrated **energy** unit $E_*$ at all colors. We now allow an unknown strictly positive continuous function $h$ on $K$.

On each launch let $V$ be a finite nonnegative measure on $K$, common in law to all settings. $V$ measures responsiveness to rejection. The spectral energy in meter units is $hV$, the total energy is $H=V(h)$ with finite mean, and the physical spectral action is $(E_*/\omega_*)(h/x)V$. No mass or frequency dependence is given for $V$. As in [83X](oneenergymean.md), success leaves the whole energy available and has conditional probability $\exp V(\log p)$ given $V$. Equivalently a monochromatic energy $e$ at $x$ contributes $p(x)^{e/h(x)}$. That response is still a strong assumption.

Use all the same finite real delay cascades and variable uniform attenuation as in 83X. The observed condition for one $A>0$ is
$$
 \frac{\mathbb E[H\exp V(\log p)]}{\mathbb E[\exp V(\log p)]}
 = A\,\frac{\mu(xp)}{\mu(p)}. \tag{1}
$$
Set $A=\mathbb E H/\mu(x)$, calibrating the energy meter and the wave independently of the conditional test. $A$ is dimensionless. We do not supply a quantum of action.

## Classification

Equation (1) is equivalent to the following representation in law. For some positive integer $k$, with $c=A/k$ and $0\le d<cl$,
$$
 h(x)=cx-d,\qquad V=\sum_{j=1}^k\delta_{X_j}+R,
 \qquad R\ge0,\quad R(h)=kd\ \text{almost surely}. \tag{2}
$$
Here the $X_j$ are independent with law $\mu$ and $R$ is an independent random measure. The implications are directly checkable.

* $H=c\sum X_j$. Under successful filtering the same description holds with each color drawn from $p\mu/\mu(p)$. This proves sufficiency, including matching the **full** conditional energy law for any allowed background.
* The variance gives the integer without knowing $h$,
$$
 k=A^2\operatorname{Var}_\mu(x)/\operatorname{Var}(H).
$$
* For any one uniform power $0<q<1$, the success rate is
$$
 P_q=q^k\mathbb E q^{R(1)}\le q^k.
$$
Equality forces $R=0$ and $d=0$, by positivity. In that case the energy per contribution is proportional to frequency and the action per contribution is $cE_*/\omega_*$. This identifies a common scale **within the measured band and response model**. Its numerical value is inferred from data.

## Proof of necessity

**Bound the unknown measure.** As in the first step of [83X](oneenergymean.md), uniform attenuation alone gives $\mathbb E[H\mid V(1)]=\mathbb E H$ by polynomial uniqueness in $e^{-V(1)}$. Therefore $V(1)\le\mathbb E H/\min h$ almost surely. In particular $H$ is bounded. For each actual cascade $p$, the same argument gives
$$
 \mathbb E[(H-m_p)\exp V(\log p)\mid V(1)]=0,\qquad m_p=A\mu(xp)/\mu(p).
$$
Multiplication by any bounded function of the total thus preserves the equality. We may add an arbitrary real constant to $\log p$ in this mathematical identity, even though the total has not yet been fixed. The [weak signed copies construction](carrysizes.md) and cosine approximation now extend (1) to $p=e^g$ for all continuous real $g$ on $K$. For a compact subset with gaps one may extend $g$ linearly across gaps first. The bounded total justifies the uniform limits.

**Read the slope from two colors.** Set $L(g)=\mathbb E\exp V(g)$, $Z(g)=\mu(e^g)$ and $\mu_g=e^g\mu/Z(g)$. Under weighting of launches by $\exp V(g)/L(g)$ the energy generating function $F(z)=L(g+zh)/L(g)$ is entire. The mean comparison gives
$$
 F'(z)\int e^{zh}\,d\mu_g
 = A F(z)\int x e^{zh}\,d\mu_g. \tag{3}
$$
This holds first on the real axis, then everywhere by analytic continuation.

We may replace $\mu_g$ in (3) by any finite mixture $\rho$ of points of $K$, with some entire $F$ satisfying $F(0)=1$. Indeed continuous nonnegative bumps in shrinking neighborhoods, normalized separately and mixed with a vanishing positive uniform density relative to $\mu$, approximate that mixture. Each bump has positive integral by support. The corresponding tilted energy laws lie in one compact interval. Take a weakly convergent subsequence. Its transform and derivative pass to the limit in (3).

If $h$ were constant on $K$, uniform attenuation would fix $V(1)$ and $H$. This contradicts (1) for a filter favoring one edge. Choose colors $x_1,x_2$ with different $h_i=h(x_i)$. For equal weights the denominator $D(z)=\int e^{zh}\,d\rho$ has a simple zero at $z_0=i\pi/(h_2-h_1)$. The logarithmic derivative $F'/F$ must have residue
$$
 k=\frac{A(x_2-x_1)}{h_2-h_1}.
$$
The numerator at the zero is nonzero, so this is the positive integer multiplicity of a zero of $F$. This uses the same [classical order-of-zero argument](pulsezeros-protocol.md) as 83V.

**A third color fixes the line.** Add relative weight $\epsilon$ at any third color. Use unnormalized weights $1,1,\epsilon$ throughout (3). By the simple-zero theorem the nearby zero $z_\epsilon$ varies continuously. The residue there is continuous in $\epsilon$ and integer valued, so equals $k$ for all sufficiently small positive $\epsilon$. Hence
$$
 \sum_{j=1}^3 w_j(A x_j-kh_j)e^{z_\epsilon h_j}=0.
$$
The coefficients $Ax_j-kh_j$ for $j=1,2$ already agree. Subtract that common coefficient times the zero denominator. The only remaining term forces the third coefficient to agree as well, even if its $h$ coincided with one of the other two. Thus $h=cx-d$ on $K$ for some real $d$.

**Show the remaining factor is a positive law.** Equation (3) now integrates on real $s$ to
$$
 \frac{L(g+sh)}{L(g)}=e^{skd}
 \left(\frac{Z(g+sh)}{Z(g)}\right)^k . \tag{4}
$$
The sign follows from $A x=k(h+d)$. At $g=0$, (4) determines the law of $H$ as $c\sum X_j$. The extreme energies are $Al,Au$ in the sense of support.

Tilt the original measure law by $e^{sH}/L(sh)$ and take subsequential weak limits $V_-$ and $V_+$ as $s\to-\infty$ and $+\infty$ respectively. Such limits exist by compactness of bounded positive measures on $K$. They have energies $Al$ and $Au$ respectively because exponential weighting concentrates at the extremes. Divide (4) by its $g=0$ version. As $s$ tends to either extreme the corresponding tilt of $\mu$ concentrates at the unique minimizing or maximizing frequency of $h$. Therefore
$$
 \mathbb E e^{V_-(g)-kg(l)}
 = L(g)/Z(g)^k
 =\mathbb E e^{V_+(g)-kg(u)}.
$$
The bounded signed random measures $V_- - k\delta_l$ and $V_+ - k\delta_u$ have identical laws. This follows from uniqueness on finite lists of continuous test functions and a countable dense family. The first measure is nonnegative away from $l$, the second away from $u$. Since $l\ne u$, their common law is nonnegative everywhere. Denote it by $R$. Its energy is $Al-kh(l)=kd$, so $d\ge0$. Positivity of $h(l)$ gives $d<cl$. The factorization $L=Z^k L_R$ proves the independent representation (2). This argument is needed because dividing generating functions need not preserve positivity in general.

## A concrete imitation and a test

Take $K=\{1,2,3\}$ with weights $.45,.40,.15$, $A=k=2$, $c=1$, $d=.2$. The fixed background $R(dx)=.4\,\mu(dx)/h(x)$ has energy .4 and makes the expected energy measure exactly $2x\mu(dx)$. Another version puts the .4 on one independent random color drawn from $\mu$. Both give the same accepted histograms as the ordinary fixed two-excitation calculation. Their half-filter success rates are .19815 and .19924. Even without knowing $R$, for $k=2$ and $d\ge.2$,
$$
 R(1)\ge 2d/(3-d)\ge .4/2.8,\qquad P_{1/2}\le 2^{-2-.4/2.8}\simeq .22643 .
$$

Use two independent streams with 100,000 launches each, the independently specified wave and mean calibration, and energy range $[2,6]$ under the model. Record overload and empty events. Pair consecutive unfiltered readings in the first stream and average $(H-H')^2/16$. This is in $[0,1]$ and has expectation $.255/k$. Use a predeclared clipped meter for out-of-band values, counting clipping in the bias budget. In the other stream count every all-quiet flag with a gray 50% transmission. Allow .003 systematic per statistic, including uncertainties in spectrum, mean, energy range, launch preparation, splitting, efficiency and blank classification. Independent calibration is needed to justify these allowances. With two-sided Hoeffding bounds at .005 each the tolerances are .010741 and .008474 rounded up.

Retain every positive integer consistent with the first interval. Reject a common scale if none also gives $2^{-k}$ within the second interval. If the only integer is 2 and the lower rate limit exceeds $2^{-2-.4/2.8}$, exclude every shift at least .2 in this family. If no integer survives even the first stream, the entire comparison model is in doubt. This is simultaneous 99% coverage for the two primary statistics conditional on calibration. There is no finite proof of an exact zero shift. The simulated ordinary case gives .12704 and .24932, resolving 2 and excluding shifts of .2 or larger. The steady imitation gives .12804 and .20038, excluding the common scale.

A 4% chance of missing each rejected excitation changes the ordinary rate to $.52^2=.2704$ and produces a false rejection if ignored. Standard fixed-number quantum optics gives the common-scale prediction, as do independent classical packets with that unit. Coherent light with mean two gives quiet rate $e^{-1}$ and fails the fixed-energy-range premise. If the conditional response is allowed to refer to the original two draws while ignoring the added background and the changed price, all rate differences vanish. Even the gray check cannot validate its own response model.

## Checks and scope

Run **python3 -B LocalExchange/shiftedcolors.py**, seed 8325, [environment](README.md#replay). The code enumerates the alternatives independently and compares each accepted energy bin to a convolution of the wave probabilities. Errors remain under $10^{-9}$ over 101 delays including a held-out spectrum. Independent samples draw the energy pairs and simulate passage of the entire spectral measure. They pass the six-standard-error checks. In the [zero continuation](shiftedcolors-residues.csv), raising the third energy by .08 moves the supposed residue from 2 to about $2.055+.060i$ at relative weight .2. Such a value cannot be the order of a zero. The grid checks the algebra, while the continuity argument above covers all settings.

**Assessment.** A common energy scale across the spectrum can be recovered without assuming it in advance. We still assume a common physical energy meter, a positive measure of filter responsiveness, and an exponential dependence on that measure. These results identify an effective action per draw within one source and band. They do not derive the value of Planck's constant, explain a detector record, or require a change to quantum mechanics.

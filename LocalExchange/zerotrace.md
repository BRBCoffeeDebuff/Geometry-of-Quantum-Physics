# 88B · One reference ranks all branches

[Index](README.md) · [Prior work and test design](zerotrace-protocol.md) · [Program](zerotrace.py) · [Data](zerotrace-data.csv) · [Moments](zerotrace-moments.csv) · [Trials](zerotrace-trials.csv) · [Examples](zerotrace-examples.csv) · [Failures](zerotrace-failures.csv) · [Replay](README.md#replay)

**One reading can put every branch in the right order.** Use some of the wave still in the center as a reference. Give it one known phase shift and measure how each branch differs from the average in that direction. For the two [indistinguishable power readings](sameall.md) of .16812 each, the new outputs are .37667 and .30866. They exchange places when the two inputs are exchanged. All branch comparisons are available in the same array.

A wave laboratory can measure those fractions on one bright launch. A one-photon counter samples one label. Repeating the **same** preparation many times reveals the fractions. Using a fresh unknown preparation on each trial does not.

![Three calibrated outputs and the worst sampled signed slopes for three receiver designs](zerotrace.png)

## A receiver independent of the unknown shares

Take $m\ge2$, any positive normalized gains, any simplex shares, the lossless star, known offsets removed and $0<T\le4$. Write $C=c(1)$ for the center amplitude, $z_i$ for branch amplitudes, $\mu$ for their mean, $L=1-1/m$. Use the [87V definitions](phaseorder.md) of $A,w,F,S$ and set

$$
 H(s)=A(s)-s/2,\quad \alpha=\mathbb E H(S)=-.18624169564\ldots,\qquad
 P_i=\frac1m+\frac{2}{m\sqrt L}\Re[e^{iT\alpha}C^*(z_i-\mu)] .
$$

These are the fractions of a single network. For $d_i<d_j$, they satisfy

$$
 P_i-P_j>\frac{.2T^2}{m\sqrt{m-1}}\ .0068\ (d_j-d_i).
$$

Equal frequencies give equal probabilities. No uniform positive spacing between arbitrarily close scores follows. The bound is conservative. The minimum scaled slope observed inside the window exceeded .22.

**Physical realization.** Put $r_i=(|i\rangle-m^{-1}\sum_j|j\rangle)/\sqrt L$ on the branches. The effect for answer $i$ is

$$
 E_i=\frac1m\left[I+e^{iT\alpha}|0\rangle\langle r_i|
                 +e^{-iT\alpha}|r_i\rangle\langle0|\right] .
$$

Its two special eigenvalues are $0,2/m$ and the others are $1/m$. Summing gives the identity because $\sum r_i=0$. Stacking the positive square roots of these effects therefore gives an isometry. Complete its columns to a unitary, feed unused inputs with vacuum and sum the powers within each output group. This gives the same fractions for ordinary coherent waves. The coefficient of the coherence is maximal within this identity-plus-cross-term family by positivity. This design may need more optical channels than the [simple swap](waveanchor.md).

## Why the center works even when depleted

For one fixed launch define $z(u)=-i(.2T/\sqrt m)\mathbb E[c(S)e^{-iTu(1-S)}]$. Only the sampling frequency $u$ changes. Write $B(s)=e^{iTA(s)}c(s)$ and let $\mathbb E_R$ use density $2(1-s)w(s)$ on the unit interval. Differentiation gives

$$
 -\frac{d}{du}\Re(e^{iT\alpha}C^*z(u))=
 \frac{.1T^2}{\sqrt m}\Re\left[B(1)^*
 \mathbb E_R B(S)e^{iT f_u(S)}\right],\quad
 f_u(s)=\alpha-H(s)+(1/2-u)(1-s).
$$

We need the real part strictly positive despite the unknown center history. Here are explicit bounds for the entire window.

**1. Phase of the surviving center.** [87V](phaseorder.md) gives $|B(s)-1|\le .32 F(s)^2$. In particular $\Re B(1)\ge .68$. Substitution of each forced leaf back into the center gives

$$
 B(1)=1-\frac{(.2T)^2}{m}\sum_k\int_{t<s}
    e^{iT[D_k(s)-D_k(t)]}B(t)\,dF(t)\,dF(s),\qquad D_k(s)=A(s)-d_k s.
$$

Replacing $B(t)$ by 1 costs at most $.8^4/24$, by integrating $F(t)^2/2$ over the triangle in uniform coordinates. The absolute sine is bounded by the absolute argument. Symmetry of the absolute differences turns the triangle into half a square. For independent $S,S'$ their mean absolute difference in $D_k$ is bounded by $\sqrt{2\operatorname{Var}D_k(S)}$. The evenness of $H$ about the midpoint kills its covariance with $S$. Therefore

$$
 |\Im B(1)|\le .32\cdot4\sqrt{2(.00139+.03268/4)}+.8^4/24<.195,\qquad
 |\arg B(1)|<.28 .
$$

**2. Spread of the effective phase.** The elementary constants used here and above are
$-.18625<\alpha<-.18624$, $\operatorname{Var}H(S)<.00139$, $\operatorname{Var}S<.03268$ and $\mathbb E_R F^2=1/6+5/(8\pi^2)<.23$.
The last equality follows by integration by parts and $F(1-s)=1-F(s)$. Put $b_u=\mathbb E_R f_u$. Symmetry gives $b_u=(1/2-u)(1/2+2\operatorname{Var}S)$, so $|b_u|<.28275$. The variance under $R$ is convex quadratic in $u$, bounded at its endpoints by .00561 and .01137.

For reproducible exact enclosures use $H(s)=-.7s+1.4s^3-.7s^4$. For any polynomial substitute $s^n\mapsto 1/(n+1)-J_n$ for its mean under $w$. Here $J_0=J_1=0$ and $J_n=n[1-(n-1)J_{n-2}]/(4\pi^2)$ for $n\ge2$ by two integrations by parts. For $R$ first multiply by $2(1-s)$. Substitution into the first and second moments with $3.14159265358979<\pi<3.14159265358980$ suffices. See also [independent quadrature](zerotrace-moments.csv).

**3. The sign.** Put $\theta=T b_u-\arg B(1)$, $Y=T(f_u-b_u)$. Then $|\theta|<1.411$, $\mathbb E_R Y=0$, $\mathbb E_R Y^2<.184$ and $|Y|<1.878$. The last follows from $-7/32\le H\le0$ and $|\alpha-H|<.18625$, with $|1-S-\mathbb E_R(1-S)|<.566$. Using $\cos y\ge1-y^2/2$ and $|\sin y-y|\le |y|^3/6$,

$$
 \Re\,\mathbb E_R[B(S)e^{i(\theta+Y)}]
 \ge \cos(1.411)(1-.184/2)-1.878\cdot .184/6-.32\cdot .23>.01.
$$

Multiplication by $|B(1)|\ge.68$, integration between the frequencies and the receiver normalization give the stated result. The pulse-dependent calibration accounts for the average phase accrued before the wave leaves the center.

## Attempts to break it

Run **python3 -B LocalExchange/zerotrace.py**, seed 8802. The independent gain and share draws use symmetric Dirichlet parameters .6. The 6,144 simulated launches at durations 1, 3 and 4 gave 105,984 dependent pair comparisons with zero reversals for the corrected linear effects. The uncorrected quadrature reversed 2,489 pairs. The simpler corrected swap reversed 406. For instance in the five-branch [failure table](zerotrace-failures.csv), $d_4-d_3=-.011325$ but the swap gives $P_3-P_4=.000384$ because of its extra squared contrast terms. This disproves universal pair ranking numerically, without asserting that every reversal changes the best label. At duration 8 even the corrected linear effects reverse 7,962 of 35,328 pairs. The largest step change was below $1.8\times10^{-8}$ and adaptive discrepancies below $1.2\times10^{-9}$ on checked launches. The near tie [in the examples](zerotrace-examples.csv) has a probability separation below $10^{-9}$ and is unresolved at that precision.

**Test.** At the fixed three-branch collision use a calibrated power meter with differential error at most .001. Reject the ranking if the observed difference is below −.001. The nominal signal is +.06801. Independently characterize the complex matrix, offset drift and losses by injecting known probe fields. For one-photon gates with common .72 efficiency, uniform guesses on misses and [87Z's conditions](unknownchoice.md#small-experiment-and-limits), the signed count difference per gate has mean .04897 and range $[-1,1]$. With 12,000 independent gates the one-sided 95% Hoeffding margin is .02235. A value below minus that margin and the certified systematic allowance rejects the predicted sign. This is one preselected comparison for a new experiment. A failure challenges the calibrated instrument and pulse. A successful measurement is explained by standard interference.

The test removes the need for a separate mixer for every pair. It leaves open how much evidence is needed to name one winner with high confidence when the two best scores can be arbitrarily close.

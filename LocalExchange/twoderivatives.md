# 77A · A phase slope predicts the required input split

[Index](README.md) · [Prior work and test design](twoderivatives-protocol.md) · [Program](twoderivatives.py) · [Data](twoderivatives-data.csv) · [Checks](twoderivatives-checks.csv) · [Forms](twoderivatives-forms.csv) · [Trials](twoderivatives-trials.csv) · [Replay](README.md#replay)

**Two devices can agree on every intensity and still disagree in a simple interference experiment.** Split a coherent source into two paths. In each path feed the same two-mode device, nudging the relative phase in opposite directions. Compare the outgoing waves and subtract the phase comparison made on the way in.

For a lossless canonical device, the slope of this phase difference tells us how to adjust the **input** split as we increase power at fixed pulse duration, keeping the output shape unchanged. A convenient way to check it is to specify the output and solve backwards for the launch. This uses an inverse function. It requires no influence from the future.

![The inverse and phase estimates agree for both canonical devices. Omitting a common output phase flattens the signal despite identical individual intensities.](twoderivatives.png)

At one reserved setting an ordinary balanced interferometer gives a predicted signed contrast of **0.45325**. Dropping a phase that looks irrelevant on the two-mode sphere predicts **zero**. A shared phase on both modes can be observed relative to the other path. The comparison requires matched devices or coherent repeated operation with a stable reference.

## Two derivatives of the same map

Let $F$ be a smooth invertible canonical map of nonzero complex mode vectors, preserving total action $N=v^\dagger v$. We use $\omega(u,w)=2\operatorname{Im}(u^\dagger w)$ and $v=(a,b)$. At fixed frequency actions are proportional to pulse energies. Since $\omega(u,iv)=dN(u)$, preservation of both $\omega$ and $N$ implies $DF_v(iv)=iF(v)$. Thus $F$ commutes with common phase rotations. Use the real differential throughout.

Write $p=|b|^2/N$, $v_t=(a,e^{it}b)$, $V=\dot v_0=(0,ib)$, and $f=F(v)$. With $\pm$ denoting $\pm h/2$, consider
$$
 \eta(v)=\lim_{h\to0}\frac{\arg[(F(v_-)^\dagger F(v_+))(v_+^\dagger v_-)]}{h}
 =\frac{\operatorname{Im}(f^\dagger DF_v V)}N-p .
$$
The overlaps approach $N$, so there is no branch ambiguity near zero. Unknown common input phases for the two copies cancel separately. A reference that drifts between input and output comparisons can still bias the test.

Set $v(s)=F^{-1}(e^{s/2}f)$ and $W=v'(0)$. Then $N(s)=e^sN$. In one line,
$$
 d|b|^2(W)=\omega(W,V)=\omega(f/2,DF_v V)
 =\operatorname{Im}(f^\dagger DF_v V).
$$
Differentiating the quotient proves
$$
 \boxed{\eta(v)=\left.\frac{d}{ds}p(v(s))\right|_{s=0}.}
$$
Both quantities are dimensionless. For any number of modes take $V=iPv$ and replace the numerator by $v^\dagger Pv$ for a fixed orthogonal projector $P$. At a vanishing component both sides vanish for its projector. This is a direct consequence of classical symplectic mechanics, with the [connections to scattering and phase geometry](twoderivatives-protocol.md) indicated in the screen.

For each unit output $u$ let $p_N(u)=p(F^{-1}(\sqrt N u))$. Perfect exchange requires $p_N(u)=|u_1|^2$. By invertibility, the supremum over $u$ of the absolute difference is exactly the worst forward fractional transfer error $E(N)$. Thus
$$
 E(N)\le E(N_0)+B|\log(N/N_0)|
$$
if $|\eta|\le B$ at **every** launch throughout that interval. If $\eta$ vanishes everywhere and $F$ extends differentiably through zero with canonical derivative, $p_N$ coincides with the law of the linear unitary $DF_0$, by taking the limit from positive totals. The derivative preserves the norm and commutes with $i$. With all projectors, equality of all expectations fixes the whole inverse ray. A single comparison cannot certify canonicity or give this uniform bound.

## What breaks

Take $X=2\operatorname{Re}(\bar a b)$, $U_\theta=\cos\theta\,I-i\sin\theta\,\sigma_x$ with $\sigma_x$ interchanging the modes, and $\theta(N)=\pi(N-1)$ in calibrated action units. Evolve under $H=\theta(N)X$ for unit time with $i\dot v=\partial_{\bar v}H$. Since $X,N$ are conserved,
$$
 F(v)=e^{-i\pi X}U_\theta v,\qquad
 \eta=2\pi N\sqrt{p(1-p)}\sin(\arg b-\arg a).
$$
Omitting the prefactor leaves both mode intensities and the inverse fractions unchanged but sets $\eta=0$. This violates the canonical identity except where the true slope also vanishes. Conversely adding a phase depending only on $N$ changes neither test. In a second canonical example set $w=U_{.43}v$, then twist $w_1$ by $-1.2|w_1|^2$ radians. All **forward** shares at fixed input shape are independent of $N$. The inverse share can vary because the untwisting changes relative phase before the inverse linear mixing.

## Held-out instrument comparison

Use $N=1.5$, $p=.5$, central relative phase $\pi/2$ and $h=.10$ radian. After ordinary reference correction the two recombinations have intensities proportional to $\|f_-\mp i e^{-ih/2}f_+\|^2$. Their difference over sum is
$$
 Q=\operatorname{Im}(e^{-ih/2} f_-^\dagger f_+)/N
   =\cos(.05)\sin(3\pi\sin(.05)).
$$
Indeed $X_+-X_-=-2N\sin(h/2)$. A linear unitary at that total gives the omitted-phase result. Ordinary Hamiltonian wave theory including the nonlinear coupling gives the full signal. A classical field law alone makes no photon counting prediction.

For 1,000 independent scores in $[-1,1]$, keep missing readings as zero. Require independent reference, gain, loss, pulse matching, timing and drift checks bounding their combined mean bias, including misses, by .02 with failure probability at most .001. Reject the omitted-phase prediction above mean .13754 using the unrounded [cut](twoderivatives-trials.csv). Hoeffding's one-sided error is at most .001 before calibration failure, with worst miss probability below $1.1\times10^{-19}$ conditional on those bounds. This one test concerns these two specified maps. A null signal with adequate precision challenges the specified canonical coupling. Phase wraps can mimic a null at other settings.

## Checks and limits

Run **python3 LocalExchange/twoderivatives.py** in the [replay environment](README.md#replay), seed 77001. Across 2,048 simulated launches, reducing both steps to $1.6\times10^{-5}$ gave maximum canonical disagreement below $1.36\times10^{-8}$, versus 6.65 for the omission. The [step study](twoderivatives-checks.csv) includes the unsuccessful forward interpretation. [Real Jacobians](twoderivatives-forms.csv) check the form independently. The [data](twoderivatives-data.csv) show the first 48 inputs per case. The [trial examples](twoderivatives-trials.csv) use 20,000 simulated batches of binary scores per case at the adverse bias. No laboratory data.

A second coherent path buys access to otherwise missing information. The identity removes a fit for one derivative if the canonical premise holds. It leaves the physical source of a fixed action, the selection of a record and the relation to spacetime open. Next ask how to handle finite separations and phase wraps.

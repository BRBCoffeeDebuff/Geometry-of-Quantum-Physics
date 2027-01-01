# 79A · Two close pulses and one detector

[Index](README.md) · [Prior work and test design](closepulse-protocol.md) · [Program](closepulse.py) · [Data](closepulse-data.csv) · [Timing](closepulse-trials.csv) · [Controls](closepulse-controls.csv) · [Window](closepulse-gate.csv) · [Replay](README.md#replay)

**A slow pulse can be an accurate clock.** If I know a flash's shape and can measure exactly how bright it is at two instants, the ratio tells me where the peak lies between them. Reducing the brightness of the whole pulse leaves the ratio alone. A small change of arrival time then makes a small but readable change of ratio. The ability to resolve that small difference is the hidden assumption.

![Two samples of a known pulse locate its peak. A detector allowed to read the field exactly can distinguish nearly identical pulses better than a one-photon measurement.](closepulse.png)

A fixed total action and a strict frequency band do **not** prevent an ideal classical field reader from identifying which pulse arrived. They also do not explain why a real apparatus should have this power. For two one-photon signals with the same shapes, standard quantum theory gives a different answer. The distinction depends on what an instrument is allowed to measure. We can identify a particularly small assumption that gives the quantum bound on one chosen pair.

## The counterexample in time

Use the angular-frequency convention with a unitary Fourier transform. A constant normalized spectrum across the band $[\omega_c-B,\omega_c+B]$, $0<B<\omega_c$, gives a complex mode proportional to
$$
 u(t)=\sqrt{B/\pi}\,\frac{\sin Bt}{Bt}\,e^{-i\omega_c t}.
$$
Here $\int|u|^2dt=1$. Multiply a translate by $\sqrt N e^{i\phi}$ for any fixed finite positive action $N$. The idealized intensity is an action rate. The arbitrary common angle and carrier disappear from it. No universal value of $N$ has been imposed.

Let the peak be at $a\in[0,W]$, $0<BW<\pi$. Record intensities $I_0,I_W$ at the two ends. The function $\sin x/x$ is positive and strictly decreasing on $(0,\pi)$ because $\sin x-x\cos x$ starts at zero and has derivative $x\sin x$. Hence $I_0$ strictly decreases and $I_W$ strictly increases as the peak moves to the right. The ratio $I_W/(I_W+I_0)$ identifies $a$ continuously and uniquely. Then the sum gives $N$. Only a finite observation window and no phase clock are needed, though the sampling times need a common origin.

Even continuity of the **probability** does not give a common precision for different readers. For two known peak times with dimensionless separation $x=B|\delta|>0$, sample at the first. In units of its known peak intensity the two levels differ by $g=1-(\sin x/x)^2>0$. Put a threshold halfway between them. A sharp threshold distinguishes perfectly. The smooth probability $(1+\tanh[K(I-I_{\rm mid})])/2$ gives a difference $\tanh(Kg/2)$ approaching one as the slope parameter $K$ increases. Each fixed smooth reader loses resolution as $x\to0$. At $x=0$ no reader of the common input has any information. At zero action the ratio is undefined and the two fields agree.

**Physical cost.** With $B=.001$ rad/ps and $W=2100$ ps, the worst of the two samples is at least .1689 of peak intensity. A 2.1 ns gate centered on the peak contains only .5934 of the action. Strictly band-limited signals have infinite tails. This is a counterexample to an inference from bandwidth and action, not a replacement for a finite pulse switched at a freely chosen time. It assumes no competing tails from other launches, no quantization of the two measured numbers and no unavoidable field noise. It uses the same local intensity information in the two cases.

## What the standard quantum calculation says

For normalized modes $u,v$, set $P_u=uu^\dagger$, $P_v=vv^\dagger$ and
$$
 d=\sqrt{1-|\langle u,v\rangle|^2}.
$$
This is the sine of their projective angle. For translated modes the overlap is the Fourier transform of the normalized spectral power at $\delta$, up to convention for its sign. For the rectangular spectrum its modulus is $|\sin(B\delta)/(B\delta)|$. With an arbitrary spectrum of angular standard deviation $\sigma_\omega$ one has $d\le\sin(\min\{\sigma_\omega|\delta|,\pi/2\})$ by the [usual speed limit](closepulse-protocol.md). For example, remove the mean carrier. The curve on the unit sphere then has speed $\sigma_\omega$ and the projective angle is no larger than the length traveled.

One photon in each alternative and one common binary effect $0\le E\le I$ give a probability difference $\operatorname{Tr}E(P_u-P_v)$. For $d>0$ the operator difference has trace zero, rank two and trace of its square $2d^2$. Thus it equals $d(P_+-P_-)$ for orthogonal unit modes $+,-$. The largest possible absolute difference is $d$, attained by $E=P_+$. Equal prior probabilities give best success $(1+d)/2$, the [Helstrom result](closepulse-protocol.md).

| Same shape within each comparison, shifted 4 ps | $d$ | Best single-photon success | Ideal exact field reader |
|---|---:|---:|---:|
| Rectangular spectrum above | .0023094 | .501155 | 1 |
| Transform-limited Gaussian of intensity standard deviation 50 ps | .0399840 | .519992 | 1 |

For the Gaussian the squared overlap is $\exp[-\delta^2/(4\sigma_t^2)]$. The photon measurement is optimized even over the whole mode. The classical idealization measures a deterministic waveform. A coherent quantum state with a phase reference is a different preparation. Equating a normalized classical wave to one photon by assigning its action a name would already assume a physical identification.

## One precise mixture test

Use equal-action pulses on each trial, selecting **one** pulse with a private classical coin. Compare two preparations
$$
 \mathcal A=(u\ \text{with weight }1,\ -\ \text{with weight }d),\qquad
 \mathcal B=(v\ \text{with weight }1,\ +\ \text{with weight }d),
$$
with weights divided by $1+d$. Here the signs denote the two eigenmodes just defined. The two lists have the same mean coherence operator since
$$
 P_u+dP_-=P_v+dP_+.
$$
These are two ensembles of pulses, not coherent sums in one launch. This is the [standard state mixture construction](closepulse-protocol.md). It is also physically economical in one limited sense. If the same fraction of auxiliary trials $t/(1+t)$ is used in each list and the auxiliary mean operators are arbitrary positive trace-one matrices, equality requires $t\ge d$. Take the expectation in the plus mode. The auxiliary difference is at most one there. The displayed choice reaches equality. With half this ratio a nonzero difference remains.

Suppose this one detector event has probabilities $f$ on pulses and the two randomized lists give the same probability, to within $\epsilon$. With no dependence on the unreported coin beyond the actual pulse,
$$
 |f(u)-f(v)-d(f(+)-f(-))|\le(1+d)\epsilon.
$$
In particular $|f(u)-f(v)|\le d+(1+d)\epsilon$. A perfect discriminator would produce an observable difference of at least $(1-d)/(1+d)$ between the lists. The geometric equality of the two second moments alone says nothing about a nonlinear element sensitive to individual fields. Equality of *its readings* is the extra premise. This is a sufficient one-pair test, with minimum extra fraction within this equal-weight mixing scheme. No claim of necessity among all possible measurement axioms is made.

**A hidden-state trap.** Let one reader answer $1,0,0,0$ on $u,v,+,-$ and another give the complements, each used half the time, for $0<d<1$. All four observed probabilities are .5 and the mixture test passes. Conditioned on the reader, discrimination is perfect. An energy label or a privately shared instruction can hide this distinction. Applying the mixture test inside the [seven-setting bound](twotimes.md) needs a conditional restriction, which pooled calibration does not provide.

## Independent checks and decision

Run **python3 LocalExchange/closepulse.py** in the [recorded environment](README.md#replay), seed 79001. Fourier quadrature of the actual field followed by a ratio inversion used 20,000 times across the full window and 20,000 per named path from [78Z](finitemeter.md), varying phase and action over three decades in action. The offset trials sample the supports of the narrow peaks, without fitting their probabilities. Exact-sample timing error stayed below $6\times10^{-12}$ ps numerically. Across the 200,000 offset cases there were no labeling errors at bounded relative intensity error $10^{-5}$, 3,514 at $10^{-4}$ and 99,607 at .01. These are numerical stress tests under uniform independent multiplicative errors.

Orders 12, 24 and 96 of spectral quadrature, with separate matrix diagonalization and a common phase rotation, agree with the analytic distances within $4\times10^{-12}$. The normalized matrix and probability mixture residuals are below $4\times10^{-16}$. The smooth and hidden controls are in the [control table](closepulse-controls.csv). No statistical decision on laboratory records was added.

**What changed.** Neither the action nor the geometry of the pulse alone fixes resolution. One operational equality gives the sharp probability bound for one chosen pair without assuming the whole quantum measurement law. Could one fixed pair shape, rotated through a two-mode space, determine that entire law?

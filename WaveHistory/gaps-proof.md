# 27H · A spectral limit on the reciprocal separation of marks

[Plain-language account](gaps.md) · [Earlier inequalities and literature](gaps-protocol.md) · [Measurement](gaps-test.md)

## Physical assumptions

Keep a **unit** of action $A$ and a receiver whose usable store never exceeds $BA$ with $B<2$. Each genuine mark removes at least $A$ at its recorded physical event time. Dumping action or failing to report some payments is allowed. There is no other source during the gap. Initial charge may depend arbitrarily on the field or the detector's seed. Define $r=2-B>0$.

Measure action in units of $A$. For each launch let a possibly random full input $f(t)$ have action flux $\|f(t)\|^2$. The field can be vector valued in orthogonal channels. Assume finite mean total action. Use a calibrated narrowband envelope or an apparatus in which this quadratic action law holds. Conversion from energy at a common carrier uses $E=\omega A$ per unit in the narrowband model. With wider spectra a valid calibration of action and the local flux law is necessary. These statements do not define an instantaneous, positive photon flux for arbitrary relativistic fields.

For two true marks at times $a<b$ let $I=[a,b]$, $\tau=b-a$. Even if there are other payments, conservation implies

$$
 r\ \le\ \int_I\|f(t)\|^2\,dt. \tag{1}
$$

The store starts with at most $B$ immediately before the first payment and has nonnegative balance after the last. The bound uses no endpoint reset, phase setting, global normalization, known total or independence of the input and decision. A simultaneous double payment is impossible with locally integrable flux under (1). Finite-duration transfers require extending the interval to include their full payment times.

## What a mean spectrum controls

Use the Fourier convention $f(t)=\int \widehat f(\nu)e^{2\pi i\nu t}\,d\nu$ with $\nu$ in cycles per second. Set $S(\nu)=\mathbb E\|\widehat f(\nu)\|^2$. One useful ideal bound follows from the triangle inequality followed by Minkowski's integral inequality,

$$
 \mathbb E\sup_t\|f(t)\|^2\le
 \left(\int\sqrt{S(\nu)}\,d\nu\right)^2.
$$

If the right side is finite, $\widehat f$ is integrable almost surely and the continuous representative can be used. The units on both sides are action units per second. For a selected pair per launch, (1) bounds $\mathbb E[r/\tau]$ by the same expression, scoring zero without a pair. There is no factorization of a field value at a random time into a stationary mean. If confined to a band of width $W$, the bound is at most $W$ times mean action. Even one guaranteed band of this width need not resolve all frequencies within it.

For the practical version fix a measured band of full width $W>0$. Write $f=g+h$ for its projection and the orthogonal remainder. Let $L=\int\|g\|^2 dt$ and $H=\int\|h\|^2 dt$ for that launch. The in-band pointwise inequality $\|g(t)\|^2\le WL$ follows by Cauchy–Schwarz. Consequently

$$
 \sqrt r \le \sqrt{W\tau L}+\sqrt H. \tag{2}
$$

The two wave components can interfere in $I$. Their **amplitudes** have been added conservatively. The exact in-band interval norm uses the largest prolate eigenvalue at $\pi W\tau/2$, as in [Sasaki and Suzuki, Eqs. 15–18](gaps-protocol.md). The elementary bound $W\tau$ is sufficient and tight to leading order on very short intervals.

On a valid two-record gate suppose each measured time has error at most $\epsilon/W$. Put $d=W\tau$, $\hat d=W|\hat b-\hat a|$ and choose a finite cap $C$. The dimensionless weight $w=\min(C,1/(\hat d+2\epsilon))$ satisfies $wd\le1$ even if timestamp ordering switches. Give the gate score $Z=rw$. Other multiplicities score zero. Thus for valid pairs $\sqrt Z\le\sqrt L+\sqrt{CH}$. Set the valid contribution to zero on bad gates and apply the triangle inequality for random variables in $L^2$. If the per-launch probability of any invalid scored gate is at most $\beta$, the result is

$$
 \boxed{\displaystyle
 \mathbb E Z\le(\sqrt{\mathbb E L}+\sqrt{C\mathbb E H})^2+\beta r C.} \tag{3}
$$

Only unconditional means occur. Missed payments cannot increase the supplied action. Observing two among many true payments leaves (1) valid. A false electronic duplicate or unknown timing offset requires an allowance in $\beta$. If $B\ge2$ the two-payment argument gives no restriction.

## Ideal obstruction

Take two photons in one normalized pulse mode $u$ with intensity density $p=|u|^2$ and $0<\int p^2<\infty$. The [ordinary multinomial expansion](wheel-proof.md#setup-and-ordinary-prediction) gives the separation density for $\tau>0$,

$$
 G(\tau)=2\int p(t)p(t+\tau)\,dt .
$$

Translations are continuous in $L^2$, so $G(0+)=2\int p^2>0$. The mean of $1/\tau$ diverges logarithmically at zero. The same argument applies inside any fixed time gate with nonzero intensity, by truncating $p$ and keeping missing pairs at score zero. It survives an independent nonzero constant pair efficiency down to zero separation. It need not survive dead time.

It follows that **no finite expected peak power and store below two** can reproduce this exact ideal record law with genuine instantaneous unit payments, even permitting random input energies and arbitrary hidden correlations. A finite band with finite mean action is sufficient to bound the expected peak. The conclusion is specific to records with positive small-gap density. A pair in two nonoverlapping separated modes can avoid the argument. An apparatus with external power or with payments that took place much earlier can also avoid it. The bounded test (3) makes no measurement of an infinite expectation.

## Attempts to defeat the argument

**One gap cutoff loses information.** An in-band mean budget $\bar L$ gives $P(d\le d_0)\le d_0\bar L/r$ for true pairs by (2) with $H=0$. For the rectangular spectrum below this limit with $\bar L=2$, $r=1/2$ is $4d_0$, while even the ideal quantum probability is at most $4d_0/3$. No rejection follows from this inequality. Weighting by reciprocal spacing uses the same power budget simultaneously across all gap lengths.

**Rare bright pulses stress the constant.** For a deterministic check added after the simulation design, let $y=Wt$, $\operatorname{sinc}y=\sin(\pi y)/(\pi y)$ and $l_d=\int_{-d/2}^{d/2}\operatorname{sinc}^2 y\,dy$. On a fraction $2.01\, l_d/r$ of launches send a pulse of total action $r/l_d$ with this normalized rectangular-spectrum shape. Send zero otherwise. Use a prefilled 1.5-unit store and permit overflow to drain. Pay at both interval edges on bright launches. The first leaves 0.5, exactly 0.5 arrives between them and the second leaves zero. Initial fill can be prepared before the gate, as allowed in the bound. With adverse but allowed timestamp offsets reducing the reported separation by $2\epsilon$ and $d\ge1/C$, the mean score is $2.01\,l_d/d$. At $d=0.002$ it is 2.0099978, with only about 0.8% bright launches. [Values](gaps-rare.csv). This approaches the in-band term of (3) alone. A mechanism that must reset on each launch from the same incident action has additional constraints.

**Mean action by itself fails.** In an unrestricted envelope model preselect any pair of distinct times. Arrange one smooth pulse strictly between the marks carrying one unit, then another after the second carrying one. Start with one, pay it, refill, pay again and refill. The store never exceeds one and total input is always two. Sampling addresses from the desired law can reproduce the entire pair distribution. This construction uses a common seed at the source and receiver and arbitrarily narrow pulses. It supplies no fixed band, fixed positive carrier restriction or bounded expected peak. It is a mathematical counterexample to a conclusion from mean total alone. Changing the available spectrum or the source correlations changes the physical premise. No signal from a future setting is needed.

**Reason for the distinction.** In ordinary quantum optics the same mean spectrum need not be a stream of classical action delivered separately on each trial. Normal-ordered two-photon counting can have nonzero coincidence density. The comparison tests a particular continuous supply and instantaneous payment model. It gives no basis for changing the quantum count law or assigning a measured reservoir to the photon itself.

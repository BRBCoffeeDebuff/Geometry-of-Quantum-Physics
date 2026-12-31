# 30P · Can noise hide which lamp is the partner?

[Research record](README.md) · [Prior results and frozen test](noise-protocol.md) · [Derivation and checks](#how-much-can-a-hidden-shift-change-a-report)

Imagine sending half a wave to each of two lamps chosen from four. A tiny change in the arrival phase could tell a lamp which other lamp was chosen. That information was enough to [defeat a previous test](locality.md). Could a controlled random wave at each lamp blur the difference?

**Yes, under specific conditions.** Two nearly identical waves with fresh independent noise added to them lead to overlapping clouds of possible readings. Even an exquisitely sharp threshold can only use the small part of one cloud that differs from the other. But the added wave has energy. Sometimes it lights a lamp that should have stayed dark.

![The field ceiling falls as noise blurs information. The counter score falls too, especially when the instrument admits many modes.](noise.png)

Choose the illuminated pair anew each time. Award one point if just one of that pair lights and the other three stay dark, zero for silence and minus one for everything else. At the marked noise level, a conventional counter model scores **0.717** on average, above the **0.560** ceiling for the specified local continuous fields. If the same noise reaches 64 modes at each lamp, the predicted score drops to **0.404**. This comparison no longer separates the models.

## The control that ends the hardware proposal

Give the lamp an exact copy of the random wave. It can subtract that wave. All histograms of the injected noise remain unchanged, even across the four stations. An arbitrarily small partner label now suffices. A common random ordering of the four lamps lets the earlier member of the illuminated pair alone light. The score can be one. Even that copy is unnecessary for certain finite lists of noise settings. Shift the list by three tiny, distinct amounts whose pairwise differences avoid the finite list of spacings. The three shifted lists never intersect.

A subtler failure uses a shared code. Before choosing the pair, permute three widely separated codes by a shared uniform random cyclic shift. Each partner then presents the same uniform mix to an outside meter. A receiver knowing the shift can decode the partner from widely separated codes. The small diameter required *at a fixed value of the shared variable* cannot be inferred from equality of the measured mixtures.

Retire the proposed inference from noise measurements alone. A model of the accepted modes, isolation of the random drive and a conditional bound on the incoming differences still do the work. This is a calculation for an engineered test. It supplies neither the energy of a single event nor a reason for a universal unit of action.

## How much can a hidden shift change a report?

Use the [four-site field model](shuffle-proof.md) with a different local control. For each fixed prior state $\lambda$, including all shared variables and any prior local randomness, station i sees only its own field $v_{ij}+w_i$ and that prior information. The active field vectors at i differ over partners j by at most $\delta$ in Euclidean norm. In d complex modes the $2d$ real coordinates of $w_i$ are independent normals of standard deviation $\sigma$, independent also of the setting, prior state and all other stations. No access to the noise draw or other paths. The setting is independent of the prior state. Use amplitudes in units where squared norm is energy divided by $\hbar\omega$ at a fixed frequency.

For two means distance r apart the two Gaussian densities cross on the perpendicular bisector. Integrate the positive difference on its half-space. Other directions integrate to one. Thus every local [0,1]-valued response has expectation difference at most

$$
2\Phi(r/(2\sigma))-1\le a=\operatorname{erf}\!\left(\delta/(2\sqrt2\,\sigma)\right).
$$

This is the [standard Gaussian comparison](noise-protocol.md). At zero spread of the means use zero, and at positive spread with zero noise use one. At fixed $\lambda$ the three active probabilities of each lamp therefore have range at most a. Fresh private noises give conditional independence, so for each active pair with probabilities p and q the mean score is at most $p+q-3pq$ after dropping inactive penalties. Apply the [interval optimization in 30O](shuffle-proof.md#sharp-bound-from-the-four-site-geometry) and average over $\lambda$. For $a\le1/3$ the ceiling is $1/2+a-a^2$. The other branches are in 30O. No sharpness claimed for Gaussian noise. Unlike interval shifts, positive-variance Gaussian shifts have identical null sets, so an exactly zero response fixes the response to zero on all shifts.

## Charge the noise for its own clicks

Use the [frozen source](noise-protocol.md), an ideal balanced splitter into the selected pair, transmission $\eta=.75$, an ideal displacement after loss and an ideal threshold detector on all d equal-frequency modes per station. A separate dark flag has probability $b=.0001$. Every station receives the displacement. Its mean photon number per mode is $\nu=2\sigma^2$. Phase averaging makes the displaced vacuum effect diagonal. On n surviving photons in one mode the vacuum probability is

$$
\int_0^\infty e^{-u}e^{-\nu u}(\nu u)^n/n!\,du
=\frac{\nu^n}{(1+\nu)^{n+1}},
$$

where $u=|w|^2/\nu$. The zero-noise result follows by a limit. Multiply over modes, then thin the incoming photons by the loss and require no dark flag. On n incident photons at one station this gives $h(1-e)^n$, where $h=(1-b)/(1+\nu)^d$ and $e=\eta/(1+\nu)$. This agrees with [thermal-noise photodetection](noise-protocol.md) after accounting for the order of loss and displacement.

Let $G(z)=.03+.96z+.01z^2$. The one-input splitter assigns binomial occupation probabilities. For silence on all four sites, or silence everywhere except possibly one specified active site, the probabilities are $h^4G(1-e)$ and $h^3G(1-e/2)$ respectively. Hence

$$
P_0=h^4 G(1-e),\qquad P_+=2[h^3G(1-e/2)-P_0],\qquad
\mathbb E Y=2P_++P_0-1.
$$

Ordinary independent allocation of discrete particles with the supplied number law, effective efficiency e and background silence h gives the same records. No phase-sensitive experiment is implied. For $\delta=.004,\sigma=.025,d=1$, $a=.063763$, $P_0=.270067$ and $P_+=.723464$. The remaining .006469 includes coincidences and all mistaken flags.

## What would have to be measured

Use all [16 records](noise-records.csv) in fixed gates, including dark runs and missed events. Independently check source occupation, all four vacuum and known-number responses, admitted modes, displacement covariance, path leakage and recovery between launches. The drive takes energy from an external source. A real injection coupler may add loss, which must be included in the calibrated transmission. A bypass carrying even one extra code can defeat the comparison.

For the single planned comparison include .02 adverse bias in each mean, requiring separate calibration bounds. For 4,096 independent launches and threshold 2,620 the [one-sided Hoeffding bounds](noise-cost.csv) using score range two give size at most .000636 and power at least .99887. Reject only the conditioned field model for a total at or above threshold. No hardware recommendation without the conditional controls. Falling short cannot establish that model.

[Reproduce](noise.py) with Python 3.12, then run [the plot script](noise_plot.py). Direct projected integration agreed within $2\times10^{-16}$. The independent count calculation exponentiates finite oscillator generators, averages seven phases (exact on retained differences up to two), integrates radial intensity and enumerates losses, destinations and flags. Raising oscillator size 18 to 32 and quadrature order 10 to 24 changed the vacuum effects by less than $2\times10^{-15}$. All [40 comparisons](noise-data.csv), including held-out .037 and seven modes, agreed within $4\times10^{-13}$. Deterministic checks only. A finite calculator grid would fail as a physical noise source against arbitrary detectors.

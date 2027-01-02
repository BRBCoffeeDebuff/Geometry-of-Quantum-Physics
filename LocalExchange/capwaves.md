# 92N · An entire attenuation curve can conceal a continuous wave

[Index](README.md) · [Prior work and test design](capwaves-protocol.md) · [Program](capwaves.py) · [Data](capwaves-data.csv) · [Integrals](capwaves-integrals.csv) · [Draws](capwaves-draws.csv) · [Laser](capwaves-laser.csv) · [Split](capwaves-split.csv) · [Power](capwaves-power.csv) · [Replay](README.md#replay)

**All 64 detector records can agree with a continuously divisible wave.** In the [last experiment](manyroutes.md) only one gate ever receives signal light on a given trial. The others see background. If the source brightness can fluctuate and the gate compares action to a uniformly random threshold, we can reproduce every recorded pattern of the proposed direct reader and the separate monitor. The same pulse law works at every attenuation.

That changes the physical response law. With ordinary quantum photodetection the simulated accuracy of 94.09% exceeds the 75.43% ceiling for coherent mixtures, even giving the reader an arbitrary quantum memory. The two conclusions are consistent. **The calibration is doing physical work.**

Try one change. Feed half of the pulse to each of two live detectors. With the same source parameters and 98% efficiency, each still flashes on about 48.8% of launches. The independent threshold model predicts both flashing about 23.8% of the time. Ordinary quantum optics predicts about .049%. Retaining every dark, missed and coincident trial matters.

![A single gate agrees for all tested transmissions. An equal split changes the joint distribution.](capwaves.png)

## A bound for ordinary coherent illumination

Take an arbitrary mixture of multimode coherent states on the entire incoming optical system, with any quantum extension to the reader. For a component with total mean intensity $\lambda$ in photon units, the accepted intensity $\lambda_+$ is at most $\lambda$. The monitor has efficiency at least $\eta$ everywhere. If its hit rate is $C$, the accepted vacuum probability $v$ satisfies
$$
 v=\mathbb E e^{-\lambda_+}\ge\mathbb E e^{-\lambda}
 \ge(\mathbb E e^{-\eta\lambda})^{1/\eta}\ge(1-C)^{1/\eta}.
$$
This is Jensen's inequality for $0<\eta\le1$. Insert $m=1-v$ into the increasing [route bound](manyroutes.md). A coherent pulse entirely in the accepted subspace with fixed intensity reaches the ceiling for an ideal minimum-efficiency monitor and optimal reader. The comparison concerns a positive coherent mixture in quantum optics. A classical wave with an exponential no-click rule and only direct gate readout obeys the ceiling as well. An exact analog amplitude readout need not.

At $C=.099599,\eta=.10$ the [two-exit ceiling](capwaves-laser.csv) is .96833 versus .97247 simulated. At 64 exits it is .75434 versus .94088. The larger network was costly for single-weight certification. It is sensitive to this narrower alternative.

## A continuous source with a different calibrated gate

Choose a fixed action scale $J_*$ for an independent laboratory threshold calibration. Write $W$ for the nonnegative incoming action divided by $J_*$. At net intensity transmission $t$ a gate marks if $tW$ exceeds an independent uniform random variable on $[0,1]$. A gate can be powered externally. This model makes no claim that a mark absorbs one unit. Its signal probability is $\mathbb E\min(1,tW)$. Test the conditional response on known inputs before comparing the unknown source. It predicts one at one threshold unit, versus $1-e^{-1}$ for an exponential response with the same initial slope. They cannot both pass a sufficiently precise version of that calibration.

For the illustrative source, $G(z)=.005+.994z+.001z^2$ gives $1-G(1-t)=.996t-.001t^2$. Choose this continuous density, with no atoms.

* Put probability .999 uniformly between $2(.994/.999)-1$ and 1. This contributes $.994t$.
* Add density $.002/w^3$ on $1<w<\infty$. It integrates to .001. Integrating the two parts on either side of $1/t$ contributes $.002t-.001t^2$ for $0<t\le1$.

At zero use continuity. The wave mean is .996 in threshold units. Every passive one-input intensity transmission, including the .10 monitor, now has the quantum signal probability. Independent dark events act identically on the resulting bit. Conditional on the route, every inactive gate sees independent dark events alone. This proves equality of the full joint gate law and any identical processing of it for the specified direct reader. It does not simulate arbitrary coherent measurements. It makes no claim about the energy supplied to a load.

**An observable price.** Exact agreement down to arbitrarily small $t$ requires infinite second moment in this uniform-threshold model. For $w>1$,
$$
 \Pr(W\ge w)=p(1/w)-p'_+(1/w)/w=.001/w^2,
 \qquad p(t)=\mathbb E\min(1,tW).
$$
The right derivative includes only $W<1/t$. With access only to $t\ge1/B$ for $B>1$, redistribute all mass above $B$ uniformly on $[B,3B]$. Every affected gate was already saturated and the first moment stays the same. Taking $B=10$ covers the actual experiment with action bounded by $30J_*$. A bound on mean energy alone would miss it.

The representation is [Williamson's known mixture of capped lines](capwaves-protocol.md). For any fixed $n\ge2$, a density $n(n-1)r(1-r)^{n-2}$ on $0<r<1$ for $R=1/W$ gives $\mathbb E\min(1,t/R)=1-(1-t)^n$, by integration. Zero and one can use constant $W=0,1$. Mixing these representations shows why an entire one-gate curve can be insufficient. The explicit continuous construction above removes the atoms for the stated mixture.

## What the split rules out

At fixed brightness, independent local meters have response probabilities $f(W)$ and $g(W)$ increasing with brightness. For independent copies $W,W'$,
$$
 \Pr(AB)-\Pr(A)\Pr(B)
 =\tfrac12\mathbb E[(f(W)-f(W'))(g(W)-g(W'))]\ge0 .
$$
This is the monotone-response version of [the anticorrelation comparison](capwaves-protocol.md). It assumes a stable split with one illuminated input and conditional independence of the local gates. A second input, changing split ratio correlated with the source, a shared threshold or detector dead time across the two gates requires separate treatment. For ordinary quantum optics with dark probability $q$, each marginal at equal splitting is $1-(1-q)G(.51)$ and both silent have probability $(1-q)^2G(.02)$. Inclusion and exclusion give the [four probabilities](capwaves-split.csv).

Run **python3 -B LocalExchange/capwaves.py**, seed 92014, in the [pinned environment](README.md#replay). [204 transmissions](capwaves-data.csv), [105 separate number cases](capwaves-integrals.csv) and [independent draws](capwaves-draws.csv) checked the integrals within $10^{-8}$ and frequencies within six sampling errors plus $10^{-5}$. The first sampler tried to initialize a uniform interval with an infinite endpoint for an empty tail. The retained sampler skips that operation for the unbounded case.

Use [two separate tests](capwaves-protocol.md) at combined risk .01. At 10,000 independent launches per arm reject the coherent mixture only when the lower accuracy exceeds its ceiling at the upper hit rate, with .0025 per binomial tail and .001 adverse allowance. On a fresh 2000 split trials require the upper coincidence rate below the product of lower marginal rates, using three one-sided exact tails at .005/3 each and .002 allowances. Lost trials count against each inference. Check blank exposures, recovery, independent gating, phase reference, split ratio, monitor law and timing independently. In [8000 simulations per loss level](capwaves-power.csv) both passed every intact repetition. At 5% missing only 11.39% rejected the coherent alternative. The split test still passed every repetition.

**Decision.** Rejecting the registered coherent comparison would be a test of a specific light and detection model. Even a whole attenuation curve can be reproduced with continuous incoming action and a different detector. The split comparison refutes independence for that alternative. It leaves coordinated thresholds open.

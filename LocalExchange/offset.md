# 62S · Why a prescribed phase misses the energy split

[Index](README.md) · [Prior work and test design](offset-protocol.md) · [Program](offset.py) · [Data](offset-data.csv) · [Protocols](offset-tests.csv) · [Leakage](offset-leak.csv) · [Replay](README.md#replay)

Build two lines with the same increase of total energy across the first link. In one, the memory takes 0.25 and the wave gains 0.25 in potential energy. In the other, the memory takes 1.25 and the wave loses 0.75. The net step is 0.5 in both cases, in units of the hopping energy. Can a phase measurement tell them apart?

Giving the memory a prescribed half turn gives the same source return, 0.454072, in both devices in the example below. Preparing the memory separately and letting it turn for the same length of time gives perfectly distinguishable states at one chosen delay. **Who sets the angle matters.** If the experimenter supplies it, the angle carries no information about the hidden split. If a free detector supplies it, the measurement is spectroscopy.

![A prescribed phase gives identical curves. A separate preparation and free wait let the two gaps produce different rotations](offset.png)

## An invisible energy shift

Use [62L](step.md) with a real flip $X$ on the first link. Write $P$ for the position projection onto sites beyond the first link and $B=|1\rangle\langle1|$ for the mark, with identity factors understood. Let $C$ be the hopping on just that link without the flip. In units $J=\hbar=1$ the Hamiltonian is
$$
H_d=F\otimes I+C\otimes X+aP+d(B-P),
$$
where $F$ contains hopping within each side, $a$ is the combined step and $d$ the bare bit gap. The two terms charging the wave and bit are $(a-d)P$ and $dB$. This is a pair of physically different models, with a common zero of energy.

The subspace $\mathcal R=\ker(B-P)$ is the span of the ready bit on the source side and the set bit on the far side. The crossing changes both indicators. Thus every $H_d$ preserves $\mathcal R$ and restricts to precisely the same Hamiltonian on it. A pulse starting ready stays there. If it leaves with probability $f$, the bit's expected bare gain is $df$, and its second moment is $d^2f$, even when every wave amplitude agrees. This settles the bare-energy question left by [the trine comparison](listen.md).

**Operational statement.** Start in $\mathcal R$ with arbitrary ancillary systems. Between intervals of evolution, allow any fixed interventions whose branch maps preserve that supported subspace and coincide there for both devices. They may depend on the entire previous record. Every history has the same unnormalized output state for the two devices, by induction through the common propagations and maps. Consequently the same final effect, even a joint effect, has the same statistics. This covers prescribed phases $e^{i\theta B}$, arbitrary extra time-dependent potentials proportional to $B$ with known identical coefficients, stopping the link, and reading the bit before adjusting the coupling. A phase comparison against an untouched external reference also agrees because even the restricted wave amplitudes coincide.

There are two ways to leave those assumptions.

* A physical device that implements a **local time translation** $e^{-i d B\tau}$ already has a control that acts differently in the two models. A controlled version on an ancillary reference would reveal the phase on the marked component by [ordinary characteristic function methods](half-turn-protocol.md). Freezing the contact alone still leaves the compensating wave potential active. To realize a local translation inside $\mathcal R$ one must isolate or undo the other contribution independently.
* Alternatively, with the first link paused, keep the wave at zero and prepare $(|0\rangle+|1\rangle)/\sqrt2$. This moves half the weight outside $\mathcal R$. Let the bit precess for time $t$ and test the state $(|0\rangle+e^{-i\pi/4}|1\rangle)/\sqrt2$. The probability is $(1+\cos(dt-\pi/4))/2$. At $t=\pi$ the two gaps give 1 and 0. At $2\pi$ both give 0.853553. A single chosen delay aliases gaps that differ by complete turns. The pulse supplies energy and probes a fresh device. It does not observe the amount on an undisturbed individual launch.

## Imperfect controls

For common controls, purify the input and keep a coherent record of any measurements. Let $\eta(s)$ be the first model's probability outside $\mathcal R$ during a protocol with a common time horizon. Since $(B-P)^2=I-\Pi_{\mathcal R}$, Duhamel's formula for the two propagators gives the following bound on the difference of any one event probability,
$$
|\Delta p|\le\min\left(1,\ |d_2-d_1|\int_0^t\sqrt{\eta(s)}\,ds\right).
$$
Indeed, bound the norm of the difference of final vectors by integrating the norm of the generator difference acting on the first vector. The pure-state trace distance is at most that vector difference. Common intervening unitaries preserve the estimate. For laboratory units the prefactor is the gap difference divided by $\hbar$. This argument assumes the same intervention even off the subspace. A small outside population can give a much larger interference signal. At a preparation angle 0.01 radian the [outside probability](offset-leak.csv) is about 0.0001 while the probability difference is about 0.020.

## Reproduction and test

Run **python3 -B offset.py** here. Direct propagation with 32 sites and a bit agrees with a distinct one-line exponential action to $10^{-9}$ in [50 random protocols](offset-tests.csv) at seed 621234, including the four joint outcomes of an adaptive two-reading test. In the left plot evolve for one time unit, apply the phase, evolve for one more and score return. The right plot uses a fresh isolated preparation. Unitary mode arrays implement the same intensity comparison.

Use 5,000 independent trials on each device for the fixed half turn and for the separate wait $\pi$. Reject any calibrated prediction if its rate differs by more than 0.045. With total systematic bias at most 0.01 per rate the four-setting sampling error bound is $8e^{-12.25}$. Independently calibrate preparation, pulses, timing, residual hopping during the pause, loss and readout. A difference in the first comparison challenges the common response or the controls. The second demonstrates extra access. The gap determines energy in calibrated units. The conversion to an action unit is still an input.

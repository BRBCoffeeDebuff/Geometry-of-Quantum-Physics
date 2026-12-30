# From a shortest wave to a single count

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-a-meter-remembers.md) · [Reproduce Notes 48G–48R](README.md#replay)

Send a pulse through an interferometer. One copy waits a tick. At one exit the two waves add. At the other they subtract. Put a detector at the first exit and ask three questions.

1. Which pulse shape best reaches this detector?
2. If it reports just one photon, did the source send just one?
3. Why should the detector ever receive an exact unit of action?

**A minimum over time answers the first question. A counterexample separates it from the second. The third remains open.**

## Draw the wave one tick at a time

Draw a row of arrows $u_1,\ldots,u_M$ for complex wave amplitudes. Put a zero arrow at each end. Give the pulse total squared length one. At the unused exit the amplitude at time $t$ is half the difference of the current arrow and the previous one. The fraction lost there is

$$
\frac14\sum_{t=1}^{M+1}|u_t-u_{t-1}|^2.
$$

To arrive as completely as possible, make this sum small. A smooth half sine does best. A classical calculation of light intensity and a quantum calculation for a single photon give the same result. The shortest conventional proof diagonalizes a tridiagonal matrix with diagonal $1/2$ and off-diagonals $-1/4$. Its lowest cost is $\sin^2[\pi/(2(M+1))]$.

![The best pulse and the companion wave it can conceal](collectone.png)

At eight input times the best photon reaches the detector with probability **96.98%**. Reverse the sign of every other arrow and the new wave nearly vanishes there. [Add a photon in this second wave](collectone.md). The chance of counting exactly one is still **94.15%**. Both numbers approach 100% on longer pulses.

This is the project's time-distance idea in a testable form. The quantity minimized is the sum of squared changes of an envelope. The early copy and the delayed copy both contribute, and a source must actually prepare the optimizing shape. This finite difference cost is tied to this interferometer. The [minimum energy filling of a surface](what-a-meter-remembers.md) answers a different optical question with its own frequency weights. Neither gives light a measured shortcut through spacetime.

## What the clock can recover

First change the relative phase. On a single launch all the photons see the same setting.

* At eight times with a common internal state, [three random phases](pairalarm.md) raise the worst probability of exposing a pair from about .09% to 13.45%. For three hidden photons [four phases](manyalarm.md) guarantee at least 3.125% over all lengths.
* [Varying phases between time slots](slotphase.md) raises the triple guarantee to 12.5% if the internal state is common, and 6.25% for unrestricted internal states. A hidden exchange of labels survives the randomization.
* [Two yes/no detectors](onein.md) at the watched exit bound the probability of one photon at the entrance. Replacing the delay by independent 50% loss can certify singles when there are none. Control calibration, not only data volume, matters.

Now keep the clock. Color alternating times differently. A photon launched at any time has one route to each color. Give the delayed arrivals of each color their own random sign. There are four settings. [Products of opposite-color counts](paritytime.md) give the true incoming pair moment. [A subtraction of two triple counts](parityfour.md) gives the third moment. The geometry saves the work of reconstructing each possible wave.

At four photons the record matters in a new way.

| Observations at one exit | What can remain unknown about the incident single-photon probability? |
|---|---|
| Total number, all phases | [Zero versus 40%](onein-proof.md) already with at most two photons and hidden labels |
| Even and odd counts, all phases | [Up to 12/55](parityfour-proof.md) at a four-photon cap, one internal state and seven or more input times |
| Every time and count, a complete mask scan | Unique under a finite cap and a single internal state, with potentially large noise amplification |
| The same full time record, two unobserved polarizations | [Zero versus 4/30](fullclock-proof.md) already with three input times and at most four photons |

These are different pairs of preparations with stated restrictions. Only the odd/even example claims the indicated maximum. In the final example the complete probability table at **each** exit agrees. Record the two exits together and the difference comes back. A proposed [310-launch test](fullclock-check.md) compares 6.852% with 15.60% for a single registered photon across both outputs at 90% efficiency. This is an ordinary quantum-optical prediction, conditional on specific calibrated mixtures.

## Who put the unit in?

Replace an outside force by two waves that can trade energy. A useful drawing is a sphere. Height gives their imbalance. Small rotations near the pole and near the equator make different changes. In [a finite store](finitering.md) a wave can return almost perfectly after a large average energy transfer when its initial uncertainty was even larger. [Projecting the area swept by two turns](latitude.md) predicts how much coherent memory a three-way recovery needs. Storing just the average starting split misses this effect.

A [coherent comparison](twopay.md) of two choices of transfer gives a lower limit on their combined squared error. A more direct question is how often exactly one unit moves. Set a passive mixer to exchange the fraction $1/N$ of the intensity, with $N$ excitations shared between its two inputs. Count the receiver before and after. An empty receiver gains one on average, but the **best probability of a net gain of one** over all starting splits is [$(1-1/N)^{N-1}$](onemove.md) for $N>1$. It approaches 36.79%. A complete swap can give a sure step if the two initial numbers differ by one. That preparation supplies the step.

Here $N$ counts excitations in an assumed quantum model. [Note 12](../PhaseRouting/README.md) uses $N$ for continuously scalable action. Replacing one with the other would insert the answer. A dimensional scale, an individual outcome rule and a stable record are still needed.

## What a boundary would have to explain

A proposed holographic description must say which boundary variables survive and how to recover a physical prediction from them. A time sequence of intensities, even with ideal photon counts, can lose correlations present in the pair of outgoing fields. This tests one concrete optical encoding. It places no restriction on a gravitational theory with a different dictionary.

| Assessment | Result |
|---|---|
| Proof | Under passive optics we have exact recovery conditions, sharp conditional bounds, and explicit incompatible input laws with identical restricted records. |
| Simplicity | The sine minimum, projected area and two-color clock give short explanations. The exchange calculation still requires the usual quantum state space and boson rule. |
| Independent physical assumptions | The source ensemble, phase control, vacuum ports, transfer map, occupation ladder, counting probabilities and calibration remain inputs. No experimental data were used. |
| Predictive difference | None from standard quantum optics. Conditional instrument failures could reject the preparation or response assumptions. |

**Next experiment in the mathematics.** Keep the same one exit but preserve its wave until different times can interfere again. Compare a coherent optical reconstruction against the complete timestamp counterexample. Price any recovery by the light thrown away, the timing reference, finite precision and the required aperture. A universal unit of action would still require a mechanism outside this inference calculation.

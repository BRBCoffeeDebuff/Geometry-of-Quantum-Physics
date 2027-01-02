# Who kept the phase?

[One pulse](../ONE_PULSE.md) · [Previous guide](one-payment-many-sizes.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine sending a pulse through two paths and bringing them together again. Just before the paths meet, a coin toss decides whether to reverse one wave. The receiver guesses the toss. On a separate, randomly chosen set of launches we divert the pulse to a detector that simply says whether it saw anything.

**What can those two rates tell us about the pulse?** Try predicting whether a receiver that guesses perfectly must have received light that would make interference fringes on its own.

## A one-bit trick

Start with one photon spread equally between the two paths. An ordinary mixer can turn the two relative signs into two separate output ports. Its arithmetic is simple. Two equal amplitudes add at one exit and cancel at the other. Reverse one sign and the exits trade places.

Now let the source toss a separate coin first. On heads it reverses a path and tells the receiver it did so. The receiver undoes that reversal before looking for the new one. It still gets every answer right. An observer with no access to the first coin sees the two fringe patterns added with equal weights. They cancel down to a flat average.

![The same perfect decision can come from the pulse alone, a tag or entanglement. An uncorrelated mixture loses the advantage.](singleblock.png)

The [calculation with the memory included](singleblock.md) shows what we can still infer. Count how well a receiver could do with **only the part containing one photon**, including the information it had already stored. Score a right answer as +1, a wrong answer as −1 and every other photon number as zero. The two observed rates can put a lower bound on the best possible average of that score, even though we never read photon number in the guessing experiment. An independent receiver would make this a test of the pulse itself.

## Why turn down a detector?

A perfect yes-or-no detector always says yes to one photon and also to three. Give each photon a 35% chance of getting through to it instead. One photon lights it up 35% of the time. Three give three chances, so the light comes on about 73% of the time. Throwing away some recorded clicks would lose that difference. The attenuation has to happen before detection.

Here are results from a single simulated source, with independently chosen monitor designs. The phase guess is correct **98.18%** of the time. Count all launches, assigning a fair guess to silence or a double detection.

| What we monitor | Chance per photon | Click rate | What these nominal rates imply under the model |
|---|---:|---:|---|
| Path whose sign changes | 80% | 34.25% | [Coherent laser mixtures](phasesign.md) could guess at most 96.83% correctly. |
| Same path | 35% | 14.99% | [At least 30.85%](oddcount.md) of launches have one photon on that path. No limit is set on the reference. |
| Both paths together | 35% | 34.85% | [At least 22.62%](wholeturn.md) have one photon in total with sixteen perfect common turns. |
| Both paths together | 10% | 9.96% | [At least 89.13%](faintmonitor.md) have one photon in total with sixteen calibrated common turns. The [score above](singleblock.md) is at least .769. |

Why the extra turn? For the last two experiments we privately rotate the phases on both paths by the same random angle before encoding the sign. The angle between the waves stays fixed. The angle between a completely empty pulse and a pulse of sixteen photons advances sixteen times as fast. With sixteen equally spaced settings those two components can land back in step every time. A bright pulse can exploit this coincidence. [Uneven angle spacing](uneventurn.md) cannot eliminate all close returns if arbitrarily large photon numbers and a suitable reference are allowed.

A 10% detector sees sixteen photons at least 81% of the time. That is a large price for the source to pay when the observed rate is below 10%. The proof combines that fact with bounds on just the first fifteen harmonics of the private rotation. The source in the calculation actually emits one photon with probability .994. The gap measures the remaining uncertainty about an unknown source.

## What changed from the time experiment?

We started by asking whether the meter in the [previous guide](one-payment-many-sizes.md) really saw the assumed wave. [Two counters and a mode sorter](twocounters.md) can check that premise in principle. At the proposed tolerances, a hundred million monitor trials still gave only 9.1% simulated power for the payment comparison.

[Choosing the target after the early readings](lastsign.md) brought a simpler explanation. At the example early rates, a meter restricted to one common positive jump size incurs at least .48582 squared error even if someone tells it the answer at the end. Adding the optical information raises the floor to .48912. The variable meter scores .47266. Most of the advantage comes from having to commit before the choice. A separate [shutter test](latemonitor.md) missed a deliberately added sign leak in all 15,000 simulated repetitions at its primary setting. We retired that sensitivity claim.

## How far does the geometry take us?

* **Time and distance.** Adding two wave components and bounding the length of an error vector replace a fit to an entire brightness distribution. The shortest conventional calculation uses exactly the same vectors, squared amplitudes and binary state discrimination. It gives the same predictions. The calculated distance concerns distinguishability of possible histories. It gives no evidence that light traverses a shorter spacetime path.
* **Boundary and holography.** A receiver can use a relation between a pulse crossing a boundary and a record already inside. An intensity record alone omits that relation. Here even a classical bit can restore it. The example helps specify what a proposed boundary description must retain. It supplies no gravitational duality.
* **Costs and assumptions.** The last comparison uses two measured rates, a trusted sign, random switching, a private common turn, fifteen harmonic bounds and a lower bound on detector response in every relevant mode. The unknown state and memory can be arbitrarily large. We assume quantum number sectors, their phase law and the detection rule. No waveform or intensity distribution was fitted. A physically independent receiver is a further premise for attributing the result to the pulse alone.

All the example rates are predictions or simulations. With two million launches per arm, the 89.13% nominal limit averages about 86.6% after statistical and calibration allowances with complete logs. Even one missing record in a thousand can matter. The [registered comparisons](faintmonitor-protocol.md) specify how to score them.

**End-to-end decision.** We have a way to test part of the source assumption within ordinary quantum optics. We still lack a geometric derivation of one physical click, a universal action unit or the source dynamics. The [next experiment to analyze](../RESEARCH_PLAN.md) asks whether exchanging the paths can reveal where the phase was stored without trusting the receiver.

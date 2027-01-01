# What counting erases

[One pulse](../ONE_PULSE.md) · [Previous guide](a-choice-before-the-end.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Can an accurate early reading make the final answer worse?** Yes. The question is whether the detector preserves a useful phase between alternatives involving different numbers of photons.

Suppose there are just two possibilities for a pulse containing 943 photons.

| Early | Late | Total |
|---:|---:|---:|
| 710 | 233 | 943 |
| 711 | 232 | 943 |

The receiver can put away the first 710 the same way in both cases. In one alternative it holds nothing more. In the other it holds one extra photon. The two alternatives can remain coherent if no record says which one occurred. When the rest arrives the totals agree, so their amplitudes can interfere. An exact record of the early count removes this opportunity, even if nobody looks at the record.

The numbers above refer to a proposed [controlled test](twonumbers.md#what-survived-the-direct-checks) using a deliberately prepared superposition. With one particular final reading, removing this coherence raises the calculated error from 1.33 per million to 7.20%. We have not run a physical experiment.

## What if the number can be anything?

The [previous result](memoryprice.md) applied to a receiver that recorded the early count before saving a qubit. We found the best compromise it could make among the possible endings of a weak light pulse. There is a way to improve on that compromise.

Group neighboring counts into pairs. For example, 710 can be used with 709 or with 711. When a detector uses 710 in the first pair, it has to leave enough for the next. The apparatus divides the probability available at each count between those two possibilities. The only ordinary message says which pair and which of three settings to use. The qubit carries the two coherent alternatives.

![Each possible early number shares its probability between two pairs. For a narrow band of source powers this gives a smaller limiting error coefficient.](neighborchain.png)

The effect is like a change of odds. For a given pair, learning the final total changes the relative weight of the two alternatives. Their interference lets the receiver take advantage of that change. The early operation was fixed before the late light arrived.

The [complete calculation](neighborchain.md) uses three quarters of the light early and a signal averaging 0.463 photons. The receiver has a single memory with two possible charges. When the comparison light becomes very bright, the device removes about **46% of the leading extra error** caused by limiting the memory to a qubit and recording the early count. We have proved a strict improvement for a narrow interval of signal strengths. This leaves open the best possible coherent receiver.

**Why this is a mathematical result for now.** To prove the comparison we allowed the receiver to guess on unusually low and high counts. Even at 131,072 mean reference photons those counts still account for roughly 4% of the example. The advantage is a limiting result. The proof does not extend to the half-photon source from our earlier test.

## What this tells us about geometry

The relevant geometry is the relative phase of two alternatives that can reach the same final state. A reference that maintains phase throughout the pulse is a physical resource. Randomizing the phase separately in the two portions removes the effect.

This model already gives meaning to storing zero or one photon. It cannot explain the size of a photon by assuming those options for the memory. Our [continuous wave action](what-one-delay-fixes.md) is still free to rescale. The next question is whether a phase comparison can force a discrete amount, or whether it only fixes an observable difference between two amounts.

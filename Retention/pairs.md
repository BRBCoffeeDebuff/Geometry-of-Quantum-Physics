# 31S · What two short pulses tell us about the first instant

[Research record](README.md) · [Proof, failure cases and experimental design](pairs-proof.md) · [Prior work](pairs-protocol.md)

Send a flash through a device with no power source. Half eventually comes out of the port you are watching. How much could come out in the very first time slot? If this is all we know, the answer is half.

Now split the same energy equally between two consecutive light pulses. The pair lets **80%** through. Reverse the second wave and only **20%** gets through. Keep the device and input mode fixed throughout. The two waves can affect one another because a little of the first is still coming out when the second arrives.

**At most 22.991% of the original single flash can come through in the first slot.** Over 27% has to come through later. These measurements force a delay even if we know nothing about the length of any path inside.

![The ordinary prediction formula requires a device that doubles power at one frequency. Passive finite devices approach the lower prompt limit while preserving both pair readings.](pairs.png)

## The tempting wrong answer

There is a familiar way to maximize the portion that cannot be predicted from earlier waves. It gives 32% here. Look at the red curve. At its peak the device would have to double the power of a steady wave. Flattening that peak by hand fails too. Only 40.56% of a single flash would then get through in total.

We can instead hold the two observations fixed and insist that power stays below or at 100% for **every** frequency. This gives the green curve. There is a subtle cost to hitting the limit exactly. A second causal port would have to stay completely dark across a whole band and yet respond at other frequencies. For a causal, stable device in this model that is impossible. Finite devices still get very close. With a maximum delay of 1,024 slots the first fraction is 22.936% and the remaining energy is fully accounted for.

## What an instrument can do

We don't have to wait forever to see what escaped. In the first setting, count the light that has already come through. In the reversed setting, count light that has already left by a separate rejected port. In the third, send a single flash and count just the prompt light. Keep every launch. If each of the first two readings is at least 80% of the input, the prompt fraction cannot exceed 23.1%, using a deliberately rounded bound. The [test](pairs-proof.md#finite-measurements) weakens this limit automatically for late or missing records.

The device must start empty and respond the same way at all times. The first slot begins at the earliest allowed arrival of a calibrated pulse. This calculation works with classical light. A single photon in the same pulse modes has the same probabilities under the usual quantum measurement law. The geometry helps rule out certain timing records. It does not tell us which photon is detected, how much action it carries, or whether the delay arose from storage or travel.

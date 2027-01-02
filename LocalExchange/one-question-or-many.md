# Why the last question matters

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-bit-buys.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine a hidden compass needle that answers yes whenever it points toward a detector. The first reading can change the needle. Give the mechanism every advantage, including knowledge of the preparation. How far must it be able to turn?

It depends on what we ask afterwards.

| Question the device has to answer | What geometry forces |
|---|---|
| [Does the original preparation pass again?](rim.md) Ignore the first sign. | 45° suffices for the entire return curve with full preparation knowledge. |
| [Can it fit one fixed pair of axes?](onepair.md) Keep both signs. | Some pairs rule out a 60° limit. No individual pair rules out 68.38° if the device is built for that pair. |
| [Can it answer any later axis chosen after the first sign?](freeaxis.md) | It needs 102.55° of reach, rounded. A construction attains the exact bound. |

These are worst-case angles on a sphere of hidden states. They do not say that light turns through those angles, or that a clock records those amounts.

## The simplest experiment

Use a first analyzer along north and a last one along east. Prepare a state 30° from south toward east. Some arrows giving north on the first question already point so strongly east that a 60° turn cannot change their second answer. Count those arrows by integrating over half a spherical cap.

![A single pair can test a limited range of turn caps. Classical minimum joint rates exceed the projective prediction at three selected caps.](onepair.png)

The result is at least 3.753% double positives in the capped model. The standard calculation gives half the first positive rate, or 3.349%. [The experimental design](onepair.md) includes all launches. It would test a specific device if we had independent evidence for the movement limit and the hidden preparation.

## Why freedom to ask a different question matters

A fixed pair tells the device which boundary to cross. If the last detector can face in any direction, the same outgoing arrows must answer every possible question. In this model the frequencies then determine an entire distribution. The most difficult case comes from a rare first sign. Most of the incoming arrows pointing that way are crowded near one edge. Supplying the opposite part of the new distribution sets the [102.55° bound](freeaxis.md).

A [finite test of a 90° limit](wedge.md) uses 159 possible final settings. It works mathematically but the gap is only 1.60 rewards per million launches. We would prioritize the simpler experiment if an independent physical limit were established.

## What the geometry has and has not explained

The continuous sphere and the hemisphere rule let us reason about what information and movement a hypothetical instrument would need. The conventional answer is still the product of two squared overlaps. It uses fewer assumptions. An angular cap remains a choice about a hidden device. The next research step is to drop that choice and examine smooth changes across the boundary between answers.

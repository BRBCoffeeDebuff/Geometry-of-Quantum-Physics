# 39P · One sign or a whole range of strengths?

[Short guide](one-signal.md) · [Prior work and comparison](pilot-protocol.md) · [Proof](pilot-proof.md) · [Phase reference](pilot-sign.md) · [Checks and experiment](pilot-check.md)

**One unknown pulse cannot reliably supply the information we gave the classical controller.** Even for a single known shape we can say exactly how many preparations suffice for one carefully defined task.

Imagine a wave that pushes one way for half a second and the opposite way for the other half. Multiply it by an unknown number between $-1$ and $+1$. Its best [minimum-cost reply](encode.md) scales by the same number. All we need to learn is that one signed strength.

Let the source send identical coherent optical signals carrying this number. At full strength each signal carries **one photon on average**. The receiver has a perfect phase reference and may examine the complete signals together. It has to choose a classical return waveform. We charge the same energy price as before and ask for an average excess cost of at most 0.0001 **at every strength**.

| Number sent | Result |
|---|---|
| Ten | Every measurement exceeds 0.000101122 at some strength, even with unlimited storage. |
| Eleven | One phase-sensitive measurement and 32 possible replies keep the mean below 0.000098869 everywhere. |

![The staircase maps a noisy reading to one of 32 answers. The worst mean cost drops below the target for eleven identical preparations.](pilot.png)

## Why the steps help

The measurement gives an estimate with a little random scatter. A reading above one cannot be the true value. Even inside the allowed range it helps to pull the estimate gently toward the middle. At eleven preparations, using the raw value costs about 0.000106 extra on average. A small [lookup table](pilot_cert.py) brings the cost below the goal. The five bits here select a different library from [the earlier controller](message.md).

How can we rule out **every** cleverer measurement at ten? It suffices to pick nine possible strengths. Each gives a different optical state. The states overlap. A measuring device must preserve the consistency of all nine overlaps before it produces a record. The [proof](pilot-proof.md) uses their nine-by-nine table to bound how far at least one answer must wander.

## A simpler question that gives a different answer

Suppose the strength is known to be full and only its sign is hidden. With the ideal reference, a single preparation now suffices in mean. With an equally bright reference pulse and no independent phase standard, it fails. Interfere these two waves. One output goes dark, and the other sometimes gives no click either. In the [ideal balanced experiment](pilot-sign.md) this happens about 13.53% of the time. On those launches the best reply for squared error is silence. Guessing a sign doubles the mean penalty.

## What changed

The earlier processor could read its input precisely. We have replaced that operation by a conventional quantum measurement, assumed the probabilities of its records and used a powered source for the reply. These results illustrate a limit of a geometric explanation. Distances tell us how much a wrong answer costs, but the state overlap and measurement law enter separately.

Eleven means eleven preparations at the specified brightness, not eleven photons counted, eleven bits, or eleven periods in a new time dimension. A brighter coherent carrier could supply the same information at once. The average criterion permits bad individual launches. No finite number can guarantee the specified error on every launch. Nor have we established that a receiver can access a complete field mode by the instant the physical pulse ends. These calculations make no prediction outside standard quantum mechanics.

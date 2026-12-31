# What has to pass from one part of a light path to the next?

[Research plan](../RESEARCH_PLAN.md) · [One signal](one-signal.md) · [Previous guide](what-the-switch-keeps.md) · [Reproduce the six studies](#replay)

**A phase angle is an economical way to remember a delay. A count of positive paths can give a square and still fail to explain interference. Neither result tells us why one detection transfers a quantum of action.**

## Try ten turns

Imagine ten people independently choosing an hour on a clock. Add their choices around the dial. A wave can keep the sum by turning its phase at each station. At the end, combine it with a reference wave. If the phase agrees with the reference the difference of the two output powers is large and positive. Half a turn later it is large and negative.

Give a rival device a choice of four marks to pass to the next station. Each station can have its own rule for which mark to send. How faithfully can the final reader follow the wave?

![Four marks gradually lose the relative phase.](freshphase.png)

For a particular reference and equal input power, score the normalized output difference times the expected cosine. Ideal waves score **0.5**. The best chain carrying four possible marks scores **0.27743**. This is an exact mathematical comparison. A proposed test takes one bounded reading per launch. A twelve-mark dial keeps the exact sum on this grid. An ordinary wave can do it for arbitrary angles.

The two simplest descriptions of the wave are one continuous angle and a pair of rotating sine and cosine coefficients of fixed length. The second makes recombination easy. Conventional wave optics and quantum mechanics already use it. A cost in distinct labels is not a cost in energy or a comparison of how many bits a classical field and a photon can transmit.

## Why a square is only half the story

There is an attractive explanation of squares in the geometry of histories. Count the paths that arrive at a place and those that leave it. If the two counts agree, multiplying gives a square. In a long symmetric network this really happens. But a detector that measures the **difference** between waves can go dark even when both contributions are bright. Counting more positive connections between the same two coordinates cannot do that. [Five inputs](darkseam.md) force an error of at least 10.35 percentage points at one of them. Allowing a larger memory changes the question.

| What the proposal allows | What the calculation says |
|---|---|
| [Continuous delay with 32 labels](delaypolygon.md) | Over 16 periods any fixed jump rates give a score at most 0.2285. |
| [Digital delay with 32 labels](stepfringe.md) | The full curve can be copied at 32 steps per turn. At 128 steps over each of 16 turns any fixed stochastic step gives at most 0.329. |
| [Fresh independent choices](freshphase.md) | Different rules at every station still give a sharp memory cost. A known one-bit experiment already demonstrates the underlying idea. |

These are **different experiments**. The last avoids an identical-operation premise but requires control over what passes between stations. Giving the final reader access to earlier choices invalidates it.

## What the surface must remember

In the [surface calculation](what-the-switch-keeps.md), the minimum cost of filling in a wave history on a disk measures how far a switch moves light in frequency. A physical switch must also supply the energy for each move. For a store starting four frequency steps from either limit, the [nine-colour example](energywalk.md) asks for impossible transfers in 12.16% of 64-pulse trains. Checking only the ending balance catches 9.40%. Some histories overspend and pay the money back.

For the best possible resemblance of the whole wave there is even a [price for not knowing when the train ends](lastpulse.md). A forward rule using one list of weights achieves the best limiting fraction of the informed benchmark. This does not require influence from the future. Both absolute overlaps eventually go to zero.

The boundary record needs to carry whatever affects the next measurement. That may include available energy as well as phase. A smooth mathematical filling by itself supplies neither a physical storage law nor a universal unit of action. No result here requires a shorter path through spacetime or establishes a gravitational dual.

## Replay

From the repository root with the [pinned dependencies](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_phasecarry.py
~~~

Notes 53U–53Z start at commit c68ac36145aa0f95a57a1160588cf11148e1ea7a. The clean replay regenerates 19 tables and six figures byte for byte, using the [earlier spectrum](gateclock-target.csv) for the energy studies. Each linked study leads to its proof, comparison with prior work, experimental limitations and code. All evidence in this series is mathematical or simulated.

# 38C · A good distance can give a bad detector rule

[Current argument](chain.md) · [Before calculation](blank-protocol.md) · [Proof](blank-proof.md) · [Numerical checks and test design](blank-check.md) · [Index](README.md)

Imagine a detector that must decide by noon whether to leave its display blank. Compute the least cost of finishing the wave in all allowed ways after noon, keeping the past fixed. [38A](earliest.md) showed how to read that number **at noon**. It is tempting to turn this cost into a probability. With zero background, arrange that zero cost always gives a blank, and that each additional unit of cost multiplies the chance by $1/e$. A complete coherent pulse and an ideal photon counter have exactly this familiar exponential relation in photon units.

**This extension to a deadline fails.** Stretching the pulse about noon preserves the cost if we keep its action fixed. Changing anything after noon also leaves it unchanged. In the specified traveling-wave quantum theory any one yes-or-no detector with both exact properties on every coherent wave gives the same probability on every input. Even allowing occasional false alarms leaves this obstruction in place. The proof uses known facts about the vacuum and gives an elementary version for this one channel.

## Four settings suffice for a particular calibration

Prepare weak pulses in one mode, differing only by quarter turns of phase. Average the two opposite signs in each pair. A detector sees the pulse but gets no message about which pair was chosen. The first pair has nothing before noon. The quarter-turned pair has a precursor. These are separate preparations planned ahead. Changing a future setting cannot produce that precursor retroactively.

| What would the counter report? | First pair minus turned pair, in percentage points of blank probability |
|---|---:|
| Proposed exponential, with the chosen phase calibration and efficiency | at least 6.591 |
| Any fixed quantum measurement passing the vacuum check | at most 3.297 |
| A fixed past quadrature with a simple acceptance window, at nominal background | 0.245 |
| A phase-insensitive test on the whole pulse | 0 |

The prepared mean excitation is 0.15. The vacuum must give a blank at least 99.8% of the time. Opposite signs cancel much of the information a receiver might have used. The remaining phase information is particularly hard to read if a receiver must almost always leave the vacuum alone. This second argument even allows the quantum measurement to wait for the whole pulse. It requires no exact symmetry under stretching.

![A four-phase contrast is large enough at the chosen calibration, but 50 percent efficiency loses the margin for systematic error.](blank.png)

The table and figure give predictions. There are no measured counts. The proposed 96,100-launch comparison needs exceptionally accurate pulse preparation. Half efficiency or a stronger demand for phase accuracy defeats this design at its stated precision. A box given the preparation label can easily simulate the proposed law with a random number. Such a box fails the common-instrument condition.

## What survives?

[The distance](../ActionScale/overlap.md) still describes how well an experiment tailored to **two known waves** can distinguish them by a deadline. [The rotating memory](spiral.md) still evaluates a quadratic score on a calibrated wave trace. Neither observation licenses identifying that score with the probability of one universal detector event. The simplest move is to drop that identification and ask what a receiver sensitive to a few specified pulse shapes can achieve. The shape and vacuum noise then become explicit parts of the apparatus.

# 33O · Read the bins without fitting a detector

[Research record](README.md) · [Prior work and frozen tests](bins-protocol.md) · [Proof](bins-proof.md) · [The single peak](onepeak.md)

Imagine two people writing down readings from the same pulse. The first must finish halfway through. The second can wait until the end and can use what the first person wrote. Do we have to trust that the readings respond linearly and have perfectly bell-shaped noise?

For the **quantum bound**, we can drop both assumptions. Keep a calibrated coherent source and a known list of pulse amplitudes. Round each reading to one of 25 fixed levels. Even a nonlinear meter that saturates has to respect a limit on what those lists can say together.

![The sign comparison falls below the quantum upper bound. The 13-bin and 25-bin comparisons exceed it under the undisturbed classical model. A conservative guarantee requires hundreds of millions of launches.](bins.png)

## An experiment on paper

Use the continuous peak of [33N](onepeak.md). Keep the receiver fixed and change only the amplitude. Include vacuum and both signs of one eighth, one quarter, three eighths and one half. Keep both numbers from **every** launch. Round to the nearest quarter unit between −3 and 3. Include readings beyond the range in the end bins. Fix the output assigned to a missing reading before the experiment.

For each amplitude, average the early and late scores. Use the [specified weights](bins-test.csv) to measure how strongly the means change when the sign changes. Subtract the mean squared readings on vacuum. This last step prevents a large amplifier gain from masquerading as extra information. The [proof](bins-proof.md) gives the precise normalization and the worst possible error of using only eight nonzero amplitudes.

| Record model | Predicted statistic |
|---|---:|
| Any fixed causal quantum instrument on the specified coherent pulses | At most 1.917120 |
| Classical recorder giving simultaneous undisturbed access to both finite noisy filters of 33N | 1.974513 |
| Same classical recorder, keeping just a sign per reading | 1.264119, below the corresponding sign ceiling of 1.917005 |

No model of the quantum receiver's noise went into the first number. The second still specifies a particular jointly Gaussian classical record. A classical device that disturbs the field could score much lower. A large value would first require checking that the source sent only one copy, its amplitude was accurately known, the early answer was actually fixed on time and the apparatus had no side information about the preparation. A small value does not by itself certify a quantum mechanism.

## The price of allowing arbitrary detector behavior

The primary design calls for **281,564,133 independent launches** under a conservative distribution-free guarantee. With the [specified allocation](bins-test.csv), compare the statistic to 1.9458165, allowing .005 systematic error in the complete statistic. Above the unrounded midpoint rejects the specified quantum model. Below it rejects the specified classical recorder. Each error probability is at most 1% under its own hypothesis. Equality is inconclusive. Both models can be wrong. The [table](bins-data.csv) gives the unrounded working numbers.

The earlier design's 630,356 launches do not suffice for this guarantee. The weights amplify small differences between frequent readings. We traded strong assumptions about the meter for a costly estimate. The launch count is sufficient and may greatly exceed what a better analysis needs. The count is a reason to improve the design before proposing a laboratory run.

A sign loses the gap. A coarse amplitude comparison with only two nonzero probes has too much worst-case interpolation error even with 25 bins. The seven-preparation variant needs fewer launches than the primary nine in this calculation. All twelve variants are retained as designs. There are no measured data.

## What changed

A quantum prediction for a pair of written records can now be checked without assigning a probability density to the readout or deciding what a microscopic click means. The prediction still depends on ordinary quantum mechanics of the input, the coherent-state geometry and quantum measurement compatibility. This study gives a way to probe those assumptions together. It does not derive why an individual outcome occurs.

[Predicted frequencies](bins-distributions.csv) · [Numerical stability](bins-grid.csv) · [All cases](bins-data.csv) · [Code](bins.py) · [Figure code](bins_plot.py) · [Replay](README.md#replay)

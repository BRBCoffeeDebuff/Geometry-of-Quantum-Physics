# 38F · A detector can remember a pulse that is already over

[What the clock explains](chain.md) · [Plan and known results](memory-protocol.md) · [Proof](memory-proof.md) · [Experiment and checks](memory-check.md) · [Index](README.md)

Give a light detector one second to listen. On some trials, play a pulse that goes up for one second and down for one second, finishing just as the detector opens. On the remaining trials leave the field in vacuum. Keep the source settings hidden. During the listening second the mean signed field is zero in both groups. In the coherent-wave model even its full local quantum statistics agree.

**A fresh receiver confined to that second cannot tell which group it is in.** A receiver that was already taking notes can. Our calibrated [two-template detector](filters.md) works with an integrated history. For the pulse in this example, its predicted blank rate falls from 84.60% to 71.81%. This is a difference between two ways of listening, both consistent with ordinary physics. Nothing travels backwards in time.

![An early bipolar pulse has zero drive but a nonzero integrated trace inside the listening window. A balanced template needs less historical information for a signed comparison.](memory.png)

## How much of the past matters?

The integration weights the past by the inverse square root of its age. Even a very old pulse leaves a small trace. No finite start time works exactly for every possible input and a nonzero template. But choosing the template well makes a big difference.

Imagine estimating one signed match from a perfect recording of the raw field. Limit the action of the unknown input to one unit. The table gives the smallest possible **worst-case squared error**, allowing even nonlinear analysis of that recording.

| Raw field recorded | Simple arch template | Same arch weighted by time from its center, then normalized |
|---|---:|---:|
| Just the listening second | .40438 | .04411 |
| One extra second before it | .13066 | .000813 |
| Seven extra seconds before it | .02734 | .00000642 |

The second shape has equally weighted positive and negative parts. A distant signal leaves almost the same offset across this short window, so the two parts almost cancel it. With a long recording, doubling its length cuts the first squared error roughly in half and the second to one eighth. These errors describe matches of known mean waves. They are not probabilities of incorrect single-shot quantum decisions.

## Why this connects to the boundary picture

Specify a weight along the edge of a sheet and minimize the interior slope cost. Restrict the weight to the part of the edge where the receiver can listen. Solving for the best weight is exactly the boundary problem in the [proof](memory-proof.md). Moving the start of the recording adds a calculable amount of information. The auxiliary sheet makes the dependence on the past explicit. Its mathematical interior supplies no evidence of another physical time dimension.

The previous [energy bound](budget.md) survives with a clearer interpretation. The window there belongs to the history of the pulse. A receiver making the exact comparison would need earlier data or equivalent stored information. An ordinary field measurement switched on only inside the window is a different experiment.

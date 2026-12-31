# What can one path announcement prove?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-a-record-selects.md) · [Replay](#replay)

**A test can certify that a named path has the wave and that the other paths are empty.** It needs access to the wave after the announcement. A second assumption about later interactions tells us when that answer will persist. Neither step derives an irreversible click or a universal unit of action.

## The smallest experiment

Split a wave equally into three paths. Keep a meter’s answer and send the outgoing wave to an independent checker. If the meter names a path, test that path. If it says “unchanged”, reverse the splitter and test whether everything comes back into the original mode. Count misses per launch. The checker needs a trusted switch and access to the stored wave. An absorbing screen alone cannot perform this experiment.

Suppose the meter names a path on half the launches and both kinds of answer pass 99% of the time. We can put the mean squared movement of its three conditional path probabilities between **0.3234 and 0.3434**. The price of an ideal meter that reveals the path half the time is **1/3**. [The label test](labelaudit.md) needs no table of probabilities for individual messages. This sharp lower bound is compatible with a whole interval of interference readings.

Why price movement at all? The [geometry of a time history](jumpcost-proof.md) gives the leading action a separate wave would have to spend to write those changing probabilities at high resolution. Fix the height calibration, the exact writing rule and the measurement schedule before making that interpretation. The audit itself needs none of that equipment.

## Can a partial answer pass?

The [previous chapter](what-a-record-selects.md) compared occasional complete revelation with always ruling out one path. Either reduces average interference by half and the output light by itself cannot distinguish them. The second saves half the price at equal illumination. We can expose the difference by choosing the optical check after the report.

![Two meters identical at a fixed output separate when a report chooses the setting](unusedport.png)

Pick one path at random according to the reported shares. Put that path aside and recombine the other two. Monitor the output that is dark for equal, aligned inputs.

| Meter | Fixed arm set aside | Arm chosen from the report |
|---|---:|---:|
| Occasionally reveals the whole path | 1/6 | 0 |
| Always rules one path out | 1/6 | 1/4 |

For the second meter, the remaining half of the light meets an empty arm. Half of that half goes to the monitored output. This version needs calibrated probabilities. The simpler yes-or-no check above uses just a sealed declaration.

## What can break the inference?

| Change one premise | Result |
|---|---|
| [59G · Use the report to choose a setting](unusedport.md) | The unused fraction limits the price saving for aligned pure amplitudes. Sign flips defeat that particular inequality. |
| [59H · Change the illumination](unequalport.md) | A tiny unused fraction can hide a much larger saving. The square-root error exponent is sharp. |
| [59I · Allow unknown phases and unread information](mixedport.md) | A second setting that recombines all paths restores a sharp bound near darkness. Exact darkness forces an unchanged wave or a definite path for three or more paths. |
| [59J · Increase the leak](pricegap.md) | A second inequality and a rational example put an eight-path minimum between 0.069568 and 0.070516. The exact value is open. |
| [59K · Remove the table of probabilities](labelaudit.md) | The declared target itself can be checked. A meter that can secretly replace the stored wave after the declaration could cheat. |
| [59L · Keep watching](firstlabel.md) | With fair updates, first-declaration error 0.001 bounds the chance of confidence ever dropping to 90% or below by 0.01. An interaction transferring light between arms breaks this guarantee. |

## Does the clock show when the decision happened?

Three equal paths can win equally often even if a clock tells us exactly which one will win whenever the meter reports. A controller can allow only one possible winner each tick and rotate in order. Merging ticks in groups of three erases that clue. The schedule becomes increasingly fast in the counterexample. It does not show that light uses a new physical time direction.

The [timing test](firstlabel-check.md) compares two explicit meters, retaining silence and the full-resolution event time. A conventional gated detector can also produce the pattern. A first announcement that remains correct gives no guarantee that the decision had not already been made.

## What the geometry explains

The standard calculation propagates a conditional state and takes squared projections. The geometric argument explains why a dark output matters. If two different arms could be set aside without leakage, the state lies in the intersection of two planes. With at least three paths their only common direction is the original wave. Otherwise a perfectly calibrated report can give weight to just one arm. The [proof](mixedport-proof.md) also works for mixtures.

That intersection is a simpler explanation of the test. It does not force a physical apparatus to pass it. Standard quantum theory permits every device in the comparison. A classical wave equipped with the same conditional intensities and an external random controller can mimic the mean intensities. The boundary surface adds an interpretation of the price, along with assumptions about what gets physically written. No new space dimension, microscopic source of clicks or measured departure from quantum mechanics follows.

**Next** · Check whether the same time geometry limits how fast a real controller could rotate the permitted path. Specify which part of its waveform has a measured energy, action or bandwidth limit. An externally supplied ideal clock can hide that cost.

## Replay

~~~sh
python3 -B OpticalStates/verify_audit.py
~~~

The [isolated replay](verify_audit.py) reproduced ten tables and six figures byte for byte in the [pinned environment](README.md#replay), using Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random seeds. Each reader note links its literature comparison, proof and independent test. All results are mathematical or simulated. The experimental thresholds are proposals.

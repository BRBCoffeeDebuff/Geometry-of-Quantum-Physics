# What an empty input can tell us

[One pulse](../ONE_PULSE.md) · [Previous guide](which-pulse-was-sent.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A wave reaches two pads. One gets 70% of its action, the other 30%. If the first eventually gets everything, at least 30% must change sides. If the second gets everything, at least 70% must move. **What can we learn if we see only the final answer?**

## Keep the same detector. Add an empty input.

Mix the two paths at random, using complex wave amplitudes. Observe one particular output. Repeat with the same source and a three-way mixer, leaving the extra input empty.

For a wave with a definite polarization, the first experiment feeds the meter every fraction between zero and one equally often. In the second, small fractions are more common. The extra path makes a triangle of possible shares. Its width decreases steadily as the monitored share increases.

![Flat and triangular distributions, and two ways of measuring the transfer distance](spareinput.png)

This simple geometry [weighs the transfer](spareinput.md). Suppose the meter uses only the fraction reaching it, with the same rule during both experiments. If the ordinary yes rate averages 50%, the three-way yes rate equals the mean fraction that would have to move in the **ordinary** experiment. The result describes a closed pair of pads paid out of the wave itself. A detector powered by a separate supply can do something else.

## A comparison with teeth

Two [models with independent source and meter noise](oneknob.md) have exactly the same ordinary polarization probabilities as an ideal photon. They predict different three-way rates.

| Same source and rule in both mixers | Ordinary mean | Three-way mean |
|---|---:|---:|
| First matched model | 50% | 28.15% |
| Second matched model | 50% | 30.93% |
| Aligned wave with linear response | 50% | 33.33% |
| Ideal single photon | 50% | 33.33% |

A conventional calculation is short. With an ideal photon and a random lossless mixer, symmetry gives equal mean probability to every output and the total is one. Classical fractional powers do the same. A binary response to classical power is an additional assumption.

## How hard is it to hide a tilted wave?

1. **A fixed rule.** [One angular average](spareinput.md) along with the two mean rates recovers the mean alignment when the rates differ. It even works with a response that bends down again.
2. **A message from the source.** With a different rule on every pulse, the calculation can fail. If brighter inputs never lower the yes probability for a given rule, [two pole readings](polepair.md) restore a bound. Without this condition a reversed pulse on one trial in six can stay hidden.
3. **Partially polarized pulses.** A meter can answer yes at one isolated direction and stay silent almost everywhere else. [Look nearby](capwindow.md) to catch this. The precision can become prohibitive. In one exact example a 2.4 percentage point loss of mean alignment changes the extra rate by six parts per million.

## Back to the original question

Here is what survives all three checks together. Allow arbitrary source instructions and partially polarized waves. Require a nondecreasing response to one share for each instruction, unchanged by the mixer choice. An exact ordinary angular curve and a three-way mean of one third then force every pulse to be fully aligned, apart from a probability-zero set. The average response at an actual fraction $q$ has to be $q$ itself. The observations alone cannot establish the restrictions on the meter.

If a binary answer must additionally put all the original action on the selected pad, the average amount that must move is [one third of the input](movetheanswer.md). At fraction $q$ the two possibilities contribute $q(1-q)+(1-q)q$. Averaging over the equally likely fractions gives one third. This last physical demand is quite strong. Real counters can draw on matter and stored energy.

The geometry here concerns a distance between action allocations. It does not shorten the distance between physical pads, turn a wave fraction into a click, or set a universal action scale. The next check is whether a causal transport law can supply this movement in the time available. The [time and distance work](../TemporalPaths/minimum.md) and [boundary description](what-one-delay-fixes.md) need to be tested against an actual local balance of energy.

All numbers above are deductions or simulations. No experimental anomalies are reported.

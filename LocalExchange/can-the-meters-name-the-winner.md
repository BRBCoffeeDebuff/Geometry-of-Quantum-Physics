# Can the meters name the winner?

[One pulse](../ONE_PULSE.md) · [Previous guide](why-the-meter-runs-backwards.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Sometimes the entire set of readings gives two different answers.** We can now prove this for the proposed sweep itself. The example distinguishes what the wave does from the hidden label we hoped to read from it.

## Try the inference

The gain fractions are 30%, 30% and 40%. The center retains 49.5512% of the initial action. Ports 1 and 2 each receive 16.8119%. Port 3 receives 16.8250%. The hidden rule chooses the smallest initial share divided by gain fraction.

| Possible launch | Initial shares, approximately | Smallest ratio | Winner |
|---|---|---:|---:|
| A | .20000, .35263, .44737 | .667 | 1 |
| B | .35263, .20000, .44737 | .667 | 2 |

Swapping the first two inputs exchanges the first two readings. Where their curves cross, the swap becomes invisible. The largest deposit in this example is in port 3. An [exact sign check](sameall.md) puts the crossing between .35263301 and .35263304 at duration 4. The equality holds at the root before any rounding.

![A crossing away from equality of the hidden scores](sameall.png)

## How much information survives?

* **Everywhere in the timing program, almost everywhere in the ensemble.** At any fixed positive finite duration, a continuously distributed preparation with a density leaves some [action in every branch and the center](nonzero.md) with probability one. An instrument may be unable to see it.
* **Even the sum varies.** The [total transfer has a density](plateaufree.md). It can be tightly concentrated. An exact unit transferred on every launch cannot be deduced from a narrow histogram.
* **A known neighborhood helps.** Almost everywhere, [all but one of the branch meters](resolveall.md) can resolve small changes in all the shares. There are only finitely many candidate inputs for almost every such reading. Poor sensitivity can make that fact useless experimentally.
* **The hidden label can still be ambiguous.** The example rules out a universal decoder for this set of powers. An isolated coincidence says little about the fraction of wrong answers in an experiment. Measuring relative phase or watching the wave during its trip would give different data.

## End-to-end assessment

These are properties of continuous wave evolution. Standard quantum mechanics gives the same probabilities for the same propagator. A single quantum measured projectively yields one sampled outcome, while the analog experiment reads many powers on one preparation. Confusing these records would hide the problem we set out to solve.

The useful next experiment is to calibrate the meter errors and compare power alone with a phase-sensitive readout on the same prepared inputs. Even perfect inference of the smallest ratio would leave the scale of the action and the creation of a permanent outcome unexplained.

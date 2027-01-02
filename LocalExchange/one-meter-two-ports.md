# Can one meter see a split?

[One light pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Local studies](README.md) · [The original sweep](../PhaseRouting/README.md)

Imagine a signal leaves a source with enough action to move a calibrated dial through one turn. Two paths lead to two storage devices. **Did both devices get something on the same launch?** The dial might also be partly wound at the source. Counting how often one storage device gets less than a full turn cannot tell us.

## An experiment with one analog dial

Read the left storage device, the right one, or their sum. Choose fairly after the amounts are stored. Give the reading a score according to the two lines on the left.

![The single-port score peaks at one fifth and the sum has the opposite score. The right plot applies this to a slow transfer between three oscillators.](singlemeter.png)

Here are two ways the same 60% could have left the center.

| Deposits | Score for left | Score for right | Score for sum | Average |
|---|---:|---:|---:|---:|
| 60% and zero | .5 | 0 | .5 | 1/3 |
| 30% each | .875 | .875 | .5 | 3/4 |

Whenever one device is empty, the other two scores add to one and the empty device scores zero. So an average reliably **above one third** shows some sharing, if all connections measure the stored amounts faithfully. It cannot tell us which individual launches were shared. Even the three entire histograms can leave the fraction above a given cutoff ambiguous.

The [proof and adversarial examples](singlemeter.md) give the strongest guaranteed mean difference for a defined class of alternatives. In the original simulated 70/30 sweep, the predicted average at duration 32 is .70880. Stretching the sweep to 2,048 brings it down to .34149. At a very short duration of 1 almost everything stays at the center and the score is one third. [See the matched calculations](checks/singlemeter-archive.csv).

## What if the dial is replaced by a light?

Flip two hidden coins to choose which inputs to admit, including the possibility of neither. Guess “one open” if the light flashes, “both or neither” if it stays dark. An empty port hides one coin from the reader. The chance of being right is exactly half, even if the meter remembers what happened yesterday. A meter with a suitable nonlinear response can do better on a split. A linear response can miss every split.

There is a trap. Combining two optical amplitudes at one output can make a single photon beat chance. The [interference example](blankchoice.md) gives 62.5% correct guesses. Add stored charges or detect independent optical modes and check for interference before using this interpretation.

## What does the geometry buy us?

* With [exactly one turn available](halfarray.md), measure a random half of an array. The simple parabola $4y(1-y)$ detects fractions of a turn. Counting the center as a cell makes retained action visible too.
* With [several turns possible](randomgroup.md), a half can fool us. Two turns spread uniformly over 64 cells always make one turn in the chosen half. Varying the group size and keeping track of the position on the circle reveals the spread.
* For [a meter with no assumed list of allowed readings](threescores.md), a full distribution law under wave mixing can make three averages enough to identify one increment. A meter that mimics those averages and fails the distribution law is an explicit counterexample to a shortcut.

The circle gives a simple test of a **proposed** step. The most direct test of sharing only needs straight lines. Ordinary waves give the same analog scores for the same sweep, and ordinary quantum optics gives the same single-photon interference. These calculations leave the size of the step, the conversion into an irreversible record and the preparation of the source open. Neither a shortest path through time nor a holographic boundary has supplied those missing facts. [Where the full chain stands](../RESEARCH_PLAN.md#current-assessment).

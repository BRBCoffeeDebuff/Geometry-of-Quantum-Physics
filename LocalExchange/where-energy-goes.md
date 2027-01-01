# Where does the old energy go?

[One pulse](../ONE_PULSE.md) · [Previous guide](where-the-sign-hides.md) · [Research plan](../RESEARCH_PLAN.md) · [Reproduction](README.md#replay)

Suppose a signal enters a box. Something comes back, but its energy seems to have no relation to what you sent. Could the box be storing the input correctly? Try the simplest possible experiment first.

## Two levels and one counter

Choose high or low by a fair coin. Send that level and read the returned level. Keep every attempt. If they agree 52% of the time, the memory inside the box got the wrong level **2% of the time**, subject to calibration uncertainty.

The reasoning only needs two matched levels, an independently prepared memory, and separate **mean** energy balance for high and low inputs. Measure energy in steps. At low input, the chance of a wrong memory reading is the old mean minus the returned mean. At high input, the chance of a wrong reading is the returned mean minus the old mean. Average the two and the old mean disappears.

![The hidden error tracks excess matches for binary inputs. A hidden energy source can break the rule. Equal errors can leave different phase responses.](readtheotherport.png)

The cross in the upper left is the dangerous failure. Exchange perfectly, then reverse the memory level using an unaccounted energy source. The returned readings look perfect. Every stored energy is wrong. An audit of average work pooled over all inputs can also miss the trick.

[See the proof, 4,000-shot design and failure cases](readtheotherport.md). This is the experiment to start with if both levels and work can be independently calibrated.

## Three different meanings of “disappeared”

| What disappeared from the returned signal? | What that can establish | What it can miss |
|---|---|---|
| Dependence of a single pulse on its input | Each individual return looks fresh | A [common secret setting](roomforlabels.md) preserves whether two inputs were equal |
| All dependence of the joint quantum state on the input | With a closed memory of minimum dimension and additive conservation, [each sharp energy arrives intact](wheretheenergywent.md) up to a fixed offset | The memory alone can lose a phase fringe |
| Differences between returned energy averages | For ordered initial occupations, a [sharp energy error bound](firstgap.md) on a common spectrum | The return can still carry a phase label |

To hide every possible correlation with two binary inputs, the closed memory needs at least four states. For ten binary inputs it needs at least 1,024. Two exchange measurements on independently prepared copies [bound this capacity](roomforlabels.md). That is a more demanding experiment than the single counter because it asks a stronger question.

## When three or more levels are available

At three equally spaced levels, send each in turn. Subtract the lowest input's returned average from each of the other two. Add the high difference and a third of the middle difference. That bounds the hidden mean square energy error. This uses a reversible energy conserving operation, identical spectra and occupation probabilities that never rise with energy. Under these assumptions three identical returned means force perfect transfer.

At arbitrary finite spacings, picture a mark at the midpoint of the lowest gap. If the mean energy of the uniformly sampled states is lower, move the mark down to that mean. [Twice the distance above the mark](firstgap.md) determines how much each excited input counts, weighted by its share of the states. The rule amplifies bounded calibration errors as little as possible in the specified family of linear tests.

That second instruction came from a failure. The first rule underestimated the error for levels 1, 1, 4. The reference point has to respect how many states sit at the bottom. We kept [the counterexample](firstgap-controls.csv). A [different failure](energyranks.md) occurs when the order assumption is broken inside unresolved groups of levels.

## What has this explained?

The calculation explains why a task that appears to require opening the box can sometimes be done entirely at its entrance. A simple subtraction works for two levels. Sorting equal-total-energy states works for many. The phase calculations use standard quantum mechanics. The energy inequalities already work for classical reversible shuffling. No experiment was run on physical hardware.

For the wider question of light taking a shortest route, the distance here is a squared difference **between energy labels**. It is distinct from the [distance between wave histories](fractionalspread.md) and from a travel time through space. A boundary that stores these labels would have to account for capacity and energy, just as a local memory does. These results do not select a holographic description, a unit of action or one irreversible detector record.

The next comparison is a classical wave with continuously adjustable action. Can finite resolution make it pass every energy test above? A useful distinction would have to survive the same calibration and the same readout in both models.

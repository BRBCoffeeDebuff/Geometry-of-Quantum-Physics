# Why sample the bright beam?

[One pulse](../ONE_PULSE.md) · [Previous guide](how-much-the-source-must-carry.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Try to fool a test of entanglement.** Three times in four, send nothing at all. The remaining time send a bright wave into the reference arm and a simple signal telling the box to make the matching wave. The waves meet at a splitter. One exit is always empty. The original beams almost always agree about whether any light is present. Both checks look excellent, and the preparation is entirely separable.

The brighter the wave, the closer the agreement. That suggests a third check. Divert a small part of the light from the bright exit to a second counter. The trick will make that counter fire too often.

![A weak optical sample distinguishes the intended cancellation from a mixture of empty trials and bright matched waves.](vacuumtap.png)

## One angle sets the sampling strength

We can ask whether the original reference is empty, or whether the final exit is empty. For one photon those two possibilities correspond to two directions. Suppose reversing the splitter would send four fifths of the light toward the box and one fifth toward the reference. The overlap between the two directions is the square root of four fifths, about 0.8944.

With two photons the overlap is that number squared. With three it is cubed. Each photon multiplies the answer by the same factor. That is exactly how a simple counter misses light. Give each photon an 89.44% chance to escape detection and the chance of missing the whole pulse is the overlap. **The drawing sets the effective detection efficiency to about 10.56%.** A known loss in the direct reference measurement changes the angle and can lower the required tap strength.

No bright pulse has to be assigned an energy in this calculation. All that matters is whether each counter registered anything.

## Two ways of using the same setup

On randomly chosen launches check the original reference and signal directly. On other launches pass the signal through the box, recombine it with the reference and watch the two exits. Keep every launch. The following are two alternative designs. Both require an isolated reference and a box with no private message from the source.

| What we want to know | What to compare | Prospective result with 100,000 launches per setting |
|---|---|---|
| [How mixed could the source be?](vacuumtap.md) | Direct mismatches, reference silence, dark hits and double silence | With the specified high-efficiency counters, passing would put at least 80.75% in one pure component. The separable ceiling is below 78%. |
| [Could one apparatus perform both jobs?](pairlabel.md) | One average score from the direct records, double silence and dark hits | With 90% nominal direct efficiency, a matched quantum source predicts an excess of 0.0382 over the score. The rejection cut is 0.024 plus a five-hit limit. |

The second calculation asks us to imagine attaching the signal's direct yes-or-no label to every returning beam. If this were possible, we could sort the returns into two piles. Within each pile, the chance of reference silence limits how often both exit counters could stay quiet. For a separable source we can always do this sorting on paper. It also works if a single device could give both the direct reading and the return beam with the specified statistics. Exceeding the limit rules out both possibilities.

This second test needs no calibration of the incoming signal counter. A useless label simply makes the test harder to pass. The reference, the dark detector and the weak tap still need calibration. Claims of a 1% false rejection limit apply to one preselected rule under its assumptions. The numbers are predictions. No laboratory observations are reported.

## The cost of the simplification

The [earlier calculation](mixedlimit.md) used separate source measurements and very demanding checks on the highest photon numbers. We gained something important by allowing the two direct local records to be paired on each launch. This is more information about the source. If the records cannot be matched, these simple rules do not apply.

A weakly calibrated tap can make the original trick look like a successful entanglement test. So can a phase message sent secretly from source to device. Neither problem can be solved by increasing the sample size.

## Back to the larger question

Geometry now picks a physical setting on a detector and explains why two alternative records can be incompatible. This is a useful simplification inside quantum optics. The calculation starts with photons, a state space and a probability law. It leaves the origin of an action unit and a single permanent record unresolved. The angle is between measurement directions in state space. It gives no evidence of a shorter route for light through spacetime.

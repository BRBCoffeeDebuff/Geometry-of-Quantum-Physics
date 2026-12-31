# Does a detector rate reveal how light travelled?

[Plan](../RESEARCH_PLAN.md) · [One signal](one-signal.md) · [Previous guide](what-marks-a-path.md) · [Reproduce this series](#evidence-and-replay)

**No.** Different wave geometries can give exactly the same path readings. The surprise is how much of the familiar probability law follows from a question about the *other* outputs. That result gives us a useful way to test proposed explanations based on the time history of light.

## One beam to leave alone

Send a pulse into a three-port apparatus. Imagine that 70% of its intensity reaches the first port, 30% the second and none the third. Put a late splitter on the last two beams. Leave the first untouched.

| Meter hypothesis | Before | After a balanced late split |
|---|---:|---:|
| Ordinary wave intensity fraction at port one | 70% | 70% |
| Ordinary ideal one-excitation detection at port one | 70% | 70% |
| Square the intensities again, then divide by their sum | 84.48% | 91.59% |
| Square the intensities again, record the rest as missed | 49% | 49% |

For the third row, $.70^2/(.70^2+.30^2)$ changes to $.70^2/(.70^2+2\cdot.15^2)$. In the last row the missed fraction changes from 42% to 46.5%. Mark every launch, even when nothing is registered. A reader that drops the blank launches would confuse the last two models.

![First-port responses and the worst calibration error under perfect isolation](isolatedport.png)

A classical wave model gives a continuous amount at the exit. A conventional single-excitation experiment gives a probability. They agree in the first column of numbers for different reasons. A real test would have to calibrate its own readout.

## The shortest explanation of those rates we found here

For each physical setting suppose the complex mixing matrix contains everything relevant to the reading. Require one label on every launch. Suppose each label's probability stays fixed when a later mixer acts **only on the other ports**, at all settings. With at least three paths this already has a powerful consequence.

The chance of the first report can depend only on the first row of the mixing matrix. The same holds for each other port. The rows are perpendicular. Their reports have to sum to one for every possible arrangement. That consistency removes sensitivity to a row phase, and reveals how two different readers could disagree about the same direction. They can differ only by a fixed offset. A known theorem of Gleason then gives a quadratic rule for the common part. [The earlier theorem and the exact hypotheses](isolatedport-protocol.md) matter here.

One calibration can leave a detector that sometimes names its favorite port regardless of the light. Verify two settings that route input one with certainty to **different** labels. This removes the offsets and fixes the quadratic rule to the usual squared amplitudes. We have assumed neither a general quantum meter nor a rule minimizing travel time. We did assume a complete description of the setting and the existence of a calibrated exhaustive record.

[With exact isolation](isolatedport-proof.md), 1% mean calibration error at those settings permits up to ten percentage points of error on a superposition. That limit is achievable. [With small drifts and losses](almostalone.md), a weaker bound holds if we can control the worst changes. A continuous failure can hide in an arbitrarily small region of settings. A random scan supplies no such guarantee by itself.

**Decision.** For predicting these rates, use the familiar projection calculation when a single excitation is specified. For explaining why a reader must give that law, first ask what justifies isolation, exhaustion of the alternatives and the description of a setting by a single matrix. A longer geometric argument must explain something additional to earn its cost.

## What the geometry can still teach us

The earlier [time-boundary construction](what-marks-a-path.md) follows the changing wave as a path phase turns. A minimum-energy surface spanning that history prices a component winding three times at three times the price of a single winding. A budget that covers every mixer selects a simple signed response under stated assumptions. Here we tried to remove that budget.

* **A shorter relative distance.** Draw two tips of the full wave before and after opposite sixth turns in one pair of paths. Keep a common phase reference. The [mean squared chord after random mixing](sixthturn.md) selects a single signed path response under calibration. A half turn can select a different wave. Common twists disappear in this comparison.
* **A reader without assigned quantum effects.** [Rank repeated successes against one reference](rankread.md). This is equivalent to saying that every probability is the same power of the closest calibrated overlap. When the minimum selects the ordinary wave, normalization forces power two. A stationary counterexample shows why independent launches matter.
* **No minimum at all.** Suppose operating on unused paths leaves the input ray alone. Then the same ranking makes the [whole overlap](idlepaths.md) a product of a whole number of forward and reversed overlaps. The path probabilities are the same at every degree. There is a second route. If disjoint switches make changes to the whole wave that simply add, [two quarter turns on four or more paths](disjoint.md) exclude every extra type except an unchanging part. Distinguishable labels with orthogonal preparations exclude that part at exact equality.

The last two bullets show how an apparently good prediction can survive removal of its proposed cause. We can ask whether a real detector sees the difference.

## A test that looks easier than it is

Two waves have overlap $1/\sqrt2$. A wave consisting of two forward factors and one reversed factor has whole overlap $1/(2\sqrt2)$. Both carry the same net phase charge one. If we could split the *complete object* into a control and a reference branch, a standard calibrated control would give different dark fractions, 14.64% and 32.32%.

![An extra path does not have the same effect as controlling the whole object](whichbypass.png)

[Adding more ordinary paths fails](whichbypass-proof.md). The path model distributes factors over the arms. In the three-factor example only one quarter of the squared length has all factors together. We would have to justify an additional coupling to compare entire wave histories coherently. Standard quantum mechanics itself predicts different results for these two different couplings. This is a failure of a proposed shortcut to distinguishing the models.

## What we learned about the original question

| Route | Geometry or state supplied | Reader and controls supplied | What follows |
|---|---|---|---|
| Conventional calculation | One unit input column, $2m-2$ real ray coordinates | Projective readout and calibrated mixer | All $m-1$ independent path probabilities immediately |
| Isolated outputs | Full unitary setting up to determinant convention, no hidden orbit required | Setting sufficiency, isolation for every port, exhaustive labels, two routing checks | The same path probabilities and error bounds |
| Relative geometry | Arbitrary reversible unitary representation and either a chord minimum or additivity of disjoint changes | Phase calibration and either an ideal quantum reader or an independent ranking law with exhaustive records | An additional constraint on what wave can carry the mark |
| Several possible hidden waves | Input ray fixed by rotations of its complement, two unknown integer powers in the resulting representation | One comparison standard, independent strings and exhaustive labels | Same path probabilities, distinguishable overlaps only if a separate control is available |

The number of free controls matters. A mean chord needs a continuous distribution of orientations. The exact isolation test quantifies over every complementary mixer. The two routing checks alone do not establish either condition. A power law for repeated records and a minimum geometric expense are physical hypotheses.

**Time, surfaces and action.** The boundary filling computes a geometric quantity from a history. The endpoint matrix discards the history. If a detector keeps a record of an earlier loop, two controls with identical final matrices could be different preparations for the detector. This is the next place to look for missing data in the proposed holographic account. None of these results demonstrates extra spacetime dimensions, gravitational holography, a faster physical route, a fixed value of $\hbar$, an individual irreversible event or a departure from quantum mechanics.

## Evidence and replay

| Question | Investigations |
|---|---|
| Can an almost perfect calibration fail on a superposition? | [53A, a wrong group with certainty](softmark.md) · [53B, two independent phase settings](phaseguard.md) |
| Can a bounded comparison of waves replace a surface expense? | [53C, random turns and aliases](pairprobe.md) · [53D, one sixth turn](sixthturn.md) |
| Is the exponent supplied by the reader? | [53E, one reference](rankread.md) · [53F, all allowed products](idlepaths.md) |
| Which changes have to add? | [53G, two bypasses](whichbypass.md) · [53H, a sharp lower bound](disjoint.md) |
| What do we know from the other ports alone? | [53I, exact isolation](isolatedport.md) · [53J, errors and misses](almostalone.md) |

The series starts at local commit ac4b912880ddf611bbed0339fef6328caf887759. Each study links to the preceding revision, screen, protocol, proof, failure cases, executable calculations and data. The [clean replay](verify_portgeometry.py) regenerated 47 tables and 10 figures byte for byte under Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Run from the repository root in the [pinned environment](README.md#replay).

~~~sh
python3 -B OpticalStates/verify_portgeometry.py
~~~

All numbers are mathematical, simulated or prospective. The designs are alternatives. The simplest practical comparison in this series is the [late splitter](isolatedport-check.md). It can reject a specified reader response. It cannot prove that light minimizes a distance or settles on a particular route.

**Next assignment, 53K.** Screen when the boundary record of a complete pulse can be compressed to one mixer matrix without changing the output statistics. Start with a closed control loop versus doing nothing, matching total duration and the single-column return. Keep timing, losses and detector memory explicit. First test the strongest ordinary wave and quantum explanations of any difference.

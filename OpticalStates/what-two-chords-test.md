# What two chords can tell us about quantum physics

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Reproduce Notes 50A–50Q](README.md#replay)

**We have a geometric test for whether a certain family of measurements can come from one quantum device. We do not have an end-to-end explanation of quantum physics.** The most instructive part is where a simple picture stops working.

## Start with the time history of light

Imagine recording the field on a surface as a pulse passes it. Its phase information survives even when a power meter would miss it. The [earlier minimum](clock.md) compares two histories by drawing their integrated difference around the edge of a disk and filling in the interior with the least integrated squared slope. With the stated clock symmetries and a calibration, each frequency contributes spectral energy divided by angular frequency. This has units of action.

That is a useful boundary construction in the holography program. It supplies a way to compare fields. The inside of the disk is an auxiliary mathematical construction. We have no evidence that light travels through an extra time direction or picks the shortest path there. [A direct comparison](which-distance.md) shows why even the closest state and the quickest physical preparation can differ.

Now imagine asking a surface to supply two or three later readings of a phase. A more demanding question arises. Could **one** physical surface be responsible for all the readings we predict?

## Put two recipes at the same point

Draw a disk with four arrows on its rim. Use the two horizontal arrows equally often. Now try a second source that uses the two vertical arrows equally often. Both mixtures sit at the center.

![Two diameters meet at the center but demand incompatible unseen correlations](oneslot.png)

For two calibrated readers, knowing all their individual and joint sign rates in a plane leaves one relevant correlation outside that plane. A physically allowed two-qubit state restricts it to an interval. In [one worked example](oneslot.md), every individual input has a valid state. Yet the first mixture needs a negative hidden correlation and the second needs a positive one. The two visible records agree on the mixtures. It is the attempted explanation by one device that fails.

[The crossing rule](crossing.md) turns this observation into an exact criterion. Interpolate the intervals along chords. Two chords reaching the same point must give overlapping possibilities. For this model that condition at **all** crossings suffices. A single tilted plane can thread the intervals and a known factorization theorem gives a quantum channel. Every failure has a four-point witness. A particular four-point test may miss it.

The [visible-sign experiment](crossingtrial.md) eliminates the unknown correlation from the score. Its illustrative alternative gives 36.712% marked trials against a quantum floor of 37.019% before calibration errors. This is a proposed diagnostic of a mathematical alternative. There are no laboratory results and no known physical source for the excess.

## Can positivity alone produce quantum predictions?

With three readers we tried maximizing how clearly each can see an input phase. Let $R$ measure the average sign along the prepared direction and $C$ the average pair product on a common axis for a centered input. These are dimensionless numbers.

* At $C=1/2$, three dials spaced by 120 degrees give a [ceiling of $5/8$](trineforce.md). Probabilities that touch zero must have zero slope. Those slopes fix all eight probabilities if we optimize the weakest direction in the planar model. [Optimizing only the average](freecurves.md) leaves two parameters. An earlier guess that zero bias would suffice failed.
* On the [whole boundary](trineface.md) $R=1/2+C/4$, local positivity forces a representation by ordinary squared quantum amplitudes. Contact is possible exactly for $2/7\le C\le2/3$. This is a conditional derivation for this task.
* At $C=0$ the [sharp planar maximum](zeropair.md) is 0.474624. The quantum maximum is 0.462475. Positive local rates alone allow too much. [Four settings at one known input](statecut.md) already expose the problem. Each pair can still have a valid state separately.
* Requiring individually valid joint three-reader states at [five equally spaced phases](phasecompletion.md) restores the quantum region of the two scores. The proof builds a channel for the rotation average. That average can discard precisely the directional information responsible for the two-chord contradiction.

## What must the surface remember?

For a specific three-reader channel and a trusted unknown qubit, the minimum probability of keeping a quantum system across the time boundary depends on who gets the later questions.

| Later questions | Minimum fraction at the ideal limit |
|---|---:|
| [Two specified arrangements](qubitshare.md), one decoder | $7/8$ |
| [All rotations](allcuts.md) or [all independent angles](trinecut.md), one decoder | $15/16$ |
| [All independent angles, separated readers](separatecut.md) | $1$ |

The remaining classical launches in the second case can use [three messages](bitcut.md). The last result requires that each message permit a response whose local and pair statistics are independent of distant choices. The [finite comparison](turncut.md) still gives a gap, but [misses are expensive](triadtrial.md). A weaker [polygon model](phasepolygon.md) proves a related bound if the record respects equivalence of mixtures. Keeping the full preparation label evades it.

## What has become simpler?

| Question | Geometric account | Conventional comparison |
|---|---|---|
| Can two readers share one preparation map? | One hidden interval per input and three coefficients of a plane. Four inputs can witness failure. | A normalized $8\times8$ positive Choi matrix with 60 real degrees of freedom before matching the table. An ordinary semidefinite program can be easier numerically. |
| Why the three-reader optimum? | A triangle, a zero slope and a positive square explain the isotropic case. | A channel and three local projectors give the same measured table. The general geometric classification needs a rank-75 calculation. |
| Why a particular detector and a fixed action? | The earlier [sweep](../PhaseRouting/README.md) routes action under assumptions about gains, the ensemble, the controls and a slow limit. Its classical scale is adjustable. | A quantum source, coupling and readout model already predict specific records. None of the above dimensionless tests fixes the universal scale. |

The crossing construction saves variables by using known quantum positivity at the outputs. It relocates an assumption. Our next test is whether an independently motivated law for composing pieces of a light history can enforce this same consistency. Start by trying to keep the wave distance and single-reader readings fixed while changing the pair response. If that works, the distance alone cannot supply the missing law.

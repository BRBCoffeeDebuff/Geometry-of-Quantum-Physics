# One wave, many readers

[Research plan](../RESEARCH_PLAN.md) · [Earlier guide](what-the-clock-keeps.md) · [Proof](wholephase-proof.md) · [Replay 49A–49D](README.md#replay)

**A single geometric calculation now explains two different limits.** It tells us which light pulse changes least from one instant to the next. It also tells us how well many people could each receive the phase of a single quantum system if their whole record has a particular classical explanation. Neither calculation explains why light comes in quanta.

## Draw the same line twice

Put eight marks on a line, with a zero just beyond each end. Draw an arrow at each mark. If the sum of squared arrow lengths is fixed, the cheapest way to change from each arrow to its neighbor is a half-sine envelope. A [delayed light pulse](from-a-push-to-a-count.md) with those amplitudes loses just 3.02% of its power at the unwanted exit. This is a minimum in the space of wave histories. Light does not have to search for an exit.

Now imagine seven receivers comparing their phase dials to the same source. For a candidate explanation, suppose each gets a secret arrow. Once they receive their arrows they respond independently, with a bias equal to the projection on the dial. The arrows themselves may be strongly correlated.

Start at one point of a circle and turn successively by the seven arrow angles relative to the input, taking them in random order. That makes eight points, including the start. Each neighboring pair tells us about one receiver's phase match. The more distant pairs tell us about products of several arrows. A single phase qubit makes those longer-distance contributions average to zero in this construction. This is a consequence of the allowed dependence on the source phase. The [derivation](wholephase-proof.md) states which part can be checked directly.

![A smooth pulse and an alternating sum share the same shape. A common model of the entire record has a measurable cost.](wholephase.png)

Take a weighted sum of those eight points, alternately adding and subtracting. Its squared length must stay nonnegative. The same half-sine weights give the strongest constraint on the neighbors. They limit the average phase contrast to **53.21%** for seven receivers. The proof also uses the half-sine to build a channel attaining the bound, with no access to the secret phase label.

For a physicist, the common object is the matrix with ones just above and below the diagonal. A pulse minimizes the squared changes by using its largest eigenvalue. The phase bound uses the reciprocal of that eigenvalue. The line counts **time slots** in the first calculation and **successive turns** in the second. Their agreement has a mathematical reason. It establishes no extra spacetime dimension.

## Why ask about the whole record?

The [six-phase example](sixways.md) has five ways to prepare exactly the same mixed state. The hidden arrows can remember differences a real instrument cannot read. The [two-reader example](thirdreader.md) forces the two arrows to agree. Giving somebody a third read of the same arrow would expose the preparation recipe, violating equality of the input states. Preparing three systems using the same known phase is physically different.

For three receivers we can now compare four sharp limits. Each device receives one unknown phase qubit. The experimenter subsequently checks a randomly chosen receiver with its dial aligned to the input. Contrast is the mean exit sign, so a contrast of .60 means plus on 80% of ideal launches.

| Requirement on the distributor or the record | Best contrast | What fixes it |
|---|---:|---|
| Measure once and send a classical record to all | .500000 | Average of the squared projection |
| One arrow description for every sign together | .618034 | [Four points on the line](wholephase.md) |
| Each pair separately admits an arrow description | .625000 | [Pair correlations and a quantum channel bound](phaseprice.md) |
| Unrestricted deterministic quantum channel | .666667 | [Known quantum copying limit](thirdreader-proof.md) |

The two middle optima are attained with genuinely separable states of the whole output and of each pair respectively, for every phase on the equator. In the pair case a triple measurement rules out a common assignment. These statements are conditional proofs. The test designs use extra physical carriers and calibrated qubit analyzers.

## What should we measure?

For the specified three-output channel, the [two-axis correlation test](thirdreader-check.md) is the simpler first experiment. It needs 2,358 independent launches under its stated calibration budget. The [matched sign test](wholephase-check.md) uses one receiver per launch and 32,307 launches to challenge a common arrow description, assuming a trusted single-qubit input and channel model. Those power calculations refer to separate preselected comparisons. Neither measures a departure from quantum theory.

The more informative challenge for the geometry is the [device that passes every pair test](phaseprice-proof.md). Its three-way record fails. The next task is to find a short direct test of that failure that tolerates unknown source harmonics and realistic loss.

## Where the explanation stops

The geometry earns its place by reusing one calculation for a propagation problem, a finite bound and a channel design. Conventional quantum mechanics still gives the output probabilities directly once the channel is known. The drawing on a boundary reproduces the recorded signs, but drawing it separately for each preparation can require knowledge the physical distributor never receives as a classical record.

This is a concrete limitation on a proposed holographic explanation. A geometry that specifies only the output surface must still explain which transformations are allowed when a second surface is attached. The present construction assumes a phase qubit, extra carriers, a relation between amplitudes and probabilities, and a binary response. It gives no origin for the unit of action or the occurrence of a single irreversible outcome.

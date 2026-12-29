# 35A · When a light meter stays silent, can we get the wave back?

[Research record](README.md) · [Prior work and test plan](silence-protocol.md) · [Further search](silence-search.md) · [Proof and receiver](silence-proof.md)

Give a wave four possible paths. Each path controls a light source. On path 0 it emits nothing. On the other three it emits the same pulse with a phase of zero, one third of a turn or two thirds of a turn. We want an instrument that can say which path was used without ever being wrong. It is allowed to say “I don't know.”

Ask for one extra service. **Whenever the reader gives no path answer, it must tell us how to restore the original wave.** A message can specify which phase adjustment to make on each path without revealing which path was taken. We can apply these adjustments to an unknown superposition, even one entangled with a reference. The reader has access to all the outgoing light and can send classical messages back. It cannot bring the light back to interact with the paths again.

A silent message can be very easy to arrange. Just ignore the light. Restoring the wave is much harder.

![A vacuum at the center of three equally spaced pulse phases. The exact requirement exceeds 100 percent for weak pulses. Where recovery becomes possible the best reporting rate can still be lower.](silence.png)

## What the calculation says

Measure the action of each nonempty pulse in units of the calibrated quantum of action. In the assumed coherent source this equals the mean photon number. A quarter unit is an average over repeated preparations.

| Pulse action | Best certain answer rate | Best rate if silent trials must be restored |
|---:|---:|---:|
| 0 | 0 | 0, wave intact |
| 0.25 | 0.182% | Impossible even with no answers |
| 0.50 | 1.334% | Impossible even with no answers |
| 0.60 | 2.213% | 1.269% |
| 1.00 | 8.412% | 8.412% |
| 4.00 | 76.323% | 76.323% |

These are ideal, equal rates on each of the four paths. Each nonempty pointer is a quantum state of light with a nonzero overlap with the vacuum. Definite answers can therefore be rare. At .60 the extra service costs nearly half the available answers. The [explicit receiver settings](silence-reader.csv) include a working way to do it. The receiver uses a general quantum measurement, potentially difficult to build.

## Why four paths matter

For three paths, the known geometry of phase noise lets an observer with full access to a pure environment undo any loss of interference of this kind by sending phase instructions. To see it for the three outer pulses, measure the light's photon number modulo three. It carries no path information. Each result tells us exactly which phase ramp to remove.

Add the vacuum path. A nonzero photon number now rules out that path. Perhaps a different measurement of the light would avoid the problem. For weak enough nonzero pulses the [proof](silence-proof.md) excludes **every** measurement on that light followed by classical phase instructions with perfect recovery on silence. Giving up a selection of trials as certain path answers cannot help in that range.

The reason can be seen in the drawing. Each blue spoke measures how closely the pulse matches the vacuum. The direction around the orange triangle measures the phase picked up in comparing the three outer pulses. A classical list of four phase instructions cannot make both contributions arbitrarily large. The quantum pulse overlaps can exceed their combined limit. The [minimum sheet](../RayGeometry/route.md) supplies the distances. To get the answer we also need the signed phase from the two wave quadratures.

## A test without building the optimal receiver

Take a single path excitation. Choose one of the six pairs uniformly and send equal positive amplitudes on those two paths. Attach the pointer, then leave it unread. On a spoke measure the ordinary plus output. On a triangle edge advance the analyzer's second basis amplitude by a quarter turn, in cyclic order 1 to 2, 2 to 3, 3 to 1. Average the six binary results without selecting on any pointer reading.

At action .25 ordinary quantum theory predicts **75.7535%** plus results. The [known four-phase inequality](silence-protocol.md) puts the ceiling at **75%** for a model in which the effects can be accounted for entirely by random path phases and perfectly identifying marks. This is a necessary test of the restoration promise. Passing this one inequality is insufficient. At action .50 it passes even though exact restoration still fails.

Calibrate the controlled optical displacement, mode overlap, pulse action, analyzer phase, source purity and losses separately, with controls for additional excitations and path leakage. A path controlling a separate light source is a specific interaction. Ordinary splitting of a classical probe does not implement it on an unknown path qubit. The drive supplies energy and a phase reference. Hold the pointer interaction fixed for all pairs and conceal the analyzer selection from it. For the one frozen comparison take [300,647 independent launches](silence-test.csv) with .001 absolute total bias and .01 directional risk per law. Reject the classical phase ceiling if the lower possible rate exceeds .75376745. Reject this exact coherent model if the upper possible rate lies below that midpoint. Use the table's unrounded value. Retain missed, ambiguous and multiple results with scores allowed from zero to one. If the range crosses the threshold the design is inconclusive.

The effect is a prediction **within quantum mechanics**. It rules out a restricted explanation by correctable phases and certain reports, assuming the stated coupling and controls. It cannot distinguish the geometric calculation from a direct quantum calculation. A coherent inverse on the path and light together could still restore the original wave. The actual making of a single lasting record, the source of the action unit and the energy cost of resetting the reader remain open.

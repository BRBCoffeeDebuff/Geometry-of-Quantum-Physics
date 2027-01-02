# What an average forgets

[One pulse](../ONE_PULSE.md) · [Previous guide](how-many-meters.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Suppose two meters each receive half the signal on average. Perhaps one gets everything on each launch, with each meter winning half the time. Perhaps both always receive half. **The average cannot tell you.** Multiply the two readings before averaging. The first experiment gives zero. The second gives one quarter.

![A product reveals partial transfers even when the mean is close to the ideal one-port answer.](metervariance.png)

## What we can now explain

The [oscillator sweep](../PhaseRouting/README.md) gives many partial transfers even when its averages look excellent. Look at the two sides of a close finish. On one side the first receiver gives away some of the action. On the other it gains just as much to leading order. Those changes [cancel in the average](metervariance.md). A product keeps both contributions positive. This explains the small mean error without treating the individual transfers as perfect.

The geometry does useful work here. A tie is a wall in the space of possible input shares. The sweep gives that wall a width. Getting close to two independent walls at once costs another factor of the width. The same powers apply to [products without any reporting threshold](unthresholded.md), even though many tiny signals outside the walls also contribute.

## What a photon counter changes

An ideal single photon produces at most one counted port in a gate. You cannot measure a product of two analog shares by calling it a pair of clicks. Instead, ask whether a **new** launch samples the same optical transfer as the previous one.

* [Keep the program or redraw it](repeatgate.md). A finite optical design including losses predicts 56.45% versus 31.30% agreement of complete records. Count empty gates and simultaneous detector marks.
* [Change the wiring twice](rewired.md). A faulty reader can repeat the previous socket number. Route each pulse independently and record the assignments. For a centered comparison one calibration handles a fixed reader even with memory between windows, provided the reader cannot identify the routing.
* [Use the same lamp in a bypass](onesource.md). Passing both launches through one known path supplies the reference. Bound the chance of extra photons independently. Extrapolating from three brightnesses was far less precise in the tested design.

These are proposed laboratory comparisons and simulations. The two-launch test presumes a specified optical transfer, a reset and a source. With a single excitation the usual quantum prediction is the squared output amplitude. That rule enters the comparison explicitly.

## Where the end-to-end explanation stops

| Question | Current answer |
|---|---|
| Can a boundary encode a useful distance in time? | [Yes, for a wave history](../ActionScale/boundary-proof.md). A minimum over a surface and a [calculation using only the past](../ActionScale/credit-proof.md) give the same total action functional. |
| Does a real switch use that coordinate? | [Short and long comparisons](shortlong.md) test candidate responses on sampled frequencies. The switch law is a physical premise. |
| Which branches share? | [One product of weights per set](threemeters.md) predicts limiting labels and rates for the programmed star, with a specified ensemble and taper. |
| Why a single lasting record? | Open. Finite-time evolution can give several deposits. Inferring repeated labels uses a separate counting law. |
| Why exactly one unit of action? | Open. Multiplying the wave amplitude by two multiplies the action by four, leaving normalized fractions unchanged. |
| Does this require another direction in spacetime or a faster path for light? | No such inference follows. The surface and the tie walls describe wave data and possible preparations. |
| Is there a difference from quantum mechanics? | None established. The comparisons above distinguish settings, control laws and readers within ordinary physics. |

**Decision.** Keep the geometric explanation of partial transfer and the matched bypass as a control. Stop adding detector calibrations to try to explain why a count exists. Return to the question of what could produce a single irreversible record. Require that any proposed mechanism specify its energy supply, initial randomness, lifetime and measured action scale.

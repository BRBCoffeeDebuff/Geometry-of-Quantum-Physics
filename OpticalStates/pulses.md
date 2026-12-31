# 38O · Can two states look like an oscillator?

[Prior work and comparison](pulses-protocol.md) · [Proof](pulses-proof.md) · [Finite test](pulses-test.md) · [Pulse construction and checks](pulses-check.md) · [Short guide](chain.md)

**Yes, to remarkable accuracy over a chosen range.** Exact agreement over any open interval is impossible with finite linear control strength in the model below.

Picture a compass needle that can turn about different axes. Store one number from a light pulse. Each push rotates the needle by an angle proportional to that same number. Between pushes the designer can change the axis. At the end test whether the detector is back in its ready state. This is a quantum two-state system, so the needle represents its state on a sphere. A turn through angle $\theta$ away from ready gives a blank with probability $\cos^2(\theta/2)$.

The [previous result](level.md) used the same direction throughout. There a detector with the specified Gaussian return needed infinitely many states. Changing axes breaks the rule that comparing two final states only requires the difference of their pushes. This gives a two-state detector much more freedom.

## Try to tell the devices apart

The target blank probability for an ideal quadrature value $x$ is $e^{-x^2/2}$. Our simulation applies each rotation to the two complex amplitudes. Between $-6$ and $6$, twelve pushes of width 0.4 each give a largest mismatch on the grid of about 0.00000202. An analytic upper bound for the exact design throughout this interval is 0.00000318.

Now try $x=2\pi/0.4$, about 15.71. Every controlled rotation completes a full turn. The blank probability returns to one. The Gaussian prediction is below $10^{-53}$. This survives realistic input spread in the model. With vacuum variance one and the mean shifted this far, the twelve-pulse blank probability is about 0.7071 and the Gaussian prediction is below $10^{-26}$.

![Twelve pushes closely fit the Gaussian near zero, then repeat it near 15.71. Errors decrease rapidly with pulse count until numerical error dominates.](pulses.png)

Unequal pushes need not have this common period. A second test works across the whole class if one can certify a strength limit. Vary the input mean and weight each blank by a cosine. Linear pushes of limited total strength cannot produce oscillations fast enough to survive that average, apart from a small error when the apparatus runs out of range. A Gaussian always contains some of the faster variation. A [predeclared test](pulses-test.md) gives an example with squeezed light.

## What changed

The geometry is easy to picture. A sequence of rotations can imitate a new response without adding more detector states. The price is a programmed set of axes, access to the same stored mode and an increasing total interaction strength. The [proof](pulses-proof.md) quantifies how that price grows. Conventional quantum signal processing supplies the rotations.

If a two-state detector has one excited level, a signal is already associated with a fixed action by the choice of detector and readout. Nothing here sets that action, explains a stable record or makes the pulse program inevitable. The oscillator gives a shorter explanation of the Gaussian. The two-state construction gives a simpler spectrum only because it starts with that spectrum. Neither is evidence that light physically travels in an extra time direction.

[Deterministic data](pulses-data.csv) · [Control settings](pulses-controls.csv) · [Code](pulses.py) · [Plan](../RESEARCH_PLAN.md)

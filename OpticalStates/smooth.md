# 39D · A tangent and a chord

[Short guide](one-signal.md) · [Frozen comparison](smooth-protocol.md) · [Derivation](smooth-proof.md) · [Test and data](smooth-check.md)

**The same energy curve gives two different answers.** To see why, draw a parabola. The height at momentum $k$ is $k^2$. Draw a straight line through the origin, with slope set by the light and the external control.

* To connect zero to one, the line must go through the point $(1,1)$. Its slope is one.
* To match the cost of starting from rest by an infinitesimal change, the line must be tangent at the origin. Its slope is zero.

The [previous sweep](chirp.md) moves the slope from one half to one and a half. It passes through the first match and moves away from the second. What does that mean for a receiver?

## Try measuring just the momentum

Send one unit of energy into the light mode. Start the receiver at rest. At the end ask whether its momentum has gone up by at least half a unit. Do not ask a photon counter to interpret a continuous energy.

| With the same weak sweep at strength 1/128 | Chance of reaching the threshold |
|---|---:|
| Quantum exchange, one photon and a rotor at rest | 49.10% |
| Continuous classical wave of fixed action and a rotor at rest | 0 for every starting phase |

The quantum calculation assumes that the light can couple those two momentum states directly. It gives a **distribution of final readings**. It does not describe a small ball physically jumping over the middle. The classical equations give a continuous trajectory. The [work bound](smooth-proof.md) actually confines it to less than one eighth of a unit from rest throughout the pulse, however slowly the pitch is raised. Stronger coupling can break the bound.

![Classical momentum after the original sweep for several strengths and phases. A differently tuned sweep can move the receiver continuously from zero to one.](smooth.png)

## Make the classical receiver reach one

Start the line tangent to the curve and tilt it to keep it tangent at the current momentum. With a suitable starting phase the receiver now takes a full unit and empties the wave. Stop halfway through the new program and it has taken three quarters. Stop sooner and it takes less. Changing the phase by minus a tenth of a radian leaves only about 61% at the original stopping time.

This is a simpler use of distance geometry than a rule selecting a path for light. The two matches explain which response to expect once the exchange law has been chosen. **The chord requires a specified endpoint.** The geometry cannot tell us that one is the endpoint before we supply the momentum step.

This contrast tests one classical Hamiltonian with a fixed initial wave action against standard quantum mechanics. A source whose energy varies wildly from run to run could make that classical assumption too strong. The next question is what survives if only the mean is calibrated.

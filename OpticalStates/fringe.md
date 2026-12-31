# What can two holograms tell us?

[Research plan](../RESEARCH_PLAN.md) · [The absorber](debit.md) · [Prior work](fringe-protocol.md) · [Proof](fringe-proof.md) · [Proposed experiment and simulation](fringe-check.md)

A ring turns forward one step. The light has lost one excitation. **Has the rest of the light changed its rhythm?** We can ask with ordinary coherent light at two brightnesses. We do not have to prepare the [special pairs of number states](debit-phase.md) to see a phase effect.

Prepare a pulse with one photon on average, then one with six on average. Either pulse can contain other numbers. Mix what comes out with a reference wave. Turn the reference through four quarter cycles and record the difference in brightness between the two exits each time. Keep every trial. Score zero whenever the ring failed to move one step forward.

This is the simplest mode of [optical holography](../WaveHistory/hologram.md). The four readings give two components of a wave. Draw them as one arrow per brightness. Divide each arrow by its incident wave amplitude. An unknown common delay rotates both arrows together.

**If the absorber simply lowers the number and gives every excitation the same extra phase per step, the arrows line up.** This remains true even if the chance of success depends on the initial number. For the [ring calculation](fringe-data.csv), the dim arrow points at 13.73° and the bright one at 2.88° in the calibrated frame. The difference is **10.85°**. The two arrows enclose a parallelogram of area **0.0820**. A common delay leaves that area unchanged.

![The ring model gives two arrows at a nonzero angle. In a separate example two different absorbers agree at the primary brightnesses but disagree at other settings.](fringe.png)

## Where the picture fails

1. A change of about 10.8° in the reference **between** settings can fake the area. Alternate the settings and independently check the phase of a bypass pulse.
2. Two other absorbers can [agree at exactly these brightnesses](fringe-hidden.csv), even if the phase changes they cause are opposite. Try a mean of two and the examples separate.
3. Even a complete scan can miss hidden storage. Suppose part of the apparatus remembers whether the input number was even or odd. Another version remembers the whole number. Both can reduce the visibility between neighboring numbers by exactly half. They differ on a superposition of one and three. The ordinary mean wave only compares neighbors.

The [technical result](fringe-proof.md) identifies exactly when a complete noiseless scan suffices for this one-step model. A finite experiment has a more modest use. It can challenge a specified description of the phase. The conservative [precision budget](fringe-check.md) calls for 512,004 independent launches spread over eight settings and stringent calibration. The inputs are easier to describe than the earlier special superpositions. The statistical cost is higher under these bounds.

## What geometry earned

A common time shift drops out of one signed area. Standard quantum optics gives the same answer by summing neighboring amplitudes. The area makes the cancellation easy to see. This is a geometry of two measured field components. It supplies no evidence for an extra time direction, a shorter physical route for light or a fundamental gravitational hologram. The exchange model still assumes one action step. No experiment has been conducted.

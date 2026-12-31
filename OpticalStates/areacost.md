# A square of light has more than side lengths

[Proof](areacost-proof.md) · [Checks](areacost-check.md) · [Literature and protocol](areacost-protocol.md)

Draw a square on paper. The corners stand for four waves, each a quarter turn from the previous one. Ask a receiver to write down a horizontal sign and a vertical sign before learning which axis matters. [The first version](pulsebits.md) put all the light in one path.

Now put half in each of two paths. Advance one phase as before. Turn the other phase the opposite way. This keeps the light budget and every distance between the four signals unchanged. Even the minimum energy of a smooth fill of the difference between any two waves on the circle stays the same. But the **signed areas** swept in the two paths now cancel.

![Accuracy for two isometric squares and sensitivity to their phase area](areacost.png)

A balanced mixer sorts the two axes into separate paths. Measuring both paths immediately works. At 0.1 mean signal photons, simple displaced light counters can recover the requested sign **75.37%** of the time. Even an ideal one-path receiver is limited to **72.43%**. An ideal two-path receiver could reach 78.71%.

This is a prediction using ordinary coherent states and a shared phase reference. If the receiver hears the question early, the two squares perform identically. Looking only at how well pairs of waves match misses a feature of the experiment. A time boundary can carry that feature in the relative timing of two oscillations. The experiment doesn't prove that a physical surface fills the boundary.

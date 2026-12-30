# 42Y · Can one pulse certify the smooth spectrum?

[Plan](../RESEARCH_PLAN.md) · [Prior results](echotail-protocol.md) · [Proof](echotail-proof.md) · [Checks](echotail-check.md)

Send a short pulse. Vary the delay before listening with a second short gate. Some ringing may come from the apparatus. Suppose both the driving and listening circuits stop responding after finite times, however long. Can the field itself have a repeating pattern of frequencies if **every** sufficiently late echo is exactly zero?

**No, within the ideal time-doubling model.** The field repeats the same rule at larger and larger scales. On a stretched clock any fixed pulse starts to look like a point. Even a pulse with a positive half and an equal negative half still tests a derivative of the response. If there is no tail, the underlying response must vanish away from coincidence. That gives the usual free current and its smooth surface cost.

## What if the meter just reads zero?

![An eighty per cent modulation becomes hard to detect even after the best delay is chosen. Scaling by the modulation frequency collapses the curves.](echotail.png)

The conclusion fails at any fixed nonzero precision for the triangular pulse family. Keep the spectral variation at 80% but fit more oscillations into each octave. Contributions with different signs cancel almost everywhere. The strongest echo moves later and its height falls like the inverse square root of the number of oscillations. This is true even after adjusting the width and delay to help the experiment.

For 64 oscillations in an octave, listening after three gate half-widths gives a shift smaller than .000014 even with the best alignment. Listening about 185 half-widths later with a specified width gives .0487. It would be wrong to use a null early reading to certify a structureless field.

The [experiment](echotail-check.md) is conditional on a specified modulation. Unknown electronics, limited bandwidth or a differently chosen test shape change the problem. The result helps decide what one receiver shape can tell us. It does not establish a new physical echo in light.

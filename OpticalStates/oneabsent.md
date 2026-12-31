# 46C · What one missing count tells us

[Plan](../RESEARCH_PLAN.md) · [Sources](oneabsent-protocol.md) · [Derivation](oneabsent-proof.md) · [Reproduction and tests](oneabsent-check.md)

Prepare two independent copies of a pulse. Combine them on a balanced splitter. One output adds the two fields and the other takes their difference. **If exactly one excitation never comes out of the difference port, how much does that tell us about the original pulse?**

Here is how to ask with two on/off counters. Send a small fraction of the difference port to a tap. Count a tap click only when the main path stays quiet. One excitation gives a contribution proportional to the tapped fraction. Two excitations have to travel together to the tap and contribute its square. Look for the missing linear term as the tap gets weaker.

~~~text
copy A ─┐                   sum ─── variable reference ─── quiet?
        ├─ balanced mixer ─┤
copy B ─┘                   difference ───┬───────────── main quiet?
                                          └─ weak tap ── click?
~~~

The striking part is what happens to the **other** output. If the linear term is absent even before checking the sum, adding the requirement that the sum also be quiet cannot bring it back. That puts a constraint on the whole picture drawn by a variable reference. After a known correction for the vacuum, the logarithm of the picture has to be harmonic wherever the picture is positive. Its height at a point equals the average on a sufficiently small circle about the point.

That is the same kind of equation we met when [filling in the boundary of a time trace](route.md), here on the plane of reference settings. A theorem originally used in the geometry of surfaces handles the places where the picture is completely dark. With the assumptions in the [proof](oneabsent-proof.md), the result is precisely the wave comparison of a **pure quantum state of one mode**. We did not have to start with a density matrix or a full list of allowed measurements.

![Only a quadratic dependence remains for the illustrated pure superposition. A mixture of increasingly separated waves can have a tiny linear term despite substantial impurity.](oneabsent.png)

## An example and a trap

Take an equal superposition of empty and one excitation. Compare it with an independent coin toss on each preparation that chooses one of those two possibilities. Their separate occupation probabilities agree. With a tap taking 40% of the difference arm and ideal detectors, the joint event occurs on **2%** of pairs for the superposition and **12%** for the coin tosses.

The right panel explains why an almost zero slope is not enough. Choose a bright wave with a random sign independently on each launch. Matching signs give an empty difference. Opposite signs give a difference so bright it very rarely contains just one excitation. The source remains a substantial mixture. Likewise, two devices following the same random instruction need not be independent copies.

Conventional quantum theory explains the missing event by exchange symmetry. Swapping two identical pure inputs changes the sign of the difference amplitude without changing the state, so every odd occupation is absent. The reverse argument here costs a smooth scan, its normalization, an integral rule for ignoring one detector and an ideal limit. It makes a precise connection between geometry and a quantum state. It does not say why a real source prepares such a state or why one detector fires.

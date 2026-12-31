# 36N · When a detector sees more than its reference

[Assumption under test](silent.md) · [Literature and plan](area-protocol.md) · [Proof](area-proof.md) · [Instrument and calculations](area-check.md)

An on/off light meter has a simple answer on every launch. Now vary a reference wave, trying every amplitude and phase. Plot the chance that the meter stays quiet above each point. Calibrate area using the volume under the curve for a blank source, and call that one.

[Our previous reconstruction](silent.md) used a rule about this map. To ignore a second meter, integrate the joint quiet probability over its reference settings. **Can the rest of the geometry justify that operation?**

## A counterexample in ordinary optics

Let a meter accept two pulse shapes. The reference matches only one shape. Send a single excitation with 70% of its squared overlap in the matched shape. In the remaining component a click is unavoidable even when the reference is adjusted. The whole quiet curve is 70% as high as for a perfectly matched excitation. Its area is now 0.70, although the blank and every calibration wave still behave exactly as specified.

![The area of a single-mode sweep can miss orthogonal light even though a local detector's unconditional probability is well defined](area.png)

Split the excitation equally between two laboratories with such meters. Leave the local reference at zero. The local detector stays quiet half the time. Nothing done to the remote reference changes that fraction. But integrate the probability that both are quiet over the remote settings and you get **0.35**. Integrating projects onto the part of the remote signal that a single reference can reach. Simply ignoring the remote detector retains every part.

## How to tell what the rule costs

If the single-port area is one for every preparation, including those prepared by a remote result, the rule for ignoring any number of ports follows. A way to say the same thing is to add a prescribed random displacement to the input and compare it with randomly chosen ordinary waves. Neither normalized preparation may be quieter **at every setting**. The [proof](area-proof.md) shows that this apparently simpler condition has the same strength as unit area with unrestricted randomization.

The failure identifies an experimental issue. A short scan can miss a distant part of the response. A detector can also collect an optical mode that the reference never probes. Ordinary loss has a different signature in this example. Calibrating the entire receiver matters. None of these arguments sets the amount of action in one photon or explains which launch makes a record.

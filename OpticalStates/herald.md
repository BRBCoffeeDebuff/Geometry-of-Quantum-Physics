# 37Q · Did the flag leave the right pulse behind?

[Short guide](chain.md) · [Proof](herald-proof.md) · [Measurement and checks](herald-check.md) · [Prior experiments](herald-protocol.md)

**A lamp that lights when a pulse is present might also absorb the pulse.** Checking the lamp alone tells us little about what comes out. The previous [quarter-turn argument](quarter.md) needed a preparation that would pass its own one-payment test. Here is a conditional way to approach that preparation and check the output.

## Two pieces of a pulse that must stay together

Send a weak pulse along two paths with 70% of its action in one and 30% in the other. Randomize their common phase. Keep their relative phase. Use a device that can announce that something is present without finding out which path. The announcement has to come before the final test.

After a flag, add a comparison wave with the opposite sign and see how often the result registers as quiet. Repeat with four orientations of the comparison wave, and also with no comparison wave. The combined reading tests for the two perpendicular directions that picked out the [one-payment reference](quarter-proof.md). An empty output is easy to expose. It gives zero for this combined score even with a perfect sequence of flags.

There is a useful route to the same conclusion. When we ignore the flag, check that those comparisons have barely changed. Check separately that failures leave silence. The change we attribute to a successful pulse is what remains after subtracting the silent failures. It must be large enough to distinguish the desired state from noise. The [proof](herald-proof.md) specifies how much accuracy is needed as success becomes rare.

![Preparation quality and success rate, compared with a wave-only limit and a bound based on the probability geometry](herald.png)

For an ideal conventional quantum device and input strength .1, about **9.52% of launches** get a flag. Of those, **95.08%** contain exactly one excitation in the right two-path wave shape. The others contain more. With a comparison wave of strength .25 the geometric check on the same simulated data guarantees only **89.10%** overlap with the desired direction. It uses less information about the machine. The score also exceeds what any random mixture of ordinary waves can give under the calibrated comparison rule.

Now turn the input down to .001. The ideal single-excitation fraction improves to 99.95%. Let just one in a thousand empty launches give a false flag and this drops to **49.99%**. We also have to keep the two paths coherent. An instrument that learns which path and then discards the answer can pass a test of the average energy division while spoiling the interference.

## What this buys us

The geometric argument needs a real flag and the ability to compare its outgoing preparations in the same probability geometry as ordinary waves. It gives a test for approaching the desired direction, even if other features of the apparatus are invisible to ordinary probes. At finite input strength it gives bounds. In the ideal limit the preparation cost diverges. Measuring a flag does not create a guaranteed one-payment source.

Ordinary quantum optics already predicts this filtering effect and there are [earlier experimental demonstrations of related heralds](herald-protocol.md). The useful change is that we can state what to check on the output before assigning a single-excitation model to it. This is an optical test. It does not establish how a stable record is formed or why the physical step has its value.

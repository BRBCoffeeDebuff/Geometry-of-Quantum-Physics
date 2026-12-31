# The display is right. Can we put the source back together?

[48C · Plan](../RESEARCH_PLAN.md) · [Comparison](sumchannel-protocol.md) · [Proof](sumchannel-proof.md) · [Tables and trial](sumchannel-check.md)

Imagine one excitation that could arrive in any of eight time slots. Combine those possibilities coherently. A meter should report one. Now run the source preparation backwards. If the only information recorded was the total and nothing else changed, the original input must return every time.

There are two ways to fail this test with a perfect display. A hidden copy of the time leaves just one chance in eight of returning. A sign reversal on four of the eight alternatives makes the return impossible. Even measuring how strongly every pair can interfere misses the second fault if we ignore **where** the bright fringe occurs. The same argument works when both units arrive together in any one slot.

![Two histories can underestimate the worst disturbance. The rescaled excitation cost approaches one as both the number of bins and precision grow.](sumchannel.png)

## How expensive is the whole guarantee?

Let the source control a displacement of the meter in each time slot. The [delayed interferometer](earlylate.md) loses one of its two beams. Demand that every later test of the source and total agree with an ideal measurement to within a probability error $\epsilon$, even if the source has an untouched partner elsewhere. Allow any repair after the beam has gone.

For many slots and small error, the minimum initial meter excitation per slot is asymptotic to **$A^2/(4\epsilon)$**, where $A$ is the largest allowed total shift. This matches the [pairwise price](quietsum.md). A superposition tagged by an outside reference exposes the information a repair cannot replace. In the other direction, one collective wave reads the total. Broad uncertainty in all the differences hides the timing.

For eight slots and total two there are 36 allocations. With the example settings a single pair shows distance .01941 from undisturbed. Eight jointly give .03397, the worst for this part of the measurement. With much stronger noise, including split allocations raises the worst from .87413 to .91199. The display error has a separate bound.

The geometry explains which directions in a wave matter and how their costs add. The time slots, fixed step and coherent quantum source were supplied. No energy has been transferred from that source by this argument. A different meter could have a different cost. The simplest one to try next is a single oscillator that keeps the running sum.

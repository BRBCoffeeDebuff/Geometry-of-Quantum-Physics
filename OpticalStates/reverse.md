# 36T · Does running the drive backward explain the light?

[What a stretched pulse looks like](ruler.md) · [Mathematics](reverse-proof.md) · [Apparatus](reverse-check.md)

A device doubles one component of a wave and halves the other. Its reverse restores both. Feed it empty space, run it backward, and the final detector always stays quiet. **What was in the middle?**

A perfect return leaves room for very different answers. Imagine an instrument that knows the wave setting. It can prepare a fresh ordinary wave at the stretched setting and undo that instruction later. An empty input stays empty. In quantum optics an ideal powered stretch creates a squeezed pulse on the outward trip, and the inverse absorbs it again. Both explanations give perfect returns.

## Put a weak probe on opposite sides

Use the same receiver and the same probe amplitude in two separate runs.

1. Drive the empty input forward. Compare the output with a reference wave of amplitude one along the doubled component.
2. Send that reference wave through the reverse drive. Compare the output with empty space.

| Model at gain two | First quiet rate | Second quiet rate | Return to empty |
|---|---:|---:|---:|
| Ordinary waves and reversible labels | 36.79% | 77.88% | 100% |
| A detector seeing half the power in the model below | 47.36% | 61.65% | 100% |
| Ideal physical stretch | 53.63% | 53.63% | 100% |

For an ideal unitary drive the two probabilities agree by taking the complex conjugate of an amplitude. We can ask for this equality as an independent experimental fact without assuming a unitary drive. Also check both zero-probe rates. The [result](reverse-proof.md) only needs equality of the two rates **after dividing each by its own zero-probe value**. One nonzero probe size suffices in the exact model.

![Two perfectly reversible models disagree on exchanged probes and noisy-reference scores. Fresh noise breaks the perfect return.](reverse.png)

## Why two points can matter

A quiet scan records the chance of silence for many reference settings. With the area calibrated, it also describes a distribution of possible settings. Add random shifts to the pulse made by the drive, with the shifts drawn from the empty scan. In another experiment shift an empty input, this time drawing from the pulse's scan. Both recipes give exactly the same scan because they add the same two distributions in opposite orders.

If the reverse device accepts either recipe interchangeably and moves shifts by the stated gain, its outputs have to agree as well. This says that **two independent spreads add up to a known bell curve**. A classical probability theorem forces both spreads to be bell curves. Optical uncertainty then restricts how the spread can be shared. Equal normalized responses to the exchanged probe leave only the ideal squeezed pulse.

It follows that the [separate random-reference experiment](ruler.md) must give 40% silence at this gain. That pulse can supply the [missing reference](missing.md) for reconstructing many-mode states. No need to assume that a physical device maximizes the random-reference score. The new premise is the reciprocal comparison, along with the full shift and mixture controls.

## Where this stops

A receiver with imperfect efficiency can give perfect returns and violate reciprocity even in conventional quantum optics. An unknown offset, access to the randomizer, or a hidden mode can spoil the inference. Checking two points does not verify the other assumptions. In particular, the drive must act on actual inputs and carry their displacements correctly. Merely rewriting the time coordinate does no work.

This explains how to recognize a quantum reference from operations on a calibrated optical mode. We still need a physical reason for the reciprocal relation, a power source for the drive, the scale of the action unit and an account of the individual recorded outcome.

[Prior art and frozen comparison](reverse-protocol.md) · [Research index](README.md)

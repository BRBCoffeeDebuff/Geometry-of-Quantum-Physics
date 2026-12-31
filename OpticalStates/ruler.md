# 36S · Can a noisy reference select a unique pulse?

[The geometry of time histories](route.md) · [How the pulse can supply a reference](missing.md) · [Test and costs](ruler-check.md)

A wave has two components a quarter of a cycle apart. Imagine a device that doubles one component and halves the other. It can draw energy from a pump. Now switch off the incoming wave. Does the device leave the receiver looking at empty space, or has the drive created light?

Try **adding noise on purpose**. Shift the reference along the doubled component by a fresh random amount on every launch. Count how often the detector stays quiet. The random shift must be independent of the pulse.

| Pulse arriving at the calibrated detector | Quiet frequency predicted in this test |
|---|---:|
| Empty, or the best mixture of ordinary coherent waves | 34.30% |
| Ideal stretched vacuum | **40.00%** |
| Same stretch, axes exchanged | 22.19% |
| Same occupation frequencies with randomized phase | 29.16% |

The stretched pulse has more fluctuation along the moving reference and less across it. It tolerates a wider range of shifts. Stretch it too much and its best match becomes too weak. The optimum is unique **among all one-mode states**, even those with highly irregular shapes. If the true rate is at least 39.84%, at least 99% of the state's weight lies along the target direction.

![Quiet probability against gain, a two-point distribution that selects a different pulse, and false equality caused by shared random displacements](ruler.png)

## Why the geometry matters

Consider two positions of the moving reference. Their waveforms differ by a known multiple of a single measured shape. [The minimum on the time boundary](clock.md), once calibrated, assigns a squared distance to that difference. The square root of the predicted match probability gives a bell-shaped function of the separation. On a single straight line of reference settings the comparison amplitudes can all be taken real and positive in the reconstructed optical model.

Put the comparisons for every pair of positions in a table. The direction that best fits the whole table is a Gaussian of a particular width. The [proof](ruler-proof.md) obtains that width, the 40% limit and the nearest competing score directly from this table. The shortest conventional derivation uses the spectrum of a squeezed thermal state. Both give the same answer.

**Why not use two positions instead?** Choose only the two opposite shifts with the same variance. A coherent superposition of those two waves now achieves about 50%, against just 17.85% for the proposed stretch. Matching the spread of the settings loses the result.

## What this earns

The [previous test](missing.md) worked on light with a completely scrambled phase. This comparison can check the actual orientation supplied by a temporal drive. If it reaches its maximum for a nonzero stretch, the pulse supplies exactly the special reference needed for the multimode reconstruction. An optional two-copy version works without knowing a constant displacement. The copies must be independent.

We chose the random shifts from the desired gain and found out which pulse best tolerates them. **There is still no explanation of why a device must prepare the optimizer.** A passive change of coordinates supplies no light. A source told the desired mean on each launch can emit an ordinary coherent wave and leave an empty input empty. Observing the predicted signal would test the preparation and the detector model. Standard quantum optics already predicts it.

[Derivation and two-copy estimate](ruler-proof.md) · [Predeclared comparison](ruler-protocol.md) · [Measurement budget](ruler-check.md) · [Index](README.md)

# 41L · How much can the shape change?

A source with independent fermions and full control of their orbitals is asked to make one prescribed traveling wave. [Perfect success](whichwave.md) forces a particular pulse family. What if it gets very close?

**If the source passes the complete state test with probability at least 99%, then the requested wave must itself match some member of the family with probability at least 97%.** The member can be in any one physical stream, at any time and width. The shape is a square root of frequency times an exponential. The two corresponding orbital intensities have the familiar Lorentzian profile in time.

More generally, for preparation fidelity of at least 96%, the error in the best pulse match is at most three times the preparation error. Both errors mean one minus squared overlap. The factor three cannot be decreased, even for arbitrarily small errors.

![The first and third shapes together approach the factor three. Two orthogonal waves look almost identical after keeping only a narrow frequency band.](nearshape.png)

## Why three?

The wave amplitude treats all ways to share a fixed energy between a particle and a vacancy equally. In a useful basis the first change in shape can be absorbed by moving or stretching the pulse. The next change, the third shape in our list, is split equally among **three** orbital pairs. Adjusting the two separate orbitals can copy two of those terms to first order. One third of the change in squared amplitude remains as preparation error. The [proof](nearshape-proof.md) shows that no other small distortion does worse.

## What can fool us?

Take two exactly orthogonal waves. Keep only the narrow band below one hundredth of the inverse pulse width. After renormalization their apparent agreement exceeds 99.997%. The band kept less than 0.06% of either wave. No amount of repetition of that conditional measurement repairs the missing information.

The result restricts a source in conventional quantum mechanics. Its strength is that small errors no longer remove the shape prediction. A complete state test still needs a physical readout, and nothing sets the duration or the size of a quantum here.

[Proof](nearshape-proof.md) · [Tests and controls](nearshape-check.md) · [Literature and predeclared comparison](nearshape-protocol.md) · [Index](README.md)

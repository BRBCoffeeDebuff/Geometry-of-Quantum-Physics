# 44S · Let the surface choose the fringe

Imagine a circular frame with the phase of an interferometer marked around its rim. A height of +1 means the first output always wins. At −1 the other always wins. A height of zero means equal chances. Suppose we know the exact heights near the top and bottom of the interference curve. Can we fill in all the other answers by stretching the least energetic sheet across this frame?

**The sheet gives a wrong prediction.** We fixed the correct response within 15° of a perfect yes and a perfect no. At a phase of 60°, the sheet predicts **60.13% yes**. Ordinary quantum optics predicts **75%**. A direct computer minimization that was free to choose every uncalibrated height agrees with the sheet calculation.

![Two calibrated green arcs on a circular sheet and the fringe compared with the quantum answer](freerim.png)

The left picture looks down on the sheet. Red means high and blue means low. The white curves join equal heights. The sheet becomes nearly level across much of the middle by concentrating the change close to the two green arcs. When the arcs shrink to points, the cost of holding up just those points tends to zero. Even an exactly correct initial rate of change of the miss probability leaves this escape open.

The conventional prediction takes one line. Two equal arms return amplitudes $1/2$ and $e^{it}/2$ to the first output, so $P=|1+e^{it}|^2/4=(1+\cos t)/2$. A coherent classical wave gives the same intensity fraction. Converting that fraction into a yes frequency still requires a readout law.

There is a way to recover the cosine by allowing a second signed height. Require the two heights to form a unit arrow at every phase and the arrow to reverse after half a turn. Now it cannot hide near zero. The least-energy arrow rotates uniformly. This adds a whole relation between two signals. The challenge is to explain that relation independently.

The earlier [distance between light histories](../ActionScale/boundary.md) uses actual field data on a time boundary. This calculation uses detector probabilities on a control dial. The mathematical filling is the same operation. The measured quantities and their units have changed. A surface that computes the distance between waves need not select their outcomes.

[Derivation](freerim-proof.md) · [Independent checks and 500-trial design](freerim-check.md) · [Literature](freerim-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

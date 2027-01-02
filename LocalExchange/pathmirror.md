# 92J · Why even every mixer can miss the tag

[Index](README.md) · [Prior work and test design](pathmirror-protocol.md) · [Program](pathmirror.py) · [Data](pathmirror-data.csv) · [Fringe](pathmirror-angles.csv) · [Replacement](pathmirror-control.csv) · [Risk](pathmirror-risk.csv) · [Replay](README.md#replay)

**Swapping paths cannot tell us whose phase it was.** Let a single photon be spread evenly over two paths, with a plus or a minus sign between them. Exchanging the two paths leaves plus unchanged and multiplies minus by an overall sign. Neither change affects any output intensity. The [one-bit trick](singleblock.md) survives. The receiver can still use the preparation bit to undo an initial minus.

Try something stronger. Replace the photon by a fresh, known plus, leaving any bit in the receiver alone. A direct reader at zero imposed phase always answers plus. A reader that reverses its interpretation on half the launches now reports plus just half the time. That difference will motivate the next test.

![The untagged and tagged fringes coincide until the pulse is replaced.](pathmirror.png)

## Any lossless mixer, even with a record of missed events

The general ambiguity is [Matsumoto's Theorem 5.3](pathmirror-protocol.md). Here is a construction that needs only a fair classical label in addition to whatever memory the original reader already used. If the original had no correlated memory, the example requires no entanglement.

The incident system is exactly the two-dimensional space of a single photon in two matched paths. A trusted operation $\Phi$ acts on it alone. Suppose $\Phi$ is trace preserving and unital, meaning it leaves the maximally mixed state $I/2$ fixed. This includes any combination of known rotations, swaps and mixtures of them, without an intermediate record. Let the source and reader have joint state $\rho$ on path and memory. Denote the final measurement effects by $E_j$. Include every classical outcome, including misses, in a single measurement.

For a joint matrix define
$$
 \mathcal F(A)=(Y\otimes I)A^T(Y\otimes I)
$$
with $Y$ the Pauli matrix and the transpose on **both** systems in fixed bases. This maps valid states and measurements to valid ones. It preserves $\operatorname{tr}(AB)$ when applied to both factors. On the path alone it sends $A$ to $(\operatorname{tr}A)I-A$ by direct multiplication. The latter map commutes with $\Phi$ by preservation of trace and identity. Including the memory transpose preserves commutation with $\Phi\otimes{\rm id}$.

On heads prepare $\rho$ and use $E_j$. On tails prepare $\mathcal F(\rho)$ and use $\mathcal F(E_j)$. The halves give identical probabilities for each $j$ and each trusted operation, while the traveling path state averages to $I/2$. This is a choice of two state descriptions and two analyzers. No apparatus transposes an unknown state. For a qubit without a memory, the geometry just reverses the preparation and analyzer arrows together. Their dot product stays fixed. The same proof works for multiple reader settings. It makes no claim for an accessible second launch, arbitrary extra optical modes or invasive intermediate measurements.

With a fresh independent reader the mixture has no response to any phase. For an arbitrary path state $\rho_Q$ the best success on a fresh fair relative sign is $(1+2|(\rho_Q)_{01}|)/2$, by diagonalizing the two-by-two difference. A completely mixed path gives chance. A trusted replacement by a pure state breaks the commutation used above. Such an operation can reveal the difference between the two examples. Its general force still needs proof.

## Checks and decision

Run **python3 -B LocalExchange/pathmirror.py** in the [pinned environment](README.md#replay), seed 92010. [300 full matrix cases](pathmirror-data.csv) with memory dimensions 1, 2 and 5, two to five possible records and up to three mixed rotations verify equality within $10^{-10}$. Leaving the measurement unpaired generally spoils it. The [fringe](pathmirror-angles.csv) follows $\cos^2(\phi/2)$ with and without a swap. Classical equal-amplitude waves give these same normalized intensities.

At zero phase, replacing a fraction $r$ by plus gives plus probabilities $1$ and $1-r/2$ for these readers. [The control](pathmirror-control.csv) also shows the effect of discarding the tag. At full replacement use [200 independent records](pathmirror-risk.csv). Reject the direct model below .75 plus and the tagged example above .75, leaving equality unresolved. Assign missing data against the proposed rejection. Under an independently verified .02 total probability allowance the binomial tails, including equality, are below $3\times10^{-39}$ and $2.1\times10^{-11}$ respectively. A different arrival time, spectrum, or switch signal that discloses the replacement could change the reader. Neither these powers nor the example alone certify an arbitrary source.

**Decision.** Retire every path-only lossless mixer as a universal way to locate phase in this qubit test. The obstacle already exists in ordinary quantum mechanics. Try a fresh probe with the same memory.

# 43W · When a map of light preserves angles

[Research index](README.md) · [Screen and plan](raycost-protocol.md) · [Proof](raycost-proof.md) · [Independent checks](raycost-check.md)

Put each pure two-mode preparation on a globe. Latitude tells you how evenly the two modes share intensity. Longitude records their relative phase. A common phase change leaves the point in place. For light these coordinates describe a state of two modes. A rotation on the globe need not be a rotation of the apparatus in space.

Program a second globe of outputs. As you vary one input phase, track how the output projector changes. Charge each Fourier component in proportion to how many times it cycles. Average over both phase controls, all settings and all choices of axes. This cost uses only comparisons between rays. It ignores the phase that made the [previous calculation](ballflow.md) sensitive to the choice of reference.

**What could keep an inexpensive device from sending nearly everything to one pole?** Requiring every point of the globe to have exactly one preimage sounds strong. It fails. Stretch the map as if using a magnifying lens. It stays smooth and invertible. The steepest part eventually fits into a tiny cap and the average cost tends to zero. Ordinary squared slope misses this change too, in a different way. Its average stays exactly two.

![A stereographic squeeze lowers cost while bias grows. A balanced twist increases cost.](raycost.png)

## What works

Require instead that uniform settings give an output cloud centered at the origin. This can be checked by measuring just the three mean polarization components. It also follows if every pair of opposite settings gives opposite outputs. Now the lowest cost is $2/3$. The only maps attaining it are rigid rotations and reflections. Hence they preserve every pairwise transition probability in the usual qubit description. A near minimum with small bias also gives a bound on the *mean* distortion.

Try twisting each latitude by an angle proportional to its height. This preserves even the full uniform distribution. It costs extra. Pick points at heights $1/2$ and $-1/2$ on the same meridian. A rigid map leaves their intensity overlap at 75%. A twist by $\pi$ times the height takes it to zero.

## Where the explanation stops

An ordinary lossless linear two-mode mixer already preserves inner products by $U^\dagger U=I$. Our longer derivation allows arbitrary nonlinear programs of known settings and recovers ray symmetry from **balance, purity and minimum cost**. It does not derive these constraints, determine the overall phase or explain why a single count has the probability given by a squared overlap. Even reflection is allowed by the geometry. Conjugation of arbitrary unknown states is not an ordinary quantum channel.

Next ask what this phase average means as one filling now that the common phase has disappeared.

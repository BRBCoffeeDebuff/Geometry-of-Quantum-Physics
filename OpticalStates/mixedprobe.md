# 43D · Multiply two pulse shapes to see what their order can change

[Proof](mixedprobe-proof.md) · [Numerical test](mixedprobe-check.md) · [Prior work and comparison](mixedprobe-protocol.md)

Two controls can change a common phase without leaving any visible disturbance. Start with a blank signal, apply the controls and reverse each as in [43C](twodrives.md). Look for anything left over beyond a phase. Halve both weak drive strengths and the probability of a disturbance drops by about a factor of sixteen, provided the leading response is nonzero.

There is a geometric shortcut for that leading response.

1. Multiply the two pulse profiles point by point.
2. Fill that product into the half-plane at the least possible squared slope, as for [one wave](../ActionScale/boundary-proof.md).
3. Multiply this cost by a single constant for the chosen pair of channels.

That is the entire coefficient of the fourth power of drive strength. The proof uses a quantum vacuum with positive excitation frequencies, disjoint-support commutation on the line and the [energy limit](meanpower.md) for superpositions through two insertions. No assumed list of extra fields or symmetry of magnification is needed. In a conventional current algebra the rule follows directly because the commutator multiplies the profiles. Here that dependence follows from the assumptions.

![The product-profile limits and a numerical false zero](mixedprobe.png)

On a ring, a cosine multiplied by a uniform second drive gives a coefficient of .125 for the spin currents. Replacing the uniform drive with the same cosine gives .0625. The constant part in the squared cosine contributes nothing and the remaining wave oscillates at twice the frequency with half the amplitude.

**Exact conclusion on the line.** Test one nonzero compact overlap per pair. If each coefficient vanishes exactly, the fields are jointly Gaussian. Checking the covariance then tells us whether the chosen components are independent. A single finite reading cannot establish the required zero. A full rotation can conceal a coupling and a laboratory can only bound a small response. Even measuring a nonzero value would distinguish two couplings that ordinary quantum theory already permits.

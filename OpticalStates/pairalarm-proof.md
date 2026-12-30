# Three equally spaced phases are optimal for finding hidden pairs

[Guide](pairalarm.md) · [Search and controls](pairalarm-protocol.md) · [Reproduction](pairalarm-check.md)

## Apparatus and result

Use the [48K balanced delay interferometer](collectone-proof.md) on $M\ge2$ incident bins with independent vacuum in the unused port. Both paths reach the observed output with magnitude $1/2$ and relative delay one slot. Choose the phase of the delayed path afresh, independently of the input. Count the full output including the two boundary times. An alarm means **at least two** collected photons, irrespective of arrival times. The other output is inaccessible. Assume identical transfer on every permitted internal label. The input can be entangled with an unobserved system.

The maximum over phase distributions of the minimum alarm probability for inputs supported on at least two photons is
$$
\ell_M=\frac14-\frac18\cos\frac{\pi}{L+1},
$$
where $L$ is the largest odd integer up to $M$ for a single internal state. With two or more allowed internal labels, $L=M$. Zero first and second circular moments are sufficient, and necessary except at $M=2$ with extra labels. The smallest design has three equal weights a third of a turn apart, except in that case where two opposite phases suffice. Even without knowing $M$ the guaranteed limit is $1/8$. This is a minimax statement. A fixed unfavorable input need not be worst at every phase.

## 1 · Reduce all input counts to a pair

On one input particle write $S|k\rangle=|k+1\rangle$ for $k<M$, zero at $M$. Its effect for arriving at the observed port is
$$
T_\phi=\tfrac12 I+\tfrac14(e^{i\phi}S+e^{-i\phi}S^\dagger)
$$
up to the choice of sign of $\phi$. This is the compression of the isometry on the full output time range. The term at the last input time has both outgoing copies, despite truncating $S$ in the **effect**.

In the first-quantized description the event that two specified tensor factors are collected is contained in the event of at least two collected. Compress this positive inequality from the output space to the input. For a symmetric $n$-body state, the pair marginal lives on the symmetric two-body space including internal labels. Thus a lower bound for $\mathbb E(T_\phi\otimes T_\phi)$ there holds for all $n\ge2$. Number coherences drop out. Conversely a minimizing pair is an admissible input.

## 2 · The chain left by averaging

Zero first and second circular moments remove every term except
$$
H_0=\tfrac14 I+\tfrac1{16}(S\otimes S^\dagger+S^\dagger\otimes S).
$$
This moves one particle forward and the other backward. Their **sum of time indices** stays fixed. Each such diagonal is a path of length $r$ vertices, with possible lengths $1,\ldots,M$. Its normalized eigenvectors at vertex $i=1,\ldots,r$ have entries $\sqrt{2/(r+1)}\sin(k\pi i/(r+1))$ and eigenvalues $1/4+\cos(k\pi/(r+1))/8$. Swapping particles reflects the chain. Symmetric vectors have odd $k$.

For a single internal state choose the most negative allowed cosine. Odd length $r$ permits $k=r$. Even length only reaches $k=r-1$ and does worse than length $r-1$. Thus length $L$ as stated is optimal. With an antisymmetric pair of internal labels an antisymmetric temporal wave is also allowed, since their product is symmetric. All $k$ are then available. A state attaining the floor occupies $(i,L+1-i)$ with the signs of successive entries alternating.

## 3 · Why no other distribution improves the guarantee

That same fixed-sum state has expectation $\ell_M$ at **every** phase. All terms removed by averaging move it to a different time sum. Thus no phase law can guarantee more. For equality this vector must be a lowest eigenvector of the actual average. The terms changing the sum by $+1$ and $+2$ are the first and second moments times $(S\otimes I+I\otimes S)/8$ and $S\otimes S/16$. They land in orthogonal subspaces, and each has nonzero action on the chosen state when $L\ge3$. For the first, the first two alternating sine magnitudes are unequal. For the second there is an interior term. When $L=1$ at $M=2$ use the state at $(1,1)$. The only remaining case, $M=2$ with additional labels, has an antisymmetric temporal eigenstate at length two annihilated by both raising terms. **This case requires separate treatment.**

For those extra labels at $M=2$ the unrestricted minimum is $3/16$. The antisymmetric sector always gives $3/16$. The symmetric block for a law with moments $m_1,m_2$ on the ordered basis $|11\rangle,(|12\rangle+|21\rangle)/\sqrt2,|22\rangle$ has diagonal $(4,5,4)/16$, with adjacent lower entries $\sqrt2 m_1/8$ and bottom left $m_2/16$. It suffices that this block minus $(3/16)I$ be positive. Small residual moments can therefore still be optimal. For two opposite phases the equal-weight choice $m_1=0, |m_2|=1$ already attains $3/16$. A single phase has minimum $1/16$. Hence the minimal design in this exceptional case uses **two** settings. The moment necessity and three-setting minimum above apply to all other cases.

When both moments vanish, $1,e^{i\phi},e^{2i\phi}$ are orthonormal in the phase law, requiring at least three support points. With three the square evaluation matrix weighted by square roots of the probabilities is unitary. Column norms give equal weights, and orthogonality gives ratios of phases equal to nontrivial cube roots of unity. This proves the minimality and uniqueness up to common rotation and permutation.

## 4 · Detector response

With independent per-photon efficiency $\eta$ the pair bound becomes $\eta^2\ell_M$ by applying the same two-factor argument. With a balanced splitter on that one output and two idealized threshold detectors of equal efficiency, require both to respond within the same gate. The lower bound becomes $\eta^2\ell_M/2$. Indeed the selected pair can occupy opposite arms in two orders of weight $1/4$ each, and extra photons cannot prevent both clicks in this detector model. Both bounds are attained by the indicated pair. Dead time spanning gates, phase information at the source, missing end bins and wave-shape dependent efficiencies require new controls. A detection-frequency change without such calibration is not a fundamental discrepancy.

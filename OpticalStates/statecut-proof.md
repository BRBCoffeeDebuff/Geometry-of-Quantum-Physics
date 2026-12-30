# A positive operator measured with four arrangements

[Overview](statecut.md) · [Registration](statecut-protocol.md) · [Trials](statecut-check.md)

## Scorecard

Fix the input along a known axis. Use a local basis in which that axis is $Z$ and the perpendicular equatorial axis is $X$. This is a rotation of the Pauli frame. For $ZZZ$ let $D$ be the score by the number of negative signs.

| Negative signs | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $D$ | 1 | 2 | 44 | 128 |

At each of $ZXX,XZX,XXZ$ let $M_i=(6\text{ if }s_i=+1,\ -48\text{ otherwise})s_j s_k$ where $i$ asks $Z$. Form
$$H=E[D]+\frac13\sum_i E[M_i].$$

**Claim.** $H\ge0$ for every three-qubit density matrix. No permutation or phase covariance assumption on that state is needed.

## Proof

The score operator has diagonal $D$ and off-diagonal operator $\sum_i(-7+9 Z_i)X_jX_k$. In the computational basis it flips two bits, with entry 2 if the unchanged bit is zero, $-16$ otherwise. It preserves even and odd parity.

In the even block separate the weight-two plane of zero-sum vectors. There the eigenvalue is $44+16=60$, twice. In the odd block the corresponding weight-one plane has eigenvalue $2-2=0$, twice. The two remaining blocks, in the extreme string and uniform remaining vector bases, are
$$\begin{pmatrix}1&2\sqrt3\\2\sqrt3&12\end{pmatrix},\qquad
\begin{pmatrix}128&-16\sqrt3\\-16\sqrt3&6\end{pmatrix}.$$
Both determinants vanish and both traces are positive. This proves the claim. The superposition $(|001\rangle-|010\rangle)/\sqrt2$ attains zero. The diagonal term alone is positive on every sign law. The mixed terms alone are not a valid nonnegative score, even on the quantum state with every axis $X$ positive and zero $Z$ mean.

For the [50L planar family](zeropair-proof.md) each particular string with $j$ negatives has probability $(1+(3-2j)R-3Rd(-1)^j)/8$ at $ZZZ$. At $ZXX$ the pair product vanishes and the triple is $-Rd$. Thus
$$H=(267-507R+3Rd)/8-27Rd.$$
For $d=1/3,\ R=3/\sqrt{40}$ the result is $-0.89618414\ldots$. The sharp optimum gives $-1.01554203\ldots$. Hence neither table has a quantum state even for this single preparation. The claim is relative to the two trusted local measurements at each site. It is not a device-independent Bell inequality.

## Why testing two readers separately misses this

Represent a real qubit ray by the two-vector $(\cos(t/2),\sin(t/2))$. Its real projector is $(I+Z\cos t+X\sin t)/2$. Any planar two-reader probability of $++$ separately affine in the question vectors is a real biquadratic form in the two ray vectors after homogenizing with their squared norms. Nonnegativity on unit rays extends to all real vectors. By [Calderón's theorem](statecut-protocol.md) it is a sum of squares of bilinear forms. Vectorize the coefficient matrices and sum their outer products. The resulting positive matrix gives exactly the tested probability. Sign reversal gives all the complementary rays, so normalization fixes its trace to one. Conditioning on a fixed third reading of positive probability preserves the hypotheses by consistent marginals. This works separately for each such slice, without requiring the slices to have a common extension.

The triple failure therefore locates a real limitation of independently valid planar projections. It does not identify a unique new physical rule for combining them.

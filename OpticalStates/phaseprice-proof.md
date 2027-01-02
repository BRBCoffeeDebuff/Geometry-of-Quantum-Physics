# A sharp trade between phase and pair correlation

[Picture](phaseprice.md) · [Prior work](phaseprice-protocol.md) · [Test](phaseprice-check.md)

## Domain and result

Input $\rho_t$ is the pure state $(|0\rangle+e^{it}|1\rangle)/\sqrt2$ with $t$ uniform on the regular hexagon. Use one fixed completely positive trace-preserving channel $\mathcal E$ to three labeled qubits. The input label is unavailable to it. Let $M_t=X\cos t+Y\sin t$ in the equatorial plane of each qubit. Define dimensionless scores

$$R=E_t\,\tfrac13\sum_i\langle M_t^{(i)}\rangle_t,\qquad
 C=E_t\,\tfrac16\sum_{i<j}\langle X_iX_j+Y_iY_j\rangle_t,$$

where expectations are in $\mathcal E(\rho_t)$. For an asymmetric channel $R$ is the mean matched sign. The maximizing examples have identical sinusoidal responses at every receiver. The same proof holds with uniform continuous phase or any regular polygon with at least three vertices.

**Theorem.** Every such channel obeys $R\le2/3$ and $R\le1/2+C/4$. If each pair for each tested input admits [49B's independent planar sign rule](thirdreader-proof.md), then $C\le1/2$ and $R\le5/8$. This optimum is attainable even with separable full two-qubit marginals on the equator. No symmetry or covariance of a competing channel is assumed. The planar laws may depend on the tested input. There is no requirement here of affineness of their underlying instructions.

## Bound from the channel

Use the normalized Choi matrix $J=(I\otimes\mathcal E)(|\Phi\rangle\langle\Phi|)$ with $|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$, using $I$ here for the identity map. Index 0 denotes the reference. The expectation of an output operator $B$ at input $\rho$ is $2\operatorname{tr}[J(\rho^T\otimes B)]$. The mean of $\rho_t$ is $I/2$ and the two quadratures have covariance $I_2/2$. Hence $R=\operatorname{tr}(JF)$ and $C=\operatorname{tr}(JG)$ with

$$F=\tfrac16\sum_i(X_0 X_i-Y_0 Y_i),\qquad G=\tfrac16\sum_{i<j}(X_i X_j+Y_i Y_j).$$

The minus sign comes from $Y^T=-Y$. It makes $F$ flip an equal reference and output bit together, with matrix element $1/3$. The operator $G$ interchanges unequal output bits with matrix element $1/3$.

Split the register by output bit count minus reference bit. In a block with reference 0 and $k$ output ones, the coupled sector has reference 1 and $k+1$ output ones. Write $D_k$ for the normalized uniform output over all strings with $k$ ones. For $k=0,1,2$ the two uniform directions form a block. Its off-diagonal in $F$ is $\sqrt{(3-k)(k+1)}/3$, by counting bit flips. $G$ is diagonal with entries $g_k,g_{k+1}$, where $(g_0,g_1,g_2,g_3)=(0,2/3,2/3,0)$.

Thus the largest uniform-sector eigenvalue of $F$ is $2/3$. The outer blocks of $F-G/4$, up to reversal, and the central block are

$$\begin{pmatrix}0&1/\sqrt3\\1/\sqrt3&-1/6\end{pmatrix},
\qquad\begin{pmatrix}-1/6&2/3\\2/3&-1/6\end{pmatrix}.$$

Their largest eigenvalues are all $1/2$. The two unpaired extreme strings have zero score.

**Check the nonsymmetric states.** In the weight-one and weight-two sectors, $G$ is the adjacency matrix of the triangle divided by three. It gives $-1/3$ on the zero-sum plane. The outer blocks have no coupling there. Between weights one and two, label each pair by its missing index. The off-diagonal of $F$ is the same triangle matrix since we must keep the original one. Its norm on the zero-sum plane is $1/3$. Hence $F-G/4$ is at most $1/3+1/12=5/12$ there. Positivity and trace one of $J$ now imply both claims. The extra trace-preserving constraint cannot weaken these upper bounds.

For a pair with disk arrows $v,w$ and conditionally independent signs, the sum of the two same-axis correlations is $E[v\cdot w]\le1$, proving the stated cost. This is the planar part of a familiar [separable-state bound](thirdreader-protocol.md).

## A channel at equality

Use three Kraus operators with columns specified by

| Operator | Input zero | Input one |
|---|---|---|
| $K_0$ | $D_0/2$ | $\sqrt3 D_1/4$ |
| $K_1$ | $3D_1/4$ | $3D_2/4$ |
| $K_2$ | $\sqrt3 D_2/4$ | $D_3/2$ |

Each column has total squared length $(4+9+3)/16=1$ and the columns in each row are orthogonal. This gives a trace-preserving channel. The three vectorized operators lie in the top eigenspace above. On any equatorial state the output populations of $D_0,D_1,D_2,D_3$ are $(1,3,3,1)/8$. Thus $C=1/2$, $R=5/8$.

To check the full marginal, use phase covariance to set $t=0$. The state is real, invariant under flipping all bits and permutation symmetric. Single $Y,Z$ and mixed products of distinct axes vanish by reality or bit flip. The diagonal distribution is uniform in the bit basis, so $\langle ZZ\rangle=0$. The absence of coherence between weights differing by two gives equal $XX,YY$, both $1/2$. The $X$ means are $5/8$.

Choose a sign $s$ fairly and an independent sign $h$ with mean $5\sqrt2/8$. Give each receiver the equatorial state pointing along $h e_{t+s\pi/4}$. This mixture of two-fold product states has the same local Pauli means and pair tensor, proving equality of the full marginal at all phases. The unconstrained $2/3$ is attained by [49B's $V_3$](thirdreader-proof.md).

## Failure on all three together

Each pair saturates $E[v_i\cdot v_j]\le1$, so a common independent-arrow model would require the same unit arrow almost surely for all three outputs. It would give

$$\langle M_t^{(1)}(X_2X_3+Y_2Y_3)\rangle=\langle M_t^{(1)}\rangle=5/8.$$

In the actual channel the outer Kraus terms cannot contribute because the swap on the last pair needs one of each bit and the first bit must flip. Only the central term contributes. Its weight is $9/16$ and its normalized contraction is $4/3$ by [49B](thirdreader-proof.md), giving $3/4$. The pair description therefore fails on a three-way statistic. The expression is a sum of means from different settings.

## Classical record benchmark

A measure-and-prepare channel first draws a classical label from a positive operator measure. Write a qubit effect as $w(I+b\cdot\sigma)$ with $|b|\le1$ and $\sum w=1$ (or use densities). Let $u$ be the average planar output Bloch vector at that label. Phase averaging gives $R=\sum w\,b_{\parallel}\cdot u/2\le1/2$. Measure in a random phase basis from the hexagon and prepare all receivers along the indicated direction to attain it. A device told the source label would bypass the premise. A deterministic physical implementation of the constrained channel can use two extra qubit carriers and an environment of dimension three recording the Kraus index coherently, then ignore it. For fixed-frequency photonic dual rails the two blank photons already account for an extra $2\hbar\omega$ of incident energy. This is bookkeeping under standard quantization, with control work unspecified.

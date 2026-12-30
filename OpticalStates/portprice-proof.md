# An exact path reduction for independent sites

[Reader](portprice.md) · [Checks](portprice-check.md) · [Literature and protocol](portprice-protocol.md)

### Assumptions and result

Use the [54U preparation](portprice-protocol.md), with $K\ge1$ an integer and a pure reserve $\chi=\sum_{j=0}^K r_j|j,K-j\rangle$. Initially the left site has a known unit apart from its share and the right has vacuum. All other inputs are fixed product blanks. Each site applies a fixed local conserving isometry. The entire net output apart from the reserve is either $(1,0)$ or $(0,1)$ with certainty, with right probability $M$. No common auxiliary randomness, unobserved energy or postselection. Let $F$ denote the unconditional probability of passing the joint pure reserve test. With one state per local reserve level the achievable maximum is

$$
F_K(M)=(1-M)^2+\max_{s\ge0}
\left(\sum_{\ell=1}^{K}s_{\ell-1}s_{\ell}\right)^2,\qquad
s_0=\sqrt{1-M},\quad\sum_{\ell=1}^{K}s_\ell^2=M.
$$

**Local determinism for a fixed level.** Projections onto the possible joint receipt values commute with local totals. Contributions from different $j$ therefore cannot cancel in a forbidden receipt. Each populated $j$ starts as a product across sites and stays product for that component. Two independent local outcomes whose sum is fixed are each deterministic. Thus some subset $J$ of levels diverts to the right, necessarily excluding $K$. Its probability is $\sum_{j\in J}|r_j|^2=M$. No actual level measurement has been inserted.

**Projection.** Correct receipts retain their reserve index, whereas diverted receipts increase it by one. Projecting the reserve back, taking the triangle inequality within each of the two orthogonal receipt spaces and adding squared norms gives

$$
F\le(1-M)^2+\left(\sum_{j\in J}|r_jr_{j+1}|\right)^2.
$$

Neutral environment records cannot improve this upper bound. Real nonnegative amplitudes and identical remaining states within each receipt attain it. The sites implement the same decision from complementary levels. These maps preserve local totals and orthogonal columns, and extend with blanks to local unitaries in each total.

**Combine disjoint runs.** Draw an arrow from $j$ to $j+1$ exactly when $j\in J$. Each run ends with one inactive vertex, and isolated vertices count as runs. For each distance $\ell$ backwards from the endpoint put the moduli at that distance into a vector over runs, padding absent entries by zero. Its norm $s_\ell$ has the stated constraints. Consecutive vector inner products sum to the edge sum above. Cauchy–Schwarz bounds them by the adjacent norm products. Conversely use one run, $J=\{0,\ldots,K-1\}$ and $r_{K-\ell}=s_\ell$. This saturates the bound, including when some levels are unpopulated.

### Computing and interpreting the optimum

For $0<M<1$ set $x=(s_1,\ldots,s_K)$, and let $A$ be the symmetric $K$-vertex path with edge entries $1/2$. Maximize $x^TAx+s_0x_1$ at $\|x\|^2=M$. Use

$$
x=(\lambda I-A)^{-1}s_0 e_1/2,\qquad \lambda>\cos(\pi/(K+1)).
$$

The norm decreases continuously from infinity to zero by the path eigendecomposition and the nonzero first component of the leading eigenvector. The inverse has nonnegative entries by its power series. For any competitor $z$ of equal norm the objective loss is $(z-x)^T(\lambda I-A)(z-x)\ge0$. At zero diversion $F=1$. At full diversion $F=\cos^2(\pi/(K+1))$ by the leading sine mode of the remaining $K$ vertices. The last level cannot be occupied initially in that case.

A second Cauchy–Schwarz gives $F\le(1-M)^2+M=1-M(1-M)$. For fixed $0<M<1$, take $s_\ell$ for $\ell\ge1$ proportional to $M^{\ell/2}$ with the required total mass. The edge sum tends to $\sqrt M$ as the truncation grows. Thus the size-independent envelope is sharp as a supremum. At $K=1$, the exact formula simplifies to $1-M$. A zero-width store allows only $M=0$.

### Failure with one extra label

At $K=1$ give the paired reserve basis three labels $(a,b,c)$ at left energies $(0,0,1)$ with complementary right energies. Use positive amplitudes with squared values $(0.5,0.1,0.4)$. Send $a$ to $c$ with a right receipt, $b$ to $a$ and $c$ to $c$ with left receipts. Both local maps are injective once their receipt is included. They conserve charge and use no communication. Now

$$
M=1/2,\quad F=(\sqrt{0.1\cdot0.5}+0.4)^2+0.5\cdot0.4=0.588885\ldots
$$

The correct branch can move within a level to a more strongly weighted target. This breaks the proof of the $K=1$ ceiling. A separate analysis is needed for arbitrary multiplicities.

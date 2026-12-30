# What the full splitter fails to constrain

[Overview](onecut.md) · [Prior work](onecut-protocol.md) · [Checks](onecut-check.md)

## A common list

Use [45K's two local records](quietshare-proof.md), independent of settings, with private randomness absorbed separately into each. At perfect efficiency a single photon produces exactly one response for a full split. Set $A_j$ to the left response at $j/M$ and $D_j$ to **one minus** the right response at $(M-j)/M$. The target gives $A_j=D_j$ almost surely with mean $j/M$. A finite intersection makes the entire bit string $K$ common to both records. Include fixed endpoints 0 and 1. By data processing their mutual information is at least $H(K)$ and giving both the same string attains it. This equivalence uses the actual zero rates for neither and both at full transmission. No need to suppose the original records identical.

## Exact minimum on a full grid

Every $j/M$ must be a subset sum of the masses of $K$. Conversely, choose a subset of masses giving each such probability and use its membership as the corresponding answer. If distinct masses give identical strings, merging cannot increase the entropy.

Start at $n_0=M$, put $n_i=\lfloor n_{i-1}/2\rfloor$ and $w_i=(n_{i-1}-n_i)/M$ until zero. These decreasing weights suffice. Indeed the remaining masses can represent every integer from 0 through $n_i$ in units of $1/M$, and adding the next larger integer weight $n_{i-1}-n_i\le n_i+1$ leaves no gap. Induct from the last weight.

For any decreasing candidate $p_i$ with residual $T_i$ after $i$ masses, $MT_i\ge n_i$. To see this, assume $MT_{i-1}\ge n_{i-1}$. If $MT_i<n_i$, then $Mp_i> n_{i-1}-n_i\ge n_i$. Neither any of the first $i$ masses nor the entire remaining tail can produce $n_i/M$. This is impossible. Hence $w$ majorizes every admissible $p$, making $H(w)$ the least cost by Schur concavity. Arbitrary fractional masses were allowed. Equal entropies can correspond to different response maps.

At $M=8$ the weights are $(4,2,1,1)/8$, costing 1.75 bits. For $M=2^s$ the cost is $2-2^{1-s}$ bits by summing the capped geometric probabilities. The full-split grid costs need not increase from $M$ to $M+1$ because the tested sets need not be nested.

## All full fractions

The dyadic lower bounds tend to two bits. The [known geometric splitting construction](onecut-protocol.md) attains this. Give both counters $K=k$ with probability $2^{-k}$, $k=1,2,\dots$. The left answer is digit $k$ of the binary expansion of $x$, and the right is one minus digit $k$ of $1-y$. Use the terminating expansion for dyadics below one and all ones for one. The two probabilities are $x,y$ at all full splits. No uncountable intersection argument is required. The common index has unbounded support, but $H(K)=\sum k2^{-k}=2$ bits. This does not imply that two binary memory cells suffice.

The rule is measurable. Each index has finitely many jumps, but there is no common resolution. Stopping at digit $s$ and rounding $x$ down to $s$ digits introduces at most $2^{-s}$ absolute probability error when the fractions are perfectly complementary. A bounded number of reversals **uniformly across instructions** would be stronger. If each shared string makes at most $R$ switches on the grid, the set of its change locations must collectively cover all $M$ steps. This gives a support bound $\lceil M/R\rceil$, which by itself is not an entropy bound. Monotonicity is stronger still.

## One extra level of loss

Add $x=j/M,y=(M-j-1)/M$ for $1\le j\le M-2$. True exclusion there gives $A_j\le D_{j+1}=A_{j+1}$ almost surely. Thus the common string goes up exactly once. Its first one is uniform on $1,\ldots,M$ by the prescribed marginals. Cost is exactly $\log_2 M$ bits. The ordinary shared threshold realizes this law on the entire triangle and handles all remaining loss settings.

Even if the common string is allowed to be nonmonotone, **each of these extra comparisons is necessary within this list for that exact conclusion**. If comparison $j$ is removed, start with a uniform index $K=1,\dots,M$ and $A_i=D_i={\bf1}_{K\le i}$. In the $j$th answer swap membership of indices $j$ and $j+2$. This preserves all marginals and every required order except $j$. Now indices $j$ and $j+1$ yield identical strings. Merging them saves $2/M$ bits and produces doubles at the omitted setting with probability $1/M$. This is no lower bound for arbitrary alternative experiments.

## Imperfect data, no counterfactual measurements

Introduce deterministic sentinel endpoints $A_0=D_0=0$, $A_M=D_M=1$ purely for the proof. For each interior full split bound
$$
 |\Pr(A_j=1)-j/M|\le\epsilon,\qquad
 \Pr(A_j\ne D_j)=\Pr(\text{both or neither})\le e ,
$$
and for the adjacent settings $\Pr(A_j=1,D_{j+1}=0)\le o$. These are all directly estimable. Hypothetical lists of answers exist only in the local model. Within that model denote the first indices of one by $I,J$. A union bound gives $\Pr(I\ne J)\le (M-1)e=:b$. The expected number of falls of $A$ is at most $(M-2)(o+e)$, since any fall requires an adjacent double or a full-split disagreement.

For each step $j$, the positive part of the difference between $\Pr(I=j)$ and $\mathbb E(A_j-A_{j-1})$ is bounded by the probability of a fall at that step. Every first rise contributes to the increment, later rises only increase it. Both vectors sum to one. The half sum of absolute discrepancies between the expected increments and the uniform vector is at most $(M-1)\epsilon$ by telescoping the marginal errors. Thus total variation from a uniform first index is at most $t=(M-1)\epsilon+(M-2)(o+e)$.

Use $g_M(z)=H_2(z')+z'\log_2(M-1)$ with $z'=\min(z,1-1/M)$ and $H_2$ binary entropy. Entropy continuity by maximal coupling and Fano on $J$ predicting $I$ give the lower bound
$$
 I(S;T)\ \ge\ H(I)-H(I\mid J)\ \ge\ \log_2 M-g_M(t)-g_M(b)
$$
in bits. Negative lower bounds are vacuous. The quality depends strongly on efficiency. It remains a bound on **pre-existing** classical correlation with local fraction-only inputs. A particle assigned to a port upstream, a context-dependent signal or a later message need not admit these lists.

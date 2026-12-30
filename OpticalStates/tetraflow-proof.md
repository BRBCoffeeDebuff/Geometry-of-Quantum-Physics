# Eliminating leaves and filling the two central photon moves

[Reader](tetraflow.md) · [Checks](tetraflow-check.md) · [Literature and protocol](tetraflow-protocol.md)

Keep [54P's hypotheses](levelcycle-proof.md), including a sharp two-tick receipt per message, finite pure reserve of fixed total energy restored exactly, degenerate message dimension two, one forward field with a unique vacuum and one possible nonzero energy of three ticks. Independent pure ground-state receiver ancillas. Occupied label counts below mean Schmidt ranks within energy blocks. The label lower bound assumes at most two such labels per level, equal Schmidt weights within each level, and integer ticks. The mode bound does not require this restriction on the reserve.

### Each move has a scalar reference reduction

Send half of a Bell pair. For the state after encoding, project on initial source energy $k$ using the untouched receiver share, and on final source energy $h$ directly. Let $X_{kh}$ be the resulting unnormalized reference state after all other indices are traced. These projections commute. The [two marginal identities](commonstore-proof.md) give row and column sums $p_k I/2,p_h I/2$. Subtract half the trace from each matrix, times the identity. The traceless remainders sum to zero on every row and column.

The bipartite graph of allowed entries has lines $h=k+2$ or $h=k-1$. A nonbacktracking path between successive row vertices must keep moving in the same direction by three. There is no cycle. On this finite forest the leaf equation sets one remainder to zero. Remove that line and repeat. Thus $X_{kh}$ is always scalar. This is the [elementary forest criterion](tetraflow-protocol.md) applied entry by entry. In fact it holds for **any two distinct field energies** and fixed payment, by replacing three with their difference. Consequently the probability of each energy pair is independent of the logical input by the Bell-state identity for an effect. The measurement can still destroy coherence. At three field energies one can have a square and put a small traceless matrix with alternating signs around it on top of positive scalar entries. The row and column identities alone then do less. This is a linear counterexample, not a claim of physical realizability.

For vacuum the reference has to be purified by the two internal labels alone. A positive vacuum move cannot join two rank-one levels. In particular the nine-label guess $1,1,2,1,2,1,1$ would forbid both $1\to3$ and $3\to5$.

### A lower bound on reserve size in the specified class

Use a connected component of positive flux, shifting its minimum to zero and writing $K$ for its highest level. A stationary finite circulation is a union of directed cycles. A gap in occupied levels cannot be crossed downwards by a step of one, hence each component can be treated on contiguous levels. At the minimum only vacuum can leave and at the maximum only vacuum can enter. Thus the end ranks are one and the ranks at 2 and $K-2$ are two. This follows from the two fixed marginal identities, since purifying a full reference times an end block needs twice its rank. In particular $K=2$ is impossible.

Use [the flow formulas](levelcycle-proof.md) $p_j=v_j+v_{j-1}+v_{j-2}$ with outside vacuum weights zero. The two end constraints give $4v_0\le p_2$ and $4v_{K-2}\le p_{K-2}$. At $K=3$ they contradict each other. At $K=4$ write $v=(A,B,C)$. They require $A+C\le B$. But $2B\le\sqrt{(A+B)(B+C)}\le B+(A+C)/2$ by [the vacuum bound](commonstore-proof.md). This is impossible with positive end weights.

For $K=5$ write $v=(A,B,C,D)$. Both $A,D$ are at most $(B+C)/3$. The destination of $B$ has rank two. If its origin has rank two, $2B\le A+B$ by the uniform rank bound. If the origin has rank one, $4B\le B+C+D$. Either way $B\le(B+C)/3$. Reflecting gives the same bound for $C$, impossible.

At $K=6$ the only rank sum below ten has the nine labels above. Then $v=(A,0,B,0,C)$, so $3A,3C\le B$ and $2B\le\sqrt{(A+B)(B+C)}\le4B/3$, again impossible. For $K\ge7$ at least two distinct ranks must be doubled, giving at least $K+3\ge10$ labels. This proves the stated lower bound for uniform blocks of rank at most two. Nonuniform weights at rank two are a separate question.

### Construction at equality

Keep $p,v,f$ of 54P in units of $1/18$. Take the ranks $(1,1,2,2,2,1,1)$. Denote a normalized singlet by $\Psi^-$ and the symmetric two-qubit projector by $P_+$. As before $R$ is the external reference, $A$ the residual source label, $B$ the initial source's receiver partner, and $M$ the field label. The following unnormalized entries are divided by $\sqrt{18}$ in the final state.

* At vacuum $0\to2,1\to3$ put a singlet on $RA$ with unique $B$. At $3\to5,4\to6$ put it on $RB$ with unique $A$. At $2\to4$ put amplitude one on each of the two entries $i=a=b$.
* For each outer photon move $1\to0,6\to5$ use a Bell pair on $RM$, both other labels unique. At $2\to1$ put amplitude one at $b=1-i,m=i$ for both reference indices $i$. At $5\to4$ use the same prescription with $a=1-i$.
* On each central photon move $3\to2,4\to3$ use $\sqrt3$ times the [known tetrahedron state](tetraflow-protocol.md) on $RABM$,

$$
|\tau\rangle=\frac{|0000\rangle}{\sqrt3}
+\frac{|0111\rangle+|1011\rangle+|1101\rangle+|1110\rangle}{\sqrt6}.
$$

Tracing out any two indices leaves $P_+/3$ by permutation symmetry and direct summation. Hence each central photon contributes $P_+$ to both pair marginals. Each missing singlet comes from an adjacent vacuum move. The middle vacuum on $2\to4$ supplies the two equal-index diagonal entries, and the two opposite-index photon moves supply the other two. The outer Bell pairs give $I/2$ on the reference. This yields both product marginals with the required weights. [The local isometries](smallerstep-proof.md) therefore transfer the input and return the entire pure reserve. All amplitudes respect energy. This is ordinary quantum tensor algebra.

### Why a single mode fails

Let the receiver initially have entropy $S(B)$ in bits from the shared pure state. Before decoding the enlarged laboratory has entropy $S(BM)\le S(B)+S(M)$ by subadditivity. The receiver's isometry preserves entropy when all outputs are retained. At the end the delivered half of the Bell pair contributes one bit and the exactly restored pure shared resource contributes the original $S(B)$ to that laboratory. Both pure pairs factor from any remaining systems. Thus $S(M)\ge1$. With one mode and only zero or one photon the field entropy is at most $h_2(1/3)=0.91830$ bits because the mean is $2/3$ and dephasing cannot decrease entropy. Contradiction. The same argument applies to any strictly intermediate binary histogram other than half and half. Multiple photon numbers invalidate the dimension step.

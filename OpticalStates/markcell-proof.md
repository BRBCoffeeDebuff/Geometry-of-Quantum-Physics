# 59T · Stationary cells, a monotonicity test and a free receipt parameter

[Reader](markcell.md) · [Checks](markcell-check.md) · [Literature and protocol](markcell-protocol.md)

### Necessary symmetry

Use the same finite silent meter and a fresh independent cell at each tick. A unitary commutes with their additive **bare** energy $A+C$. The blank state commutes with $C$, as do the cell readout projectors. Conditioning on silence and tracing out the cell gives an operation commuting with conjugation by $\exp(-itA)$, by moving both rotations through the interaction. Arms are equal-energy alternatives, with no transfers between arms. On a fixed arm suppose the operation on the continuing space has a single invertible Kraus matrix $K$.

By [time covariance](markcell-protocol.md), $\exp(itA)K\exp(-itA)$ must equal $K$ up to a phase for each real $t$. Indeed the two rank-one Choi matrices coincide. Taking determinants and using continuity forces that phase to be one. Thus $[K,A]=0$. In a nondegenerate continuing spectrum $K$ is diagonal. With initial energy probabilities $p_j$ and $x_j=|K_{jj}|^2$, survival through $l$ cells and first-report probability at $l+1$ are
$$
s(l)=\sum p_j x_j^l,\qquad d(l+1)=\sum p_j(1-x_j)x_j^l .
$$
In particular $d$ is nonincreasing on each arm. The classical model chooses a constant failure probability $x_j$ once and repeats the same trial. A multi-Kraus silent update can change the internal populations and invalidate the conclusion, even classically. For example a compulsory first silent transition before becoming eligible produces an increasing pair.

### Sufficient construction and ledger

In one degenerate sector of energy $E$ choose **any** contraction $K_s$ for arm $s$. On input active with a blank cell, send $x$ to $K_s x$ with blank plus $(I-K_s^\dagger K_s)^{1/2}x$ with arm mark and a spent meter. These are orthogonal branches. The latter branch keeps a copy of the internal *space* to carry the residual vector. No cloning is needed. Put the spent space at $E-w$, the blank at zero and the mark at $w$ for any $0\le w\le E$. Both branches conserve additive energy exactly. Complete the unitary on this sector with the two further blocks $-(I-K_s K_s^\dagger)^{1/2}$ and $K_s^\dagger$ in the second column. Unitarity follows from the singular value decomposition. Leave a spent meter with a fresh blank unchanged. Use a direct sum over arms, and identity on unused subspaces. All visited cells are isolated thereafter.

For two equal energy states the initial superposition is stationary for the bare energy. The coupling can act inside that sector without a reference that breaks time-translation symmetry. Take $K_s=\exp[-(D_s/2+iH_s)h]$ from [59Q](selftimer-proof.md). Contraction follows by norm loss. Survival and the unresolved vectors agree exactly on the grid. The $H_s$ entering this gate need not equal $A$ in frequency units. Splitting the two bare energies while keeping the same off-diagonal gate generally violates conservation. The experiment assumes a fresh cell every $h$ and a stable order. This is an energy-preserving sequence, with a prepared energy supply, not an autonomous equilibrium clock.

A recorded launch deposits $w$, an unrecorded one zero, so the mean is $qw$. The squared norms and timing law depend only on $K_s$. Reusing the device requires replenishing the spent energy or recovering it from the cells and restoring the internal state. The classical tape entropy counts the information in time, arm or silence. Entropy alone does not fix reset heat for a reversible evolution with accessible side information. A zero-energy mark still consumes a prepared distinguishable blank. No universal action per mark follows.

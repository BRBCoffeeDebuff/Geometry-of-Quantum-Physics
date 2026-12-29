# 38Y · When passive coupling excludes every extra minimum

[Reader](network.md) · [Screen](network-protocol.md) · [Checks](network-check.md)

## Model and limits

Take a finite connected graph with a reference conductor 0. Every edge is an ideal two-terminal capacitor of capacitance $c_{ij}>0$. No ideal transformers, negative capacitances, active feedback, frequency dependence or inductive exchange enter the static calculation. Initially write the quadratic energy at zero offset charge. At a fixed charge step $q_*$ and energy unit $E_0$ use dimensionless edge weights $2E_0 c_{ij}/q_*^2$. The grounded Laplacian $C$ omits row and column 0. Its diagonal entries are sums of incident weights, and $C_{ij}$ for $i\ne j$ is minus the corresponding weight. Its quadratic form sums weighted squares of voltage differences, so $C>0$. Solving for potentials and using $\tfrac12 Q^t V$ gives
$$
E(k)/E_0=k^tGk,\qquad G=C^{-1}
$$
for integer terminal charges in units $q_*$. The same quadratic form can serve as the kinetic energy for phases conjugate to these charges. The integer charge hypothesis is separate. The graph describes energy, without specifying transitions, phase space compactness or measurement.

Keep only the observed terminals and ground. To eliminate a node of fixed zero incremental charge apply its potential equation. If the edge weights to its neighbors are $c_i$ in normalized units, the elimination adds $c_i c_j/\sum_l c_l$ between each pair of distinct neighbors, including ground. Positive edges remain positive. Repeating this [Schur complement](network-protocol.md) gives the reduced connected graph, with $G$ equal to the terminal block of the full inverse. Fixed nonzero internal charges or voltage biases may also add linear terms. These must be measured and removed or incorporated in matching. A floating node exchanging charge with the apparatus during the pulse is a further dynamical variable. Its elimination by this static argument is unjustified.

In what follows the graph is the **reduced graph**. Testing for cut vertices before eliminating neutral nodes can give the wrong conclusion.

## The network supplies the optimal cross term

For $m$ terminal capacitors of common physical capacitance $c$ feeding one neutral conductor and a common capacitor $d$ from it to ground, Gauss's law fixes every branch charge $q_* k_i$ and the charge on the common capacitor $q_*\ell$ up to orientation. Thus
$$
E=\frac{q_*^2}{2}\left(\frac{\sum_i k_i^2}{c}+\frac{\ell^2}{d}\right),\qquad
\ell=\sum_i k_i .
$$
Dividing by $E_0=q_*^2(1/c+1/d)/2$ gives [38W](rings-proof.md) with $\eta=c/(c+d)$. Equal capacitances give $\eta=1/2$, the unique maximum-gap choice of [38X](simplex-proof.md). The tree has a central cut vertex in the original network. Eliminating that **uncharged internal** vertex produces a complete graph on the terminals and ground. This explains why the original cut vertex is harmless. The assumptions hold for signed charges as well as positive ones.

## A general criterion from elementary circuit identities

For general $G$ set $d_i=G_{ii}$ and use the mismatch
$$
D(k)=k^tGk-\sum_i d_i k_i .
$$
If $d_i=1$ this is precisely the net cost against a single light frequency. Otherwise it corresponds to **separately compensated** site energies, e.g. static gate offsets providing the additional linear terms. The compensation is an extra physical requirement. Without it, some individual transitions already miss the common resonance.

Let $\tau$ be the weighted spanning tree sum. For each nonempty terminal set $S$ let $w_S$ be the sum of weights of spanning forests with exactly two components, one with vertex set $S$ and the other containing ground, divided by $\tau$. A forest weight is the product of its edge weights. The [classical potential identity, Eq. 4.3](https://arxiv.org/pdf/2308.03859#page=8) states
$$
G_{ij}=\sum_{S\ni i,j}w_S .
$$
For positive integer weights replace an edge by parallel copies. The numerator and denominator then count the corresponding choices. Scaling all edge weights multiplies each side by the inverse scale, giving rational weights and then real weights by continuity. In particular $w_S>0$ exactly when both induced sides are connected. The term “resistance” in the cited literature uses the identical Laplacian with conductances in place of capacitances.

Substitute the identity twice. With $k_S=\sum_{i\in S}k_i$ one gets
$$
D(k)=\sum_{S\ne\varnothing} w_S k_S(k_S-1)\ge0 .
$$
This is a useful replacement for testing all possible signed configurations. It works because the subtotal on each side of a cut is an integer. Equality requires that every subtotal with positive weight is 0 or 1.

For $m\ge2$ the following statements are equivalent.

1. Only $0,e_1,\ldots,e_m$ give zero mismatch, across all permitted incident photon numbers.
2. Every two-terminal restriction, with all other charges held at zero, has only its intended zeros.
3. Removing any one vertex of the reduced graph, including ground, leaves it connected.
4. Every pair satisfies $0<G_{ij}<\min(d_i,d_j)$.

**Proof.** If deletion of any vertex leaves the remainder connected, each singleton and the set $A$ of all terminals have positive weights. The singleton terms force each $k_i$ to be 0 or 1, and the full term forces at most one 1. Every other cost is at least
$$
2\min\{w_A,w_{\{1\}},\ldots,w_{\{m\}}\}>0 .
$$
This bound can be conservative. Uniqueness implies its two-terminal restriction. Testing $e_i+e_j$, $e_i-e_j$ and $e_j-e_i$ gives respectively $2G_{ij},2(d_j-G_{ij}),2(d_i-G_{ij})$, so the strict inequalities are necessary.

If deletion of ground disconnects the network, the grounded inverse is block diagonal. Distinct components give $G_{ij}=0$. If deletion of a terminal $j$ separates a terminal $i$ from ground, every connected set containing $j$ with connected complement containing ground must include $i$. Otherwise no path in the complement can reach ground from $i$. Hence $G_{ij}=G_{jj}$ by the forest identity. Both failures violate statement 4. This closes the proof. The first extra mark in the ground-disconnected case has total 2 and needs at least two incident excitations. The signed difference in the other case has total zero.

**Single common frequency.** When all $d_i=1$, positive definiteness already gives $G_{ij}<1$ for distinct sites. A non-ground cut vertex in the reduced graph is therefore impossible. The only remaining condition is connectivity after deleting ground. The charging energy is then a sum of nonnegative integer costs with only the desired zeros. The full [weak-pulse argument](rings-proof.md) applies with the positive gap above if we also assume exactly the exchange Hamiltonian there. The static circuit equations themselves say nothing about the availability of that exchange.

## Why the three-site counterexample needs another physical law

Fix three observed sites. Conditioning on zero incremental potential at site 3 makes it another reference. The block inversion identity for $G=C^{-1}$ gives
$$
G_{12}-G_{13}G_{32}/G_{33}=(C_{\widehat 3,\widehat 3}^{-1})_{12}\ge0 ,
$$
where the hat means deleting that site. The inequality follows from nonnegative two-forest weights on the contracted reference graph, or the potential maximum principle. It holds also with other sites present. At $G_{13}=G_{23}=2/3$ and matched diagonal, the lower bound is $4/9$. In [38X](simplex-proof.md) the exact tie required $G_{12}=1/3$. The mismatch for $(1,1,-1)$ is now at least $2+2(4/9-4/3)=2/9$.

This lower bound is attainable. The reduced edge weights between each outer site and site 3 are $6/5$, with no direct 1–2 edge. The ground edges are $3/5,3/5,1/5$. Inversion gives the stated diagonal and cross coefficients. For the earlier exact tie the required direct 1–2 edge is $-3/8$ in the reduced network. Positive hidden capacitors cannot produce this sign. These are normalized weights, not farads.

## What remains an assumption

Finite positive capacitors store continuous classical charges. At $k=e_1/2$ the continuous mismatch is $-d_1/4$ and the integer proof fails. With background charges the energy differences change linearly, even if the quadratic matrix is the same. Offsets, nonlocal interactions and field retardation can change the physical question. No circuit theorem fixes $q_*$, sets $\hbar$, chooses a detector or produces an irreversible record. A passive charging law can account for one part of the energy geometry of a local apparatus.

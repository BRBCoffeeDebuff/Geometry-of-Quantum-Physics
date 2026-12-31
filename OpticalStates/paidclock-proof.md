# 59Z · Isospectral autonomous exchange and the limits of a geometric objective

[Reader](paidclock.md) · [Checks](paidclock-check.md) · [Literature and protocol](paidclock-protocol.md)

### Which energy is charged?

Use the [59X first inspection](wrongdate-proof.md), autonomous step $U=e^{-ihG}$ and angular units. Restore physical energy with $\hbar$. Assume a nonnegative bare sum $B=B_S+B_R$ for the store and receiver. Require $[G,B]=0$, $C=G-B\ge0$, and all inspection projectors commuting with $B$. Use finite dimensions. Define the common floor so the vacuum has zero energy. This extra positivity prevents a negative interaction from paying the bare bill. It does not follow from conservation alone.

Every inspected history has exactly the same probability under $C$ alone. Commuting the factors $e^{-ihB}$ to the end leaves a unitary on each branch. At the final stop the unconditional bare expectation is unchanged, even with the nonselective inspections, by the same commutations. If the receiver starts empty and holds mean $w$ per report at that stop with the store nonnegative, then $\langle B\rangle\ge qw$. Hence
$$
h\langle G\rangle\ \ge\ h q w + h\langle C\rangle .
$$
Use either finite timing bound in 59X on the last term. For the regular profiles of [59Y](pairedshift-proof.md),
$$
\liminf_{N\to\infty}\big(h\langle G\rangle-h q w\big)\ge qF(c).
$$
A store with exactly $w$ available on active launches and complete exchange attains this leading excess by the construction below. This statement subtracts the actual bare charge before the limit. At fixed $w$ even an unused finite surplus disappears after multiplication by $h$. The timing result alone cannot resolve terms of order one in the unscaled energy.

### A symmetry that preserves every timing history

Fix a constant unitary $W$ commuting with $B$ and the pointer projectors, fixing the initial state. Replace $G$ by $WGW^\dagger$. Every projected trajectory, including an uninspected orbit at arbitrary times, is the image under $W$ of its original vector. Thus the launch spectral measure, all first-time and reread probabilities, and all pairwise inner products of the corresponding vectors are unchanged. Any criterion built solely from those quantities must give them the same value. For an auxiliary harmonic filling with vector boundary data and squared gradient norm, applying $W$ to every interior vector preserves its cost and its minimizing property in both directions.

The conclusion need not hold for $B_R$ because $[W,B_R]$ can be nonzero. This is an active change to the interaction while the local energy observable stays fixed. Passive coordinate changes would transform that observable too. A fixed local coupling, a prescribed spatial partition with local boundary costs, or a constraint on what can cross that partition can break the symmetry. The proof covers objectives and feasible sets invariant under this transformation.

### Implement an exchange on a single continuous orbit

Take the two shifts of 59Y on the active branch and their nonnegative generator $C_0$. Use a product of stores with levels $0,1,2,3$ on each side in the same angular unit. The active input is $|3,0\rangle$ in source, receiver order. The dark weight $1-q$ occupies a stationary vacuum with empty stores. A mixture across these sectors gives the same observations without any reference between different bare energies.

On the part where the first pointer is nonnegative, apply a store unitary $V$ commuting with $B$, with $V|3,0\rangle=|\xi\rangle$ for any unit vector of total 3. Else act by the identity. Denote the resulting constant unitary by $W_\xi$. It fixes the launch, whose first pointer has strictly negative support. Take
$$
G_\xi=B+W_\xi(C_0\otimes I)W_\xi^\dagger .
$$
This is one time-independent Hamiltonian. There is no feedback at the crossing. It commutes with the sum $B$ continuously. The measured state at a tick has stores $|3,0\rangle$ on the active blank part and $|\xi\rangle$ on its entire reported part by conjugation. That payment stays readable through the horizon. At an arbitrary time between ticks a wave may overlap both regions. We make no claim of a local finite-range generator for the cyclic translations.

Choose $|\xi\rangle=|1,2\rangle$ or $(|2,1\rangle+|0,3\rangle)/\sqrt2$. Both give conditional mean two. Conditional variance is zero or one. The mean and spectrum of $G_\xi$ agree exactly at each finite size, even beyond the leading timing price. The energies remain correlated on the latter branch, so no conservation error occurs. A separate check of the receiver alone, in the same units, separates the models. Other basis choices give deterministic gains zero, one or three. A two-level store of arbitrary gap $w$ and the corresponding empty receiver suffice for complete exchange at an assigned gap. None of these choices follows from the time cost.

### Measurement and reset

An isolated conserved readout projector commuting with the **whole generator** has constant probability. Such a register initially blank cannot develop a report. Our date readout commutes with $B$ and generally fails to commute with $C$. Inspections can disturb the timing energy. The uninspected state at each grid stop gives the same date and energy statistics. The price computed here is the initial expectation, excluding a laboratory reader and its timing reference. There is no assumption of a thermally passive supply.

Reversing all motion coherently before an external read restores the stores and removes the mark. If the receiver keeps its energy, a new launch at the original store level requires replenishment, or an equivalent transfer from another store. Preparing the clock and clearing external copies require their own operations. The model has not derived an irreversible click.

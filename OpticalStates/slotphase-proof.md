# Random delayed links and the sharp lower probability

[Picture](slotphase.md) · [Protocol and related results](slotphase-protocol.md) · [Checks](slotphase-check.md)

## Statement

Take $M\ge k\ge2$ input times, all unused ports vacant. The linear transfer to one exit on a basis pulse is

$$C e_t=(e_t+e^{i\phi_t}e_{t+1})/2,\quad T=C^\dagger C.$$

Internal labels pass unchanged. Include both ends. Optimize the launch-averaged probability of at least $k$ at that exit against any input supported on at least $k$ photons, independent of the random setting. The maximum worst probability is $2^{-k}$ for one internal state and $(k+1)/4^k$ for an unrestricted internal space. The latter bound holds for every label dimension, and is attained with dimension at least $k$. We leave intermediate dimensions open.

## Why the randomization is optimal

As in [48L](pairalarm-proof.md), on any higher sector the event that the first $k$ tensor factors all arrive is contained in the alarm event. This is a commuting projection comparison on an enlarged tensor space, restricted afterward to bosons. The first $k$ factors have a bosonic reduced state including any labels. Lower bounds for exactly $k$ therefore suffice. Equality examples can stay in that sector. Number coherences do not contribute.

$T$ has diagonal $1/2$, adjacent entries $e^{\pm i\phi_t}/4$, and other entries zero. The final phase never enters. In $T^{\otimes k}$, the exponent at any edge counts signed crossings of that edge between the two time strings. It is the difference, up to sign, of their occupation totals on one side of that cut. Thus it vanishes on every edge exactly for equal multisets. Independent uniform $(k+1)$st roots per edge erase every other entry since no absolute power exceeds $k$. This is also dephasing by input time phases since the graph is a line.

Every phase law has the **same compression** inside each multiset. A state confined to any one such block gives a universal upper bound on worst performance. The proposed law eliminates all off-block entries and hence attains the least block eigenvalue in the allowed symmetry space. This argument would need revision on a graph with loops.

With one label the allowed vector in each block is uniform on the distinct strings. Every matrix entry there is nonnegative and the diagonal is $2^{-k}$. All in a single time attains this bound. To attain it globally every such vector must be a minimum eigenvector. Its coupling to the vector with $r$ photons moved to a neighboring slot is a nonzero constant times $\mathbb E e^{ir\phi_t}$. All moments $1,\ldots,k$ must vanish at every relevant edge. The functions $1,z,\ldots,z^k$ for $z=e^{i\phi_t}$ are then orthonormal. The support has at least $k+1$ points, and equality forces equal weights and rotated roots by orthogonality of the rows of the square weighted Vandermonde matrix. Marginals alone can fail, as the common-phase test shows. We claim no minimum alphabet for the unrestricted case.

## A bound that survives any hidden states

Allow all time tensors, which can only decrease the minimum. Within one multiset of times, orthogonalize the **distinct occupied** columns of $C$ in increasing order. Within each run of $\ell$ occupied neighbors the squared pivots are

$$d_1=1/2,\qquad d_r=1/2-1/(16d_{r-1})=(r+1)/(4r).$$

This follows by tridiagonal elimination, restarting at a gap. Expand the outgoing tensor in the resulting orthonormal basis. Project onto the same multiset of basis indices as the input. Every off-diagonal replacement moves an index earlier, decreasing the total index sum. Only the product of diagonal factors remains. Distinct input strings have orthogonal images in that projection. Thus the squared norm on the block, relative to input norm squared, is at least $\prod_r d_r^{n_r}$ with $n_r$ the multiplicities, multiplying across runs. Tensoring with label identities preserves the inequality.

For a run containing $h$ photons, use each pivot once and then bound the others by the smallest. This gives

$$4^{-h}(\ell+1)(1+1/\ell)^{h-\ell}\ \ge\ 4^{-h}(h+1)$$

by the binomial inequality. Multiplying over runs gives at least $(k+1)/4^k$. A determinant of the original repeated list would give zero whenever times repeat and would lose the bound.

Finally place one photon in each of $k$ successive times and use the normalized alternating sum of all permutations of those times. Its all-arrive probability is the Gram determinant on those columns, hence the product of the $k$ pivots. Multiply by the normalized alternating state of $k$ orthogonal labels to get a symmetric total wave. This input works for **every** phase pattern. Merely choosing independent random labels does not prepare it.

At $k=2$ this yields $1/4$ or $3/16$. A loss of one end bin changes even the diagonal. Dependence between the launch and setting invalidates the phase average. No continuum limit or clock law was used.

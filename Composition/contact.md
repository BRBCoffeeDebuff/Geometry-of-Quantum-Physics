# 24A · What can one reversible interaction tell us?

[Research index and data](README.md) · [Prior work and frozen comparison](contact-protocol.md) · 28 December 2026

## Two devices and a switch

Imagine a two-path interferometer next to a three-path interferometer. With the coupling turned off, each can be prepared, rotated and tested independently. With the coupling on, a setting of the first can change a fringe on the second. Suppose the switch has only one fixed pulse, and the laboratory can undo it. How much does this tell us about the geometry of the six possible joint paths?

**More than the independent tests alone.** If all local measurements together tell us everything about the pair, all local rotations are available, and that pulse can turn a pure product into a correlated state, the joint preparations have the usual complex density matrix geometry, up to a choice of phase sense on one side. The argument below works for two arbitrary finite dimensions. The fixed pulse can be discrete. The local controls must still be continuous. A shared phase convention never requires the two devices to have the same phase angle.

The corresponding qubit conclusion with continuous interactions is [established work](contact-protocol.md). The arbitrary-size argument here is a **conditional proof offered for review**. It uses a theorem on maps of positive matrices to handle unequal dimensions. I have no basis for claiming priority. The conclusion concerns the possible states and tests, not which interaction a particular source actually supplies.

### Why testing the two devices separately misses something

Try the rule “give equal settings a perfectly matching answer along every direction.” For a pair of two-level systems, take

$$
W=\tfrac12 F,\qquad F(x\otimes y)=y\otimes x .
$$

Each pair of unit-vector tests $x,y$ gives the ordinary-looking probability $\tfrac12|\langle x,y\rangle|^2$. All product bases normalize. Either side alone is completely random. Yet the antisymmetric joint vector, which changes sign under exchange, gives $-1/2$. No positive probability model can combine this assignment with an analyzer that tests that vector in those same conventions.

The rule is a perfectly consistent alternative if the second laboratory reflects its phase axis and **all** joint states, transformations and analyzers change with it. Trouble comes from mixing conventions. A standalone array of good local probabilities cannot decide which joint tests exist.

### The simple laboratory check

On two levels of each device, imagine that holding B on its first path rotates A's relative phase by $2t$. Interchanging their roles rotates B by $2\beta t$. Both rotations look sensible separately. Take the particular symmetric coupling defined in step 4 below, no additional local drift, and calibrate the pulse area $t=\pi/4$ from separate reference runs. Send an equal superposition into the responding device. Recombine it and measure the output opposite to the initial superposition.

| Phase gains | A responds | B responds | Difference |
|---|---:|---:|---:|
| 1 and 1 | 50% | 50% | 0 |
| 1 and −1 | 50% | 50% | 0 |
| 1 and 0.7 | 50% | 27.3005% | 22.6995 percentage points |

The first two pass. The last pair of rates, when extended linearly by the proposed coupling to **two** simultaneous superpositions, demands a negative probability. This rules out that extension. A real device could show different gains because it has further terms, loss, incomplete calibration or irreversible behavior. Arbitrary interacting devices need not give equal rates in this protocol.

The usual quantum calculation for the balanced model is one line. The gate multiplies the four arms by $\exp(-\mathrm i t z_a z_b)$ with $z_0=1,z_1=-1$. Either conditional phase difference has magnitude $2t$, hence the opposite output has probability $\sin^2 t$. Classical coherent waves in four joint modes give the same intensities. This construction would have to provide the four joint modes physically.

**Precision proposal.** Use the two input choices above on randomized separate trials. Include every attempt in the response probabilities and retain loss separately. Independently check eigenstate preparation, pulse area, local phases, analyzer contrast and leakage to unused levels. With one primary difference, 10,000 independent bounded readings per setting give a simultaneous 99% Hoeffding radius of $2\sqrt{\log(400)/20000}<0.0347$ on the difference. Allow a separately established absolute systematic budget of 0.010 per probability, for a combined radius below 0.0547. If calibration itself is statistical, share the error budget. Reject a specified response if its predicted difference falls outside this interval. A result near zero rejects the 0.7 response at this pulse under calibration. A detected difference rejects the calibrated balanced model only. This contrast was selected after the algebraic checks. There are no experimental data.

## The theorem and its price

Consider finite systems A and B of sizes $m,n\ge2$. Set $V_d=\mathrm{Herm}_d(\mathbb C)$, as a **real** vector space with inner product $\mathrm{tr}(XY)$. We use the following premises.

1. Each local system has the complex states and binary tests of [23B](../StateGeometry/pairs.md). Every product preparation is available, and all independent local unitaries and their inverses can be used continuously. Tests on one device leave the other's unconditional statistics unchanged.
2. The state space is compact, convex and described completely by joint probabilities of pairs of local effects. These probabilities respect equivalent mixtures and linear relations among local effects separately. Product inputs give product probabilities. The action of each local reversible transformation on the product inputs is its ordinary one.
3. Reversible gates are affine automorphisms. They can be composed, inverted and kept available in one fixed apparatus description. Some reversible gate takes at least one **pure product** to a nonproduct state. The gate can be a single fixed operation. There is no requirement of a continuous way to turn on that gate.
4. We take closures for reachable sets and allow limits of tests. For implementation of arbitrary binary effects also allow classical randomization of outcome labels.

**Conclusion.** In the unique real array of local statistics, choose either the original complex coordinates or transpose the local matrices of one party. In one of these choices the normalized joint states are exactly the positive trace-one matrices of size $mn$. The closure of the connected control group consists of all unitary conjugations. Every binary effect is represented by some $0\le E\le I$ and every such effect is implementable up to limits. This statement alone neither assigns a physical meaning to absolute complex orientation nor supplies arbitrary state updates. A disconnected symmetry of the whole body can include a global transpose. Extension of a gate to an arbitrary additional system needs a further premise.

**Assumption accounting.** The two local spaces need $m^2-1,n^2-1$ real state coordinates. Premise 2 supplies exactly $(m^2-1)(n^2-1)$ additional correlations, for a total of $m^2n^2-1$. Classical independence only describes a subset of those coordinates. A pure joint wave in the resulting geometry needs $2mn-2$. The ordinary quantum model starts with the same total dimensions and supplies global positivity. The reconstruction replaces that choice with a strong completeness premise, local control and one reversible correlating contact. It leaves the generator and duration of the actual apparatus to calibration. No savings in measured parameters or different probability predictions have been demonstrated.

## Proof

### 1. Where the tensor product first enters

By premise 2, bilinear pairing of local effects with a state defines a unique $W\in V_m\otimes_{\mathbb R} V_n$, using the trace pairing. Identify this real vector space with $V_{mn}$ by sending a product of basis elements to its Kronecker matrix. This is an isometric identification since products of local orthonormal Hermitian bases form a real orthonormal basis. With $P,Q$ rank-one projectors we know

$$
\mathrm{tr}(W)=1,\qquad \mathrm{tr}((P\otimes Q)W)\ge0 .
$$

Only positivity on product tests has entered. The swap example proves it is weaker than global positivity. The **linear** tensor structure is already contained in the tomography premise. The shape of the positive state body remains to be proved.

The product states span the full unnormalized space. Thus each affine gate extends uniquely to a trace-preserving real linear map, and the local transformations act by tensor products of their local conjugations. Let $G$ be the closed group they generate together with the reversible gate. The body contains an affine basis of product states. Images of that basis under all operations and inverses are bounded by compactness, so limits are invertible and preserve the body in both directions. Thus $G$ is a compact matrix Lie group.

### 2. A fixed pulse already forces a nonlocal continuous motion

Let $K$ denote the group of local conjugations $PU(m)\times PU(n)$. Suppose for contradiction that $G$ has identity component $K$. Every $g\in G$ normalizes this component. The two simple Lie ideals of $K$ must be preserved individually, except for a possible exchange when $m=n$. Account for that exchange by relabeling the outputs.

Averaging over B's conjugations is the projection $W\mapsto \mathrm{tr}_B(W)\otimes I_n/n$. Normalizing the B subgroup implies $g$ commutes with this projection by invariance of normalized Haar measure. Likewise for A. Hence each outgoing marginal depends only on its own incoming marginal, and $g^{-1}$ gives the inverse marginal map. Each is an affine bijection of the whole local body, so preserves purity.

A product-positive array with a pure A marginal $P$ must factor. For any B effect $0\le Q\le I$, contraction against $Q$ gives a positive A matrix bounded by $P$ because the complementary effect is also positive. It is a scalar multiple of $P$. Its trace is fixed by B's marginal. Since the effects span $V_n$, the array is $P\otimes W_B$. Consequently every $g$ would preserve pure products, contradicting premise 3. The identity component is strictly larger than $K$.

This step only needs continuous motion on the **local** devices. A discrete swap alone does not qualify. A gate and its inverse let us turn a continuous local motion into a new continuous motion by conjugation.

### 3. Which infinitesimal directions can respect all zero probabilities?

For $X$ a generator of $G$, at every product input and product test giving zero initially, the derivative of the probability is zero. Both signs of the parameter are allowed. Take two orthogonal rank-one projectors $P,P'$ on A. For arbitrary rank-one $Q,Q'$ on B,

$$
\mathrm{tr}\big[(P'\otimes Q') X(P\otimes Q)\big]=0 .
$$

Since $Q,Q'$ span, every local A block of $X$ satisfies $\mathrm{tr}(P'L(P))=0$ on orthogonal rays. By spectral decomposition this holds for all orthogonal positive matrices. [Tao & Gowda, Theorem 2](https://userpages.umbc.edu/~gowda/papers/trGOW12-01.pdf#page=7) gives $L(Y)=MY+YM^\dagger$ for a complex matrix $M$. Write these local maps as the direct sum of the two real spaces

$$
D_A(Y)=-\mathrm i[A,Y],\qquad S_A(Y)=(AY+YA)/2 .
$$

Here $A$ is Hermitian, traceless in $D_A$ and arbitrary in $S_A$. The former maps are skew-adjoint, the latter self-adjoint, and $S_I$ is the identity map. The dimensions are $d^2-1$ and $d^2$. Repeating the argument on B and intersecting the two block restrictions puts $X$ in the tensor product of these two local map spaces. This follows by expanding in bases completed outside each restricted space.

Trace preservation of the flow says $X^*(I\otimes I)=0$. It eliminates the entire $S\otimes S$ part because $S_A(I)=A$ and $D_A(I)=0$.

For the other symmetric possibility average a positive inner product on the vector space over $G$. It is $K$-invariant, hence a separate positive scalar multiple of the trace metric on each of

$$
\mathbb RI\otimes I,\quad V_m^0\otimes I,\quad I\otimes V_n^0,\quad V_m^0\otimes V_n^0.
$$

A superscript 0 means traceless. These are inequivalent absolutely irreducible real representations. Indeed the traceless conjugation representation complexifies to the adjoint representation of the simple complex Lie algebra $\mathfrak{sl}_d$, and the exterior tensor of irreducibles for the two independent groups remains irreducible. This works also when $m=n$ since the groups act separately.

Compress $X$ to the last block. It is skew for the trace metric there because the averaged metric is scalar on that block and orthogonal to the others. The mixed terms $D\otimes S,S\otimes D$ are already skew under the trace metric on the whole space. The $D\otimes D$ part is symmetric and supported entirely on the last block, so it must vanish.

Subtract the local generators, already in the Lie algebra. What remains lies in two copies of the same absolutely irreducible $K$-module $V_m^0\otimes V_n^0$, represented by $D_A\otimes S_B$ and $S_A\otimes D_B$. Invariance under the local group and real Schur's lemma mean that for some nonzero real coefficient subspace $M\subseteq\mathbb R^2$ the interaction directions are spanned by

$$
X_{\alpha,\beta}(A,B)=\alpha D_A\otimes S_B+\beta S_A\otimes D_B,
\quad (\alpha,\beta)\in M,
$$

with **all** traceless $A,B$. In detail, decompose the invariant subspace into irreducible summands. Each projection of a summand onto either copy is zero or a scalar times the fixed module identification. Thus each summand provides a line of coefficients valid for all $A,B$. Step 2 ensures at least one line.

### 4. Two dark outcomes fix the relative coefficient

Choose $A,B$ each diagonal with entries $(1,-1,0,\ldots,0)$. Work only in their first two levels, with $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. Start at $|++\rangle$. Entries flipping only A acquire phases of magnitude $2\alpha t$ in the exponent, with signs given by the occupied B level and direction of the flip. Entries flipping only B similarly use $2\beta t$. Both-flip entries are fixed because both anticommutator sums vanish. Thus in the two-level subspaces the two local $X$-basis means are $\cos(2\alpha t)$ and $\cos(2\beta t)$ and their product observable has mean 1. Consequently

$$
p_{+-}(t)=\frac{\cos(2\alpha t)-\cos(2\beta t)}4,
\qquad p_{-+}(t)=-p_{+-}(t).
$$

Both must be nonnegative at **every** sufficiently small time. The second derivative forces $\alpha^2=\beta^2$. A nonzero linear subspace contained in the union of the two diagonals in $\mathbb R^2$ is precisely one diagonal. The same relative sign must hold for the entire coupling space. A single accidental agreement at one duration would not prove this.

### 5. From a sign to global positivity

On product matrices, direct expansion gives

$$
D_A\otimes S_B+S_A\otimes D_B=-\mathrm i[A\otimes B,\,\cdot\,].
$$

The other sign is reduced to this one by a fixed transpose on B since $T D_B T=-D_{B^t}$ and $T S_B T=S_{B^t}$. The transpose here is a change of coordinates for states, effects and operations together. We are not claiming a local physical gate that transposes an unknown quantum state.

After alignment the local and mixed generators together span all commutator generators on $V_{mn}$. They form exactly the Lie algebra of the unitary conjugation group. Its connected subgroup is therefore the identity component of $G$. Any unit vector can be carried to a product ray by this group, so every quadratic form of every allowed state is a nonnegative product probability after a control. Conversely the orbit of a product projector contains all rank-one projectors, whose convex hull is the entire trace-one positive body. Binary effects are then trace pairings with $0\le E\le I$ by testing on all rays. Diagonalizing and randomly labeling product outcomes realizes them.

This derives global positivity from interaction and product tests in finite dimension. It leaves open experiments with extra variables invisible to local measurements or insufficiently many reversible controls.

## More than two devices

### A network of contacts

Suppose the same premises apply on a connected finite graph. Require complete statistics of local products on the whole network, independent preparations and a reversible correlating gate on each edge. Crucially, each pair control extends by the identity to arbitrary spectators, is the same in each use, and acts on the designated pair as in its isolated calibration. One cannot assume this just from good isolated experiments.

Choose a spanning tree. Fix the orientation at its root and, along each new edge, transpose the new endpoint if necessary to put the edge into the plus sign convention. These choices allow the entire unitary conjugation group on the network. To see this inductively, suppose a subtree has its full group. A new edge supplies a nonzero Hamiltonian $A_{\rm edge}\otimes B_{\rm new}$ with both factors traceless after extending the old endpoint by identities over the subtree. The real span of its conjugates by the subtree group and the new local group is the full tensor of their traceless Hermitian spaces, by the irreducibility used in step 3. Together with the two local algebras this gives every Hamiltonian on the enlarged space. Start the induction with a single site.

Any extra edge with the opposite convention would supply a partially transposed entangled projector in the now fixed frame. Its negative eigenvector can be measured with the available tree controls, contradicting positivity. Thus all loop products of relative signs are positive. One simultaneous reversal on the entire connected component is unobservable from this algebra alone.

**Explicit failure.** On three qubits use the 02 edge to prepare $(|00\rangle+|11\rangle)/\sqrt2$ from $|00\rangle$ with a Hadamard and controlled flip, reflected when indicated. Swap 0 into 1 over the 01 edge. Use 12 to undo a preparation of the antisymmetric vector and read the all-zero outcome. In an aligned tree this tests the antisymmetric projector against either the equal pair or its partial transpose $F/2$. Across [all eight assignments](cycle.csv) the even loops give zero and the odd loops give $-1/2$. All stated gates here are ideal, including compiled gates in the closure. The impossibility has a margin, so sufficiently close approximations also fail. This specializes the three-site reasoning in [de la Torre et al., Theorem 2](https://arxiv.org/pdf/1110.5482#page=2).

### Does this explain a common unit of action?

Only with further assumptions. On every site and on the joint system add the [linear, conserved, nontrivial energy assignment for all generators](../StateGeometry/time.md#2-what-makes-the-generator-an-energy). For angular generator $K$ the assigned energy differs from $\kappa K$ only by a scalar matrix. Now require that running the isolated clock of A in the presence of an idle B leaves its energy gaps unchanged in **the same** time and energy units, and conversely for B. This is a calibration and context-independence premise.

Write $\tau_i=+1$ for an unchanged site frame and $-1$ for a transposed one. Under a transpose the generator of a clock $e^{-\mathrm iKt}$ becomes $-K^t$, whereas a measured energy observable becomes $E^t$ with no minus sign. For a nonzero local frequency gap the two descriptions therefore require

$$
\kappa_i=\tau_i\kappa_{\rm joint}.
$$

Here the sign convention of the individual generators is fixed before alignment. In a connected assembly the magnitudes must agree. If all local signs are fixed by positive energy-frequency slopes and a common clock, those conventions also constrain the edge senses. This is a version of the [known consistency argument](https://arxiv.org/pdf/quant-ph/0301044#page=13). It neither fixes the magnitude numerically nor requires a particular discrete energy packet in a detector.

For example unit angular gaps with assigned energy gaps 1 and 1.25 cannot both be preserved by one joint slope. [The restriction table](energy-restriction.csv) checks this directly. If energy depends on whether the other laboratory is present, the comparison fails. If one asks for conservation only during free motion, $E_A\otimes I+I\otimes E_B$ commutes with the uncoupled generator even for unequal slopes. Conservation in a single experiment does not impose the premise about a whole linear assignment. No independent physical derivation of this premise has been obtained.

## Assumptions removed one at a time

| Change | What survives or fails |
|---|---|
| Independent rotations but no reversible contact | Both the convex hull of products and the larger body of all normalized product-positive matrices pass independent probability tests. The latter includes $F/2$. |
| Allow only a swap | The devices can trade states. Pure products remain products. The local identity component need not grow. |
| Allow a correlating reset without an inverse | Replace every input by a fair mixture of $00$ and $11$. This is correlated even on the separable state body. It erases the input. |
| Keep a reversible contact but limit local gates to phases and permutations | The convex hull of all diagonal-phase images of pure products is invariant under these controls. A controlled sign flip entangles a flat product. Every generating pure state's computational probabilities still factor, so an equal $00,11$ pure superposition is absent. An extreme rank-one projector cannot be made by mixing other projectors. |
| Drop complete local statistics | Add an unseen coordinate $b$ with $|b|\le\lambda_{\min}(\rho)$ to the positive joint body. Unitary dynamics keeps $b$ fixed. All product preparations may have $b=0$, but a joint test $(1+mn b)/2$ can distinguish states with identical local statistics. |
| Infer a continuous family from one accidental match | At $t=\pi/4$, gains 1 and 3 have identical cosine readings. At $t=10\pi$, even gains 1 and 0.7 coincide. These agreements do not imply a physical reversible extension at nearby times. |

## Independent checks

[First design 2eb6a0f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/2eb6a0fd95901428b278cc26d0e02d2dbe663f7b) · [Second checkpoint 480fe40](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/480fe400d4b9021e27732fecdd19f59441d9aad6) · [Calculations](contact.py) · [Instrument comparison](readout.py)

1. The [tangent test](tangent.csv) starts with completely arbitrary real maps on Hermitian coordinates and imposes zero derivatives using sampled orthogonal rays. Nullities were 7, 17 and 31 for local dimensions 2, 3 and 4. Retained singular values exceeded 0.87 and discarded ones were below $4\times10^{-15}$. A separate projection verified the resulting span against the theorem.
2. The [fixed gate test](contacts.csv) uses a pulse $\exp[-\mathrm i\pi Z\otimes Z/4]$ on the first two levels with $Z$ extended by zeros. It also tries a reflected pulse and a disconnected gate made by a whole transpose after the pulse. The latter is a valid automorphism of an isolated state body. It is not a completely positive physical channel with arbitrary ancillas. Conjugate a continuous local generator by the gate and by random local controls. Evaluate the resulting maps on two generic Hermitian probes. The numerical rank is a **lower bound** on the generator span. Each nontrivial example reached the full theoretical dimension already by these conjugations.
3. The [phase tests](imbalance.csv) use real maps on Hermitian coordinates and an independent entrywise complex propagation. Both branches were also compared to unitary or reflected unitary evolution. Maximum discrepancy was below $3.9\times10^{-15}$. The [two-response table](response.csv) and independent product tests retain the invalid rule as a control.

| Local dimensions | Identity pulse | Fixed contact | Reflected contact | Transpose after contact | $(mn)^2-1$ |
|---|---:|---:|---:|---:|---:|
| 2 and 2 | 6 | 15 | 15 | 15 | 15 |
| 2 and 3 | 11 | 35 | 35 | 35 | 35 |
| 3 and 3 | 16 | 80 | 80 | 80 | 80 |
| 3 and 4 | 23 | 143 | 143 | 143 | 143 |

These rank tests cannot certify exact reversibility, completeness of local statistics or universal controllability in an actual device. The theorem is exact. Quantitative stability under imperfect control remains open.

**Decision.** Retain the contact argument as an explanation of why independently sensible phases cannot be combined arbitrarily. It produces familiar quantum geometry only with explicit premises. It does not select a source, synchronize clocks, explain measurement outcomes or distinguish fundamental physics from the conventional predictions. Next construct a source and a swapping analyzer from specific interactions, and audit unconditional records and local timing separately.

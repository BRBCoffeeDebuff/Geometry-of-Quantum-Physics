# Exact resource return forbids a zero receipt

[Reader](repaid.md) · [Checks](repaid-check.md) · [Literature and protocol](repaid-protocol.md)

Work in steps of $\hbar\omega$. There is a pure prearranged state $\chi_{AB}$ of two finite stores of sharp total energy. $A$ stays with the sender and $B$ with the receiver. Initially an independent $d$-level message, $d\ge2$, is entangled with a test reference $R$. The source has a fresh supply. The receiver's other systems start in fixed pure energy-zero states. There is one forward field with a unique vacuum and nonnegative integer energy. No other link, conditional selection, time label or uncontrolled phase reference. Include all receiver ancillas in a local energy-preserving isometry. Its outputs are $B$, a degenerate decoded register $Q$, and **all** remaining receiver systems $W$ with nonnegative integer total energy $D$. In particular any waste and residual field must be counted. Zero-energy degeneracies are allowed. The receiver can process its share beforehand if that processing and all of its outputs are included in the same isometry.

Write $F$ for the unconditional joint overlap of the final $RQAB$ state with $\Phi_{RQ}\otimes\chi_{AB}$, where $\Phi$ is the normalized maximally entangled state. With exact recovery and return $F=1$. Let $e$ be the lowest occupied energy of $B$. Let $\lambda_i>0$ be the $r$ nonzero eigenvalues of its initial subnormalized block there, totalling $w$. Let $c$ be the sum of the largest $r$ entries in the list containing each $\lambda_i/d$ exactly $d$ times.

$$
\boxed{(w-c)\Pr(D=0)\ \le\ 1-F,\qquad w-c>0.}
$$

In particular exact recovery and exact joint return force $D\ge1$ almost surely. The empty-receipt effect is positive and vanishes at the maximally mixed message, so it vanishes for every input. Under a sharp one-step fresh supply with all other systems initially empty outside the shared resource, and globally conserving evolution, the returned resource has the same sharp energy. Thus $D\le1$ and $D=1$ with certainty. More generally, minimizing the mean to one forces the same result. Direct single-photon delivery in $d$ modes attains it. Higher payments can carry the message too. A separate record announcing which detector fired was never required.

### Proof

Before the receiver acts, $B$ retains its original reduced state by locality, although it may be correlated with the field. At total receiver energy $e$, the accessible input space has dimension at most $r$. It consists only of the lowest occupied block times vacuum and the initial ancilla vector. The local isometry maps it to a space of dimension at most $r$ at the same energy. Project on $D=0$. In that branch the receiver part with $B$ at $e$ still lies in a subspace of dimension at most $r$ in $BQW$. Projection does not increase dimension.

For a normalized pure vector in the zero-receipt branch, its squared overlap with the desired $RQAB$ projector is the maximum squared overlap with the full target times a unit vector on the remaining systems. Choose this additional vector in the zero-receipt subspace. At $B$ energy $e$ the target has local reduced block on $BQW$ of the form $\sigma_{B,e}\otimes I_Q/d\otimes\tau_W$. Its weight is $w$. At most $c$ fits in an $r$-dimensional space by the [largest-weight projection bound](repaid-protocol.md). Tensoring with a density matrix only splits eigenweights and cannot increase the top-$r$ sum. At higher energies at most $1-w$ fits. Thus the conditional overlap is at most $1-w+c$. The argument extends by convexity. The joint target projector commutes with reading $D$ and the other branches have overlap at most one. Averaging proves the result. For uniform support on $L$ distinct energies and a qubit, $w-c=1/(2L)$. The robust constraint weakens for wide reserves. No width-independent approximate statement follows.

### A reusable cycle with fluctuating carrier

For $L\ge2$ take the shared state $L^{-1/2}\sum_{j=0}^{L-1}|j,L-1-j\rangle_{AB}$. Supply one fresh energy step at the source. At logical basis input $i=0$ set $a=(j+1)\bmod L$, and at $i=1,\ldots,d-1$ set $a=j$. Leave $A$ at $a$ and send $n=j+1-a$ photons. Use distinct one-photon modes for the positive indices, one fixed $L$-photon state for overflow, and the unique vacuum otherwise. The message and supply finish blank. These images are orthogonal and conserve energy separately in each input sector.

The receiver uses only its local $b$ and the field. It always fills an independent one-step store. On a one-photon mode it keeps $b$ and reads $i$. On vacuum with $b>0$ it sets $B$ to $b-1$ and $Q$ to zero. On $L$ photons with $b=0$ it sets $B$ to $L-1$ and $Q$ to zero. These prescriptions have distinct outputs and conserve energy. They extend to local unitaries on the relevant energy spaces after including the blank output registers. For each $i$ the pair ends at $(a,L-1-a)$ with $a$ a permutation of $j$. Therefore the complete reserve factors out in its original pure state and every input superposition is restored exactly. The cycle can be iterated with independent fresh steps and empty output registers. Reusing the reserve does not erase the earlier outputs.

For the maximally mixed input the alternative experiment measuring field number gives

$$
(P_0,P_1,P_L)=\left(\frac{L-1}{dL},\frac{d-1}{d},\frac{1}{dL}\right).
$$

At $d=L=2$ the possibilities are vacuum or two photons at logical zero and one photon at logical one. The unconditional field mean is one. A detector bank at the output of the specified coherent receiver gets exactly one even after number dephasing, but joint return then fails. This defeats inference of a fixed travelling packet from a fixed deposit, or of coherence from either number count.

### Limits

The proof uses only local rank at the low-energy boundary for the no-zero statement. Sharp initial global energy is used for the matching upper bound. Consuming the shared state voids the joint target, as in [54L](commonstore.md). A freely available additional signal with multiple distinguishable zero-energy states can transport the message at zero cost. A qubit encoded at an arbitrarily small positive frequency invalidates any fixed absolute energy floor across apparatuses. An initially charged reader can itself supply a receipt. The argument does not derive a spectrum, the scale $\hbar$, localization of waste at one detector or an irreversible selection rule.

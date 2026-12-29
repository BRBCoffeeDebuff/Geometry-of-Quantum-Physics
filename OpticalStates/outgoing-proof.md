# 37H · Certifying the field operation and locating the missing premise

[Reader's picture](outgoing.md) · [Prior work](outgoing-protocol.md) · [Checks](outgoing-check.md)

## One probe for emptiness

Keep the [optical instrument domain](mixing-proof.md#statement-and-assumptions) with a countable branch for every window label or flag from [37G](ports-proof.md). The output includes the specified field modes immediately before their independent monitor. All branches are retained. The instrument $\mathcal G$ is the same on both probe settings. It can act alongside a reference. Alternatively assume ordinary quantum instruments. The bright input is

$$
\tau=\sum_n p_0(n)|n\rangle\langle n|,\qquad p_0(n)>0
$$

on every occupation of the named input modes. It is faithful, meaning it assigns a positive probability to every nonzero projection. No strictly positive lower bound on the weights is needed for the exact statement.

Let $P$ be the vacuum projector on **all monitored modes**. The monitoring effect for at least one genuine detection obeys

$$
I-P\ \ge M\ \ge \eta(I-P),\qquad 0<\eta\le 1.
$$

For independent loss on mode $i$ with efficiency $\eta_i\ge\eta$, the no-count eigenvalue on occupation $k$ is $\prod_i(1-\eta_i)^{k_i}$, giving this inequality. The operational lower bound on the entire nonvacuum subspace is what matters. A good response on a list of single-mode tests alone need not imply it. A calibrated independent probability $b_0<1$ of an accidental in the gate changes a signal probability $L$ to $c=b_0+(1-b_0)L$. Use $L=(c-b_0)/(1-b_0)$.

**Exact conclusion.** If $L=0$ for $\tau$, every input gives vacuum in the tested modes in every branch of nonzero probability. Indeed, if $\ell_n$ is the output probability of $I-P$ on input $|n\rangle$, then $\eta\sum p_0(n)\ell_n\le L$. Each term vanishes. The effect pulled back from $I-P$ is positive with zero diagonal, so is identically zero. Every positive subbranch is bounded by the sum for this event. A state supported on a pure vacuum factor is a product with that vacuum. The conclusion includes inputs entangled with a reference. This argument needs no measurement of the reported label.

If in addition the window comparison gives $D=0$ with injective scores, the **entire accessible operation** on label $J$ and monitored field $F$ is fixed. For any joint input with spectator $R$,

$$
(\mathcal G\otimes {\rm id}_R)(\rho_{AR})=
\sum_n |n\rangle\langle n|_J\otimes P_F\otimes
\langle n|_A\rho_{AR}|n\rangle_A .
$$

The operator on the reference follows by testing any reference event together with the rank-one effect of 37G. This is also the [rank-one instrument result](outgoing-protocol.md) with the output state fixed by silence. No claim concerns an unobserved reservoir. Without the emptiness test the same effects allow forwarding the measured number state on each branch.

## Finite errors with an untouched reference

Take the one-excitation input subspace, minimum row probability $p_*$ and protected code distance $\gamma$ of [37G](ports-proof.md#precision-on-the-one-excitation-subspace). Let $r_j$ denote the probability of a wrong label on $e_j$. Let $z_j$ be the probability of either a wrong label or nonvacuum in the field, using commuting label and field projections. By the union bound and the two comparisons,

$$
\sum_j z_j\le \sum_j(r_j+\ell_{e_j})\le B,\qquad
B=\frac{D/\gamma^2+L/\eta}{p_*}.
$$

No independence between those errors is needed. **For every input on this sector, with arbitrary reference, the trace distance of the normalized joint output from the displayed ideal operation is at most $\min(1,\sqrt{2B})$.** Use half the trace norm.

To see this, dilate the actual instrument to an isometry $V$, putting an extra orthogonal copy of each classical label in the environment. For each $e_j$ project $V e_j$ onto the correct label and vacuum. The projection has norm $\sqrt{1-z_j}$. Normalize it to get $W e_j$, using a fresh matching environment vector if that norm is zero. The different columns are orthogonal by their labels. Tracing the environment removes cross terms by the copied labels, so $W$ realizes the ideal operation on this subspace. Also

$$
\|V-W\|^2\le\sum_j\|(V-W)e_j\|^2
=2\sum_j(1-\sqrt{1-z_j})\le 2B .
$$

Tensoring with an identity preserves this operator norm. Apply to a purification, use the pure-state trace-distance bound by vector distance, then discard the environment. This proves the estimate directly using the easy side of [Stinespring continuity](outgoing-protocol.md). It needs no finite output cutoff. The result controls a whole experiment including flags. Conditioning on a sufficiently rare label can amplify errors.

## Exact limits of the energy inference

For equal frequencies let the proposed energy unit be $E=b\omega$. Independently impose energy in joules, spectral conservation across the interaction, ground preparation of the receivers and stores, zero register energy, and additive nonnegative energies at the time of isolation. These are additional physical premises.

Let $r(n)$ be an orthogonal label with zero energy. Map each occupation to the same label and field vacuum while storing the occupation in one of three ways. In order, the last three systems are the two pads together, the auxiliary store, and the monitored field.

$$
\begin{aligned}
|n\rangle&\longmapsto |r(n)\rangle |n\rangle |0\rangle |0\rangle,\\
|n\rangle&\longmapsto |r(n)\rangle |{\rm swap}(n)\rangle |0\rangle |0\rangle,\\
|n\rangle&\longmapsto |r(n)\rangle |0\rangle |n\rangle |0\rangle .
\end{aligned}
$$

All three maps preserve inner products and each total energy sector. Read the label classically. The accessible operation above is identical for **all** inputs and spectators. In the one-excitation sector the named pad has the full energy in the first case and none in either of the others. If external work is available even the origin of a verified pad increase is ambiguous. A charged battery can pay the pad and receive the incident excitation in a different chamber. Its net energy can stay unchanged.

**Sufficient closure at a specified time.** Assume each port independently intertwines its incident energy with the sum of its pad energy and all its monitored output energies. Include no other store, exchange, work or interaction term. Resolve the label without supplying energy or moving it between ports. On basis input $n$ the monitored fields are vacuum and hence pad $j$ has energy exactly $b\omega_j n_j$. For a general input the rank-one record isolates that row, giving the same conclusion conditional on each reported pattern. This uses local spectral balance as in [31D](../Retention/escape-proof.md). Global balance only gives a total. Mean balance alone allows fluctuations. The premise about closure is stronger than any optical test here.

Alternatively read each pad independently at that clock time. Compare the joint label and pad energies with the proposed values. A faithful input can expose a nonzero discrepancy event under fixed calibrated tests. A finite-resolution pad measurement only tests the chosen windows. Neither route says that storage is permanent. A later swap into a delay line can empty the pad. The energetic cost of establishing or erasing the record lies outside the ideal degenerate-register model.

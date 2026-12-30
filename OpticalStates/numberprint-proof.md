# A retained number copy, an exact obstruction and an optimum recovery

[Reader](numberprint.md) · [Checks](numberprint-check.md) · [Literature and protocol](numberprint-protocol.md)

Let $N$ denote the travelling energy in fixed units, $w$ the prescribed net energy at the receiver outside the returned pure resource, and $B$ the receiver share. Assume the incoming wave is the only signal. All other reader systems start in pure ground states. Local recovery preserves energy including every output. An external register makes an ideal copy of $N$ in orthogonal states with no energy exchange. It is permanently inaccessible to coherent decoding. A copy of the value can be provided as a classical control. The state before the screen is that of an exactly recoverable coherent implementation. The test includes a maximally entangled reference $R$, the original shared state, and the intended receipt. All other receiver energy counts as failure if it changes the stipulated total.

### The count and receipt must agree at perfect return

The complete initial energy distribution of $B$ is unchanged by the sender. Condition on screen value $n$. At perfect unconditional return the final pure resource is identical in every occupied branch, including its marginal energy law $p$ at $B$. Conservation then says that the conditional **incoming** share energy has distribution $p$ shifted by $w-n$. Equivalently use the incoming total energy, which commutes with the number projector. The unconditioned incoming law is therefore $p$ convolved with the law of $w-N$. Since it equals $p$, its mean and variance give $E[N]=w$ and $\operatorname{Var}(N)=0$ for finite reserves. Even without moments, the characteristic function of $p$ is nonzero near the origin. Cancelling it forces the characteristic function of $w-N$ to be one throughout an interval, with the same conclusion. Conversely a single value $N=w$ leaves the original coherent protocol undisturbed by such a copy.

This argument needs no qubit input. It needs conditional restoration of the same share statistics, which follows from exact **pure joint** return. The [consumed resource in 54L](commonstore.md) need not satisfy it. A single mixed marginal looking unchanged on average is insufficient. A conditional initial energy law here is a statement about commuting energy projections after the sender, not a measurement on the initial coherent resource.

### Exact feedback at a fixed source

Combine $R$ with the inaccessible spent source to form $X$. Let $Y$ be the receiver share and light, $T_n$ the matrix of pure amplitudes on $X,Y$ restricted to energy $n$ in the field, $C_n=T_n T_n^\dagger$ and $C=\sum C_n$. For the stipulated pure target across $X$ and receiver outputs, the marginal on $X$ is $C$ by perfect recovery before marking. The **squared** overlap maximized over all deterministic readers is

$$
F_{\rm count}=\sum_n\left(\operatorname{tr}\sqrt{\sqrt C C_n\sqrt C}\right)^2 .
$$

For each classical branch, purification overlap bounds its contribution by the squared trace norm of $\sqrt C T_n$. Align the two Schmidt frames by the partial isometry in its polar decomposition to attain the bound. Equivalently, choose a target purification with matrix $\sqrt C$ in appropriate bases. The overlap amplitude is a trace against a contraction and is maximized by the singular-vector alignment. An isometric extension on unmatched vectors may use an unobserved failure flag. The proof is standard [purification and conditional correction](numberprint-protocol.md). Here the reference weights need not be uniform.

In the sharp-total implementations studied here, different spent-source energies give disjoint receiver totals. The target has the same totals, so each alignment is performed inside a common energy sector. There is room to complete it by adding degenerate local flags. Orthogonal field energies permit separate corrections. If instead one uses the original inverse with its orthogonal complement flagged, the joint success is $\sum_n p_n^2$ for $p_n=\operatorname{tr}C_n$. Measuring the source energy $a$ in the two compared reduced states gives a further upper bound on the optimum by monotonicity of fidelity,

$$
F_{\rm count}\le\sum_n\left(\sum_a\sqrt{p_a\,p_{an}}\right)^2 ,
$$

where $p_{an}$ is the joint probability of spent energy $a$ and field energy $n$. This is an information bound. Taking that measurement on an actual run can destroy the target.

For [54Q](tetraflow-proof.md), $C$ is scalar in each energy block. In its simultaneous eigenbasis with $C_0$, the ratio $x=C_0/C$ takes values $1,1/2,0$ with weights under $C$ of $5/18,2/18,11/18$. For example the mixed ratio is at spent level 5, which receives both a vacuum and a photon contribution on the same two reference directions. Therefore

$$
F_{\rm count}=\frac{(5+\sqrt2)^2+(11+\sqrt2)^2}{18^2}
=0.6026383765\ldots .
$$

### A weaker bound that tests the qubit alone

For logical dimension $d$ let $v$ be vacuum probability and $B$ include every prearranged receiver system. Before recovery the $RB$ marginal is $I_R/d\otimes\sigma_B$ by locality. The subnormalized vacuum contribution is a positive summand of this marginal. With a unique vacuum there is no additional logical system in that branch. Applying any deterministic vacuum-branch decoder to the upper operator gives Bell overlap exactly $1/d^2$, so vacuum contributes at most that much. All other events together contribute at most $1-v$. Thus

$$
F_{\rm logical}\le\min(1,1-v+1/d^2).
$$

This [no-signalling comparison](numberprint-protocol.md) even allows the receiver to consume its share. It concerns a complete vacuum record. Before that record, coherence between the energy sectors invalidates the sum over alternatives. An independent noisy control or an additional message from the sender is a different task.

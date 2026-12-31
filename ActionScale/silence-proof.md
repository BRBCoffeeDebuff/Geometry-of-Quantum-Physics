# 33X · A one-unit eigenspace in the directions away from the vacuum

[Reader explanation](silence.md) · [Prior work and protocol](silence-protocol.md) · [Joint energy theorem](ports-proof.md)

## 1. The whole accessible family

Take the [33W assumptions](ports-proof.md#1-assumptions) at one pair of strictly positive unit-frequency amplitudes $r_1,r_2$ with phase origins chosen there. Time is in inverse angular-frequency units. Write $\lambda_i=r_i^2$. The joint spectral measure on the original vector $\Psi$ has the product Poisson probabilities. Let $e_{nm}$ be the normalized projection of $\Psi$ onto the joint energy $(n,m)$ for $n,m\ge0$. These vectors are mutually orthogonal, one per occupied joint energy in this cyclic span. Other multiplicities are allowed. Fix the phase of $e_{00}=\Omega$ this way.

For positive $|z_i|\le r_i$ put $u_i=-\log(|z_i|/r_i)$ and advance the two clocks by $t_i=-\arg z_i$. The saturated common path, followed by the extra depth in the less intense **relative** label, gives the ray of
$$
e^{-(u_1+it_1)H_1}e^{-(u_2+it_2)H_2}\Psi .
$$
This follows from [33V §2](spectrum-proof.md#2-derivation) on the two successive saturated paths. The equal-frequency hypothesis turns smoothing into a scalar contraction of each complex coordinate. Strong commutation removes the order ambiguity. The phases are well defined modulo $2\pi$ on the occupied span. Substituting the original sector norms and normalizing in the vacuum-positive gauge gives
$$
\psi_z=e^{-(|z_1|^2+|z_2|^2)/2}
\sum_{n,m\ge0}\frac{z_1^n z_2^m}{\sqrt{n!m!}}e_{nm}.
\tag{1}
$$
The limits at a zero amplitude exist in norm. They predict a separately specified preparation on an axis only if that preparation equals the continuous endpoint. The formula covers the closed polydisk reached from this launch. It does not identify unrelated external preparations with that family.

The Gram kernel is therefore $e^{-(\|z\|^2+\|w\|^2)/2+\bar z\cdot w}$. It is the usual coherent kernel. An isometry of the cyclic span maps the $e_{nm}$ to the standard number basis. Nothing forces this isometry to preserve some independently specified pair of laboratory subsystems. For example, a fixed phase on the $(1,1)$ sector in an external basis is absorbed into $e_{11}$. The [33W phase example](ports-proof.md#4-a-pure-control-that-preserves-three-full-distributions) is consistent with (1).

## 2. A tangent with exactly one unit

For any direction $h\in\mathbb C^2$, form in this gauge the Hilbert-space derivative
$$
Th=\lim_{\epsilon\to0}\frac{\psi_{\epsilon h}-\Omega}{\epsilon}
=h_1 e_{10}+h_2 e_{01}.
$$
The sum of the squared sector norms of order at least two is $1-e^{-q}(1+q)=O(q^2)$ for $q=\epsilon^2\|h\|^2$, and the vacuum coefficient differs from one by $O(q)$. This proves the norm limit and real Fréchet derivative at zero. That derivative happens to be complex linear. It is an isometry and $(H_1+H_2)Th=Th$. Making the phase reference explicit matters. An arbitrary varying ket phase could add a vacuum derivative. Equivalently project orthogonally off the vacuum before taking the horizontal derivative.

For a unit direction the total-one projection of $\psi_{\sqrt\mu h}$, normalized on success, is exactly $Th$ for every accessible $\mu>0$. Individual energy probabilities on this ray are $|h_i|^2$ by the assumed ray measurement law. The two labels share one energy unit **only after choosing the common frequency and the conversion between energy and action**. The measured value in physical units is $I_*\omega_*$, giving action $I_*$ in this monochromatic mode. No numerical value or universality of $I_*$ follows. With unequal frequencies $e_{10}$ and $e_{01}$ have different energies. With a continuous pulse spectrum [33V](spectrum-proof.md) does not even require a positive point mass. Smoothing a broadband pulse changes its shape.

The direction $Th$ belongs to the closed span. The physical limit of the **unmodified** normalized input is instead the vacuum. Its distance to the vacuum goes to zero and its probability of occupying $Th$ goes to zero. The derivative includes subtraction and rescaling. It is not a trace-preserving preparation on unknown states.

## 3. Two ways to use an additional instrument

A nondestructive projection onto total one preserves the two paths coherently if the instrument learns nothing about which path. Its success probability is $\mu e^{-\mu}$, at most $1/e$. Learning the occupied arm and erasing the classical label instead gives a mixture. Both have the same direct energy statistics.

A coherent projection onto odd total keeps the normalized difference of the two opposite input kets. The probability and fidelity to $Th$ are
$$
P_o=(1-e^{-2\mu})/2,\qquad F_o=\frac{\mu e^{-\mu}}{P_o}=\frac{\mu}{\sinh\mu}.
$$
The fidelity tends to one as the rate vanishes. For a flag with probabilities .95 on odd and .001 on even inputs, with no energy disturbance, $P_f=.95P_o+.001(1-P_o)$ and $F_f=.95\mu e^{-\mu}/P_f$. It now tends to zero. Any nonvanishing false flag probability has this limiting effect. The [data](silence-data.csv) describe this specified instrument, not the performance of the [prior experiments](silence-protocol.md).

## 4. Independent checks and readout formula

[Simulation](silence.py) starts with two orthogonal coordinates in every number sector, rotating by an index-dependent angle and phase. The code applies the two filters and delays to the input vector, then compares overlaps to the closed formula. [Truncation](silence-cutoff.csv) separates missing mass from overlap error. [Finite differences](silence-tangent.csv) at step $2^{-14}$ give one-sided error .0000529 and centered error $2.40\,10^{-9}$. At this resolution the fidelity rounds to one. The vector residual is more informative. Direct Poisson summation through 79 checks both flag probabilities within $10^{-10}$. No sampling is used here.

In the one-unit subspace choose an independently calibrated balanced analyzer whose positive row is $(1,1)/\sqrt2$ in the $e_{10},e_{01}$ basis. That basis identification is physical input. For $h=(\sqrt{.7},e^{i\delta}\sqrt{.3})$ the ideal probability of the positive arm is $r=.5+\sqrt{.21}\cos\delta$. A which-arm measurement with its result discarded gives $r=.5$. The calculations also exponentiate a real antisymmetric generator for the analyzer. This comparison tests remaining coherence. The dephased alternative breaks pure conditional preparation.

Let $d$ be the dark probability and $\eta$ the common efficiency. Conditional on a correct one-unit flag, the probability of neither click is $c=(1-\eta)(1-d)^2$. The two exclusive probabilities are $(1-\eta(1-r))(1-d)-c$ and $(1-\eta r)(1-d)-c$. The remaining mass is coincidence. Multiply these four probabilities by the flag probability and keep the unflagged mass as a separate record. The signed contrast per launch is $\mu e^{-\mu}\eta(1-d)(2r-1)$. These [record probabilities](silence-record.csv) assume the exact flag in this experiment. The parity design has multiphoton contamination and cannot silently replace it.

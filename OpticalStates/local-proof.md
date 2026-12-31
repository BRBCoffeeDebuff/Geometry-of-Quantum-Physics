# 37I · An input and pad comparison with one phase reference

[Picture](local.md) · [Screen and protocol](local-protocol.md) · [Checks and assumptions](local-check.md)

## What is controlled

Use $d$ incident optical modes in the [positive-transmission representation](latent.md) with a [fixed local instrument](mixing.md), or assume standard optical quantum theory. The input generators $N_k$ are occupations. The instrument outputs a classical report $j\in\mathbb N_0^d$ or a flag, and a physical pad system at a specified time. The report may be the window label of [37G](ports-proof.md). **Its accuracy is unknown.** Flags always count as failures.

Let $Y_k$ be strongly commuting nonnegative self-adjoint generators on the pads. Their joint spectral values $y$ may be continuous or degenerate. No pad spacing is assumed. For an energy interpretation require the independently calibrated relation $Y_k=H_k/(b\omega_k)$ to the isolated local energy above a specified blank. The angular frequency $\omega_k$ is positive, $b$ is an action and the clock angle $v_k$ is dimensionless. Under the usual time evolution convention a phase of size $v_k$ corresponds to a delay of magnitude $|v_k|/\omega_k$ with an appropriate reference sign. The origin of energy matters in a controlled phase. This identification and the qubit controls are additional physical assumptions beyond optical reconstruction.

Write $\mu_n(j,dy)$ for the joint report and pad spectral probabilities after input $|n\rangle$. This is an effect on the input, obtained by pulling back the commuting output events. The pad spectrum need never be read out directly. Use one diagonal mixture $\tau=\sum_n p_n|n\rangle\langle n|$ with every $p_n>0$, e.g. independently phase-randomized coherent pulses of positive means.

## A single binary test

Draw independent $d$-vectors $u,v$ with all entries uniform on $[-\pi,\pi]$. Prepare a two-level reference in $(|0\rangle+|1\rangle)/\sqrt2$.

1. Apply $\exp(iu\cdot N)$ to the incident system on reference path 0 only.
2. Run the same tested operation on the incident system in both paths. Its only input is the incident system. It has no access to the reference or clock settings.
3. Apply $\exp(iv\cdot Y)$ on the settled pads on reference path 1 only. For a valid record apply phase $-u\cdot j$ on path 0 and $-v\cdot j$ on path 1 to the reference. These two corrections use ordinary classical control. Read the reference in the plus/minus basis and count minus as a failure.

These are relative phase operations. A signed control on one path can equivalently be implemented with the opposite signed rotation on the other path and a common rotation when acting on the input mixture or a pad that is subsequently traced out. Do not alter the time over which the receiver is allowed to capture or leak energy depending on the settings.

For a fixed input number row the first gate changes only a relative phase of the reference. After the receiver acts, the pad contribution to the off-diagonal element of the reference is its characteristic function. The conditional minus probability integrated over a valid branch is the integral of

$$
\frac{1-\cos[u\cdot(n-j)-v\cdot(y-j)]}{2}
$$

against $\mu_n(j,dy)$. This is the usual [Ramsey energy-change measurement](local-protocol.md) applied to two vectors with a classical phase correction. The same formula follows by expanding the off-diagonal block $e^{iu\cdot N}\tau/2$, applying the instrument linearly, multiplying by $e^{-iv\cdot Y}$ and taking its trace. No coherence between different classical reports, inverse of the apparatus or observation of an initial hidden occupation is required.

With $\operatorname{sinc}(z)=\sin(\pi z)/(\pi z)$ extended to 1 at zero, the measured failure probability is

$$
F=\sum_n p_n\left[\mu_n(\mathrm{flag})+
\sum_j\int
\frac{1-\mathbf1_{n=j}\prod_k\operatorname{sinc}(y_k-j_k)}2
\,\mu_n(j,dy)\right]. \tag{1}
$$

Indeed the average of $e^{iuz}$ is the sinc, and its value at any nonzero integer is zero. All summands are nonnegative and bounded. There is no moment assumption. The independence of the two angle lists matters. Setting $v=u$ cancels $j$ entirely. Using a common angle across all arms loses the location whenever totals agree.

## Consequence of zero failures in probability

For any $z\ne0$ the modulus of the sinc is strictly below one. Thus $F=0$ if and only if on every number row $n$ the report is exactly $n$ and the pad energy coordinates are exactly $n$, with probability one. This is a statement about the underlying probability, beyond any finite observation of zero failures.

For any joint event the effect on the input has diagonal entries equal to its indicator at $(n,n)$. The effect or its complement therefore annihilates each basis vector as in [37G](ports-proof.md#why-two-settings-can-work-and-when-they-fail). Consequently the full joint effect is

$$
E(A)=\sum_{n:(n,n)\in A}|n\rangle\langle n|.
$$

It holds on superpositions and determines the unnormalized state of an untouched spectator for each such event. The internal state in a degenerate energy space is undetermined. If a needed local energy has no spectral atom, exact equality is impossible for normal pad states. A sharply peaked continuous distribution can give arbitrarily small error, so the conclusion about atoms is unstable. No extra measurement of outgoing fields has been made here.

## Finite tolerance

For a correct label but at least one pad coordinate wrong by at least $\delta=1/4$, the product of sinc factors is at most $\operatorname{sinc}(1/4)$. The positive central lobe decreases on $[0,1]$, and outside it the absolute value is at most $1/\pi$. Thus every mistake of either type contributes at least

$$
g=(1-\operatorname{sinc}(1/4))/2=0.04984184\ldots
$$

to the conditional failure probability. A wrong label alone contributes at least $1/2$. If $r_n$ is the error probability for the joint label and pad windows on input $n$, then $\sum p_n r_n\le F/g$.

On the single-excitation sector take $p_*=\min_j p_{e_j}$. For any union of binned events, let $A$ be the measured effect and $Q$ the target projection. Since $A^2\le A$, $\|(A-Q)|e_j\rangle\|^2\le r_{e_j}$ for each column. The squared norm on that sector is bounded by the sum over columns. Taking the supremum over events gives

$$
\operatorname{TV}(\text{actual bins},\text{ideal bins})
\le\min(1,\sqrt{F/(p_*g)}).
$$

Use pad windows of strict radius $1/4$ and retain an outside bin. For labels alone replace $g$ by $1/2$. The bound concerns probabilities of events, not trace distance of microscopic pad states. Small rotations make the square-root dependence necessary in general. Labels and pads can also agree exactly on the wrong row if the input comparison is omitted.

## How far the inference goes

The test asks whether the input generator agrees with two outputs at one chosen time. This compares local quantities directly and avoids assuming independent local conservation in the receiver. The price is coherent access to the very generator whose energy interpretation is at issue. For an operation with a calibrated label law one can drop the input comparison and test only the output difference $y-j$. This variant needs prior evidence linking $j$ to $n$.

A battery can reproduce the target pad energies while the incident energy escapes. A fake pad gate controlled by the report instead of the physical generator can even pass with empty pads. The first example defeats inference about energy provenance. The second violates the trusted control premise. Nothing in (1) determines a universal $b$, creates a record, or proves a rule about a path in spacetime.

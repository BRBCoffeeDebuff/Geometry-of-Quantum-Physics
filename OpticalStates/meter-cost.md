# 38K · Resolution, work and memory

[Reader](meter.md) · [Local dynamics](meter-proof.md) · [Checks](meter-check.md)

## What the controls supply

In [Eq. 1](meter-proof.md) the classical work rate on the wave is $\dot b\,\phi_t(0,t)=G'^2-F'^2$. At finite width the explicit derivative of the Hamiltonian gives $\partial_t H=\dot b\int l\phi_t\,dx$ with the momenta held fixed. In the quantum model compute the integrated change of free field energy after the pulse, with the input vacuum contribution subtracted. For centered product probes independent of the input,
$$
\Delta\langle H_{\rm line}\rangle=\sum_i\langle P_i^2\rangle\int |g_i'|^2dt,
\qquad
\Delta\langle N_{\rm line}\rangle=\sum_i\langle P_i^2\rangle\|D_-g_i\|^2 . \tag{1}
$$
Here $g_i=f_i$ at the point limit. Conditional on the commuting momenta the line displacement has raw drive $\sum_i P_i g_i'$ and action label $-\sum_i P_i Ju_{g_i}$ by [38J](ticks-check.md). This proves the second formula and the first by weighting the frequency distribution by angular frequency. Equivalently expand the output power. The input cross terms vanish on averaging. Independent probes eliminate cross terms even when the filters overlap. In the unconditioned field state the same answer holds after any complete probe readout with no feedback. A biased initial kick or correlated momenta change (1).

For a unit weight and ground probe, the mean occupation added is $1/2$ and energy added is $\bar\omega/2$ per attempt. For the independent clock this is greater than $\pi/2$ in units $\hbar/\tau$ with $\tau$ one tick, and $5\pi/6$ in the primary example. These are costs **even with vacuum input**. For coherent input the externally prepared wave has its own energy. Restoring unit oscillator frequency for bookkeeping, the change in probe $i$'s mean excitation from its ground state before projection is
$$
\Delta n_i=[R_{ii}+m_i^2+(BB^T)_{ii}/2]/2 .
$$
This follows from $(Q_i^2+P_i^2-1)/2$. Suspending the oscillator Hamiltonian and restoring it at the end requires control. The net mean probe energy change at restored frequency is distinct from the line work. Switching, holding, amplifying the ground test and resetting the record are not costed by the field energy. The regularized Hamiltonian contains a term proportional to $b^2\int l^2$, with coefficient growing as $1/\epsilon$. Net work remaining finite does not bound peak resources of an actual controller.

## Why measuring just a bit can help

A position reading after coupling to a Gaussian probe of variance $\sigma^2$ gives a noisy $x+Z$ with $Z\sim N(0,\sigma^2)$ at a spectral value $x$. For any finite $\sigma>0$, a decision function in $[0,1]$ giving expected acceptance one at $x=0$ must be one almost everywhere because the noise has positive density. It cannot give $e^{-x^2/2}$ at all $x$. Equality only almost everywhere in $x$ also fails by continuity of Gaussian smoothing. This is consistent with [38D](filters-proof.md), whose sharp quadrature measurement supplied the field value before randomization. At minimum uncertainty the position approach to a sharp reading costs $\langle P^2\rangle\ge1/(4\sigma^2)$.

For the conserved-generator coupling $e^{-ixP}$ there is a sharp lower cost for the exact bit. Require a fixed probe, possibly mixed, and a fixed acceptance effect giving $b(x)=e^{-x^2/2}$, with finite second moment of $P$. The target effect on all coherent inputs fixes the operator by [38C](blank-proof.md). Hence the response must have this spectral function, since both functions are continuous and the field spectrum has full support. Purify the probe to $\xi$ with generator $P$ acting trivially on the purifying factor. The acceptance effect fixes $\xi$ at zero and dominates $|\xi\rangle\langle\xi|$. Thus
$$
b(x)\ge |\langle\xi,e^{-ixP}\xi\rangle|^2
=1-\mathrm{Var}(P)x^2+o(x^2).
$$
The same local survival bound underlies the [speed-limit literature](meter-protocol.md). It requires $\mathrm{Var}(P)\ge1/2$, attained by the ground test. This is optimal for a single such translation coupling, or individually implemented commuting product tests with fresh probes. The bound is on the normalized generator including gain. It does not cover arbitrary nonlinear interactions, energy recovery, correlated controllers, or merely matching one measured probability. It fixes a mean cost in a specified mechanism. In particular (1) is no argument for a quantized payment to a detector.

## How the limit is approached

For a fixed finite list of $n$ desired clock labels $u_i$, approximate each by actual labels $\tilde u_i$ with action errors $\|\tilde u_i-u_i\|\le\delta_i$. Include the finite contact and early stopping in those errors. Let $S$ be the extra symmetric response of [Eq. 2](meter-proof.md). On any coherent label of squared norm at most $M$, the total variation distance of **all** bit statistics from the ideal list is bounded by
$$
\min\left(1,\sqrt{\mathbb E_p\left[D^2+(2\sqrt M\,D+D\|p\|+|p^T S p|/2)^2\right]}\right),
\quad D=\sum |p_i|\delta_i,\quad p_i\sim N(0,1/2)
$$
independently. Indeed compare the joint output vectors in the momentum representation with identical input. At fixed $p$ the displacement difference has norm at most $D$, and the ideal displacement norm is $\|p\|$ by orthogonality. Coherent overlap has modulus at least $e^{-D^2/2}$ and phase magnitude bounded by the sum inside the square, using the Weyl commutator, coherent mean and extra phase. Thus the vector difference squared is at most $D^2$ plus that phase bound squared. Integrate and use contractivity of trace distance under measurement. A coarse version with $b=\|\delta\|_2$ replaces the squared bound by
$$
(1+8M)b^2 n/2 + 2(b+\|S\|_{\rm op}/2)^2 n(n+2)/4
$$
before taking the square root and capping at one. This need not be tight. It proves convergence at fixed $n,M$, without an exchange of the memory and sequence-length limits.

A smooth cut over a lookback of $L$ ticks converges in $H^1$ by [38J](ticks-check.md), and a shrinking contact and readout guard preserve convergence. With one-tick spacing and immediate reuse after reset, at most $\lceil L\rceil+1$ probes need be active at once for the cut model, plus any undergoing readout or reset. Exact semi-infinite envelopes in this construction require arbitrarily many concurrent probes for arbitrarily many requested ticks. The finite-list proof grants neither a single finite-memory device for the entire train nor a finite total energy bound for unlimited operation. The [38J obstruction](ticks-tail.md) explicitly excludes exponentially accurate short-memory replacement in the stated norm.

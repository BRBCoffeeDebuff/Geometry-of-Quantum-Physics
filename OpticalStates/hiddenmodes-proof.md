# A conditional reduction that removes optical tags

[Reader](hiddenmodes.md) · [Checks](hiddenmodes-check.md) · [Literature and protocol](hiddenmodes-protocol.md)

### Setup and conclusion

Allow all states of the Fock space of a known finite set of $d$ equal-frequency internal modes in one spatial input. Include coherences and entanglement with the detector memory $B$. All other splitter inputs are vacuum. The splitter acts identically on every internal mode. The chosen triple and private controls are independent of the entire initial state. Use [55A's score](blindtriple-proof.md).

With independent hidden Haar $U(d)$ operations at the selected sites, the same inequality holds for the **total** photon number in these input modes. Alternatively use a common Haar transformation on the input followed by private uniform phase rotations on the three output paths. No mode-specific routing information or later communication is allowed. These are transformations of degenerate modes. Conversion between different optical energies would require its own accounting.

### Separate rotations

On the $k$-photon space the hidden rotation replaces an operator by its trace times $\tau_k$, the normalized identity on $\mathrm{Sym}^k\mathbb C^d$. It kills coherences across different $k$. This is the [known passive averaging law](hiddenmodes-protocol.md). One short proof uses invariance under individual phase rotations, which leaves only the diagonal occupation entries. Commutation with each two-mode rotation then equates diagonal entries linked by moving one quantum. The graph of configurations at fixed total is connected. Taking coefficients in an external basis proves the same partial-trace statement in the presence of memory.

On the incident $n$ sector let $V$ be the equal split and $\Pi_{\bf k}$ the projector onto local totals $k_1,k_2,k_3$ summing to $n$. Then

$$
V^\dagger\Pi_{\bf k}V=w_{\bf k}I_n,\qquad
w_{\bf k}=\frac{n!}{3^n k_1!k_2!k_3!}.
$$

For example pull back the operator weighting each occupation by $\prod_i z_i^{k_i}$. On one particle it gives $(z_1+z_2+z_3)I/3$. Taking the symmetric tensor power and comparing coefficients proves the assertion. Thus even for initial optical correlations with $B$ the unnormalized memory state at a partition is $w_{\bf k}\operatorname{Tr}_{\rm light}\rho_{nn}$. It depends on $n$ but, once normalized, is independent of the allocation and setting.

The independent averages leave the local inputs $\tau_{k_1}\otimes\tau_{k_2}\otimes\tau_{k_3}$ times that memory. Incorporate each $\tau_k$ into its site's conditional measurement. The 55A proof works separately at every $n$ with any common memory. In particular initial independence of source and meters is unnecessary for this protocol. Independence of the choices remains essential.

### One common rotation

The input average gives $\tau_n$ times the conditional memory. By the same invariance argument $\tau_n$ is also the mixture of $|u\rangle^{\otimes n}$ for a uniform single-particle unit vector $u$. For each fixed $u$, the path phases remove occupation coherences. Condition on $u$ in the proof of 55A and average. The two protocols differ operationally. In the first, the local polarizations have no residual common direction.

### Finite exact implementation up to a cutoff

For $d=2$ assume total at most $L$. Independently apply to each active site

1. A phase chosen independently on each of the two modes from the $(L+1)$st roots of unity.
2. A real rotation with intensity transmission $t$ drawn from the $\lceil(L+1)/2\rceil$-point Gauss–Legendre rule on $[0,1]$ with its normalized weights.
3. A final phase on just one mode chosen from the same roots.

Step one kills every off-diagonal input matrix unit up to the cutoff, including coherences across numbers. Step three kills output coherences within each number. For an input and output occupation at fixed $k$, the squared transition amplitude is a polynomial in $t$ of degree at most $k$. Terms in the amplitude have equal parity of the powers of each square root because the net occupation transfer is fixed. The quadrature is exact. Uniform $t$ and uniform input and output phases produce the Haar average, since the squared first coordinate of a uniform complex two-vector is uniform. The menu size is $(L+1)^3\lceil(L+1)/2\rceil$. For general finite $d,L$ a finite weighted set also exists by convexity in the finite real space of channel entries. No claim of minimal size.

A finite list of $M$ unitaries cannot give the exact sector average at all brightnesses for $d\ge2$. The output rank on a pure state is at most $M$ but the desired dimension $\binom{k+d-1}{d-1}$ grows. This excludes that proof of exact averaging at all numbers. It does not exclude a direct finite witness.

### A tail allowance

Let a separate characterization bound the incident weight above $L\ge1$ by $\delta$. For the actual finite controls write $s=E S$, $s_*=\max S$, $g=2\lambda/27$. Purify the source. The score effect has square root of norm at most $\sqrt{s_*}$. Apply the triangle inequality to the below-cutoff and tail components. The first component has squared score norm at least $g(1-p_1-\delta)$. Consequently

$$
p_1\ge1-\delta-\frac{(\sqrt s+\sqrt{s_*\delta})^2}{g}.
$$

If the joint source and memory is block diagonal across the cutoff, nonnegativity gives the sharper $1-\delta-s/g$. Diagonality of the optical marginal alone need not establish the latter. Leakage in untested modes is a separate issue.

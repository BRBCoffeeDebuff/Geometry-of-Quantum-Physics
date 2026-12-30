# Linear path accuracy after two finite phase averages

[Reader](phaseguard.md) · [Checks](phaseguard-check.md) · [Literature and protocol](phaseguard-protocol.md)

Assume the [53A setting](softmark-proof.md) and take its bound $d$ on the unwanted relative representation weight $\delta$. Write $\alpha=\sqrt e+\sqrt d$. For a fixed lifted mixer $V$, apply independent uniform phase masks before and after it. Use the following finite family of determinant-one controls. For the averaged reading $\bar q$ and the ideal law $p_i=|V_{i1}|^2$,
$$\boxed{\|\bar q-p\|_{\rm TV}\le \min(1,d+3\alpha^2+2\sqrt d\,\alpha).}$$
This is $O(e+\epsilon)$ uniformly in $m\ge3$, since the constants in 53A are uniformly bounded. The statement compares probability distributions, with misses included.

### Implementing the phase ensemble

Set $L=2m+1$. Give the $m$ arms distinct absolute frequency residues $1,\ldots,m$. Assign signs to make their sum zero modulo $L$. Indeed $T=m(m+1)/2$ is either even, or odd with $T\ge L$ for $m\ge3$ in this latter case. Negate a subset of sum $T/2$ if even or $(T-L)/2$ if odd. Every integer from zero through $T$ is attainable by successive addition of $1,\ldots,m$, or by greedy descent. Subtract a multiple of $L$ from one frequency to make the sum exactly zero. For uniform $j=0,\ldots,L-1$ apply angles $2\pi j k_i/L$ with those signed integers $k_i$. A simultaneous traceless ramp is sufficient and the lifted common angle stays zero.

The residues $\pm k_i$ are all distinct. Thus the mean of every phase difference between distinct signed coordinates in the two desired representations vanishes by a geometric series. This is [ordinary dephasing](phaseguard-protocol.md) on the signed coordinates. At least $2m$ settings are needed for exact elimination of all such cross terms by a random diagonal ensemble, since the $2m$ phase columns must be orthogonal in the space of settings weighted by their probabilities. This rank bound does not price a general approximate solution. We use $L$ choices per plate and sample a pair on each launch.

### Bounding coherent contamination

Use the purified vector and let $h$ denote the two fundamental components starting along path one, $b$ the other initial coordinates in those representations, and $r$ the rest. These are orthogonal before the measurement. Work at the common lift of the desired mixer. From 53A,
$$\|r\|^2=\delta,\qquad \|b\|^2\le\frac{m-1}{m-2}\alpha^2\le2\alpha^2.$$
For each output $i$ separately, the sum of wrong-label probabilities from the two unnormalized signed components of $h$ relabeled to $i$ is at most $\alpha^2$. To see this remove $r$ from a calibrated input at that common angle, paying at most $\sqrt\delta$ in wrong-label norm, and average the square over relative phases. Each signed coordinate contributes nonnegatively. This argument uses only the action of the two desired representations for that average.

Fix an event $A$ among the records, with effect $0\le M_A\le I$. Let $P_A$ project on the desired signed coordinates carrying a path in $A$ and be zero on the unwanted representation. For each mask pair use primes for the propagated vectors. Output phase averaging gives
$$\mathbb E\langle h',P_A h'\rangle=\|h\|^2p(A),\qquad
\left|\mathbb E\langle h',(M_A-P_A)h'\rangle\right|\le\alpha^2.$$
In the second inequality each individual coordinate carries coefficient squared $|V_{i1}|^2$. Its discrepancy for any event is bounded by its wrong-label probability. The same reasoning gives $\mathbb E\|(M_A-P_A)h'\|^2\le\alpha^2$, using $M_A^2\le M_A$ for coordinates outside $A$, and $(I-M_A)^2\le I-M_A$ inside.

The input masks kill the $h',b'$ cross term exactly. They need not kill the $h',r'$ term. But $\langle r',P_Ah'\rangle=0$ for every setting, so Cauchy–Schwarz bounds the latter interference in probability by $2\sqrt\delta\,\alpha$. Finally $b'+r'$ has squared norm $\|b\|^2+\delta$. Its contribution minus that same weight of $p(A)$ is bounded by this weight. Adding the bounds proves the result.

### Why both positions matter

With just a final mask the same proof gives the size-independent bound $\alpha^2+\ell+2\sqrt\ell\,\alpha+2\|b\|\|h\|$ with $\ell=\delta+\|b\|^2$ by the triangle inequality. In fact the term involving $\|b\|$ may be order $\sqrt e$. Send $(\sqrt{1-e},\sqrt e,0,\ldots)$ through a balanced splitter and read ideally. The first probability is $1/2+\sqrt{e(1-e)}$ regardless of final phases. An initial mask removes this cross term. With no final mask the [reflection attack](softmark-check.md) still works on a perfect single-path input.

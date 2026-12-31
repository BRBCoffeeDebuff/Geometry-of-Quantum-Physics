# Stability for noisy phase-insensitive path marks

[Reader](softmark.md) · [Checks](softmark-check.md) · [Literature and protocol](softmark-protocol.md)

Use the [52Z definitions](pathmark-proof.md), including a purifying spectator, and $m\ge3$. Let $e$ bound the probability of a wrong or missing label on every calibration, including all phases and permutations. Let $B\le1+\epsilon$. The target sector is now **relative**. It consists of the defining and conjugate representations of $SU(m)$, allowing arbitrary multiplicities and all common shifts on the cover. Denote the weight outside by $\delta$.

Set
$$D=\begin{cases}64/41&m=3,\\2m/(m+1)&m\ge4,\end{cases}\quad
\kappa=\min\{1/2,D(1-1/m)-1\},\qquad a=D\sqrt{e/m}.$$
Then $\kappa>0$ and
$$\boxed{\quad\delta\le d=\min\left(1,\left[\frac{a+\sqrt{a^2+\kappa(\epsilon+De)}}{\kappa}\right]^2\right).\quad}$$
In particular this bound tends to zero uniformly in $m$. It controls representations, not the probability of an exact absolute charge.

### Step 1. A common component cannot identify the path

Use $P$ for the trivial-character sector of the finite center of $SU(m)$ as in [52Z](pathmark-proof.md), $P_0$ for relative weight zero, and $P_{\rm inv}$ for $SU(m)$ invariants. Write $x=\|Pv\|^2$, $z=\|P_0 v\|^2$, $p=\|P_{\rm inv}v\|^2$ for the purified source $v$, so $p\le z\le x\le\delta$. Let $W$ be the isometry $w\mapsto (\sqrt{M_i}w)_i$ for the measurement, including any failure outcome. Take $m$ determinant-one relabelings of $P_0v$, one for each requested output. Each is a relative phase average of calibrated vectors, so the norm of its wrong-label part after $W$ is at most $\sqrt e$. Their correct parts are orthogonal and have norm at most $\sqrt z$. Their invariant projections coincide before $W$. Taking their mean gives
$$\sqrt p\le\sqrt{z/m}+\sqrt e,\qquad p\le z/m+2\sqrt{xe/m}+e.$$
No orthogonality of the actual erroneous words was assumed.

### Step 2. A uniform penalty outside the two fundamental types

Cost is diagonal in the irreducible type and common order, so the following estimates add even on coherent inputs. Outside $P$ each joint weight has absolute cost at least one. Unless it is a relative fundamental or conjugate weight its cost is at least two. Indeed for range at least two use the extreme pair. At range one there are $r$ copies of the high value and $m-r$ of the low value, with least possible cost $\min(r,m-r)$. Their center character determines $r$ modulo $m$.

In a nonfundamental irreducible type with the defining center character, let $s$ be the multiplicity of the weight represented by $(1,0,\ldots,0)$ after subtracting the common offset, in integer coordinates of sum one. All other weights outside its permutation orbit cost at least two. The combined simple-root raising map on that weight is injective. Otherwise a nonzero vector killed by all raising operators would be a highest vector of the defining type. The first raised weight has pattern $(2,-1,0,\ldots)$ of multiplicity $r_1$, and the other $m-2$ have pattern $(1,1,-1,0,\ldots)$ of multiplicity $r_2$. Thus $s\le r_1+(m-2)r_2$. Permuting both patterns shows there are at least
$$m(m-1)r_1 + m(m-1)(m-2)r_2/2\ge m(m-1)s/2$$
other dimensions. The lightest orbit occupies at most $2/(m+1)$ of the type. Conjugation gives the same bound on the reversed type. All remaining nontrivial center characters cost at least two everywhere. Haar averaging therefore gives an excess above one of at least $(m-1)/(m+1)$ on the unwanted nontrivial-character weight $y=\delta-x$.

For $m\ge4$, the [zero-weight bound](pathmark-proof.md) gives mean cost at least $D(x-p)$ on $P$. Together the Haar bounds imply
$$\epsilon\ge[D(1-1/m)-1]x+y/2-2D\sqrt{xe/m}-De.$$

### Step 3. The exceptional three-path array

Use a mixture of $36/41$ Haar orientations and $5/41$ of the three-path Fourier mixer after uniform determinant-one diagonal phases. A scalar phase corrects the Fourier determinant as needed. Any average is bounded by the uniform budget. On $y$, Step 2 gives an excess at least $18/41$ from the Haar contribution alone. This exceeds the required $\kappa=5/123$. The Fourier term costs at least one per unit weight there.

On $P$, excluding scalars and the adjoint, the zero-weight fraction is at most $1/9$ by the same interlacing bound $2/[(\max(r,s)+1)(r+s+2)]$. Here $r-s=0\bmod3$ and the first possibilities are $(2,2)$ and $(3,0),(0,3)$. Thus the weighted Haar contribution alone is at least $(36/41)(16/9)=D$ per unit weight. On the adjoint, realized on traceless matrices by conjugation, the zero-weight space is the traceless diagonal. The Fourier mixer moves that space entirely off the diagonal. Every initial off-diagonal matrix unit retains off-diagonal squared norm $2/3$. The phase average removes cross terms between distinct roots. All off-diagonal output weights cost at least two. Together with the Haar cost of at least $3/2$, the result is at least $D$ on the diagonal part and $D-10/123$ on the rest. Since $10/123<D/3$, the loss on this latter part is covered by the $D(x-z)/3$ gain from Step 1.

Combining the estimates in either case gives $\kappa\delta\le\epsilon+2D\sqrt{\delta e/m}+De$. Solving the quadratic proves the assertion.

### Step 4. Convert to path probabilities for any given mixer

Let $\alpha=\sqrt e+\sqrt d$, $r^2=d+(m-1)\alpha^2/(m-2)$. If $r\ge1$ take the trivial total variation bound one. Otherwise put $u=\sqrt{2m}\,\alpha/\sqrt{1-r^2}$. For every mixer the reported law $q$ obeys
$$\|q-(|V_{i1}|^2)_i\|_{\rm TV}\le\min(1,r+u+u^2).$$
Append a zero to the ideal law for a possible missed outcome.

Fix the lifted common angle of the mixer. The target representation has one vector of multiplicity amplitudes for each signed path, with the common angle acting inside the multiplicities. Removing the non-target component leaves wrong-label amplitude at most $\alpha$ on calibrated vectors by the triangle inequality. Average squared errors over relative phases and uniform permutations at that same common angle. The $2m$ signed coordinates are distinct torus characters, so their errors add. For an original coordinate other than path one, conditional on the output position, the requested label is uniform on the other $m-1$ positions. Its average failure is at least $(m-2)/(m-1)$ for any reader. Thus projecting to the two signs along path one discards squared norm at most $r^2$. Normalizing the retained vector changes any probability by at most $r$ by pure-state trace distance.

For the retained input the sum of squared wrong-label amplitudes of the two signed components mapped to every possible output, after normalization, is at most $u^2$. This follows from the same permutation average, which gives the bound with $m$ in place of $2m$ for the sum. In a general coherent mixer, consider an event of ideal probability $t$. The part originating in its paths has norm $\sqrt t$. The contribution to this event from all other paths has norm at most $\sqrt{2(1-t)}\sqrt m\,\alpha/\sqrt{1-r^2}$ by Cauchy–Schwarz on the two signed lists of coefficients. The event probability is bounded by $(\sqrt t+u\sqrt{1-t})^2$, giving the stated bound by taking the largest positive difference. This uses the same fixed measurement throughout.

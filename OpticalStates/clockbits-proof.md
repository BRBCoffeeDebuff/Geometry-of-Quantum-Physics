# A threshold in the number of classical outcomes

[Reader](clockbits.md) · [Checks](clockbits-check.md) · [Literature and protocol](clockbits-protocol.md)

Fix $m\ge2$ and mean budget $B$ in the [periodic experiment](clockarc-proof.md). Let $e_k(B)$ be optimal mean error with at most $k$ available classical records. All information passed from the measurement to the decoder counts. A deterministic decoder suffices. No other copy of the wave survives disclosure. Write $\alpha=\pi/m$, $\beta=\pi/k$.

### Fewer records than candidates

For each list a deterministic decoder can name at most $k$ correct answers. Thus $e_k\ge1-k/m$ for $k<m$. Measure phase into $k$ equal bins and guess the closest candidate to the bin center. A phase measurement concentrated arbitrarily close to the input then succeeds with probability tending to $k/m$, the fraction occupied by the central width $2\alpha$ of each bin. The sine probe below suffices. Hence the limit is exact.

### Exactly as many records as candidates

Let $p_j(\theta)$ denote the record probabilities. Each varies by at most $\sqrt{2B|d|}$ under an angle increment $d$ by [51R](clocktest-proof.md). For a given list, if a decoder is not bijective, conditional error is at least $1/m$. For a bijection, a candidate at angle $\theta$ contributes at least $(1-\max_j p_j(\theta))/m$.

If some probability exceeds $1/2$ at every angle (allowing its index to depend on angle), the index must actually be constant by continuity and connectedness. This record can be decoded correctly for only one candidate per list, so average error is at least $(m-1)/(2m)$. Otherwise take an angle where every probability is at most $1/2$. For nearby lists shifted by $d$, conditional error is at least
$$
\frac1m\left(\frac12-\sqrt{2B|d|}\right)_+ .
$$
Averaging over one list period $2\pi/m$ gives $e_m(B)\ge1/(48\pi B)$ for $B\ge m/(8\pi)$ by integrating from $-1/(8B)$ to $1/(8B)$. The constant-index alternative obeys this as well. A discontinuous perfect label would evade the argument and violate the free orbit hypothesis.

For an upper bound take $n=\lfloor2B\rfloor$ and the normalized sine coefficients $c_j\propto\sin(\pi(j+1)/(n+2))$, $0\le j\le n$. Their mean is $n/2$. The adjacent product sum equals $\cos(\pi/(n+2))$ by the sine recurrence. Canonical phase measurement gives a wrapped displacement $D$ independent of uniform input with this first cosine moment. Record only its measured angle bin among $m$ arcs. Conditional on the displacement the error is bounded above by $m|D|/(2\pi)$ by translating the decision arcs. Since $|D|\le\pi|\sin(D/2)|$,
$$
e_m(B)\le \frac{m\pi}{4(n+2)} .
$$
Together these prove order $1/B$. The continuous phase used in the calculation need never be stored. Integrating the phase POVM over each bin gives the specified finite detector.

### More records than candidates

The bin-center rule cannot err for $|D|<\alpha-\beta$. Apply the construction of [51O, Eq. 2](clockrate-proof.md) with arc half-width $\alpha-\beta$ (its proof works for any fixed positive width below $\pi$). Thus
$$
\liminf_{B\to\infty}-B^{-1}\log e_k(B)\ge2\pi\tan((\alpha-\beta)/2)>0.
$$
For an explicit converse, symmetrically sort each posterior density as in 51P and take their marginal-weighted average $p$. Each weighted posterior before or after sorting is at most one, so $p\le k$. It is normalized, its mass outside $I=(-\alpha,\alpha)$ is at most the actual error $e$, and $\mathcal C[p]\le B$ by joint convexity of $(u-v)\log(u/v)$ (the sum of two scalar relative entropies) and rearrangement.

Cap $K(s-t)=\csc^2((s-t)/2)$ at a fixed $M$. Apply the cross-side log-sum argument of 51O to $p$. The backward mass is at most $Me/m$. The forward mass is at least
$$
k\int_{|s|<(1-e)\beta}\int_{I^c}\min(K(s-t),M)\,d\mu(t)d\mu(s).
$$
Indeed the inner integral is smallest at the center and nondecreasing in $|s|\le\alpha$ by circular interval overlap or layer decomposition. Filling the cheapest places first at density $k$ minimizes the weighted mass at given total. First take $e\to0$ and then $M\to\infty$. The coefficient of $\log(1/e)$ in the lower bound for $B$ is at least
$$
\frac k4\int_{|s|<\beta}\frac{2\sin\alpha}{\pi(\cos s-\cos\alpha)}\,d\mu(s)
=\frac{k}{\pi^2}\operatorname{atanh}\!\left(\frac{\tan(\beta/2)}{\tan(\alpha/2)}\right).
$$
Use $u=\tan(s/2)$ to integrate. Consequently the reciprocal of this expression bounds the upper limiting rate. It is strictly smaller than the unlimited rate $2\pi\tan(\alpha/2)$ since the integrated kernel strictly increases away from zero. This proves exponential order with a strict penalty for every fixed finite $k>m$. Equality of the upper and lower rates remains open.

### Every fixed finite memory loses something

The infimum at finite $k$ is attained. Purification and compression to the occupied orbit reduce any input to one nonnegative coefficient per order and $k$ effects on a fixed countable basis. The normalized coefficient set with bounded first moment is compact in norm by uniform tail control. Effects admit subsequences converging on all matrix entries and preserve positivity and the identity sum. At each angle the probabilities converge by finite truncation. Optimal success is the average over the disclosed offset of the sum over outcomes of the largest candidate probability divided by $m$. Dominated convergence gives continuity along this subsequence. [51T](onlyclock-proof.md) therefore implies a strict gap at every positive finite $B$.

Conversely any probe with orders $0,\ldots,n-1$ and the nearest-candidate rule achieves exactly its continuous-phase mean risk with $n$ discrete Fourier outcomes. The matrix with rows $e^{-2\pi i jk/n}/\sqrt n$ is unitary. Integrating each row's probability over the wrong arc gives the same error divided by $n$. This applies to the integer witness in 51R. Truncating the optimal wave and normalizing preserves feasibility and gives convergence. In fact the order tail from 51T yields an $O(n^{-2})$ error excess at fixed $B>0$. The removed wave has squared norm $O(n^{-3})$ and order cost $O(n^{-2})$. In the quadratic form of $H_t-\lambda$ the cross term with the full eigenvector vanishes, leaving the same $O(n^{-2})$ upper cost. The change in mean is also $O(n^{-2})$, so division by the fixed penalty gives the stated error estimate.

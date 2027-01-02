# Sharp whole-train efficiency with no advance stopping cue

[Reader](lastpulse.md) · [Checks](lastpulse-check.md) · [Literature and protocol](lastpulse-protocol.md)

### Claim

Use the exact source and store of [53U](energywalk-proof.md). Let $K_{ij}=p_{j-i}$ inside the finite allowed interval of running sums. Denote the starting index by $o$ and suppose $K$ is primitive, meaning some power has all entries positive. Write $Kr=\lambda r$ with $r>0$ and define
$$Q_{ij}=\frac{K_{ij}r_j}{\lambda r_i},\qquad \pi Q=\pi,\quad\sum_i\pi_i=1.$$
This is the established [long-survival process](lastpulse-protocol.md). Let $s_n=(K^n\mathbf1)_o$ be the best squared fidelity achievable with advance knowledge of length $n$. Use one program producing consistent emitted prefixes. It may depend on elapsed slot number and have unbounded energy-degenerate memory. No final pulse flag, intervention on light already emitted, outcome selection or extra energy. For its squared fidelity $F_n$ to the **unconditional** common-phase train,
$$\boxed{\limsup_{n\to\infty} F_n/s_n\le
C=\frac{(\sum_i \pi_i/\sqrt{r_i})^2}{\sum_i \pi_i/r_i}.}$$
One repeated sector unitary attains this limit. Equality requires the law of **every finite tone prefix** to agree with $Q$. The tone law alone need not suffice. When row sums vary, $C<1$ by strict Cauchy–Schwarz and no such source reaches $s_n$ for every length. Equal row sums give $C=1$ and one exact optimum for all lengths.

### Lower construction

At current sum $i$ emit amplitudes $x_{ju}\sqrt{r_{i+j}/(\lambda r_i)}$ for allowed shifts and change the store level as in 53U. The columns have norm one by the eigenvalue equation. In each endpoint sector the feasible amplitude relative to the ideal is constant on legal paths to that endpoint. Writing $X_n$ for the final sum under $Q$ gives exactly
$$
s_n=\lambda^n r_o\,\mathbb E_Q[1/r_{X_n}],\qquad
F_n/s_n=\frac{(\mathbb E_Q[1/\sqrt{r_{X_n}}])^2}{\mathbb E_Q[1/r_{X_n}]}.
$$
These follow by telescoping products and summing the absolute overlaps in orthogonal endpoint sectors. The start is fixed. Finite-state mixing gives $C$. An arbitrary positive normalization of $r$ cancels.

### Why memory cannot do better asymptotically

For any consistent device, consider the distribution $P$ obtained by measuring all outgoing frequency changes. Earlier tone probabilities are the marginals of later ones, since the outgoing light cannot return. No physical measurements need be performed during preparation. On $Q$ paths write $Z_n=P(X_1,\ldots,X_n)/Q(X_1,\ldots,X_n)$, allowing $P$ to give some mass to histories absent from $Q$. These nonnegative likelihood ratios are a supermartingale since summing over continuations in $Q$ gives at most the full $P$ mass. $\mathbb E_Q Z_n\le1$.

Set $f_i=1/\sqrt{r_i}$. Measuring tones can only increase fidelity. By the path likelihood of $Q$, the classical square-root overlap therefore gives
$$
\sqrt{F_n/s_n}\le
\frac{\mathbb E_Q[f(X_n)\sqrt{Z_n}]}{\sqrt{\mathbb E_Q f(X_n)^2}}.
$$
We justify decorrelation with the final point even if the program is nonstationary. Let $H_n=\mathbb E_Q\sqrt{Z_n}$, decreasing by conditional Jensen, with limit $H_\infty\le1$. For $n\ge k$, on $Z_k\le R$,
$$
\mathbb E_Q[(\sqrt{Z_n}-\sqrt{Z_k})^2\,;\,Z_k\le R]\le 2\sqrt R(H_k-H_n).
$$
Expand the square conditional on the prefix of length $k$, use $\mathbb E[Z_n|X_{1:k}]\le Z_k$ and nonnegativity of the conditional Jensen deficit. On $Z_k>R$ the expected absolute difference is at most $2/\sqrt R$ by the same conditioning and $\mathbb E Z_k\le1$. Thus $\sqrt{Z_n}$ may be replaced in the numerator by $\sqrt{Z_k}$ with uniformly vanishing error by choosing $R$ large and then $k$ large. For fixed $k$, mixing of $Q$ sends the replaced numerator to $H_k\,\pi f$ as $n\to\infty$. Consequently the sharper upper bound is $C H_\infty^2$. Equality at $C$ requires $H_k=1$ at every length, which is equality of the normalized path laws by Cauchy–Schwarz.

### Negative controls and scope

* A different first row followed by $Q$ changes the limiting fraction by its squared first-step affinity for the phase-aligned construction. Repeating a different fixed transition matrix $L$ on the same support makes the ratio vanish. The entrywise matrix $\sqrt{K_{ij}L_{ij}}$ gives the common-path overlap. Equivalently $\sqrt{Q_{ij}L_{ij}}$ has row sums at most one with one strict inequality and is irreducible, so its spectral radius is below one.
* Multiplying transitions by signs can cancel contributions within one endpoint sector while leaving every tone probability unchanged. For nearest neighbors, flipping every nonzero shift gives just endpoint parity. That particular change is invisible under common-phase averaging.
* Without aperiodicity, the same endpoint calculation can oscillate between different values. Without a fixed program, the projected state of 53U attains ratio one at each separately specified duration. Even a perfect **ratio** does not avert vanishing absolute fidelity when the survival probability tends to zero.

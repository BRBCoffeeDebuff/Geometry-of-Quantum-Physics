# 27X · Which coherent timing pairs can be recovered?

[Reader](edges.md) · [Literature record](edges-protocol.md) · [Tests](edges-test.md)

## Fixed encoding and calibration

Use $d$ orthogonal clock labels $s$. No identification of their index with a physical trajectory or a phase generator is required. Fix a list of $d^2$ rows $(s,a,b,c)$ such that each choice of two columns gives every ordered pair exactly once. This is an index-one orthogonal array of strength two. Use a superposition of the rows for each $s$,

$$
V|s\rangle=\sum_{a=0}^{d-1}\sqrt{p_{sa}}\,e^{i\phi_{sa}} |a,b(s,a),c(s,a)\rangle,
\qquad \sum_a p_{sa}=1,\quad p_{sa}\ge0.
$$

Different labels have disjoint support, so $V$ is isometric. Phases are arbitrary and known. The reference state
$|\Psi\rangle=d^{-1/2}\sum_s|s\rangle_R V|s\rangle$
has four legs $R,A,B,C$. We require each individual leg maximally mixed. Every single-edge conditional density is diagonal in the specified basis because any two other output coordinates determine the row. Thus these constraints are exactly that $p$ sums to one on each symbol of each column. They also make every single output maximally mixed on equal-population coherent inputs. Nothing requires the output to have the same statistics on different *individual* labels. Measuring that distinction is the point.

## Counting the weights

Take the real space of functions on the $d^2$ rows with uniform counting measure. For a column, the zero-sum functions of its symbol span $d-1$ dimensions. Two such subspaces for distinct columns are orthogonal because every ordered pair occurs once. The four marginal conditions fix the constant and all four subspaces. The space left has dimension

$$
d^2-1-4(d-1)=(d-1)(d-3).
$$

The uniform choice $p_{sa}=1/d$ is interior relative to this affine space. Thus the dimension persists with positivity. This is the usual orthogonal-array contrast count.

* At $d=3$, choose $a=j,\ b=j+s,\ c=j+2s$ modulo 3. Only uniform weights work. Known phases can be undone by any surviving pair. This gives the [three-qutrit code](https://arxiv.org/pdf/quant-ph/9901025#page=1). The failed attempt to change weights here depends on fixing the array. Arbitrary three-qutrit tensors need not be perfect.
* At $d=4$, label the binary pairs $00,01,10,11$ by $0,1,2,3$. Use bitwise addition $\oplus$. Let $M$ fix 0 and cycle $1\to2\to3\to1$. This is a linear permutation of the binary pairs, $I+M+M^2=0$ and $M^3=I$. The five columns are
$$
 s,\quad a=j,\quad b=j\oplus s,\quad c=j\oplus Ms,\quad f=j\oplus M^2s.
$$
Each pair determines $(s,j)$ since the difference of two distinct slopes among $0,I,M,M^2$ is invertible. The fifth column is a mathematical label only. Its three zero-sum contrasts exhaust the remaining space. Consequently **every** allowed set of weights is $p_{sj}=r_{j\oplus M^2s}$ for a probability vector $r$ of length four. Strictly positive $r$ gives the same support for every device. Zeros describe limits.

## Exact reduced channel

Let $Z$ be the erased output, with row symbol $z$. The other two registers can be permuted reversibly to $(s,z)$, since each pair determines the row. Undo the known row phase there. Write $p_s(z)$ for the weight on this row. Before discarding $Z$ the state for label $s$ is then

$$
 |s\rangle\sum_z \sqrt{p_s(z)}\, |z\rangle_{\rm flag}|z\rangle_Z .
$$

Tracing out the erased leg yields the flagged channel $\bigoplus_z T_z\rho T_z$ with $T_z=\operatorname{diag}_s\sqrt{p_s(z)}$. The flag is in the two surviving registers. No access to the erased system or knowledge of the input is used. Ignoring the flag now gives the simple rule

$$
 \rho_{st}\longmapsto B_{st}\rho_{st},\qquad
 B_{st}=\sum_z\sqrt{p_s(z)p_t(z)}.
$$

The matrix $B$ is a Gram matrix of unit vectors with nonnegative entries. Every diagonal entry equals 1. The two-label fringe probability for $|s\rangle+e^{i\alpha}|t\rangle$, normalized, tested against the normalized plus sum, is $(1+B_{st}\cos\alpha)/2$. Equal populations in a classical mixture give $1/2$ independent of phase.

There is an operational limit even if one processes the flag further. For the two opposite equal superpositions the difference of output density matrices is block diagonal, with blocks $\sqrt{p_s(z)p_t(z)}(|s\rangle\langle t|+|t\rangle\langle s|)$. Half the trace norm is $B_{st}$. No physical decoding can increase this distance and the plus/minus test attains it. Thus a deterministic fringe test cannot recover full contrast for that pair unless $p_s=p_t$. The same condition is sufficient by the displayed channel. Postselecting some values of the flag would be a different task.

More generally, the channel Kraus operators are $E_z=|z\rangle_{\rm flag}\otimes T_z$ up to register order. Products $E_z^\dagger E_{z'}$ vanish unless $z=z'$ and then equal $\operatorname{diag}p_s(z)$. By [Bény, Kempf and Kribs, Theorem 2](https://arxiv.org/pdf/quant-ph/0608071#page=2), the largest correctable observable algebra is block diagonal on the equivalence classes of labels with the same conditional law. It includes all classical labels.

For the full $d$-level input the optimum entanglement fidelity, defined as overlap with the pure maximally entangled target, is

$$
 F_{\rm opt}=\frac1{d^2}\sum_z\left(\sum_s\sqrt{p_s(z)}\right)^2
 =\frac1{d^2}\sum_{s,t}B_{st}.
$$

This is [Gregoratti and Werner, Proposition 4](https://arxiv.org/pdf/quant-ph/0403092#page=8). To verify directly, a recovery on each flag has Kraus operators $L_{zk}$ with $\sum_k L_{zk}^\dagger L_{zk}=I$. The contribution multiplied by $d^2$ is $\sum_k|\operatorname{tr}(L_{zk} T_z)|^2$. The vector of diagonal entries $((L_{zk})_{ss})_k$ has norm at most one for each $s$. The triangle inequality gives the bound. Keeping the logical register unchanged saturates it. Since the input to recovery is already block diagonal this covers all deterministic recovery channels.

## What spectra do and do not fix

For dimension four, $p_s(z)=r_{z\oplus U_Zs}$ with $U_A=M^2$, $U_B=M$, $U_C=I$. For each loss,

$$
 B_{st}=\sum_x\sqrt{r_x r_{x\oplus U_Z(s\oplus t)}},\qquad
 F_{\rm opt}=\frac14\left(\sum_x\sqrt{r_x}\right)^2.
$$

A phase between two labels is preserved exactly when the indicated translation leaves $r$ invariant. Uniform $r$ protects all labels coherently, a point mass keeps only classical information after one erasure. In the latter case $F_{\rm opt}=1/4$. Full support can approach this value arbitrarily closely.

Across any two-versus-two split of $|\Psi\rangle$ the amplitude matrix has one entry per row and column, permitting zeros. Its squared singular values are $r_x/4$ each repeated four times, since the fifth column takes each value four times. Across any one-versus-three split they are all $1/4$ on the smaller side. The larger reduced state has the corresponding additional zeros. Thus all spectra of this one reference state determine the **multiset** of $r$ and the optimal whole-space fidelity. They need not determine the protected labels.

For example, use $(.4,.4,.1,.1)$ and $(.4,.1,.4,.1)$. They have the same spectra, the same optimal fidelity 0.9 and all weights positive. With C erased, the first protects differences 1, the other differences 2. The other nonzero differences give $B=0.8$. Local relabeling explains the equivalence of the spectra. With zero row phases, applying the cycle $M$ simultaneously on all four legs sends $(s,j)$ to $(Ms,Mj)$ and $f$ to $Mf$. This takes the first reference state precisely into the second. The physical test holds the clock labels fixed.

The single-vertex graph gives the same two-leg cut capacity $2\log_2 4$ in both examples. The actual entropy on the cut is $2+H_2(r)$ bits with $H_2$ the base-two Shannon entropy. Equality with capacity requires uniform $r$. Thus demanding maximal entropy on that split would remove the ambiguity. This is consistent with the stronger perfect-tensor premise and with reconstruction theorems requiring entropy relations for an entire family of input states.

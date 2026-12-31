# From continuous conserved receipts to the projection determinant law

[Reader](onecalibration.md) · [Checks](onecalibration-check.md) · [Literature and protocol](onecalibration-protocol.md)

### Statement

Fix a complex Hilbert space of finite dimension $n\ge4$ and a subspace $S$ of dimension $1\le d<n$, with orthogonal projector $P$. Each orthonormal basis of rays is a possible detector setting. In each basis let the real random receipts $X_v$ be nonnegative with sum $d$ almost surely. Assume

1. An aligned ray in $S$ receives one almost surely. A ray in $S^\perp$ receives zero.
2. The joint distribution for any subset of orthogonal rays depends only on that subset, independently of its completion to a basis. Labels of identical rays and phase representatives are immaterial.

These are consistency of measured distributions and a physical calibration. No global joint law for nonorthogonal rays is required. Put $p_v=\langle v,Pv\rangle$ using unit representatives.

Then a **single** number $0\le\lambda\le1$ for this preparation determines all first and second moments:
$$
 E X_v=p_v,\qquad
 \operatorname{Var}X_v=\lambda p_v(1-p_v),\qquad
 \operatorname{Cov}(X_v,X_w)=-\lambda|\langle v,Pw\rangle|^2
 \quad(v\perp w).
$$
Whenever one ray with $0<p_v<1$ has only zero and one receipts, $\lambda=1$. In that case for every orthonormal list $B=(v_1,\ldots,v_k)$,
$$
 \boxed{\Pr(X_{v_i}=1\text{ for all }i)=\det[\langle v_i,Pv_j\rangle]_{i,j=1}^k.}
$$
All receipts are binary, so these inclusion probabilities fix the entire law. The same conclusion holds if the single mixed-ray test verifies the maximal variance or just the absence of fractional receipts. Nothing determines $\lambda$ from the first two hypotheses alone.

### 1. A bound and a mean

For any mixed ray $v$, complete it by $d-1$ aligned rays in $S\cap v^\perp$ and then fill out the basis. Nonnegativity and conservation leave at most one for $v$. Its marginal law is independent of completion, so $0\le X_v\le1$ everywhere in the probabilistic sense for each setting. This step is where aligned exclusion enters.

The function $v\mapsto E X_v$ is a positive frame function of weight $d$. By [Gleason's theorem](onecalibration-protocol.md) it is a quadratic form with $0\le T\le I$. On $S$ each aligned expectation is one, so $I-T$ annihilates $S$ by positivity. Similarly $T$ annihilates $S^\perp$. Thus $T=P$.

### 2. Condition on a detector without assuming a collapse rule

Fix a mixed ray $v$ and put $p=p_v$. On $v^\perp$ the function $w\mapsto E[X_v X_w]$ has constant frame sum $d p-E X_v^2$ by exact conservation and pair consistency. Since $n-1\ge3$, it is represented by a positive operator $T_v$. As $X_w\le1$, $T_v\le pI$. Its eigenvalue on $S\cap v^\perp$ is $p$ by the aligned property and saturation of the upper bound. On $S^\perp\cap v^\perp$ it vanishes. The only remaining direction is
$$
 r_v=\frac{Pv-pv}{\sqrt{p(1-p)}}.
$$
Subtract the other eigenvalues from the trace. The remaining eigenvalue is $p-E X_v^2=p(1-p)-\operatorname{Var}X_v$. The compression of $P$ to $v^\perp$ on the same decomposition has eigenvalues $1,0,1-p$ respectively. Consequently
$$
 E[X_v X_w]=p p_w-\lambda_v|\langle w,Pv\rangle|^2,\qquad
 \lambda_v=\frac{\operatorname{Var}X_v}{p(1-p)}\in[0,1].
$$
Symmetry forces equal coefficients whenever the two rays are orthogonal and the matrix element is nonzero.

**Connectivity.** Suppose first that $\dim S^\perp\ge2$. For any two mixed rays with linearly independent projections onto $S^\perp$, choose $a\in S$ having nonzero inner product with both of their projections onto $S$. This is possible off two proper hyperplanes. Solve for $b\in S^\perp$ so that $a+b$ is orthogonal to both given rays. The two linear constraints are independent. Its normalized ray is mixed and connects to both by the preceding rule. For dependent projections, first insert a mixed ray with empty component independent of both, and use this argument twice. When $\dim S^\perp=1$, replace $X$ by $1-X$ and $P$ by $I-P$. All assumptions hold with $n-d$ full modes instead and $\lambda_v$ is unchanged. This proves a common coefficient without a symmetry assumption about the orientation of $S$.

### 3. From saturation to the entire distribution

For a mixed ray $E[X_v(1-X_v)]=(1-\lambda)p_v(1-p_v)$. Thus calibration at one such ray forces $\lambda=1$, and nonnegativity forces binary readings at every ray. Exactly $d$ distinct rays report one in each basis.

If $n-d=1$ there is just one zero. Its probabilities are $1-p_v$, which already determine the law. Indeed with unit empty direction $h$ the determinant of a compression to $B$ is $1-\sum_{v\in B}|\langle h,v\rangle|^2$ by the rank-one determinant lemma. It is the probability that the zero falls outside $B$.

Otherwise fix $k<d$ orthogonal rays $B$ with positive probability of all ones. In $B^\perp$ (orthogonal complement of their span) the conditional one probabilities are well defined independently of completion. Their frame sum is $d-k$. The remaining dimension is at least $n-d+1\ge3$. Gleason gives a positive contraction of trace $d-k$. Its eigenvalue on $S\cap B^\perp$ is one. This space has dimension at least $d-k$ and hence exactly $d-k$. The contraction must be its orthogonal projector. Here conditioning is just a ratio of simultaneous detection probabilities.

The probability of one more specified hit at $w\perp B$ is therefore the squared norm of the projection of $Pw$ perpendicular to the earlier $Pv_i$ **inside $S$**. Multiplying these factors from the empty list gives the Gram determinant, by orthogonalization. If a factor vanishes, the remaining determinants and inclusion probabilities vanish. More than $d$ hits are impossible and have zero determinant. This proves the formula without assuming alternating amplitudes. The resulting probabilities are standard [projection determinantal probabilities](onecalibration-protocol.md). Conversely they exist by squaring the maximal minors of the basis overlap matrix with an orthonormal basis of $S$. Cauchy–Binet normalizes them and gives the inclusion formula, for example by comparing coefficients in $\det[V^\dagger(I+\operatorname{diag}z)V]$ with $VV^\dagger=P$ in the detector basis.

### 4. Failure cases

* Fixed continuous powers $X_v=p_v$ obey both starting hypotheses, with $\lambda=0$. Randomly choosing this model or the determinant law once per trial gives every intermediate $\lambda$. No action spacing follows from conservation and consistency alone.
* In dimension three with one full input put $h_i=\operatorname{dist}(p_i,.1\mathbb Z)$ for the three mean shares. Give the full unit to $i$ with probability $p_i-h_i/2$. Split equally between $i,j$ with probability $(h_i+h_j-h_k)/2$. These numbers sum to one. They are nonnegative because $h_i\le p_i$ and distance to the lattice is subadditive, with $1$ in the lattice. The marginal probability of a half is $h_i$, and the mean is $p_i$. Hence untouched rays have consistent laws. Two rays already fix the third in three dimensions. All aligned tests pass. At $.70,.15,.15$ the first output has no fractions while the other two share on .05 of trials. Complementing the receipts gives a rank-two counterexample. In dimension two each basis is determined by either ray and the same type of freedom is immediate.
* For any **one** prescribed probability $p_0$ in dimension three one can instead take the distance to the additive group generated by $1,p_0$ when it is discrete. For irrational $p_0$ that group is dense and this construction gives no fractions. We have not claimed failure for each angle in dimension three.

### 5. Finite-accuracy consequence and boundary of the argument

Under the two exact premises a bound $E[X_{v_0}(1-X_{v_0})]\le\epsilon$ at one mixed calibration implies for every ray and $0<\eta\le1/2$
$$
 \Pr(\eta\le X_v\le1-\eta)
 \le \frac{\epsilon\,p_v(1-p_v)}{p_{v_0}(1-p_{v_0})\,\eta(1-\eta)} .
$$
This follows by Markov's inequality and the common coefficient. It is not total variation control of the atoms, since tiny continuous shifts can move them. Even a perfect verification on a finite grid cannot ensure the consistency hypotheses over all completions. The scale of the full-mode calibration is outside the theorem.

For a clean analytic winding-$d$ loop the space $H_+\ominus U H_+$ in [57S](twoturnmatrix-proof.md) has dimension $d$ by iterating the scalar-factor argument. One can embed this space and a chosen finite collection of test modes into a finite mode space, adding actual empty modes as needed. Treating the former as full, the latter as empty, and allowing all basis changes and joint readouts is new apparatus input. A rotation of two spatial channels without temporal mode access need not realize these settings.

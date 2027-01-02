# A scalar readout on a random partition

[Reader](chosenpiece.md) · [Checks](chosenpiece-check.md) · [Literature and protocol](chosenpiece-protocol.md)

### Physical premise

Condition on a fixed positive total and a finite or countable list of positive fractions $w_j$, $\sum_j w_j\le1$. The remaining fraction $w_* = 1-\sum_j w_j$ is divided equally as a smooth background. Each piece chooses one of three active sites independently and uniformly. Choose the triple uniformly from $m\ge4$ without telling the sites their partners. Each active site receives only its local sum

$$
X_i=w_*/3+\sum_j w_j Y_{ij},
$$

where $Y_{ij}$ indicates arrival of piece $j$. A local response may also use a fixed common preparation independent of the allocation and triple, including entanglement. One may condition on the list in proving necessity, even if the meters lack it. A measurable coarsening of $X_i$ is allowed. This random-measure representation is [prior work](chosenpiece-protocol.md) under assumptions about permutation symmetry and consistent refinement. A general electromagnetic wave is not required to obey them. No equal amounts, universal scale or optical count rule is assumed.

### Statement

Suppose exactly one active lamp responds almost surely. For each fixed list outside a null set, the entire conditional distribution of the reporting site given the allocation is reproduced by selecting an index $J$ independently of its route, with probabilities $\pi_j$, and reporting its destination. Every index with $\pi_j>0$ must be recoverable from the local sum in the following sense. There must exist a measurable decision on one local scalar telling whether that piece arrived, almost surely. Conversely any mixture on such indices is feasible for a fixed known list, with the decisions available at the sites. This characterizes observable behavior and does not posit a unique underlying mechanism.

### Why the common decision has this form

For one active site drop the site index on $Y_j$. They are independent Bernoulli variables with mean $p=1/3$. For a common pure vector $\chi$, represent each response as the vector $f_i=P_i(X_i)\chi$ of a binary local projector after adding blanks, as in [55A](blindtriple-proof.md). Classical instructions use the same argument with ordinary indicator functions in a real probability space. Products over finite subsets $A$ of the standardized centered bits form an orthonormal basis, with the empty product included. In a countable product this follows by approximating by finite-coordinate conditional expectations. Vector coefficients are square summable.

Between two different active sites only the same subset survives in the inner product average, weighted by $(-1/2)^{|A|}$. The squared count error is the mean of $\|\sum_{\rm active} f_i-\chi\|^2$. The [triple expansion](blindtriple-proof.md) now applies separately to each subset instead of each symmetric polynomial. Its constant part can vanish only when each site's constant coefficient is $\chi/3$, since $m>3$. All nonconstant coefficients must vanish except the *common* singleton coefficients, since $1+2(-1/2)^d$ vanishes only at $d=1$ and each between-site variance has positive coefficient. Thus with the same vectors $b_j$ at every site,

$$
f_i=p\chi+\sum_j b_j(Y_{ij}-p),\qquad
\sum_j\|b_j\|^2=1 .
$$

The last equality follows from $E\|f_i\|^2=\operatorname{Re}\langle\chi,E f_i\rangle=p$. Use real inner products, taking real parts in complex space. In the pointwise identity $\|f_i\|^2=\langle\chi,f_i\rangle$, compare a pair of distinct centered bits. It gives $\langle b_j,b_k\rangle=0$ for $j\ne k$. Comparing a single centered bit gives $(1-2p)(\|b_j\|^2-\langle\chi,b_j\rangle)=0$ by the Bernoulli square identity. These comparisons are valid in the countable case by $L^2$ convergence of the vectors and $L^1$ convergence of their squared norms. Hence $\sum b_j=\chi$ in norm and

$$
f_i=\sum_j b_jY_{ij},\qquad \Pr(i\text{ reports}\mid Y)=\|f_i\|^2=\sum_j\pi_j Y_{ij},\quad \pi_j=\|b_j\|^2 .
$$

Exclusivity makes these marginals the whole distribution. The scalar $\langle b_j,f_i\rangle/\pi_j$ recovers $Y_{ij}$ whenever $\pi_j>0$. This uses the geometry of the vectors, without assigning simultaneous outcomes to incompatible local measurements. A fully diffuse input supplies no singleton coefficient, so is impossible under this model. With only a fixed triple a preset favorite can always report.

### The distinguishability condition

Let $\mu_j$ be the law of $w_*/3+\sum_{k\ne j} w_kY_k$. A scalar can reveal piece $j$ exactly when $\mu_j$ and its translate by $w_j$ are mutually singular. This is the disjoint full-measure decision criterion for two distributions with positive prior weights. For a coarse instrument use the corresponding pushforward distributions. Finite lists require no collision across the two classes of subset sums. Amounts $(1,2,3)$ fail for every index because $1+2=3$. An infinite list $w_j=2^{-j}$ allows all bits to be read from the binary expansion almost surely. Ambiguous dyadic endpoints have zero probability. This is mathematically possible and highly sensitive to finite resolution.

### A second observable

If the action sums and the address $I$ can be read together without changing this law, set $L=X_I$. Given the chosen piece, every other piece reaches its site with probability $1/3$. Therefore

$$
E L=\frac{1+2\sum_j\pi_j w_j}{3}.
$$

Average over lists for random amounts. A mean of one forces the chosen piece to carry the entire action almost surely. More generally $\Pr(w_J\le1-\eta)\le3(1-E L)/(2\eta)$ **under the perfect-report premise**. Scaling all actions and readout thresholds changes no normalized prediction. A fixed amount from one launch to the next is an additional hypothesis.

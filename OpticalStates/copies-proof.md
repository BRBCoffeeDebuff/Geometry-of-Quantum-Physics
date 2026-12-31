# 36Q · A uniform separation for each fixed number of copies

[Reader's picture](copies.md) · [Screen and prior tensor-power results](copies-protocol.md) · [Tests](copies-check.md)

## Claim and scope

For any positive integer $M$, there is a two-mode Hermitian trace-one table $H_M$ with exponential occupation tails and a negative direction such that for **every** $1\le m\le M$, $H_M^{\otimes m}$ supplies valid normalized probabilities to every finite passive circuit with ordinary reference waves, displacements, vacuum inputs, and any occupation or threshold outputs. Arbitrarily many launches may be repeated independently. The ceiling concerns the total independent unknown inputs combined on one branch, including any used to herald an auxiliary. Retaining quantum outputs across launches counts as combining resources. Mixtures of controls, ignoring outputs and finite feedback on measured ports are allowed, as in [36P](factors-proof.md#a-normalized-nonstate). No independent source other than waves is stipulated.

This claim uses a different testing cone from tensor-stable positivity of maps in [Müller-Hermes, Reeb and Wolf, Theorem 1](https://arxiv.org/pdf/1502.05630#page=2). Their finite-power versus unlimited distinction matters here as well.

## Separation lemma

Use the entire-function space of [36P](factors-proof.md#a-gap-uniform-in-the-number-of-factors), with norm
$$
\|F\|^2=\int |F(z)|^2 e^{-|z|^2} \,\frac{d^{4m}z}{\pi^{2m}} .
$$
Group $z$ into $m$ pairs $(x_j,y_j)$. Let $P(x,y)=x/\sqrt2+y^2/2$, $\Pi=|P\rangle\langle P|$ and $Q=I-\Pi$ on one pair. Here $Q$ denotes an orthogonal projection, not a quiet probability. Let $\mathcal F_m$ be arbitrary finite products of affine linear functions of **all** coordinates times a constant and the exponential of a linear function. This includes joint tests across copies. It is closed under fixing any coordinates, allowing the zero function. Define
$$
d_m=\inf_{F\in\mathcal F_m,\ \|F\|=1}\|Q^{\otimes m} F\|.
$$
Then $d_m>0$ for every finite $m$.

**1. Exclude escape.** We have $d_1\ge .16$ from 36P. Suppose $d_{m-1}>0$ and a sequence of unit tests $F_n$ has $\epsilon_n=\|Q^{\otimes m}F_n\|\to0$. Fix the first pair $z_1$. In the remaining variables the slice is another product test. Apply the induction hypothesis to each slice and integrate only over $|z_1|>R$. Write $\|\cdot\|_{1,R}$ for this restricted Gaussian norm. We get
$$
d_{m-1}\|F_n\|_{1,R}
\le \|(I\otimes Q^{\otimes(m-1)}) F_n\|_{1,R}
\le \epsilon_n + \left(\int_{|z_1|>R}|P(z_1)|^2\,d\gamma(z_1)\right)^{1/2}.
$$
Here $d\gamma$ is normalized complex Gaussian measure. The last inequality expands $I=Q+\Pi$. The part in $\Pi$ is $P(z_1)G_n$ with $\|G_n\|\le1$. No projection is commuted through the restricted integral. The same holds on each pair. A union bound gives arbitrarily small total norm squared outside a large product of balls for sufficiently large $n$.

By local evaluation bounds and Montel's theorem a subsequence converges uniformly on compact sets to an entire function $F$. Equivalently take a weak Hilbert subsequence, use bounded evaluations for pointwise convergence and local bounds for compact convergence. The tail estimate forces norm one in the limit by integration on compact balls. Weak convergence with equal limiting norm is strong. Hence $Q^{\otimes m}F=0$.

**2. Determine where the limit vanishes.** Evaluation at a point $p$ on $P=0$ annihilates $\Pi$. At $m$ such points, evaluating $F$ gives the same answer as evaluating $Q^{\otimes m}F$. Thus $F$ vanishes on
$$
\Gamma=\{(-t_1^2/\sqrt2,t_1,\ldots,-t_m^2/\sqrt2,t_m): t\in\mathbb C^m\}.
$$

Every zero $a$ of a nonzero compact limit of our tests lies on a full affine complex hyperplane of zeros. Indeed choose a line through $a$ on which $F$ is not identically zero, for example toward a nonzero value. By one-variable Rouché on shrinking circles a subsequence has zeros $a_n\to a$ there. Each lies on a whole affine factor hyperplane of $F_n$. The exponential has no zeros. Choose unit normals and pass to a convergent subsequence. Every point on the limiting hyperplane is a limit of points on those hyperplanes, for instance by orthogonal projection. Compact convergence makes the whole limiting hyperplane a zero set of $F$.

A nonzero entire function in $D=2m$ variables contains at most countably many distinct complex affine hyperplanes in its zeros. To verify this, choose a small open ball on which the function never vanishes. For each coordinate direction fix $D$ parallel complex lines passing through the ball with affinely independent base points in the other $D-1$ coordinates. Each line has at most countably many zeros. A hyperplane with nonzero coefficient in the chosen direction is the graph of an affine function determined by its intersections with those $D$ lines. Only countably many tuples are available. The $D$ choices of direction exhaust the hyperplanes.

Finally no such hyperplane contains $\Gamma$. Substitution gives a nonzero polynomial in the independent $t_j$, since the constant, the $t_j$ and the $t_j^2$ are linearly independent. Its zero set has Lebesgue measure zero. Countably many cannot cover the parameter space. This contradicts the vanishing of $F$ on $\Gamma$ and proves the lemma.

## Translate separation into probabilities

Put $d_*=\min_{1\le j\le M}d_j>0$ and choose $0<\eta<d_*^2$. Set $c=1+\eta$ and use exactly [36P's normalized table](factors-proof.md#a-normalized-nonstate) with $r=1/2$. Its negative direction remains $A^{-1}P$. With $W=I-c\Pi=Q-\eta\Pi$, the mutually orthogonal sectors with $k$ factors in $\Pi$ have eigenvalue $(-\eta)^k$ under $W^{\otimes m}$. For every unit product test,
$$
\langle F,W^{\otimes m}F\rangle
\ge d_m^2-\eta(1-d_m^2)>0 .
$$
This uses $\eta<1$, and does not sum independent lower bounds over overlapping events. The thermal factor $A^{\otimes m}$ preserves $\mathcal F_m$ by scaling the arguments. It contributes a positive squared norm together with $Z^{-m}$. The optical amplitude formula of 36P on all $2m$ modes now proves the claim. In particular nonselective local marginals are independent of the other settings by summing patterns. A denominator-zero event gets no conditional state.

## Why the unlimited inference fails here

The distance used in the proof goes to zero. Even the separated test $F=\prod_j x_j$ has $d_m^2\le 2^{-m}$. A better separated test is $F=\prod_j [y_j^2-(a-bx_j)^2]$ after normalization, with $a,b>0$, $ab=\sqrt2-1$ and $a^2/b^2=\sqrt2$. Its single-copy overlap squared is
$$
\frac{(1+\sqrt2 ab)^2}{2+4a^2b^2+a^4+2b^4}
=\frac32-\frac{1}{\sqrt2}=s.
$$
Hence $d_m^2\le (1-s)^m$. This destroys a uniform estimate of the form just used. Yet the actual signed score of that example is $(1-cs)^m$, positive at $c=1.02$ for every $m$. Small exclusion norm is insufficient for activation. A sharper test must track the distribution of the number $k$ of projected factors and possible cancellations. The statement proved is $\forall M\ \exists H_M$. The statement $\exists H\ \forall M$ remains open for the present construction.

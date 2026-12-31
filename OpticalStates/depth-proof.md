# A sharp variance witness from the two local noise budgets

[Overview](depth.md) · [Screen](depth-protocol.md) · [Checks](depth-check.md)

## Statement

Use the canonical axes and twice-variance convention of [47G](onenote-proof.md). Assume $N\ge2$, $1\le k\le N$, $x\ge1$, and
$$
 \sum_j 2\operatorname{Var} Q_j \le Nx,\qquad
 \sum_j 2\operatorname{Var} P_j \le Nx .
$$
Depth at most $k$ means a mixture of products over groups each of size at most $k$, allowing arbitrary quantum states in a group, variable partitions, shared classical randomness and continuous mixtures. Equivalently use the trace-norm closed convex hull. For finite modes the mixture representation follows by tightness. Indeed for any converging sequence of barycenters choose finite-rank projections whose mean tail weights decay uniformly faster than $2^{-2m}$. Markov and the union bound make the ensemble measures tight on individual states with tails bounded by $2^{-m}$ for all sufficiently large $m$. Those closed sets are compact by finite-dimensional approximation. Take a weak subsequential limit, supported on the finite union of closed product sets, and test bounded operators to recover the barycenter. Finite second moments then pass to integrals by truncating the positive observables.

Form $N$ weights $w_i$ by filling as many entries of size $k$ as possible up to total $N$, one remainder if needed, and zeros. Write $\langle\cdot\rangle$ for the mean over these entries. The sharp lower bound on $p=2\operatorname{Var}(\sum_jP_j/\sqrt N)$ is
$$
 \boxed{p\ \ge\ L_k(x)=\sup_{\lambda\ge0}
 \left[\frac{\langle\sqrt{w+\lambda}\rangle^2}{x}-\lambda x\right].} \tag{1}
$$
This concerns measured moments. The preparation need not be Gaussian. For $k=1$ it reduces to the [known separable squeezing bound](depth-protocol.md) $1/x$. At $k=N$ it recovers [47G](onenote-proof.md). Dropping the transverse momentum budget by choosing $\lambda=0$ already gives at least $1/(kx)$ since $\sqrt w\ge w/\sqrt k$.

## Proof for all partitions

In each product component rotate separately within each group to its normalized sum and perpendicular coordinates. Let the relative variances in this basis be $p_i,q_i$. The sum of local variances for either quadrature is unchanged inside the component. By independence between groups the collective noise there is $N^{-1}\sum_i s_i p_i$, with $s_i$ the group size on each sum coordinate and zero otherwise. Averaging these variances can only underestimate the output variance, by the law of total variance. The averaged budgets still hold by that same law.

For $\lambda,\mu\ge0$, $p_iq_i\ge1$ gives
$$
 (s_i+\lambda)p_i+\mu q_i\ \ge\ 2\sqrt{\mu}\sqrt{s_i+\lambda}.
$$
Moving weight from a smaller positive entry to a larger one until zero or $k$ is reached cannot increase the sum of square roots, by concavity. Thus the most favorable list is $w$ in every component. Average and subtract the two noise budgets to get
$$
 p\ge 2\sqrt\mu\langle\sqrt{w+\lambda}\rangle-(\lambda+\mu)x.
$$
Maximizing in $\sqrt\mu$ gives (1).

## Attainment and limits of the claim

For $k>1,x>1$ put $a_i=\sqrt{w_i+\lambda}$. Choose the unique $\lambda>0$ satisfying $\langle a\rangle\langle1/a\rangle=x^2$. The left side decreases continuously from infinity to one since each unequal pair contributes a ratio plus its reciprocal, shrinking towards two. Set
$$
 p_i=\frac{\langle a\rangle}{x a_i},\qquad q_i=1/p_i .
$$
Independent pure squeezed modes with these variances, rotated back inside the specified groups, attain both budgets and every inequality. At $x=1$ take vacuum and $\lambda\to\infty$. For $k=1$ take $p_i=1/x,q_i=x$ and optionally add classical Gaussian momentum shifts with zero sum to use the spare budget. Randomly permuting receivers makes each variance equal to its average. When $k$ divides $N$ one can realize identical thermal marginal states by the equal groups construction, using the shifts for $k=1$. For uneven groups, the random permutation gives equal second moments but does not generally give exactly thermal marginals. Sharpness is asserted for the two budgets.

At $N=16,x=2$, $L_5=.135503$ and $L_6=.111573$. The prepared value $.125$ certifies depth at least six. In general the simple $1/(kx)$ bound alone forces $k\ge Nr/D$ at fixed $r$ if the measured **collective** momentum is Gaussian and the displacement is as in 47G. A local thermal histogram does not justify that hypothesis.

## Exact failure of the single-fringe shortcut

Take $N=4,x=5/4$, squared displacement difference $b_0=4$ per mode. Sample $j\ge0$ with probability $(8/9)(1/9)^j$ and prepare $|j\rangle^{\otimes4}$. Each marginal is exactly Gibbs with mean occupation $1/8$. The seed is separable, all intersite second moments vanish, and $p=x$. Normal ordering the displacement gives $\langle j|D(\sqrt{b_0})|j\rangle=e^{-b_0/2}L_j(b_0)$ by expanding the two exponentials, where $L_j$ is a Laguerre polynomial. The fourth powers are nonnegative. The $j=1$ contribution alone gives
$$
 V\ge (8/81)\,3^4 e^{-8}=8e^{-8}>e^{-6.4}.
$$
But a jointly Gaussian separable state with these budgets has $V=\exp(-Nb_0p/2)\le e^{-6.4}$. Thus even exact local Gibbs states cannot make the Gaussian visibility inference safe. This example uses a scan only for illustration. The two inequalities prove the counterexample at one specified value.

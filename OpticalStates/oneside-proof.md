# 44R · A sharp one-sided information cost and its equality model

[Reader version](oneside.md) · [Literature and protocol](oneside-protocol.md) · [Checks](oneside-check.md)

## Resources

Consider independent uniform settings $X,Y$ on $S^2$ and signs $A,B\in\{-1,+1\}$. The classical model factors as

$$
 P(d\lambda,a,b\mid x,y)=P(d\lambda\mid x)P(a\mid x,\lambda)P(b\mid y,\lambda).
$$

All kernels are jointly measurable and the shared record $\Lambda$ is standard Borel. Include all common random variables in it. Settings are independent of each **other**, while $\Lambda$ may depend on $X$. The cost is $I(X;\Lambda)$ in bits, equal here to $I(X,Y;\Lambda)$. The factorization specifies a statistical condition. It does not orient a causal arrow between $X$ and $\Lambda$.

The ideal target is
$$
 P(a,b\mid x,y)=\tfrac14(1-ab\,x\cdot y).
$$
For the standard prediction take the singlet density operator $(I\otimes I-\sum_j\sigma_j\otimes\sigma_j)/4$ and local projectors $(I+a x\cdot\sigma)/2$, $(I+b y\cdot\sigma)/2$. The trace gives the table directly. This preparation is an input.

## Minimum

**Proposition, conditional on [44L](bias-proof.md).** For the full table, or just its product correlation almost everywhere, the minimum under the specified classical factorization is

$$
 \boxed{1-\frac{1}{2\ln 2}=0.27865248\ldots\ {\rm bits}.}
$$

For the lower bound, form a bookkeeping record $M=(\Lambda,A)$. Given $M$ and $y$, ask the probability that Bob's answer differs from the stored sign. This is a stochastic response depending only on $M,y$. Since $Y$ is independent of the record given $X$, its preparation kernel depends only on $x$. Its yes table is $(1+x\cdot y)/2$. Therefore
$$
 2-\frac1{2\ln2}\ \le I(X;M)=I(X;\Lambda)+H(A\mid\Lambda)-H(A\mid X,\Lambda)
 \ \le I(X;\Lambda)+1 .
$$
No sorting trials by Alice's result has occurred. The related one-bit reduction in [Montina and Wolf, Corollary 2](oneside-protocol.md) is prior work.

For attainment use the [known model](oneside-protocol.md) with $v$ sampled at density $2|x\cdot v|$ relative to uniform sphere probability $\sigma$. Set $A=\operatorname{sgn}(x\cdot v)$ and $B=-\operatorname{sgn}(y\cdot v)$. Both are fair by $v\mapsto-v$, even before averaging the settings. The product has conditional mean
$$
 -2x\cdot\int v\operatorname{sgn}(y\cdot v)d\sigma(v)=-x\cdot y .
$$
The marginal of $v$ is uniform, so the information is $\int_0^1 2z\log_2(2z)\,dz$ as claimed. For any other setting prior its mean divergence relative to uniform remains the same, and subtracting the marginal divergence can only lower the information. Thus the same value holds for the infimum of worst-prior information for pointwise simulation.

## How much freedom remains at equality?

Use [44M](lean-proof.md). Equality requires both $H(A\mid\Lambda)=1$ and $H(A\mid X,\Lambda)=0$. Each sign has conditional mass half for almost every record. For $M=(\lambda,+)$ the disagreement probability is Bob's probability of returning minus. The equality theorem identifies it with a hemisphere $v(\lambda)\cdot y>0$ almost everywhere. For $(\lambda,-)$ it is the complement, so the polar direction must be $-v(\lambda)$. The corresponding densities of $X$ given the two extended records are $4(\pm v\cdot x)_+$. Averaging and conditioning back gives

$$
 f_{X\mid\lambda}(x)=2|v\cdot x|,\qquad
 A=\operatorname{sgn}(v\cdot X),\qquad B=-\operatorname{sgn}(v\cdot Y)
$$

up to null sets. The shared record contains no further information about the setting conditional on $v$.

The distribution of the extended pole is uniform by 44M. Thus the even part of the distribution of $v$ is uniform. For the **full** singlet, Bob's mean averaged over $X$ vanishes for almost every $y$. Therefore the integral of $\operatorname{sgn}(v\cdot y)$ against this pole distribution vanishes. The odd-measure inversion in [44M §4](lean-proof.md) forces its odd part to be zero. Hence $v$ itself is uniform and Bayes' rule gives the known model above. With only product data one may orient every axis to a fixed hemisphere, preserving the product and the cost while generally ruining local probabilities. This distinction matters experimentally.

## What survives finite settings and imperfections?

* The same record argument subtracts at most one bit from **any** single-system score lower bound for the observed disagreement probability. With the prior in [44O](fewaxes-proof.md), 2,048 directions on each side give over .261 bits and 128 directions over .10 bits for ideal probabilities. No measurement of the hidden record is needed to reject a specified bound on it. Correlations alone cannot establish the assumed factorization.
* At visibility $\gamma$, replace the product mean by $-\gamma x\cdot y$. The lower bound is $\max(0,C_\gamma-1)$ with $C_\gamma$ the minimum in [44N](contrastcost-proof.md) in bits. Equality in the ideal argument need not persist. For $\gamma=1/2$ take $v$ uniform independent of $X$, Alice's conditional mean $x\cdot v$ and the same Bob sign. Integrating gives $-x\cdot y/2$. At lower visibility add independent fair answers. Above half, mix this model with the ideal one using an independent shared flag of ideal probability $2\gamma-1$. This gives an upper bound $(2\gamma-1)C_*$, where $C_*$ denotes the ideal one-sided cost. The marginal means remain zero.
* A stronger mixture uses the [published local range](oneside-protocol.md) and conservatively chooses $\gamma_0=.687$. A global independent random sign can make any correlator construction unbiased. Above $\gamma_0$ the upper bound becomes $C_*(\gamma-\gamma_0)/(1-\gamma_0)$, and below it zero suffices. We use the published theorem without redoing its large rational computation. At .95 visibility our lower bound is .07247 and this upper bound is .23414 bits. The gap is real uncertainty about the optimum. Vanishing of the lower bound does not prove locality.

If $\Lambda$ could also depend on the second setting, the constructed record might already depend on the later question and 44L would not apply. A Bell model with full measurement independence would instead require cost zero. Quantum systems are not assumed to have this classical factorization. No claim of observed measurement dependence follows.

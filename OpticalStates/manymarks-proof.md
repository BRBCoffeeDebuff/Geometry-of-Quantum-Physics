# Asymptotically sharp mean cost for exact Poisson output from an additive Gaussian recording

[Reader](manymarks.md) · [Checks](manymarks-check.md) · [Literature and protocol](manymarks-protocol.md)

## Experiment and conclusion

In the [sheet coordinates](extralight-proof.md) let $Z=X+B$, where $X$ is a sequence of independent standard normal variables, and the signal $B$ is an independent random element of $\ell^2$ with $C=E\|B\|^2/2<\infty$. The blank has $B=0$. One fixed Markov kernel from $Z$ to a nonnegative integer has no access to the input label, to $B$ separately, or to any random seed correlated with the choice of $B$. In these coordinates $aC$ is the expected Dirichlet cost of writing. A compulsory harmonic edge for input $u=A/a$ already costs $2u$ in these units. This is an action functional. No identity with thermodynamic work is assumed.

Fix $b>0$ and $\eta>0$, let $\lambda=b+\eta u$ and require a Poisson distribution of mean $\lambda$ for every $u\ge0$. Then

$$
 H_b(\lambda)=\lambda\log(\lambda/b)-\lambda+b\ \le C(\lambda).
$$

There is a single reader and a family of random writes for which $C(\lambda)\sim\lambda\log\lambda\sim H_b(\lambda)$ as $\lambda\to\infty$ at fixed $b$. This is an exact simulation at each brightness with a leading-order optimal mean cost. There is no assertion of optimality at finite brightness. Including a prescribed harmonic edge that the reader ignores adds $2u=O(\lambda)$ and leaves the leading coefficient unchanged.

## Lower bound, including a weaker requirement

For a fixed translation $h$ the Gaussian likelihood ratio against blank is $\exp(\langle h,X\rangle-\|h\|^2/2)$, with the scalar series converging in mean square. Its relative entropy is $\|h\|^2/2$. Under the comparison law give the blank an independent dummy label with the actual law of $B$ and leave the observation unshifted. The joint relative entropy is then $C$. Discarding the label and applying the same reader cannot increase relative entropy, by conditional Jensen applied to $x\log x$. This also follows by projecting first onto finitely many coordinates and passing to the limit.

If the output under the pulse has any law $P$ of finite mean $\lambda$, while blank is $\Pi_b={\rm Pois}(b)$, then

$$
 D(P\|\Pi_b)=D(P\|\Pi_\lambda)+E_P\log\frac{\Pi_\lambda(N)}{\Pi_b(N)}
            =D(P\|\Pi_\lambda)+H_b(\lambda).
$$

The second term uses only the mean. Thus even a linear mean response with an exact Poisson blank eventually exceeds any budget proportional to $u$. Conversely any measured binary event with rates $x,y$ under blank and signal requires at least $y\log(y/x)+(1-y)\log[(1-y)/(1-x)]$, without an assumption on the output law. These are applications of [standard relative entropy bounds](manymarks-protocol.md).

## An exact reader for all strengths

Let $p_t(i)$ and $F_t(i)$ denote the Poisson mass and inclusive cumulative distribution at $i$. For each $i\ge1$ set

$$
 x_i=\frac{p_b(i)}{F_b(i)},\qquad z_i=\Phi^{-1}(1-x_i).
$$

Flag $i$ fires if $Z_i>z_i$. Read the largest fired index, with 0 for none. Under blank $\sum_i x_i\le e^b$ and hence almost surely only finitely many flags fire. The blank maximum $M$ obeys

$$
 \Pr(M\le k)=\prod_{i>k}(1-x_i)=\prod_{i>k}\frac{F_b(i-1)}{F_b(i)}=F_b(k).
$$

For $\lambda>b$ define $G(k)=F_\lambda(k)/F_b(k)$. This increases to 1 since it is a running average of the strictly increasing ratios $p_\lambda(j)/p_b(j)$ with weights $p_b(j)$. Hence it is the cumulative distribution of an integer $J\ge0$ with $\Pr(J=0)=e^{b-\lambda}=1-\rho$. Choose the one written coordinate $I$ according to the conditional law of $J$ given $J>0$. Its probabilities are $[G(i)-G(i-1)]/\rho$ for $i\ge1$.

Write the positive displacement

$$
 d_i=z_i-\Phi^{-1}((1-x_i)e^{b-\lambda})
$$

on coordinate $I=i$, leaving every other coordinate untouched. This changes the flag's miss probability by the factor $1-\rho$. Equivalently in distribution, start with the blank flags and force flag $i$ on with independent probability $\rho$. Once averaged over $I$, the output is distributed as the maximum of independent $M$ and $J$. Its cumulative distribution is $F_b(k)G(k)=F_\lambda(k)$. No label or forced bit goes to the reader. The coin describes the distribution of a shifted threshold test. At $\lambda=b$ write nothing.

For a cap $K$, use just $K$ coordinates and combine the states $K,K+1,\ldots$ in the last bin in both mass functions before applying the same formulas. The last blank flag has probability $\Pr_b(N\ge K)$. This gives the exact saturated record, including for $K=1$. The infinite idealization has an almost surely finite maximum but scanning in ascending order gives no finite certificate that nothing larger fired. The finite construction is the implementable version.

## Mean cost of the writer

For each fixed $\lambda>b$ all indices have positive probability and the shifts are unbounded, as required by [56U](counttail-proof.md). The Gaussian tail inequality $\bar\Phi(r)\le e^{-r^2/2}$ for $r\ge0$, $x_i\ge p_b(i)$ and $1-x_i=F_b(i-1)/F_b(i)\ge e^{-b}$ give

$$
 0\le d_i\le\sqrt{2L_i}+\sqrt{2\lambda},\qquad
 L_i=b+i|\log b|+i\log i.
$$

Indeed bound the positive part of each of the two terms in $d_i$ separately. Set $0\log0=0$. The sequence $L_i$ is nondecreasing, and $G\ge F_\lambda$ implies stochastic domination of $J$ by $N\sim\Pi_\lambda$. Since $E[N\log N]=\lambda E\log(N+1)\le\lambda\log(\lambda+1)$,

$$
 E L_I\le A_\lambda=\frac{b+\lambda(|\log b|+\log(\lambda+1))}{\rho},\qquad
 C(\lambda)=\tfrac12 E d_I^2\le(\sqrt{A_\lambda}+\sqrt{\lambda})^2.
$$

Divide the bounds by $\lambda\log\lambda$ and let $\lambda$ increase. Both limits equal 1. The convergence can be slow, as the [numerical checks](manymarks-check.md) illustrate. The argument fails if the writer can see and reshape the actual background fluctuations, or if the reader has another source-dependent input. At zero background every mixture of finite translations remains absolutely continuous against blank, excluding a positive count. At zero efficiency the blank reader alone suffices.

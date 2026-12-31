# Sharp Gaussian pair cost for a continuum of Poisson laws

[Reader](radialnoise.md) · [Checks](radialnoise-check.md) · [Literature and protocol](radialnoise-protocol.md)

## Cost and information

Use the [56R Gaussian sheet](extralight-proof.md). In two fixed orthogonal zero-edge coordinates write an independent random displacement $B\sim N(0,(v-1)I_2)$ on top of standard Gaussian noise. The reader observes the sum $Z\sim N(0,v I_2)$, never $B$ separately. Here $v=v(u)\ge1$, $v(0)=1$, $u=A/a$. The extra Dirichlet cost is $a\|B\|^2/2$, mean $a(v-1)$, with no finite upper bound for $v>1$. This is the signal-writing cost with the background held fixed. It excludes processing, reader energy and reset. An imposed upper bound on the displacement in every trial brings back [56U](counttail-proof.md).

First suppose this pair gives all the information. The same lower bound holds if a separate harmonic observation is also available **and** the same $v(u)$ and response are required over arbitrarily many orthogonal input directions. For each fixed $u$ mix the first $m$ oriented orthogonal shifts of length $2\sqrt u$ uniformly. Against a blank harmonic observation the mixture has likelihood ratio $m^{-1}\sum_j\exp(2\sqrt u\,X_j-2u)$ with mean 1 and variance $(e^{4u}-1)/m$. For each event replacing the mixed edge by blank thus changes its rate by at most half the square root of that variance. The extra pair is independent. Let $m$ tend to infinity to obtain the same required rates with the edge averaged out under blank. Fixed finite known input directions with edge access can carry more information. No optimality for them is claimed.

## Least variance

Let $\lambda=b+\eta u$ with $b>0$, $\eta>0$. Write

$$
 c(\lambda)=-\log(1-e^{-\lambda}),\qquad C=c(b),\qquad Y=\|Z\|^2/2.
$$

$Y$ is exponential with mean $v$. The likelihood ratio to blank is $v^{-1}\exp[(1-1/v)Y]$, strictly increasing for $v>1$. A click probability $1-e^{-b}$ under blank gives at most $e^{-C/v}$ under the pulse by the likelihood-ratio test, attained by $Y\ge C$. It follows that

$$
 v(u)\ \ge\ v_*(u)=C/c(b+\eta u).
$$

At equality a click requires crossing the first circle up to null sets. The bound is increasing and asymptotic to $C e^{b+\eta u}$. With exactly zero background finite variances are absolutely continuous against blank, so even one click is impossible. If the efficiency vanishes, no writing is required.

## Attaining every count simultaneously

Choose the minimum. The number $K=\lfloor Y/C\rfloor$ has mass $(1-q)q^k$ on $k\ge0$, with $q=\exp(-C/v)=1-\exp(-\lambda)$. Given $K=k$, count successive record highs of $k$ randomly ordered distinct numbers. Each new number's rank among the first $j$ is uniform from 1 to $j$, independently across $j$, since insertion ranks are in bijection with permutations. Thus the generating function of the output $N$ is

$$
 E[t^N\mid K=k]=\prod_{j=1}^k(1+(t-1)/j)=\frac{t(t+1)\cdots(t+k-1)}{k!}.
$$

The empty product is 1. Summing by the binomial series gives $(1-q)(1-q)^{-t}=\exp(\lambda(t-1))$. These are [known distribution identities](radialnoise-protocol.md). The simultaneous optimum comes from setting the geometric tail by the optimal binary test. The expected number of cards is $e^\lambda-1$. A faster sampler may skip over cards. Its effort does not reduce the variance bound.

The apparatus can also handle an efficiency setting chosen later in $[0,\eta]$. For setting $r\eta$ independently retain each mark with probability $r$, then add an independent Poisson background of mean $(1-r)b$ to restore the original background. This uses an additional stochastic rule. It gives setting-wise marginals and makes no assertion about joint observations on the same launch.

## What is forced?

Average a fixed reader over angles and private randomness to get $w_n(y)\in[0,1]$. For two solutions on the optimal curve, the Laplace transform of the difference of these functions vanishes at $s=1/v_*(u)$ since each gives the same probability after multiplying by $s$. An open interval of input values suffices. Analyticity for $\Re s>0$ and uniqueness of the Laplace transform force equality almost everywhere for every $n$. Hence on $2C<y<3C$ the probabilities of one and two must each be $1/2$. A deterministic rotation-invariant reader of the pair alone cannot do it. An angular coordinate can supply the randomness with a reference direction, sacrificing pointwise rotational invariance. There is no unique microscopic algorithm.

The circle spacing is in noise units, chosen from the background rate. The transformation assigns integers to records but says nothing about how much action is delivered to a receiver.

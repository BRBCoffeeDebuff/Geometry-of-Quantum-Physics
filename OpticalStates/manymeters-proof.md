# A uniform pair comparison at eight active sites

[Reader](manymeters.md) · [Checks](manymeters-check.md) · [Literature and protocol](manymeters-protocol.md)

### Main statement

Use the conditional number model of [55A](blindtriple-proof.md) or [55B](hiddenmodes-proof.md) with $r=8$ equal active outputs selected uniformly among $m=32$. Given incident number $n$ the active occupations are multinomial, with the same conditional common detector memory for each allocation and setting. Local responses depend only on local occupation and local memory. For $N$ active binary reports put $C=\binom N2$ and $Y=N-24C$. We prove

$$
E Y\le0.6375+0.3625\,p_1 .
$$

Here $p_1$ is the total input single-photon probability in the trusted modes. Nothing is inferred about power outside them.

### A central set with frequent joint visits

For $n\ge2$ let $q_k$ be the marginal binomial law with $p=1/8$, and $\nu_{kl}$ the two-site multinomial law. There exists a set $A$ with $a=\sum_{k\in A}q_k\ge.95$ such that on $A\times A$,

$$
R(k,l)=\frac{\nu_{kl}}{q_k q_l}
=\frac{(n-k)!(n-l)!}{n!(n-k-l)!}
\frac{(1-2p)^{n-k-l}}{(1-p)^{2n-k-l}}\ge 1/5 .
$$

Take $k\le n/2$ with $R(k,k)\ge1/5$. On this square $R(k,l)^2\ge R(k,k)R(l,l)$ by log convexity of factorials at $n-2k,n-2l$. Here are the two parts of the mass proof.

* For $2\le n<1600$ the [integer certificate](manymeters.py) includes exactly those $k$ with $5\binom{n-k}{k}6^{n-2k}8^n\ge\binom nk 7^{2(n-k)}$. Sum $\binom nk7^{n-k}$ over those entries. The code checks that twenty times the omitted weight is at most $8^n$ in each case. The maximum omitted fraction is $11/256$ at three. Recurrences are exact integer updates of these three named terms. The table displays rounded ratios only.
* For larger $n$ put $x=k/n$ and define $D=x\log(x/p)+(1-x)\log((1-x)/(1-p))$. The two binomial Chernoff tails give total mass at most $2e^{-\log 40}=.05$ outside $nD\le\log 40$. This follows by optimizing the exponential moment $(1-p+pe^\theta)^n$ on each side. Within this region $x<.15$ because $D''(x)=1/[x(1-x)]$ implies $1600D(.15)\ge1600(.15-.125)^2/(2\cdot.15\cdot.85)>\log40$.

For the second part compare the decreasing sum $\sum_{i=0}^{k-1}\log(1-k/(n-i))$ to the integral of the same function from 0 to $k$. The sum bounds the integral from above. Substitution gives $\log R(k,k)\ge-n I(x)$ where

$$
I=(1-2x)\log\frac{1-2x}{1-2p}-2(1-x)\log\frac{1-x}{1-p}.
$$

Both $I,D$ and their first derivatives vanish at $p$, and $I''/D''=2x/(1-2x)\le3/7$ on the required interval. Thus $R(k,k)\ge40^{-3/7}>1/5$. This proves the claim for all numbers. Vacuum satisfies the comparison with $A=\{0\}$ and $a=1$.

### From two-site probabilities to a bound on the apparatus

For analysis only, independently draw a local number at **each** of the $m$ sites from the restricted distribution $q_k\mathbf1_A/a$. Apply all those local measurements to the same conditional common state. A simultaneous output law exists because the measurements act at separate sites. Let $T$ be its number of positive reports. No joint values for different choices at a single site are needed.

The actual active sites have the same local inputs on the retained part. On the rest bound each bit by one. Pair probabilities are nonnegative so the density comparison gives

$$
E N\le r(1-a)+\frac{ra}m E T,\qquad
E C\ge\frac{a^2}5\frac{r(r-1)}{m(m-1)} E\binom T2 .
$$

Using $T\le1+\binom T2$ and $a\ge.95$ yields, for every $n\ne1$,

$$
E N\le .4+\frac{7.6}{m}+
\frac{5(m-1)}{.95\cdot7}\,E C .
$$

At 32 sites the coefficient is below 24. At 48 it is below 36, giving the held-out comparison. Since $Y\le1$ on every record, averaging proves the stated bound. It need not be sharp. A classical field offering the same local probe at every selected site, possibly with a shared memory and private independent noise, has the comparison directly with $a=1$ and product inputs on all sites. Its 32-site score is at most $8/32$.

The conditional number law and grouping are essential. Revealing the group to enable one designated site can give $1-(7/8)^n$ without pairs. The penalty is a statistical weight on reports. It is neither a negative energy nor a physical interaction.

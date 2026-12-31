# An information hierarchy for bounded response reversals

[Picture](reversals.md) · [Screen](reversals-protocol.md) · [Finite checks](reversals-check.md)

## Statement

Use [45L](onecut-proof.md) with ideal full splits, perfect anticorrelation and a setting-independent pair of local records. There is no discarded port. On the grid $0,\ldots,M$ let $X=(X_0,\ldots,X_M)$ be the common binary answer string after complementing the right answer and reversing its fraction. It starts at 0, ends at 1 and $\mathbb E X_j=j/M$. Denote its probabilities by $p_w$ on strings $w$. The number of falls $d_w$ counts steps $1\to0$. Each string switches $1+2d_w$ times. Common information in the sense used here is the least possible **mutual information of the two records**. It equals the minimum Shannon entropy of the common string because both parties can recover it, or share it directly.

Let $L_1(M)=\log_2 M$ and $L_{i+1}=\log_2 L_i$. All asymptotics are for fixed budget and sufficiently large $M$. The following are conditional mathematical results, open to independent review.

* For a **mean** budget $\sum p_w d_w\le D=k+\alpha$ with integer $k\ge0$ and $0\le\alpha<1$, the minimum in bits is
$$
 (1-\alpha+o(1))\,L_{k+1}(M).
$$
* If **every** string has at most $R$ falls for a fixed nonnegative integer $R$, the minimum is
$$
 \frac{\log_2 M}{R+1}+O_R(1).
$$
In particular a finite bound on mean variation rules out finite mutual information on the full continuum. This conclusion uses just the dyadic grids and does not presume common realizations over an uncountable intersection. A bound on the variation of the **averaged** response would never suffice.

## Why the less probable strings pay for the more probable ones

Write $H=\sum p_w\log_2(1/p_w)$, $B=1+2D$ and $F(v)=\sum_{p_w<v}p_w$. For $0\le u<v$ let $J$ contain the steps where any string of mass at least $v$ changes. Then $|J|\le B/v$. The net increment of the mean on these steps is $|J|/M$. The heavy strings contribute their entire net rise $1-F(v)$. Strings lighter than $u$ can offset at most $|J|F(u)$. Every remaining negative increment costs a fall. Thus
$$
 \sum_{u\le p_w<v}p_w d_w
 \ \ge\ 1-F(v)-\frac Bv\left(M^{-1}+F(u)\right). \tag{1}
$$
This observation is independent of any digit representation. It also works with $M^{-1}$ replaced by the maximum mean step on a nonuniform ramp from 0 to 1.

## A finite lower bound and its limit

Take $s_1>\cdots>s_l>0$, $a_i=2^{-s_i}$, $a_0=0$. Sum (1) on the disjoint mass intervals $[a_{i-1},a_i)$ and use $F(a_i)\le H/s_i$. We obtain the explicit bound
$$
 H\ \ge\
 \frac{l-D-(B/M)\sum_{i=1}^l 2^{s_i}}
 {\sum_{i=1}^l 1/s_i+B\sum_{i=2}^l 2^{s_i}/s_{i-1}}. \tag{2}
$$
Take $l=k+1$ and $s_i=L_i-3\log_2 L_i$. For sufficiently large $M$ all these choices are positive and strictly decreasing. The first exponential is $M/L_1^3$. Each later exponential is $L_{i-1}/L_i^3$. The numerator tends to $1-\alpha$ and the denominator is $(1+o(1))/L_l$. This proves the mean lower bound. For practical grids (2) can be very loose. Also use [45L's exact unconstrained bound](onecut-proof.md#exact-minimum-on-a-full-grid).

For the worst-case restriction take $u=0$ and $D=R$ in (1). The left side is at most $RF(v)$. Hence $F(2^{-s})\ge[1-(1+2R)2^s/M]_+/(1+R)$. Integrating over $s\ge0$ gives $H$ on the left, by summing the lengths of the intervals for each atom. For $M\ge1+2R$ this proves
$$
 H\ge\frac{\log_2(M/(1+2R))-1/\ln 2}{R+1}.
$$

## Construction at every sufficiently large grid size

The base representation chooses one of $M$ equal thresholds. Entropy is $\log_2 M$, with zero falls. To add a layer choose an integer $K$ and $t=\lceil M/K\rceil$. Divide the ramp into $K$ consecutive blocks. The last has length $t$. The first $K-1$ have positive integer lengths adding to $M-t$, as equal as possible, each at most $t$.

Assign each of the first blocks one instruction of mass its length divided by $M$, switching on permanently at the right endpoint of that block. The remaining mass $t/M$ uses a previously constructed ramp on $0,\ldots,t$. Start it from zero inside each block, with the **same** random instruction reused. At the junction itself use the new block and its zero value. At the final endpoint use the last ramp value one. The expected contribution of the permanent instructions is the completed length divided by $M$, and that of the recurring instructions is the local offset divided by $M$. Their sum is exact, including at junctions.

The entropy is at most $\log_2 K+(t/M)H_{\rm inner}$ by grouping, with equality for equal widths and distinct labeled instructions. The mean falls are at most
$$
 \frac tM\,[K D_{\rm inner}+K-1] . \tag{3}
$$
There can be at most one extra fall per restart. The estimate does not require any independence across blocks. With an ordinary threshold inside and $K=R+1$, each instruction falls at most $R$ times. This proves the matching worst-case upper bound.

For an integer mean budget $k\ge1$ take $K=\lceil L_k(M)\rceil$ and an inner construction for $k-1$. The bound (3) is at most $t(kK-1)/M\le k$ once $kK^2\le M$, using $t\le M/K+1$. By induction the entropy is at most
$$
 \log_2 K+(1/K+1/M)[L_k(t)+O_k(1)]\le L_{k+1}(M)+O_k(1).
$$
For fractional budget use the $k$ and $k+1$ constructions with probabilities $1-\alpha,\alpha$. The extra label costs at most one bit and can be removed if two strings agree. Since $L_{k+2}=o(L_{k+1})$, this gives the claimed leading coefficient. This is an existence bound, with no general finite-grid optimality assertion for these block encodings.

## What if the full splits are noisy?

Without exact agreement there need not be a common string. Use the left answers with fixed sentinel endpoints 0 and 1, and suppose the mean at each interior point is within $\epsilon$ of $j/M$. The rise on any step is bounded above by $1/M+2\epsilon$, so (1) and (2) hold with that substitution for $1/M$. If at each interior setting the chance of a blank or a double is at most $e\le1/2$, the right record can predict the left string with conditional entropy at most $(M-1)H_2(e)$ by binary error bounds and subadditivity. Subtract this from the string entropy lower bound to bound the mutual information of the enlarged records. Independent private noise leaves this mutual information unchanged. The penalty can overwhelm the bound. Unbounded growth at fixed experimental errors has not been established.

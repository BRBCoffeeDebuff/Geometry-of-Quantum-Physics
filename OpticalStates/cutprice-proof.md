# Positive products with an explicit price on six-degree arcs

[Reader](cutprice.md) · [Protocol](cutprice-protocol.md) · [Verification](cutprice-check.md)

Let $h=\tan(\pi/60)$ and let $x,y,z$ be the half-angle tangents about the three centers in [49M](darkcube-proof.md), each in $[-h,h]$. The three-minus probability $K$ is a countable sum of products of three local probabilities of total coefficient weight below $1/500$. Its normalized coefficient distribution has finite entropy.

## One square

For $a,b\in[-1,1]$ take all dyadic intervals in $[-1,1]$. At level $j=0,1,\ldots$ their midpoints are $m=-1+(2k+1)l$, $0\le k<2^j$, $l=2^{-j}$. Write $[u]_0^1=\max(0,\min(1,u))$. Use the two ramps $A(a)=[(a-m)/l]_0^1$ and $B(b)=[(m-b)/l]_0^1$ for each interval. Then
$$(a-b)^2=\sum_{j,k}2l^2[A(a)B(b)+B(a)A(b)].$$

Indeed outside a null diagonal, each ordered pair of marks first separates at a unique split. The area for one mark in each child, both between $b$ and $a$ when $b\le a$, is $2l^2 A(a)B(b)$. The other product covers the opposite orientation. All products use local variables separately, and each is continuous. Total weight is $\sum_j4\,2^{-j}=8$. At $a,b=1,-1$ and $-1,1$ the two values of four cannot share any positive product, since the two diagonal entries vanish. Thus eight is optimal for this square on the full domain. We do not assert optimality when the domain changes.

After $D$ levels the missing area is the sum of squared lengths of intersections of the segment with the $2^D$ remaining cells. Each length is at most $2^{1-D}$ and their sum at most two. Thus the uniform error is at most $4\cdot2^{-D}$, attained for opposite endpoints. Conditional on a square, the level has probability $2^{-j-1}$, followed by $j$ bits for the interval and one orientation bit. Its entropy is four bits. Arbitrarily fine intervals have nonzero probability.

## Full polynomial

Take $P=128K(1+x^2)(1+y^2)(1+z^2)$. Expansion of the [49M formula](darkcube-proof.md) gives the following identity, with $d=\sqrt3$.

$$
P=4(x+y)^2+\tfrac83[(x+\tfrac34z)^2+(y+\tfrac34z)^2]+x^2U+y^2V+z^2L ,
$$

$$
\begin{aligned}
 U&=\tfrac{10}3-4dy-16dz+4y^2+30z^2+28yz-32dyz^2+40y^2z^2,\\
 V&=\tfrac{10}3+4dx+16dz+30z^2+28xz+32dxz^2,\\
 L&=1+4d(x-y)-40xy .
\end{aligned}
$$

For example the first three squares supply $8xy+4xz+4yz$ and $3z^2$. Divide $P$ by $h^2$ and replace $x,y,z$ by $h$ times normalized coordinates. Apply the square identity to the first three terms, negating the second argument. Their combined weight is $8(4+16/3)=224/3$.

For each remaining bracket write its normalized expansion as $c+\sum t FG$, with $F,G$ powers of distinct normalized coordinates or one, and separate the squared pivot coordinate as its own factor. Reserve $c-\sum |t|$ for a constant product. For each single variable term use weight $2|t|$ with local probability $(1+\operatorname{sgn}(t) F)/2$. For each two-variable term use both signs $\sigma=\pm1$, weight $2|t|$ each and factors
$$\frac{1+\sigma F}{2},\qquad\frac{1+\sigma\operatorname{sgn}(t)G}{2}.$$
The contribution is $|t|+tFG$ as required. All factors are in $[0,1]$.

Using $h<.0525$ (bound sine by its argument and cosine below by $1-u^2/2$) and $d<1.733$, the absolute coefficient sums excluding constants in $U,V,L$ are below $2.1,2.1,.85$. The sums for just the two-variable terms are below $.09,.09,.111$. This proves positive slack in all three brackets. Their total weight is at most the three constants plus the three absolute sums plus twice the three two-variable sums. Including squares gives less than 89.

Finally multiply each local factor by its own $1/(1+x_i^2)$ and the weights by $h^2/128$. The total is below $89(.0525)^2/128<.002$. Direct evaluation gives .00188196205. Even the square part exceeds .0016 since $h>.05238$ by $\tan u\ge u+u^3/3$ here. There are only finitely many pieces besides the three dyadic constructions, hence the entropy assertion. This is a sufficient cost for the [seven-row repair](realends-proof.md), with no claim that the old reserve could never work by other means.

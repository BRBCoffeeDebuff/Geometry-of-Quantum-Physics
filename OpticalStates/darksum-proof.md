# From cancellation to a quadratic response on a passive domain

[Explanation](darksum.md) · [Prior work and protocol](darksum-protocol.md) · [Finite tests](darksum-check.md)

## Assumptions and scope

For one selected event, label a list of distinct paths by their calibrated contributions $X=(x_1,\ldots,x_m)$ in the complex plane. Labels can coincide. Write $L(X)=\sum|x_i|$, $S(X)=\sum x_i$. Allow all lists with $L\le1$ and at most six entries. See [45C](twosizes-check.md) for passive realization of the labels. Assume

1. The unconditional probability, with zero background, has the form
$$
 q(X)=\sum_i s(x_i)+\sum_{i<j}K(x_i,x_j),\qquad 0\le q(X)\le1.
$$
Here $K$ is real symmetric. The **same functions** apply to every allowed implementation. This includes unaltered shutters, equal labels on physically different paths and comparison across preparations of their auxiliary modes. Grade-two additivity on one fixed apparatus alone is weaker.
2. A common phase rotation leaves $q$ unchanged. Thus $s$ is radial and $K$ invariant under rotating both entries.
3. $S(X)=0$ implies $q(X)=0$. No assumption about any other resultant, no positive semidefinite matrix, continuity, analyticity or tensor composition.

For some $0\le c\le1$ the conclusions are
$$
 s(x)=c|x|^2\quad(|x|<1/2),\qquad
 K(x,y)=2c\Re(\bar x y)
 \quad\text{if } |x|,|y|<1/2,\quad |x|+|y|+|x+y|\le1 .
$$
Thus $q(X)=c|S(X)|^2$ whenever the component and pair conditions hold. If the same expansion holds on longer lists the conclusion carries over to those lists. These restrictions are on **individual paths and pairs**, not just the resultant. See below for counterexamples. The proof derives a version of [regularity](darksum-protocol.md) for geometrically dark lists, not for every possible zero of a general measure.

## 1. The cost of a weak probe

Write $J(A,B)=q(A,B)-q(A)-q(B)=\sum_{i,j}K(a_i,b_j)$ for concatenated disjoint lists. Two dark lists that fit have $J=0$ because their union is dark. Applying this to opposite pairs gives
$$
 K(x,-x)=-2s(x),\qquad K(x,-y)=-K(x,y),\qquad K(x,x)=2s(x).
$$
The first requires $2|x|\le1$, the second $2|x|+2|y|\le1$ (expand the two-pair interaction and rotate by $\pi$), the third $4|x|\le1$.

Let $t$ be complex with $12|t|\le1$ and abbreviate $s_j=s(jt)$, $K_{ij}=K(it,jt)$ with **integer** indices $i,j$. The dark triples $(t,t,-2t)$ and $(2t,2t,-4t)$ give
$$
 K_{12}=2s_1+s_2/2,\qquad K_{24}=2s_2+s_4/2.
$$
Their union uses six paths. Its cross term is
$$
 0=4K_{12}-2K_{14}-4s_2+K_{24},
 \qquad K_{14}=4s_1+s_4/4.
$$
Check now a **bright** list:
$$
 0\le q(-t,-t,4t)=4s_1+s_4-2K_{14}=s_4/2-4s_1.
$$
Hence $s(t)\le s(4t)/8$. The exponent here only has to beat linear scaling. No assumed intensity bound was used.

## 2. A dark triple cannot interact with a probe

Take any dark $N$ of at most three paths and a probe $w$ with $L(N)+2|w|\le1$. Use the dark pair $(w,-w)$ and triple $(w/2,w/2,-w)$ beside $N$. Their cross terms give
$$
 J(N,-w)=-J(N,w),\qquad J(N,w)=2J(N,w/2).
$$
Nonnegativity on $(N,\pm w)$ implies $|J(N,w)|\le s(w)$. Therefore
$$
 |J(N,w)|\le4^n s(w/4^n)\longrightarrow0.
$$
Indeed each factor-four reduction of a probe of size at most $1/3$ costs at least a factor eight by §1. For a larger permitted probe, first reduce it once and use the trivial upper bound one. This argument uses arbitrarily faint labels. The shape of $K$ between those labels is unrestricted.

## 3. Local real linearity

Set $N=(x,y,-x-y)$. Section 2 and the sign relation give
$$
 K(x+y,w)=K(x,w)+K(y,w)
 \quad\text{if }|x|+|y|+|x+y|+2|w|\le1.
$$
For each $|w|<1/2$ this is locally additive in $x$. It is bounded since $K=q(x,w)-s(x)-s(w)$. To see linearity directly, for a small disk of radius $r$ where $|x|+|y|\le r$ suffices, repeat a vector $n$ times inside the disk. On the radius $r/n$ disk its value has magnitude at most $2/n$. This gives continuity at zero and hence real linearity by rational approximation on two axes. Splitting $x$ into halves extends that linear expression to $|x|+|w|\le1/2$.

Symmetry gives a single real bilinear form near the origin. Joint rotation invariance and symmetry make it $2c\Re(\bar x w)$ (a quarter turn equates the two diagonal coefficients and negates the symmetric cross coefficient). Apply the two separate linearities, shrinking one argument then the other, to cover the whole domain $|x|+|w|\le1/2$ with both magnitudes strictly below $1/2$. The diagonal identity gives $s(x)=c|x|^2$ for $|x|\le1/4$ and $c\ge0$. Four equal aligned paths of length $1/4$ have probability $c$, so $c\le1$.

## 4. Extend wherever a cancellation can be made

Subtract this squared law and denote the remaining coefficients by $d(x)=s(x)-c|x|^2$ and $H(x,v)=K(x,v)-2c\Re(\bar x v)$. The residual vanishes on every dark list. Both $d$ and all mutual $H$ vanish for paths of length at most $1/4$.

For $|x|<1/2$, $|v|\le1/4$ and $|x|+|v|+|x+v|\le1$, complete $(x,v)$ to a dark list with two copies of $-(x+v)/2$. These copies have length at most $1/4$ since $2|x+v|\le1$. Compare to the same completion with $v$ replaced by two halves. All changes among small paths vanish, giving $H(x,v)=2H(x,v/2)$. The half-size pair remains completable by the triangle inequality. Eventually $|x|+|v|/2^n\le1/2$, so $H(x,v)=0$.

Applying this to $(x,-x/2,-x/2)$ gives $d(x)=0$. Finally for two arbitrary paths satisfying the theorem, add two copies of $-(x+y)/2$. Each cross pair with a copy can be cancelled using the remaining paths, hence satisfies the preceding bound. Only $H(x,y)$ is left in the dark list, so it is zero.

## 5. Finite precision for the dark interaction

Keep exact grade two, rotations, no background and nonnegativity but allow $q(D)\le\epsilon$ on all used dark lists. Then $|J(D,D')|\le2\epsilon$. The following constants are conservative. In units of $\epsilon$, opposite-pair errors in §1 are at most 1, 1 and 2 respectively. Each triple identity for $K_{12},K_{24}$ then has error at most $(1+2+2)/2=2.5$. In the six-path cross equation the opposite middle pair contributes at most 2 and the $-2K_{14}$ replacement at most 2. Thus the error in $K_{14}$ is at most $(2+4\cdot2.5+2+2+2.5)/2=9.25$. The bright-list inequality yields
$$
 s(t)\le s(4t)/8+6\epsilon.
$$
The two probe equations now give $|J(N,w)|\le s(w)+3\epsilon$ and $|J(N,w)-2J(N,w/2)|\le4\epsilon$. Iterating both, for $|w|\le1/3$ and $n$ available factor-four reductions,
$$
 |J(N,w)|\le 2^{-n}s(w)+14\cdot4^n\epsilon .
$$
Here $s(w/4^n)\le8^{-n}s(w)+7\epsilon$. For $w=1/8$, six equal paths give $s(w)\le(1+30\epsilon)/36$. With $\epsilon>0$ use the best supported depth. This is an error bound for a dark interaction. A uniform stability theorem for all coefficients has not been established here.

## 6. Why the boundary matters

All examples below are ideal selected-event tables. The other event has probability one minus the selected probability.

* At most one entry can have magnitude above $1/2$, and no such entry can occur in a dark list. Add $\sum_i 2(2|x_i|-1)_+(1-|x_i|)$ to $|S|^2/2$. This continuous extra term lies in $[0,1/4]$, preserves all cancellations, vanishes at full single-path transmission and still obeys grade two.
* Right at $1/2$, add $\sum_{|x_i|=1/2}(1/2-\sum_{j\ne i}|x_j|)$ instead. This is a sum of single and pair terms, at most $1/2$ in total. It vanishes in every dark list. Continuity would remove this endpoint freedom.
* A pair with $|x|+|y|+|x+y|>1$ cannot occur in a dark list. Add to $|S|^2/2$ the sum over unordered pairs of $|x||y|(|x|+|y|+|x+y|-1)_+$. The added amount is at most $1/2$ and is continuous.
* Without rotation invariance $(\Re S)^2$ passes. Without positivity, $\Re[\bar S\sum_i x_i |x_i|]$ obeys the algebra and all cancellations but can be negative, for example for $(.2,.2,-.3)$. Without a controlled blank, a small constant background could hide such a signed perturbation after subtraction. Without grade two, $|S|^4$ passes every cancellation. Thus the geometry of zeros alone is insufficient.

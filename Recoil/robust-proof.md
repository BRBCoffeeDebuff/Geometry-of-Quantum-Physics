# 28G · Proof of the three-valued score bound

[Physical reading](robust.md) · [Originality screen](robust-protocol.md) · [Adverse states](robust-attack.csv)

The instrument rewards one particular interference pattern when a single source transfers. If two sources transfer, reverse the sign associated with the last time. This change matters. A state arranged to favor one reading cannot freely choose the other reading as well.

## Definitions

Each register is $\mathbb C|0\rangle\oplus H$, where H is an m-dimensional active label space, with $m\ge1$. Labels on the three sites use the same orthonormal basis. For one active site use the position of the active site as a three-component coordinate. For two active sites use the position of the *empty* site instead. In either case keep the list of active labels in **increasing site order**. Thus the two-transfer space is $\mathbb C^3\otimes H^{\otimes2}$. In that space $(|0ij\rangle,|i0j\rangle,|ij0\rangle)$ share the ordered labels $(i,j)$. Do not transpose the list when comparing the first and last positions.

Set $0<x<1/2$, $a=1-x$, $y=\sqrt{ax}$ and $t\ge0$. Define a score operator S with eigenvalue $-t$ for zero or three transfers. Its matrices in the one- and two-transfer spaces, tensored with identity on the ordered labels, are respectively

$$
 S_+=\begin{pmatrix}-a&x&y\\x&-a&y\\y&y&-x\end{pmatrix},
 \qquad
 S_-=\begin{pmatrix}-a&x&-y\\x&-a&-y\\-y&-y&-x\end{pmatrix}.
$$

These are $-I+|w_\pm\rangle\langle w_\pm|$ for $w_\pm=(\sqrt x,\sqrt x,\pm\sqrt a)$. Since the squared norm is $1+x$, alignment earns x and the orthogonal space earns −1.

**Theorem.** All biseparable states have $\langle S\rangle\le0$ if and only if $t\ge x/(1-2x)$. Equality of the ceiling is attainable. In particular $x=1/4$ needs exactly $t=1/2$. There is no assumption on the probabilities of different totals, purity, phases, permutation invariance or correlated labels.

A biseparable state is a convex combination of states product across some cut, and the cut can vary between terms. By linearity it suffices to prove positivity of $M=-S$ on every pure product across each cut. The following argument uses only sum-of-squares inequalities. The independent semidefinite search that suggested this family is [documented separately](robust.md).

## Isolate the first or second site

Write the isolated factor as $\sqrt p|0\rangle+\sqrt q|e\rangle$, with $p+q=1$ and unit active direction e absorbing any phase. Expand the remaining pair in chronological order as a vacuum amplitude b, two single vectors r and s at the earlier and later sites respectively, and an arbitrary vector T on the pair of active labels. Normalization of this second factor is immaterial.

For site 1 isolated, put $U=\sqrt a\,r-\sqrt x\,s$ and $V=\sqrt x\,r+\sqrt a\,s$. The one-transfer entries are $(\sqrt q\,b e,\sqrt p\,r,\sqrt p\,s)$. The two-transfer entries are $(\sqrt p\,T,\sqrt q\,e\otimes s,\sqrt q\,e\otimes r)$. Direct substitution into M gives positive terms

$$
(tp+aq)|b|^2+(ap+tq)\|T\|^2+p\|U\|^2+q\|V\|^2 .
$$

The possible negative cross terms are bounded in magnitude by

$$
2\sqrt{xpq}\left(|b|\|V\|+\|T\|\|U\|\right).
$$

Use $2cd\le c^2+d^2$ on each. The $q\|V\|^2$ and $p\|U\|^2$ terms pay for the vector norms. The remaining costs are $xp|b|^2+xq\|T\|^2$, covered for $t\ge x$.

For site 2 isolated, the two-transfer entries instead read $(\sqrt q\,e\otimes s,\sqrt p\,T,\sqrt q\,r\otimes e)$. This cut cannot be inferred from exchanging the first two labels in the earlier formula. Resolve r and s into components parallel and perpendicular to e. The terms containing b, the parallel components and the $e\otimes e$ part of T obey the same estimate just proved. The unused part of T with both factors perpendicular contributes only nonnegative weight.

For the remaining terms now let r and s denote the perpendicular parts only, and $T'$ the sum of the $e\otimes e^\perp$ and $e^\perp\otimes e$ components. The vectors $r\otimes e$ and $e\otimes s$ are orthogonal. After discarding $p\|\sqrt a r-\sqrt x s\|^2$ and $tq\|T'\|^2$, the remaining expression is bounded below by

$$
ap\|T'\|^2+q(x\|r\|^2+a\|s\|^2)
-2\sqrt{pq}\,\|T'\|\sqrt{y^2\|r\|^2+x^2\|s\|^2}.
$$

This is nonnegative because $y^2=ax$ and $x^2\le a^2$. It also holds for $p=0$ or $q=0$. This step is essential when several labels are possible.

## Isolate the last site

The first two registers now have amplitudes $b,r,s,T$. Write $u=(r+s)/\sqrt2$ and $v=(r-s)/\sqrt2$. Their positive terms in M are

$$
d_0|b|^2+d_2\|T\|^2+(1-2x)\|u\|^2+\|v\|^2,
\qquad d_0=tp+xq,\quad d_2=xp+tq.
$$

The cross terms involve only the sum u. In the one-transfer block the third entry is $\sqrt q\,be$, in the two-transfer block it is $\sqrt p\,T$. Cauchy–Schwarz bounds the total possible decrease by $2\sqrt{2pq}\,y\|u\|(|b|+\|T\|)$. Completing the two squares leaves a coefficient on $\|u\|^2$ of at least

$$
1-2x-2y^2pq(1/d_0+1/d_2).
$$

For positive t, $d_0d_2=tx+(t-x)^2pq$ and $d_0+d_2=t+x$. The subtracted term is maximal at $p=q=1/2$ and equals $2y^2/(t+x)$. The condition becomes $t\ge x/(1-2x)$, which also covers the earlier cuts.

**Necessity.** Choose one active unit vector e. Set $p=q=1/2$, $r=s=e/\sqrt2$, $b=\sqrt{2}y/(t+x)$ and $T=-b\,e\otimes e$. Normalize the pair afterward. This product across $3|12$ makes all the preceding last-cut lower bounds equalities, even at $t=0$ for this particular p. Its score is positive below the stated threshold and zero at it. Thus a weaker penalty for the zero and three-transfer readings would allow a false positive. For any larger penalty the ceiling zero is still reached by leaving register 1 empty and using $r=\sqrt{x}\,e,\ s=\sqrt{a}\,e,\ b=T=0$.

## Domain of the conclusion

Project into the local valid subspaces before the analyzer, or implement a block-diagonal extension assigning a nonpositive score to flagged leakage with no cross terms. A product of local filters preserves biseparability even conditionally, so the ceiling remains valid for that extension. An arbitrary device that coherently maps leakage into the rewarded space is outside this justification. A joint detector can itself create entanglement. The claim about its **input** requires independent calibration of its measured operator.

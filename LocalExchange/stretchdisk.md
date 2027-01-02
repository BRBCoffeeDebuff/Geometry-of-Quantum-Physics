# 80Y · One chord for successive readings

[Index](README.md) · [Prior work and test design](stretchdisk-protocol.md) · [Program](stretchdisk.py) · [Data](stretchdisk-data.csv) · [Inversion](stretchdisk-inverse.csv) · [Grid](stretchdisk-grid.csv) · [Trials](stretchdisk-trials.csv) · [Bits](stretchdisk-bits.csv) · [Design](stretchdisk-risk.csv) · [Replay](README.md#replay)

**A single disk can supply all the signs in a sequence.** Look straight at the sphere along the prepared direction. Its hidden point projects uniformly onto a disk. The detector divides *every horizontal line* in the same ratio. Keep the piece containing the point, stretch that piece back over the whole line, and look at the disk from the new direction. The point is again uniformly distributed, even if we know the answer we just got.

In the picture a detector assigns 70% of every line to blue. A point 58% of the way from the left edge is in blue. After stretching it lies $(.58-.30)/.70=.40$ of the way along its new line. No new random number was needed. Every answer uses some of the precision of the first point.

![Every horizontal slice is divided 30 to 70. A finite binary seed in a specified implementation fails after its last bit.](stretchdisk.png)

## The comparison

Ordinary pure-state projectors give the chance of $Y=y$ on axis $a$ as $(1+y\,s\cdot a)/2$ and the new direction $p=ya$. Multiply these conditional chances down a tree of later settings. A known rotation between steps just rotates the new state. The disk construction carries **that same direction** $s$ and two further real coordinates of a hidden arrow $x$. We will use the reported sign to update both. [80K](mandatory.md) shows why ignoring $s$ in a universal deterministic one-arrow model fails.

### Why every slice gives the same answer

For nonparallel unit $s,a$, put $c=s\cdot a$, $k=(s\times a)/\|s\times a\|$, $e=k\times s$. Resolve the cosine-distributed incoming arrow by

$$
 x=z k+\ell e+\sqrt{1-z^2-\ell^2}\,s,\qquad
 w=\sqrt{1-z^2},\qquad U=\frac{\ell+w}{2w}.
$$

Its projection $(\ell,z)$ is uniform in area by [the disk law](diskclock-protocol.md). Given $z$, $U$ is uniform on $[0,1]$. Write $\ell=w\sin\alpha$, $c=\cos\beta$ with $|\alpha|\le\pi/2$ and $0<\beta<\pi$. Then $a\cdot x=w\cos(\alpha-\beta)$. The sign is positive precisely when $\ell>-cw$, up to ties. Thus each chord divides at $U=1-q$ with $q=(1+c)/2$, independently of $z$.

With $Y=\operatorname{sgn}(a\cdot x)$, set

$$
 U'=\begin{cases}
 (U-1+q)/q & Y=+1,\\
 U/(1-q) & Y=-1 .
 \end{cases}
 \qquad
 x'=z k+\ell'(k\times p)+\sqrt{w^2-\ell'^2}\,p,\quad
 \ell'=w(2U'-1),\quad p=Ya .
$$

Conditional on either answer the transverse slice has the old distribution, and $U'$ is uniform given that slice. These are exactly the uniform disk coordinates of the cosine law about $p$. For parallel or opposite $s,a$ the only possible reported pole is $s$, so keep the arrow. Measure-zero edges have no effect for any finite adaptive tree. The two formulas even approach the same arrow $z k-w(k\times a)$ from either side of a tie. The pole label jumps and the outgoing height has a square root there, as anticipated by [80T](midline.md).

Induct on the record, rotating both $x'$ and $p$ under any known intervening proper rotation. Every finite adaptive sequence has the same law as the conventional projectors, provided any private setting choices are independent of the hidden point given public history. Each step chooses a **new chord direction** if its plane changes. The operation is invertible given the old direction, measurement axis and sign. With no sign information the two preimages both matter. This is an embedding of [known interval rescaling](stretchdisk-protocol.md). It gives no law of physical motion.

## How much expansion does this buy?

Fix a finite tree of settings. Let a word $h$ of signs have probability $P_h>0$. The initial point was uniform on a disk of area $\pi$, so its conditional domain has area $\pi P_h$. All last settings remain available. The [pure sign inversion](../Receivers/hemisphere-proof.md) forces the final projected distribution given this word to be uniform on a full disk again.

For **any** deterministic implementation of this kind that is piecewise locally Lipschitz on a countable cover up to null sets, let $G_h$ map the initial projected point to the final projected point. It must obey

$$
 |\det DG_h|\ge 1/P_h \quad\text{almost everywhere on that word.}
$$

Indeed a positive-area compact subset $B$ of a Lipschitz piece has image area at least $|B|/P_h$ by the output density bound. By the [area formula](diskclock.md) its image area is at most the integral of the absolute determinant on $B$. If the claimed inequality failed on positive area we could choose $B$ there by inner regularity. Use disjoint measurable pieces and derivatives at density points. This is the [standard density inequality](stretchdisk-protocol.md) in uniform coordinates.

Here the change in $(\ell,z)$ is triangular with diagonal $(1/P(Y\mid s,a),1)$. Rotations of the next disk frame preserve area. The product attains equality on every word. Consequently the least mean log area expansion in bits is

$$
 \sum_h P_h\log_2(1/P_h).
$$

For ten successive fair signs every surviving region expands 1,024 times. The determinant measures sensitivity of an assumed continuous representation. It is neither heat nor the action of a detector. Equality of determinants does not require equality of distances in all directions.

## A finite implementation that fails

On a single great circle choose the next axis $a=k\times s$ for the same fixed normal $k$ every time. All signs are fair and the scalar map becomes doubling modulo one. Start with a uniform seed $j/2^B$ on the left endpoints of $2^B$ cells, assign a midpoint tie to the upper half and carry the exact binary residual. The first $B$ signs are perfectly independent. Thereafter the residual is zero and every sign is negative. This tie convention matters once the input has atoms. More generally, with at most $2^B$ seeds and no extra randomness the law of $d>B$ fair signs is at total variation distance at least $1-2^{B-d}$ from the projector by a support count. This does not force the particular failing position for every code.

For the named 12-bit controller take 80 independent 13-sign sequences and count upper answers in the final position. At 12 or fewer challenge the ideal projector, above 12 challenge the controller. With absolute error .02 on the final frequency the adverse binomial tails are below $5.4\times10^{-10}$ and $7.4\times10^{-9}$. Independently verify the seed grid and comparator, axis feed-forward from each actual answer, absence of new random inputs and sign or timing errors. Charge incomplete records adversely and report them. This tests a digital implementation under explicit assumptions. No universal limit on the precision of nature has been established.

### Checks

Run `python3 -B LocalExchange/stretchdisk.py` in the [replay environment](README.md#replay), seed 80025. Sample incoming arrows by rejection from uniform sphere area, choose each sign by a three-dimensional dot product and compare all 64 six-sign words with unnormalized complex matrix products. The test includes repeated and reversed axes, noncoplanar choices and a held-out oblique axis. At 320,000 launches the maximum absolute error was .000720. The ordinary sampling standard error is at most .000884 per word. Omitting chord expansion gave .117125 maximum error. Word probabilities are correlated.

The nearly opposite setting gave 35 draws on an expected .0001 branch, so its conditional moment is imprecise. Inversion errors on the tested arrows were below $10^{-8}$. Finite differences in two independent coordinates checked both the area and the shear term. Separate exhaustive binary seeds tested support exhaustion without floating-point iteration.

**Decision.** Keep the chord as a simple picture of conditional probabilities and the price of deterministic reuse. We still supply the state direction, the cosine ensemble and the post-measurement pole. Next compare the same number with [a physical stored balance](resetprice.md). Can it also decide which detector can afford a full payment?

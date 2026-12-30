# Four settings turn a speed limit into a disk

[Reader](dialrate.md) · [Screen](dialrate-protocol.md) · [Independent check](dialrate-check.md)

## Assumptions

On each launch the source can supply any shared instructions $\lambda$ before the dials are chosen. Conditional on them, three sites respond independently to their own dials, with arbitrary Bernoulli probabilities. All statements about an individual response refer to its distribution **given** $\lambda$, averaging its private randomness. The null limits that distribution at four settings. It cannot be inferred by measuring the mean response alone. We first work with complete signs. [Validity assumptions](dialrate-check.md) specify the treatment of misses.

For a conditional mean sign $m=2p-1$, put $\beta(m)=\arcsin m$. The statistical angle between responses, in radians, is

$$
D(p,q)=2\arccos(\sqrt{pq}+\sqrt{(1-p)(1-q)})
=|\beta(2p-1)-\beta(2q-1)|.
$$

This uses the angle between the square-root vectors. For each reader, let $L$ be the largest $D/(\pi/2)$ between adjacent entries of the cyclic list of responses at $0,\pi/2,\pi,3\pi/2$. It lies in $[0,2]$. No derivative or speed in laboratory time appears. A global Lipschitz bound on $\beta$ in the dial angle implies the same bound here. In particular any projection $m=r\cos(\phi-\theta)$ with $0\le r\le1$ has angular speed at most one. On smooth arcs the derivative has magnitude $r|\sin(\phi-\theta)|/\sqrt{1-r^2\cos^2(\phi-\theta)}\le1$, and for $r=1$ the lifted angle is a continuous triangular wave.

## Removing antipodal calibration

At a nominal setting, independently at each site, use either the original or opposite dial with equal chance, flipping the reported sign for the latter. The private choice is implemented by presenting only the resulting angle to the reader. For a given instruction the corrected means are

$$x=(m_0-m_2)/2,\qquad y=(m_1-m_3)/2.$$

Reversal converts opposite nominal settings into opposite corrected means. Also, mixing two pairs of distributions with common mixing weights preserves any common upper bound on $D$. Indeed the square-root affinity of the mixtures is at least the weighted mean affinity, by Cauchy–Schwarz separately on each outcome. Exchanging both signs also preserves distance. Apply this first to nominal neighbors 0 and 1, then to neighbors 1 and 2. We obtain

$$|\beta(x)-\beta(y)|\le L\pi/2,\qquad |\beta(x)+\beta(y)|\le L\pi/2.$$

Equivalently $|\beta(x)|+|\beta(y)|\le L\pi/2$. Conversely any such pair is feasible with responses $(x,y,-x,-y)$. Linear interpolation in the $\beta$ coordinate on each arc even gives a continuous response with the same global Lipschitz bound.

Write $A=|\beta(x)|, B=|\beta(y)|$. Then $x^2+y^2=1-\cos(A+B)\cos(A-B)$. The last cosine is nonnegative, so

$$x^2+y^2\le1+s(L),\qquad s(L)=\sin\!\left(\frac{\pi}{2}\max(0,L-1)\right).$$

For $1\le L\le2$, equality is attained at $A=B=L\pi/4$. At a cap of one the entire admissible set is exactly the disk. The bound above for $L<1$ is deliberately conservative.

## Three readers

Let $M_X,P_X,T_X$ denote the average single, average pair and triple sign moments at nominal common setting $X$, and $P_Y$ the average pair at the perpendicular setting. All signs are corrected. Define $W=T_X+7M_X/9-2P_X/3+P_Y$. Conditional factorization still holds because local reversals are independent. The [polynomial inequality in 49E](twodials-proof.md) applies to any $x_i$ in $[-1,1]$. Its only use of the disk was to bound $P_Y$ by $1-\sum_i x_i^2/3$. Instead use $\sum_{i<j}y_i y_j\le\sum_i y_i^2$ and the new radius bound. Averaging gives

$$ W\le10/9+E_\lambda\left[\frac13\sum_{i=1}^3 s(L_i)\right]. $$

The [49C source](phaseprice-proof.md) predicts $W=10/9+5/48$. This follows from $M_X=5/8, P_X=P_Y=1/2,T_X=9/16$ since its projectors at opposite dials exchange signs. Hence for an ideal exact simulation, at least $5/48$ of random launch and reader pairs must exceed unit speed. Any common cap must be at least $1+(2/\pi)\arcsin(5/48)=1.066435\ldots$. This is a necessary bound. Simultaneous saturation of the radius bound and the three-site polynomial has not been established. A smaller visibility $v$ gives excess $v(10/9+5/48)-10/9$.

## Ways it can fail

* Without independent reversal a constant response can give $m_0=m_1=1$ at zero speed. The raw score would exceed the proposed limit. Reversal removes this artifact.
* One local threshold facing the bisector gives $(1,1,-1,-1)$ with $L=2$. Three such readers exceed the unit-speed ceiling. The [49H model](neardark-proof.md) demonstrates the same failure for a complete, almost ideal optical table.
* If the device also learns whether reversal was requested, the underlying four-setting description may fail. Likewise a common random flip across sites can correlate the private draws. Independence and setting isolation matter.
* The limit is a hypothesis on a particular conditional decomposition. Moving private randomness into a shared variable can change its truth. This test excludes existence of a decomposition with the stated properties. It gives no constraint on every Bell-local model.

# Sensitivity of the randomized verification trial

[Picture](crowding.md) · [Literature](crowding-protocol.md) · [Checks](crowding-check.md)

## 1. The quantity to optimize

Use exactly the [46N model](arcaddress-proof.md) with $m$ nonbaseline rows and $d$ named columns, $c_0=0$ for spill. All individual phases lie on the quarter arc and each row has both endpoints on named paths. Choose baseline with probability $1/2$, otherwise one uniform row. Write
$$
 e=(e_0+m^{-1}\sum_r e_r)/2,\quad
 w_*=\max_j\mathbb E_j(1-X_j),\quad
 \Delta=\min_{1\le j\le d}\mathrm{dist}_{\rm rms}(c_j,\mathrm{conv}\{c_i:i\ne j,\ 0\le i\le d\}),
$$
where $e_r$ is the Choi failure probability and $\|u\|_{\rm rms}=\|u\|_2/\sqrt m$. The spectral expectation is taken after capture of path $j$. Neither the hidden assignment nor the path attaining the maximum need be observed.

For $0<w\le1$ let $F(w)$ be the infimum of $e$ over allowed devices with $w_*\ge w$, permitting arbitrary energy subdivisions and degeneracies. Then
$$
 \boxed{\ \frac{w^2\Delta^2}{8(1+\sqrt2)^2 d}
 \ \le F(w)\le\ \frac{\pi^2 w^2\Delta^2}{8d}\ }. \tag{1}
$$
This includes arrays that fail identifiability. It concerns the specified comparison. Individual paths, collective measurements and adaptive interrogation at other phases are different experiments.

## 2. Why both inequalities hold

The 46N projection estimate gives a column vector error $t_r\le\sqrt{2d e_r}$, with an arbitrary normalized environment vector allowed for zero success. Comparing a baseline and a row costs $t_0+t_r$ in the phase average. The endpoint argument bounds the environment overlap defect by $\sqrt2(t_0+t_r)$. The final conversion from angle to mean coordinate gives
$$
 |\mathbb E_j Y_r-c_{rj}|\le(1+\sqrt2)(t_0+t_r).
$$
The root mean square over rows is at most $(1+\sqrt2)\sqrt{8de}$. But the displaced mean is $\mathbb E_j(1-X_j)$ times a displacement to a mixture of the other columns, including spill. Choose a path attaining $w_*$. This proves the lower bound without assuming an inverse or a particular retrieval environment.

For the upper bound, choose a closest mixture $v$ for a least separated path $j$. In one joint eigenstate keep $1-w$ of its energy on $j$ and distribute the rest in this mixture. Use orthogonal tags and coherent retrieval as in 46N. Only path $j$ sees an error, the phase $\theta_r=(\pi/2)w(v_r-c_{rj})$. Its Choi failure is $4(d-1)d^{-2}\sin^2(\theta_r/2)$. Multiply by the setting weights and bound $|\sin u|\le |u|$. This construction is also the conventional quantum prediction for a one-component diagonal phase error. It shows what no test using just these pass probabilities can improve in order.

## 3. Two settings and the planar obstruction

For a fixed number $m\ge2$ of active patterns the best possible order of $\Delta$ is $d^{-2/(m-1)}$ as $d$ grows, with constants depending on $m$. Thus the best worst-case failure scales as
$$
 \Theta_m\big(w^2 d^{-1-4/(m-1)}\big).
$$
These are approximation exponents from [known convex geometry](crowding-protocol.md). Here are direct checks of their applicability.

For $m=2$, remove any nonvertex case first since $\Delta=0$. All $d$ named points are vertices of their own convex polygon when $d\ge3$. Let $L_j$ be the sum of the two adjacent side lengths $a,b$, and $\theta_j$ the exterior angle. The perimeter is at most 4 by total coordinate variation in the unit square. Hence $\sum L_j\le8$, $\sum\theta_j=2\pi$. For at least one vertex $\sqrt{L_j\theta_j}\le4\sqrt\pi/d$ by Cauchy–Schwarz. Weight the neighbors by $b/(a+b)$ and $a/(a+b)$. Their mean lies at Euclidean distance
$$
 \frac{2ab}{a+b}\sin(\theta_j/2)\le L_j\theta_j/4\le4\pi/d^2 .
$$
Allowing the origin as an extra option only improves this deception. The [circle](arcaddress.md) attains $\Delta=(1-\cos(\pi/[2(d-1)]))/\sqrt2$ for $d\ge3$. Its radial supporting direction proves the lower bound and an interior point with the midpoint of its neighbors gives equality.

## 4. More than two settings

Here is a packing proof allowing spill and lower-dimensional sets. Suppose $\Delta>0$. At $c_j$ choose a unit separating normal $n_j$ pointing from the closest alternative toward $c_j$. Thus $\langle n_j,c_j-c_i\rangle\ge\Delta$ for all other columns, using even the weaker Euclidean separation $\Delta$. On the boundary of $K=\mathrm{conv}\{c_0,\ldots,c_d\}+B_2$ with unit ball $B_2$, points $p_j=c_j+n_j$ satisfy $\|p_j-p_i\|^2\ge4\Delta$ by expansion. The disjoint open radius $r=\sqrt{\Delta}\le1$ balls around them lie in $(1+r)K$ outside the interior of $(1-r)K$. Indeed $B_2\subset K$ and every point of $(1-r)K$ admits a radius $r$ ball inside $K$. Comparing volumes and using $K\subset(1+\sqrt m)B_2$ gives
$$
 d r^m\le ((1+r)^m-(1-r)^m)(1+\sqrt m)^m\le 2^m m r(1+\sqrt m)^m .
$$
This gives the required upper order.

Conversely, include all $m$ coordinate axes for named endpoints. Use $d-m$ points on a regular grid in $[.35,.95]^{m-1}$ with $\lceil(d-m)^{1/(m-1)}\rceil$ points per side, append a final coordinate one and normalize each vector. The inverse map divides by the final coordinate, bounded below by $1/\sqrt m$ on that patch. Thus pair separations are at least a constant times $d^{-1/(m-1)}$, including the separated axes. Dotting with each unit vector turns squared separation divided by two into a lower bound on the Euclidean gap to any mixture. The origin has dot product zero. This proves the matching order for fixed $m$ and large $d$.

## 5. How many switches suffice?

For binary patterns including the zero spill word, let $\rho$ be minimum relative Hamming distance. Every coordinate discrepancy from a binary vertex has a fixed sign, so the mean absolute discrepancy from any mixture of other words is at least $\rho$. Thus $\Delta\ge\rho$.

For $d\ge4$ take $k=\lceil\log_2(d+1)\rceil$ and label paths by $1,\ldots,d$ in binary. A row is the bit parity of the intersection of a uniformly chosen nonzero $k$-bit mask with each label. Every row has a one since all powers of two occur, and a zero since labels 1, 2 and 3 cannot all give one. For each pair including spill the separation probability is $2^{k-1}/(2^k-1)>1/2$. With $m$ independent rows, the probability some relative distance is below $1/4$ is at most $\binom{d+1}2 e^{-m/8}$ by Hoeffding and a union bound. Take $m=\lceil24\log(d+1)\rceil$ for existence. For 2 and 3 use the separate short binary designs of 46N. The numerical tables instead check their chosen finite arrays directly.

A separated family therefore attains $\Theta(w^2/d)$ in (1), the best possible order even allowing arbitrary profile count since $\Delta\le1$. To keep $\Delta$ bounded below by a positive constant one needs at least logarithmically many rows even for analog arrays. Partition each coordinate into a constant number of bins narrower than the desired gap. Two columns in one cell violate separation. These estimates are for pooled trials. They introduce no extra factor for testing individual settings.

For independent launches without calibration error the reject-on-first-failure rule has zero false positives under the ideal model and miss probability $(1-e)^n$. Equation (1) gives the above reciprocal trial orders at fixed confidence. Conversely, under the constructed alternative a transcript with all passes has total overlap $(1-e)^n$ with the ideal distribution, even recording independent setting choices. The sum of the two decision errors cannot beat this overlap. This last statement concerns classical records of the specified projections, with no coherent memory between trials.

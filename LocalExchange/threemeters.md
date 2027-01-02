# 84L · A third meter costs another near tie

[Index](README.md) · [Prior work and test design](threemeters-protocol.md) · [Program](threemeters.py) · [Data](threemeters-data.csv) · [Contour checks](threemeters-checks.csv) · [Stratified sweeps](threemeters-trials.csv) · [Replay](README.md#replay)

**Two close frequencies give a line on the triangle of possible inputs. A three-way tie is a point.** A narrow strip around a line has area proportional to its width. Around a point, the area goes like the width squared. This predicts a much steeper fall in three-meter sharing as we slow the switch.

For 60/30/10 at sweep duration 512, our estimate in the sampled region is about **35 in 100,000** inputs with each meter receiving at least one fifth of the action. At 2,048 it drops to about **four in 100,000**. Zero on a grid of 16,384 in [84K](sharingpair.md) is quite consistent with that size of effect. These are continuous meter readings in a wave model.

![In the ordered gap plane, the white curve marks the computed 20 percent threshold. The simulated mass of three-way sharing falls close to the predicted power.](threemeters.png)

The picture explains the exponent once we know how wide the strip is. Two checks are essential. Widely separated frequencies must really exclude a large extra deposit. The limiting response must also avoid sitting exactly on our reporting threshold over an area of positive size. We prove both below.

## The law for any fixed number of meters

Use the fixed positive gains, equal links, lossless sweep and uniform simplex of [84K](sharingpair.md). Write $n=2r\in\{2,4\}$ and $\epsilon=T^{-n/(n+1)}$. Fix $2\le k\le m$, a threshold $0<\alpha<1/k$ and a particular **set** $S$ of $k$ labeled ports. The center is measured separately. Then
$$
 \Pr(q_j\ge\alpha\text{ for every }j\in S)
 \ \sim\ k!\,V_{k,n,\alpha}\,B_{m,k,n}\left(\prod_{j\in S}p_j\right)\epsilon^{k-1}.
 \tag{1}
$$
This counts every launch. Requiring that no additional port reaches the threshold gives the same leading term. For any $k$-way event the leading coefficient sums over such sets. Given exactly $k$ large deposits, their label set thus has limiting weights proportional to its product of $p_j$. Equivalently, make $k$ independent draws with those probabilities conditioned on distinct labels and disregard order.

For the original link the exponents are $4/5,8/5,12/5,\ldots$ for two, three, four large deposits. Changing to a linear taper gives $2/3,4/3,2,\ldots$. At $\alpha>1/k$ conservation makes the event impossible. At equality the open neighborhood used for the lower bound disappears. No positive leading coefficient is claimed there.

## Constants and a reduced calculation

Write $f(a)=a/(1+a)$ and
$$
 b_k(a)=\left[\frac{.16 k\pi^n}{m(1.2-f(a))}\right]^{1/(n+1)},\qquad
 H_k(a)=(1+a)^2 b_k(a).
$$
Let $P$ project onto the unit vector $e=(1,\dots,1)/\sqrt{k}$. For ordered offsets $0=z_1\le z_2\le\ldots\le z_k$ evolve
$$
 i\,v'(y)=(y^nP-\operatorname{diag}z)v(y)
 \tag{2}
$$
from $v(L)=e$ **down** to zero and take $L\to\infty$ in populations. Write $Q_j(z)$ for the limiting squared moduli. Define $V_{k,n,\alpha}$ as the ordinary $(k-1)$-volume in those ordered coordinates where $\min Q_j\ge\alpha$. It is finite and strictly positive. The remaining factor is
$$
 B_{m,k,n}=
 \begin{cases}
 \dfrac{(m-1)!}{(m-k-1)!}\displaystyle\int_0^1 (1-a)^{m-k-1}H_k(a)^{k-1}\,da,& k<m,\\
 (m-1)!\,H_m(1)^{m-1},& k=m.
 \end{cases}
$$
The $k=m$ case is a separate point of the simplex. For $k=2,\alpha=.25$, the volume is exactly the [binary capped length on the positive side](../PhaseRouting/FollowUp/boundary.md). Here the cap itself is replaced by a lower cut on each of the two deposits. Their difference in probability is lower order.

## Proof, part 1. A large gap excludes extra readings

Order frequencies for the argument, and put $u=1-s$. By [84K, Steps 1–2](sharingpair.md), at $u_*=L\epsilon^{1/n}$ the solution tracks the ground vector within $C/T+C/L^{n+1}$, uniformly in all leaf spacings. Choose $L$ large. On $0\le u\le u_*$ the smooth low block is $\operatorname{diag}d+O(u^n)$ with derivative $O(u^{n-1})$. If $d_{(k)}-d_{(1)}>K\epsilon$, some gap among these ordered frequencies exceeds $K\epsilon/(k-1)$. Say it separates the first $h<k$ leaves. Choose $K$ much larger than $L^n$ with fixed $m$. The gap above this low group then stays above half its original value by eigenvalue perturbation. Its full spectral projection $P_h(u)$ satisfies
$$
 \|P_h'\|\le C\left(1+\frac{u^{n-1}}{K\epsilon}\right).
$$
For example, in a basis diagonalizing the low block at a given point, differentiate the commutator with the projection. Each cross-block entry of its derivative is a derivative of the matrix divided by a gap. Within-block entries vanish by differentiating idempotence. The frame motion costs the bounded term. No internal level separation is used.

Because the projection commutes with the generator at every instant, the norm outside it can increase by at most $\int\|P_h'\|du$ in this interval, by transporting the projection with the exact propagator. The added amplitude is at most $C(u_*+L^n/K)$. Take $K$ large after $L$, then $T$ large. Total outside amplitude can be made less than $\sqrt{\alpha}$. At the endpoint the group is exactly those $h$ leaf axes, so $k$ large readings are impossible. The same reasoning works with any smaller fixed positive threshold. This proves a common bounded scaled support.

## Part 2. The last interval

For $k<m$ fix first score $a\in(0,1)$ and an interior normalized residual simplex point. The remaining frequencies are separated from the first $k$ in the limit. For $k=m$ the first score tends to 1. Set $d_{(j)}-d_{(1)}=\epsilon b_k(a)z_j$ for the low group, using limiting $a=1$ when $k=m$ to define the scale. The low projection argument in [84K, Step 3](sharingpair.md) now uses $k$ axes. At exact equality only $e$ couples, with link $.40\sqrt{k/m}\sin^r(\pi s)$. Its second-order shift is $-b_k(a)^{n+1}u^n$. All orthogonal directions are dark there. Smoothness and reflection give the matrix after scalar subtraction
$$
 \epsilon b_k(a)\operatorname{diag}z-b_k(a)^{n+1}u^nP+
 O(u^{n+2}+\epsilon u^n)
$$
on each fixed configuration. The possible $O(\epsilon)$ variation of the first score in the all-port case is included. Put $y=b_k(a)T^{1/(n+1)}u$. Moving-frame coupling has vanishing integrated norm at fixed cutoff. The interval generator converges to (2), with the minus sign from decreasing $y$. At large fixed $y=L$ the tracking error is $O(L^{-(n+1)})+o_T(1)$ and the ground ray differs from $e$ by $O(\|z\|/L^n)+o_T(1)$. These estimates suffice by unitarity. All populations outside the group tend to zero.

## Part 3. The threshold really has zero volume

A pointwise limit of analytic functions need not be analytic. Here a short complex rotation supplies the needed uniformity. This is a calculation in an auxiliary variable. It makes no assumption about light traveling in complex time. See [prior sectorial results and complex paths](threemeters-protocol.md).

Remove the bright scalar phase, using $w=\exp(i[y^{n+1}/(n+1)-\bar z y])v$ with $\bar z=k^{-1}\sum z_j$ the arithmetic mean, including for complex parameters. Then
$$
 w'=i[y^n(I-P)+F]w,\qquad F=\operatorname{diag}(z-\bar z).
$$
Write $w=e b+d$, $d\perp e$. Since $PFP=0$, the bright derivative involves only $d$. Initially choose $w=e$ at radius $L$ on the ray $y=t e^{-i\beta}$ with $0<\beta<\pi/[2(n+1)]$. Propagate inward to zero. Put $M=\sup\|F\|$ on any compact complex parameter set.

In the inward direction the dark generator has real part bounded above as a quadratic form by $-t^n\sin((n+1)\beta)+M\le-c t^n$ for $t\ge R$ large. Variation of constants gives for $R\le t\le L$
$$
 \|d(t)\|\le M\sup_{[t,L]}|b|\int_t^L e^{-c t^n(s-t)}ds
 \le (M/c)t^{-n}\sup_{[t,L]}|b|.
$$
The bright change from radius $L$ is at most $M\int_t^L\|d(s)\|ds$. Since $n>1$, take $R$ large to absorb the resulting multiple of $R^{1-n}\sup|b|$. Thus $d=O(t^{-n})$ and $b=1+O(t^{1-n})$. For arbitrary starting data there is an extra decaying dark term bounded by $\|d(L)\|e^{-cR^n(L-t)}$, with integral at most $\|d(L)\|/(cR^n)$. This proves a uniform bound for propagation from any larger radius to $R$ and hence to zero. Comparing two cutoffs at the smaller one proves locally uniform convergence. Finite-cutoff solutions are entire in the parameters, so the limit is holomorphic.

For real $z$ deform the finite path to the arc from $L e^{-i\beta}$ to $L$ followed by the real segment. The equation has entire coefficients in $y$. On the arc with increasing angle $\theta$, the dark generator has real part at most $-L^{n+1}\cos((n+1)\theta)+LM\le-c' L^{n+1}$ for large $L$. The forcing and bright derivative coefficients cost at most $LM$. The same estimate gives dark amplitude $O(L^{-n})$ and bright change $O(L^{1-n})$. On the real segment propagation of $w$ is unitary. Thus the limit agrees with the bright-start real solution after its scalar phase is removed, up to the irrelevant initial phase. Each $Q_j$ is real analytic. At $z=0$ every $Q_j=1/k>\alpha$, so the zero sets of $Q_j-\alpha$ have measure zero. This supplies a positive neighborhood of sharing. Applying Part 1 with threshold $\alpha/2$ and Part 2 excludes arbitrarily large ordered spacings from the limiting event, giving finite volume.

## Part 4. Counting the inputs

Fix an order $i_1,\ldots,i_k$ and let $v_j=t_{i_j}-a$ with $v_1=0$. For $k<m$, subtract the minimum allowed shares $p_\ell(a+v_k)$ of all remaining labels. The [same simplex slice as 84J](twolow.md) has density in $da\,dv_2\cdots dv_k$
$$
 \frac{(m-1)!}{(m-k-1)!}\left(\prod_{i\in S}p_i\right)
 \left[1-a-\sum_{j=1}^k p_{i_j}v_j-
 \left(1-\sum_{i\in S}p_i\right)v_k\right]^{m-k-1}
$$
where the bracket is nonnegative. The normalized remaining simplex is uniform. Substituting frequency spacings gives Jacobian asymptotic to $\epsilon^{k-1}H_k(a)^{k-1}$ on the bounded scaled set. The scaled Jacobian is uniformly bounded there, using the explicit inverse in 84J.

For $k=m$, $a=1-\sum p_{i_j}v_j$. Mapping the $m-1$ gaps to the corresponding shares has derivative $\operatorname{diag}(p_{i_2},\ldots,p_{i_m})(I-\mathbf1(p_{i_2},\ldots,p_{i_m}))$. Its determinant is $\prod_i p_i$. Use $v_j=\epsilon H_m(1)z_j$ directly. This gives the same limiting frequency offsets because $f'(1)=1/4$. On the common support, the difference in the scaled offsets tends uniformly to zero.

Part 1 bounds the domain after rescaling. Parts 2–3 allow dominated convergence for each output indicator, including its labels. A different order set cannot contribute at this scale since at least one requested label then has limiting fraction zero. Additional deposits above threshold have zero leading coefficient as well. Sum the $k!$ orders to get (1).

## Independent calculations and an experimental scale

[Replay](README.md#replay) the linked script after [sharingpair.py](sharingpair.py), whose solver can now be imported without running its tables. The reduced solver splits the scalar-removed equation on a rotated ray. The main integration uses $\beta=\pi/20$. A separate real DOP853 calculation at cutoff 4 misses the .002 target for the $(0,4,6)$ case by giving .00349 error. At cutoff 8 every [checked difference](threemeters-checks.csv) is below .000137. The binary positive crossing is 1.371501, inside the certified interval. Changing the tilted cutoff, angle and step tests solver error. For the planar ordered volume, grids of 96, 192 and 384 intervals to radius 4 give .64410, .64605 and .64676. Extending the coarse spacing to 8 and 12 finds no more cells. This is numerical evidence, **no certification of the volume**.

For the full star set $v_j=4b_3(1)\epsilon z_j$ in each of six order regions. Use scrambled Sobol points $(s,t)$ with seed 8412, $z_3=Rs^2,z_2=tz_3$, Jacobian $2R^2s^3$. Infeasible points contribute zero. Apply the physical pulse to those shares without sorting outputs by input identity. Weight each result by the Jacobian and simplex density above. The table gives **mass in the sampled region**, without renormalizing to that region. The scaled radius is in score coordinates for the finite simulation, and converges to the frequency convention in the limit.

| Duration | Full star, radius 4 | Radius 8, fewer points | Leading estimate | Earlier unstratified count |
|---:|---:|---:|---:|---:|
| 128 | .003060 | .003015 | .003287 | 51 / 16,384 |
| 512 | .0003467 | .0003420 | .0003577 | 5 / 16,384 |
| 2048 | .00003810 | .00003763 | .00003893 | 0 / 16,384 |

Different point counts explain why a larger region can give a smaller numerical estimate. The [nested checks](threemeters-trials.csv) include 50/30/20 at 512, giving .0005763 in radius 4 against leading .0005962. The physical solver uses the [84K step checks](sharingpair-mesh.csv). No finite-region sample proves absence of outlying events.

At a true probability .0003467 it takes about 8,640 independent launches for a 95% chance of even one event. That is a sensitivity estimate. For a one-sided test, if independent calibration could **guarantee** a detectable probability at least .002 at 128 after allowing for thresholds and losses, zero events in 1,497 independent attempts would reject that lower bound at 5%. The simulation alone does not give that guarantee. Count ambiguous and missed records explicitly. Using all three durations as rejection opportunities requires a simultaneous error budget.

**Decision.** The geometric codimension of a tie predicts a whole hierarchy of powers once the temporal response width is supplied. Ordinary coupled waves predict exactly the same hierarchy. The experiment has no rule for photon clicks, and preparing another total action still rescales every gain. Next ask why the individual deposits can be this broad while the mean fractions are so accurate.

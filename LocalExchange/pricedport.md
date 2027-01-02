# 66D · How many ways can a mark store the same energy?

[Index](README.md) · [Prior work and test design](pricedport-protocol.md) · [Program](pricedport.py) · [Data](pricedport-data.csv) · [Checks](pricedport-check.csv) · [Trials](pricedport-trials.csv) · [Replay](README.md#replay)

Suppose three different microscopic arrangements all look like the same lit indicator. Each stores precisely the same energy. Does it matter which one the detector uses?

It matters a great deal if the heat supply can fill the extra places. At a gap of $k_BT\log 3$ the [previous experiment](secondport.md) with a two-dimensional blank and a single state per symbol can score at most **.15278**. With three states per symbol and a suitable bath the same visible game scores **.34875**, above the protected stochastic ceiling of one third. Simply enlarging the indicator while keeping a simple ladder fails.

![The left panel separates an operator cap from the stronger single-state trace cap. The right panel shows how the mark and bath must work together.](pricedport.png)

The extra capacity has a price. In the working example the bath has only ten different energies, but **29,524** distinct states. The gap and the number of states were put into the device. Counting the possible arrangements helps explain how efficiently the heat raises a specified charge. It leaves the size of that charge unexplained.

## A bound from counting

Keep the [66C](secondport.md) score, reverse first pulse, independent Gibbs baths, initial uniform blank of dimension $d\ge2$, and protected alternatives. One mark now has $m$ states, each $\epsilon>0$ above the blank. Write $z=e^{-\beta\epsilon}$ with $\beta=1/(k_BT)$. The bath has multiplicities $g_y$ at energies $y$ and $Z=\sum_y g_y e^{-\beta y}$. Missing energies have multiplicity zero. Each pulse is an energy conserving unitary on the device and a fresh bath, with unrelated labels isolated. Its inverse with another such bath implements the equilibrium reverse by moving the unitary past the joint Gibbs state in the trace.

For any **one** ready ray, the input at total energy $y$ fills $g_y$ orthogonal directions with equal weight $e^{-\beta y}/Z$. Only $m g_{y-\epsilon}$ directions display the addressed mark at that energy. The trace of the product of two projections cannot exceed either rank. Counting first for that ray and then for the whole blank gives the activation effect bounds
$$
 0\le E_i\le c I,\quad c=\frac1Z\sum_y e^{-\beta y}\min(g_y,m g_{y-\epsilon})\le\min(1,mz),
$$
$$
 \operatorname{Tr} E_i\le \frac1Z\sum_y e^{-\beta y}\min(dg_y,m g_{y-\epsilon})\le mz.
$$
The operator bound is sharp in any chosen direction. Swap disjoint pairs of basis states between that ray and its mark in each energy sector until one side runs out. Fix everything else. This gives $E_i=c|v_i\rangle\langle v_i|$. It need not realize an arbitrary matrix below the cap. See [Scharlau and Müller and the projection literature](pricedport-protocol.md) for the ingredients.

## When can the score exceed one third?

From 66C,
$$
 3dS=\sum_i\operatorname{Tr}E_i-\sum_{i<j}\operatorname{Tr}(E_iE_j).
$$
Temporarily use only $0\le E_i\le cI$. For $c>0$ a maximum exists at $E_i=cP_i$ with $P_i$ projections. Indeed the score is affine in each effect separately. Diagonalize its coefficient and take either endpoint on each direction. At such a maximum, varying each projection by arbitrary unitary conjugation gives $[P_i,M]=0$ for $M=\sum_i P_i$, since the trace derivative against every skew-Hermitian generator vanishes.

On each eigenspace of $M$ its sum is $tI$ with
$$
 t\in\{0,1,3/2,2,3\}.
$$
Here is the short proof. Complementing the projections replaces $t$ by $3-t$, so take $t\le3/2$. Below one all projections must vanish. For $1<t\le3/2$, $P_1+P_2=tI-P_3$ has spectrum in $\{t,t-1\}$. The operator $P_1-P_2$ anticommutes with $P_1+P_2-I$ and its square is $I-(P_1+P_2-I)^2$. Thus every eigenvalue in $(0,2)$ other than one requires a partner reflected about one. This forces $2-t=t-1$.

Expanding $\operatorname{Tr}M^2$ now gives
$$
 S\le\max_t \frac{(c+c^2/2)t-c^2t^2/2}{3}.
$$
The zero cap is trivial. The integer choices are attained in the relaxed problem by turning that many effects fully on. They give at most one third. Only $t=3/2$ can beat it, giving
$$
 F(c)=c/2-c^2/8,\qquad c>c_* = 2-2/\sqrt3 \simeq .845299 .
$$
This proves necessity in every dimension. In dimension two the three equiangular rays of 66C realize $F(c)$ by the physical swaps. Thus the threshold is exact for that blank and **any fixed bath**. The dimension-independent upper envelope need not be attained in odd dimension.

### One state per mark

If $m=1$, $\operatorname{Tr} E_i\le z$. In dimension at least three, dropping the nonnegative cross terms gives $S\le z/d\le z/3$. In dimension two, the extreme points under the trace cap alone are zero and $z$ times a rank-one projection. With at most two nonzero terms the score is at most $z/3$. With all three, $\operatorname{Tr}M^2\ge(\operatorname{Tr}M)^2/2$ forces the sum of pairwise squared overlaps to be at least $3/4$. Hence $S\le F(z)$, approached with a long simple ladder. On a finite simple ladder the trace bound improves to $c$ and the exact maximum over $d\ge2$ is $F(c)$. The left plot uses the horizontal variable for the respective bounds on operator and trace. For $z=1/3$, $F(z)=11/72$.

### More states per mark

Allow a choice of bath. A score above one third exists for some finite bath and a two-dimensional blank **if and only if** $mz>c_*$. Necessity follows from the cap. For sufficiency choose energies $k\epsilon$ with $g_k=m^k$ for $0\le k<n$. Then $Z=\sum_{k=0}^{n-1}(mz)^k$ and $c=1-1/Z$ tends to $\min(1,mz)$, including the boundary $mz=1$. By contrast, for $g_k=1$ the cap is independent of $m\ge1$.

At $z=1/3,m=3,n=10$ we get $c=.90$. With one state per mark and the same bath it drops to .30. Starting in the blank instead of the full Gibbs distribution costs excess free energy $k_BT\log(1+3mz/d)$ by conditioning, or $.91629\, k_BT$ versus $.40547\, k_BT$ in these two cases. This is a state function. It excludes control, bath replacement and reset overhead. The energy of a marked outcome comes from a bath.

## Independent checks and a possible test

Run **python3 -B pricedport.py**, seed 66004. The script enumerates all matched states, verifies the involution, joint Gibbs weights and energy balance, and propagates each surviving blank through the next contact. Tolerance $10^{-10}$. [Coordinate optimizations](pricedport-check.csv) over complex matrices test both relaxations at ten caps in dimensions two through four. They are searches for counterexamples. At .90 they give .34875 in dimension two and .34250 in dimension three for the operator cap. The latter gap supplies no proof of optimality. In the [sampled runs](pricedport-trials.csv) the expanded design scored .34824. Dephasing scored .24797, one state per mark .13903 and the simple bath .15307.

Use the [fixed thresholds](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/772ff4b339156af58824086c73e405829cc16d6a) on 300,000 independent trials at the larger gap. Record a point only for the second symbol after both programs. All missing or malformed readings stay in the denominator. Require total adverse bias at most .005. Above .20 reject the single-state model with $d\ge2$. Above $1/3+.0075$ reject the protected equilibrium stochastic model. Hoeffding and the union bound give combined false rejection below .02352 and probability of missing either at the target below .00608, plus calibration risks. The first decision alone would also reject on the dephased design. It cannot establish coherence.

Independently check the spectrum, hidden multiplicity, bath temperature, blank dimension and preparation, phase control, protection, reversal, readout and recovery. A visible blank does not establish the correct hidden distribution. How much bias in that distribution would suffice to imitate the score?

# 61U · A ceiling on success with hidden energy fluctuations

[Index](README.md) · [Prior work and test design](capacity-protocol.md) · [Program](capacity.py) · [Data](capacity-data.csv) · [Allocation checks](capacity-tests.csv) · [Controls](capacity-controls.csv) · [Replay](README.md#replay)

A receiver that is always successful on enough different waves has less freedom to hide its payments. Suppose it has room for at most three distinct physical states behind a successful mark. Feed it arbitrary superpositions of five incoming modes. Require the same average payment on success for every wave.

* If **every input succeeds more than 20% of the time**, the payment must be fixed.
* At exactly 20%, the smallest possible receiver can still pay one, two or three units. Another receiver of the same size always pays two. They match the mean and the success rate on every wave.

This is a constraint on how the device uses its available states. The three-state cap has to come from somewhere. We cannot read it off the number of lights on the panel.

![The maximum efficiency allowing hidden payments lies just above what one fewer physical state could support. Equal means and rates conceal different payment histograms.](capacity.png)

## Result

Take $N$ orthogonal input modes, an independent finite mixed ready state and a common closed isometry as in [61Q](mixed-ready.md). The entire accepted output has dimension at most $k\ge2$, including residual energy, memory, escape channels and every interacting environment compatible with the accepted event. Any untouched purifier is excluded. The meter energy is a sharp observable on that output, initially zero, and its readout commutes with acceptance. Let $G$ be the acceptance effect, with $G\succeq pI$ for $p>0$.

If all normalized inputs have the **same conditional mean** and there are distinct possible payments, then
$$
\boxed{N^2 p\le(k-1)^2+1.}
$$

The coefficient is sharp for every $k$ when $N$ can be chosen suitably. For a particular $N$ it is only a necessary bound. The [unrestricted ceiling](mixed-ready.md#uniform-response) is $N^2p\le k^2$, also attained for suitable $N$. Hence the interval above the first ceiling can be physically populated. Both bounds are dimensionless. Both require a guaranteed success floor, not the average over a convenient test list.

More generally let $D$ be the range of conditional means, and $g>0$ the difference between the highest and lowest meter energies in the accepted sector. Then $W=D/g\in[0,1]$ and
$$
\boxed{N^2p\le(k-1)^2+1+2(k-1)W.}
$$
If the left side clears the constant part, this bounds $g$ above by $2(k-1)D/[N^2p-(k-1)^2-1]$. For two directions [61T](range.md) has a stronger sharp finite-error result. Here only the common-mean constant is claimed sharp. Bounds for smaller actual sectors also imply the displayed bounds for larger supplied caps.

## Proof in two strips of a probability distribution

The key is to charge every outcome for using the **same** initial mixture. Diagonalize it and list its nonzero weights $q_i$ in decreasing order, $i=1,\ldots,r$. Work in an energy basis of the accepted space. For each output direction $a$, form the matrix $X_a$ of amplitudes from incident coordinate $j$ with ready label $i$, multiplied by $\sqrt{q_i}$. Then $\sum_a X_a^\dagger X_a=G$. Each unweighted physical output row of the isometry has squared norm at most one.

Set $Y_a=X_a G^{-1/2}$. We have
$$
\sum_a Y_a^\dagger Y_a=I_N,\qquad
\sum_i \frac{(Y_aY_a^\dagger)_{ii}}{q_i}\le1/p
$$
because $G^{-1/2}$ has norm at most $1/\sqrt p$. For a normalized input in the new coordinates the squared lengths $\|Y_a v\|^2$ are the conditional probabilities. Every direction occurs because the coordinate change is invertible. Summing the unweighted diagonal masses $(Y_aY_a^\dagger)_{ii}$ over directions and labels gives exactly $N$.

Normalize the energy interval to $[0,1]$. If the observed conditional means range from $s$ to $s+W$, the probability of one chosen highest direction is at most $s+W$, and of one lowest direction at most $1-s$. Every other direction has probability at most one. Each such probability cap $c$ bounds the squared operator norm of $Y_a$ and hence every diagonal mass in that row.

### Fill the largest weights first

Write $f(c)$ for the largest sum of numbers $z_i$ with $0\le z_i\le c$ and $\sum_i z_i/q_i\le1/p$. Averaging two feasible allocations makes a feasible allocation at the average cap. Thus $f$ is concave, so
$$
N\le(k-2)f(1)+f(s+W)+f(1-s)\le(k-2)f(1)+2f(c),\qquad c=(1+W)/2.
$$

View $q_i$ as a constant height $q(t)$ on each successive unit interval of $[0,r)$, with total area one. Fill the cheapest entries first. Moving any available mass from a smaller weight to a larger one never raises cost. Thus $h=f(1)$ is the length filled at unit height, and $l=f(c)/c$ the length at height $c$. We have $l\ge h$ and
$$
\int_0^h\frac{dt}{q(t)}\le\frac1p,\qquad
\int_h^l\frac{dt}{q(t)}\le\frac{1-c}{pc}.
$$
The second inequality uses exhaustion of the first budget when $h<r$. If $h=r$ the second interval is empty.

### Compare lengths and areas

Cauchy–Schwarz on each interval gives $h^2\le\int_0^h q\,/p$ and $(l-h)^2\le[(1-c)/(pc)]\int_h^l q$. Put $\gamma=(1-W)/(1+W)$. For $W<1$ this means
$$
p\left[h^2+(l-h)^2/\gamma\right]\le1 .
$$
Finally $N\le(k-1+W)h+(1+W)(l-h)$. A last Cauchy–Schwarz gives
$$
N^2 p\le(k-1+W)^2+(1+W)^2\gamma=(k-1)^2+1+2(k-1)W .
$$
At $W=1$ the lengths coincide and the original dimension bound follows directly. The [screen](capacity-protocol.md) identifies the prior compression and allocation arguments. This proof uses only the row budgets and the restrictions on two extreme directions.

## Equality at a constant mean

For any positive integer $b$ choose
$$
h=(k-1)b,\quad l=kb,\quad N=(k-2)h+l,\quad p=1/(h^2+b^2).
$$
Use $l$ ready labels with weights $ph$ on the first $h$ and $pb$ on the remaining $b$. Partition the incident modes into $k-2$ blocks of $h$ and one block of $l$.

* The $k-2$ middle directions each take a separate $h$-block to the first $h$ labels by an identity matrix in $Y_a$.
* Both outer directions use the final $l$-block, each with amplitude $1/\sqrt2$. One uses the identity on this block and the other a cyclic permutation by one. All other entries vanish.

These matrices obey $\sum Y_a^\dagger Y_a=I$. To get the physical rows, multiply by $\sqrt p$, divide each ready row by $\sqrt{q_i}$, and flatten. They have disjoint support. Each middle row has squared norm $ph/(ph)=1$. Each outer row has squared norm $(p/2)[h/(ph)+b/(pb)]=1$. They are orthonormal. Therefore the [61S rotation](smallest.md#the-conserving-interaction) realizes them with equal coupling strengths. All incident modes have energy $4\Delta$. The meter energies in units of $\Delta$ are 2 in the middle and 1 and 3 on the outside, with orthogonal residual states at the complementary energies. Use distinct residual labels for equal energies. Count them all in the $k$ directions. Acceptance is exactly $pI$ at the first maximum. For every incident state the two extremes have equal probability, so the conditional mean is 2. At least one input has a nonzero variance.

Changing the assignments to meter energy 2, residual 2 for every accepted direction gives the same rates and first moments, with zero variance. The common energy sectors, time-dependent populations and incident overlaps are preserved. Since $N^2p=(k-1)^2+1>(k-1)^2$, **one fewer direction is impossible**. Thus minimizing the dimension can still leave the payment ambiguous at every $k\ge2$. Conversely, take $b=k$ so $N$ is divisible by $k$. The [61Q uniform construction](mixed-ready.md#uniform-response) with a fixed payment reaches $k^2/N^2$, strictly above the variable-payment ceiling at this same input dimension.

## Worked experiment and attempts to break it

For $k=3,b=1$ the dimensions are $h=2,l=3,N=5$. Ready weights are $0.4,0.4,0.2$. Use a uniform random choice of the five incident labels. On each launch the probabilities of gains $1,2,3$ are $0.06,0.08,0.06$ in the variable device and $0,0.20,0$ in the fixed one. Both have a failure probability of 0.80. These are averages over the random choice. The last three incident labels alone carry all the variable payments.

Test the [two specified contacts](capacity-protocol.md) at the first maximum with 5,000 independent launches. Count acceptance with gain outside $(1.5,2.5)\Delta$ over all launches. Above 0.06 favor variable, below favor fixed, leave equality undecided. Independently bound misclassification, missing events, source preparation, mistiming and label imbalance by absolute bias 0.01 in that rate, assigning ambiguous trials adversely. The probability of a wrong classification is at most $\exp[-2(5000)(0.05)^2]<1.4\times10^{-11}$ for either stated model. This does not certify the dimension cap or the input-wide minimum. The hypothetical interaction requires coherent joint control and a calibrated sharp energy measurement.

[Checks](capacity-tests.csv) use a separate linear program for each relevant cap on 400 random noninteger allocation problems, seed 618620, target $10^{-8}$. [The program](capacity.py) verifies projections, rotated bases, explicit amplitude and residual norms, and small Hamiltonian exponentials. [Constructions](capacity-data.csv) span $k=2$ through 6 and three scale factors. [Failures](capacity-controls.csv) include altered weights, a shifted outer energy and an unused direction. Replacing the ready weights by $(0.6,0.3,0.1)$ reduces the success floor to 0.125 and changes the mean across inputs. Moving just the top energy to 3.5 while compensating the residual preserves the 20% floor but changes the range of means to 0.25. Allowing unconstrained extra accepting directions weakens the bound. Purely unoccupied directions cannot improve the actual performance.

**Assessment.** Geometry helps separate two possible explanations. Minimizing how many directions hold the mark is insufficient. Requiring high enough efficiency relative to that number can force one amount. The ceiling assumes ordinary quantum measurement, exact knowledge of a physical upper dimension and a definition of the payment. It neither derives that dimension from a boundary nor fixes the energy unit. The next test should probe whether a physically restricted connection between the source and receiver can supply the missing dimension bound.

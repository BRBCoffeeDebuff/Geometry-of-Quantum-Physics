# 76T · Three returned averages can bound the hidden error

[Index](README.md) · [Prior work and test design](energyranks-protocol.md) · [Program](energyranks.py) · [Data](energyranks-data.csv) · [Inversions](energyranks-inverted.csv) · [Hidden levels](energyranks-hidden.csv) · [Checks](energyranks-controls.csv) · [Trials](energyranks-trials.csv) · [Replay](README.md#replay)

**With three equally spaced levels, prepare each level in turn and read the average energy that comes back.** Call the three returned averages $u_0,u_1,u_2$, measured in steps above the ground. Suppose the memory starts with populations that decrease or stay equal as energy increases. Under the closed exchange model below, the hidden memory's mean squared level error satisfies
$$
 M\le [u_1-u_0+3(u_2-u_0)]/3 .
$$
For example, .50, .53, .54 imply $M\le .05$ and at most 5% wrong levels before allowing measurement uncertainty. A two-step mistake counts four times. Three identical averages force perfect energy transfer. They can still miss a surviving phase.

![An upper line covers all the permitted three-level permutations. In a system with hidden degeneracy two devices can return identical populations with different memory errors.](energyranks.png)

One way to see why the order matters is to put more probability on the lowest initial memory level. Rearranging the joint states then has less freedom to conceal a mistake. With the order reversed the very same score can be negative even while the true error is positive. The [inverted controls](energyranks-inverted.csv) have six such failures.

## A population bound without a temperature model

Take two systems with the same simple spectrum $h_0<\cdots<h_{L-1}$, $L\ge2$. Use [76R](wheretheenergywent.md) with a fixed energy conserving unitary, uniform sharp input $x$, initial independent memory $c$, returned signal $y$ and stored energy $z$. Initial energy probabilities $s$ can be arbitrary. Coherences between distinct memory energies drop out of energy measurements on sharp inputs by conservation. Put $\bar h=L^{-1}\sum h_i$ and $u_i=E[y\mid x=h_i]$. Let $q_i$ denote the full returned distribution at that input, $q$ their average. The exact moment identity of [76S](readtheotherport.md) gives
$$
 M=E[(z-x)^2]=\frac2L\sum_i(h_i-\bar h)u_i
 +E[(z-\bar h)^2]-E[(x-\bar h)^2].
$$
Let $r_j$ count the position of $s_j$ in decreasing order starting at zero, resolving ties by any fixed ordering. Put $f(z)=(z-\bar h)^2$ and $R=\max f-\min f$ on the spectrum. Then
$$
 |E f(z)-E f(x)|\le R\,r\cdot(q-s).
$$

**Proof by sorting.** Start with ideal exchange as a reference, so that each joint cell $(y_j,z_k)$ has weight $s_j/L$. Compare any actual unitary after undoing that exchange. Its squared entries form a doubly stochastic matrix. Either cost $Rr_j\pm f(h_k)$ increases weakly from one rank block to the next. Within a block all the initial weights coincide. The rearrangement inequality therefore minimizes both costs at the reference assignment. A doubly stochastic mixture of permutations cannot decrease either cost. Rearranging gives the bound. This is a direct application of [passivity deformation](energyranks-protocol.md).

The old distribution can be removed. The extreme inputs give $u_0\le E c\le u_{L-1}$ by the range of $z$. In the lowest row $c-y=z-h_0\ge0$. Hence if $K$ is the maximum ratio of rank difference to energy difference in absolute value over distinct levels,
$$
 r\cdot(q-s)\le r\cdot(q-q_0)+K(u_{L-1}-u_0).
$$
Even without the order, use $(L-1)[\mathrm{TV}(q,q_0)+(u_{L-1}-u_0)/g]$ on the right, where $g$ is the least adjacent gap. This follows from the rank range and $K\le(L-1)/g$. Total variation is half the sum of absolute differences. **Identical returned histograms force $M=0$** even if the old distribution is inverted, singular or unknown. This uses the common simple spectrum. It says nothing about the off-diagonal entries of the returned state.

## Three means and sharpness

For $h=(0,1,2)$ and $s_0\ge s_1\ge s_2$, choose $r_j=j$. Here $R=1$. The rank term equals $E y-E c\le E y-u_0$. Substitution gives the displayed three-mean rule. A thermal bath is unnecessary. Knowing the order is enough.

Consider any linear upper bound vanishing on all constant triples, written $b(u_1-u_0)+d(u_2-u_0)$. Two allowed preparations force $b\ge1/3$ and $d\ge1$.

1. For a cold memory start from exchange and interchange the output assignments for incoming pairs $(1,0),(0,1)$. The averages are $(0,1,0)$ with $M=1/3$.
2. For a uniform memory start from exchange and interchange assignments for $(1,1),(2,0)$. The averages are $(1,2/3,4/3)$ with $M=2/9$, so $d-b\ge2/3$.

Both interchanges preserve energy, and our coefficients meet both constraints. The [permutation enumeration](energyranks-data.csv) and an independent numerical minimization of the squared coefficients check this result. There are $1!2!3!2!1!=24$ permutations. The passive probability simplex has the three uniform initial segments as vertices. Linearity at each fixed gate and the doubly stochastic matrices within each energy shell explain why these tests cover the population inequality. A different probe or nonlinear test need not obey the coefficient constraint.

## Why resolving levels matters

Take five states with energies $(0,0,1,1,2)$ indexed from zero. The memory equally mixes indices 0 and 2. Start with ordinary exchange. Now interchange the two pairs of **output index** cells
$$
 (0,2)\leftrightarrow(3,0),\qquad (2,2)\leftrightarrow(1,4).
$$
Each pair has the same total energy. Both destination cells were empty. For incident index 2, both occupied memory preparations now give the wrong final memory energy. The returned energies 0 and 1 simply switch places, still with equal probabilities. Every other occupied input is untouched. Thus the same returned histogram for every incident state in this basis permits $M=0$ or $1/5$ under uniform sampling. This example has unequal occupations **within** degenerate spaces. It does not contradict a theorem for a memory flat in each such space, or the stronger quantum channel premise of 76R. [Raw records](energyranks-hidden.csv).

## A decision with ordinary energy readings

Use 20,000 independent preparations per level in randomized order. For the three-mean test, independently qualify the ordering of the populations, level spacing, closed operation, initialization and readout. Assign any missed readings adversely, zero in the lowest group and two in the others. Include resulting shifts in a total score bias allowance .01 for power. Require a separate .001 budget for failed calibration. Unbounded hidden work or unverified occupation order defeats the inference.

Reject $M\ge.15$ for measured score below .095328 (rounded down). Indeed, the three means have ranges of width two and weights $k=(-4,1,3)/3$. The one-sided Hoeffding radius is $\sqrt{2\|k\|^2\log(1000)/20000}=.044672$. The remaining .01 covers bias. At ideal exchange the miss bound is $1.14\times10^{-11}$ including adverse bias, conditional on calibration. See the [synthetic trials](energyranks-trials.csv).

Run **python3 LocalExchange/energyranks.py**, [environment](README.md#replay), seed 76020. It also checks 300 independent complex gates and coherent preparations against dephased probabilities with tolerance $10^{-9}$. These simulations test the algebra. A classical reversible model gives the same energy result. We have removed coherent probes for this restricted question and retained the independent memory, known spectrum and conservation. Can the optimal weights be read off directly for any number of levels?

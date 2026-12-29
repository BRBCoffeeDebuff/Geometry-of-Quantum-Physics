# 35U · What reverse experiments and removing a unit determine

[Read first](reverse.md) · [Prior work and comparison](reverse-protocol.md) · [Specific test and checks](reverse-check.md)

## Physical inputs and their price

Fix $d$ paths of the same frequency. Use resolved energies in the single-step units of [35S](order.md). Assume that all occupations $x=(x_1,\ldots,x_d)$ of total $n$ can be prepared as sharp inputs and that a lossless device gives one of the same list of final records. Denote the column-stochastic table by $T_n(y\mid x)$. Fix a wave mixer $U$ with unitary amplitude matrix and calibrate its one-step intensity table $p_{ji}=|U_{ji}|^2$. Use a reverse mixer with transposed one-step probabilities. Mixtures of preparations are classical randomizations.

Three conditions concern **separate experiments**.

* A single occupied input of $n$ steps splits according to the multinomial law with the corresponding column of $p$. In two modes this is 35S. More generally the same law follows if a tree of binary splits with conditional binomial laws given all earlier energies has the same statistics as a direct one-input device with those powers. The conditional premise and the equivalence to that tree are additional.
* **Removal consistency** is [Karczewski et al. Eq. 6](reverse-protocol.md#literature-and-boundary). Erase one uniformly chosen step from the output record. The resulting law agrees with first selecting input $x-e_i$ with probability $x_i/n$ and actually repeating with that smaller input. If $D_n(x-e_i\mid x)=x_i/n$, this is $D_nT_n=T_{n-1}D_n$. It connects different preparations. A software deletion alone cannot establish it.
* **Restricted reciprocity.** For a final occupation concentrated at one output $j$, require $T_n(n e_j\mid x)=T_n^{\rm rev}(x\mid n e_j)$. Require it also at the lower levels. Full transpose reciprocity is stronger. In particular, a merely invertible transformation of the underlying waves does not imply this probability statement. Nor is the stochastic table of recorded outcomes required to have a stochastic inverse. A reversed experiment starts with freshly prepared occupations.

The standard comparator is passive quantum optics with all excitations identical, no internal labels, a pure number input and projective number detection. It obeys reciprocity because the reverse acts by the adjoint unitary. The deletion operation on an $n$-particle density operator is $\rho\mapsto\sum_i a_i\rho a_i^\dagger/n$. It commutes with the mixer by single-particle unitarity and gives the classical deletion probabilities on number inputs and output diagonals. A single creation operator raised to the $n$th power gives the multinomial law. Hence these assumptions are consistent. They do not introduce a probability rule for general instruments.

## What follows for all numbers of inputs

For any $r\le n$ retain $r$ uniformly chosen output steps. Given $Y_j$ in arm $j$, their probability of all being there is $\binom{Y_j}r/\binom nr$. Repeat removal consistency to move this sampling to the input. The probability of keeping occupation $z\le x$, $|z|=r$, is $\prod_i\binom{x_i}{z_i}/\binom nr$. Now use reciprocity only for the event of all survivors at $j$, then the reverse one-input law. This proves

$$
 F_{jr}=\mathbb E\binom{Y_j}r
 =\sum_{\substack{z\le x\\ |z|=r}}
 \left(\prod_i\binom{x_i}{z_i}\right)
 \frac{r!}{\prod_i z_i!}\prod_i p_{ji}^{z_i}.
$$

Set $F_{j0}=1$, including vacuum. The formula uses just probabilities. Expand $\mathbb E s^{Y_j}=\sum_r F_{jr}(s-1)^r$ to obtain
$$
 \Pr(Y_j=k)=\sum_{r=k}^n(-1)^{r-k}\binom rk F_{jr}.
$$
These are the familiar optical factorial moments and inversion [already computed in quantum theory](reverse-protocol.md#literature-and-boundary). Here the premise supplying the factorial enhancement is reciprocity of a specified measurement, with the same unit of probability for each occupation list. With **two ports**, $Y_2=n-Y_1$, so one such marginal gives the complete joint distribution for every $n$. In fact reciprocity on just the one chosen output for all lower totals suffices for this conclusion. At zero transmission or perfect transmission all formulas give deterministic routing.

### Two units

Start with one in each input. For a lossless two-mode mixer of transmission $p$, reverse splitting from either port gives one per input with probability $2p(1-p)$. Thus
$$
 \Pr(2,0)=\Pr(0,2)=2p(1-p),\qquad \Pr(1,1)=(2p-1)^2.
$$
At balance both exit together. This known result also follows without deletion or explicit reciprocity if the single-input columns are given and each row must sum to one, as in [PRA 100, Eq. 14](https://arxiv.org/pdf/1808.01820#page=3). Uniform preservation means a uniform draw among the $n+1$ **occupations** remains uniform after the mixer.

Why do independent labeled tokens fail? They have probability $p(1-p)$ of both reaching a specified output. The reversed probability of one per side from that output is $2p(1-p)$. A uniform mixture of labeled histories weights the split occupation twice as heavily as either extreme. In a real experiment, orthogonal hidden labels such as unmatched polarizations can give this distinguishable result. For a product of internal photon states with squared overlap $v$, the split probability is $p^2+(1-p)^2-2p(1-p)v$ by adding the two exchanged amplitudes before tracing the labels. At balance $v=0$ gives one half. These are different preparations. The [25E warning](../Matter/exchange.md) about hidden and entangled degrees of freedom applies even if the components look identical.

### Three units without reciprocity

Uniform preservation stops being sufficient. Order binary occupations by their first count from 0 through 3. For the symmetric 70/30 mixer let $B$ be the ordinary three-boson table. The [second table](reverse-binary.csv)
$$
 B+\frac{1}{6000}(1,-3,3,-1)^{\mathsf T}(0,1,-1,0)
$$
is nonnegative, has the same one-input columns, preserves uniform occupations and passes deletion to the ordinary two-step table. Both perturbing vectors have zero sum and the first dies under deletion. It also respects simultaneous interchange of the two arms. It fails reciprocity of the extreme rows. For example the modified transition from one on the left to zero there is $.441166\ldots$ while its reverse remains $.441$. This is a comparison through level three only.

## How many joint constraints are missing?

Fix every lower table and now grant **full** transpose reciprocity, removal in both directions and the one-input laws in both directions. A change $H$ to the level $n$ table must have columns and rows in
$$
 W=\{v:D_nv=0,\ v_{ne_i}=0\text{ for all }i\}.
$$
The converse holds as linear constraints. In particular every such vector sums to zero because deletion preserves total probability. Thus $r=\dim W$ gives $r^2$ linear degrees of freedom, or $r(r+1)/2$ for a table required to be symmetric. Nonnegativity and other symmetries can reduce this. The comparison is at a fixed top level, with no assumption about extension to larger totals.

Encode $v$ as the coefficients of a homogeneous polynomial $P(z)=\sum_{|x|=n}v_x z^x$. Removal is $\sum_i\partial_{z_i}P/n$. Vanishing means independence of a common shift, so $P$ is a degree $n$ form in $d-1$ differences. For $d=2$ it is a multiple of $(z_1-z_2)^n$ and the vanishing extreme coefficients force zero. For $d\ge3$ and $n\ge2$ the $d$ extreme values $P(e_i)$ are independent constraints. For each $i$ choose distinct other indices $j,k$ and use $(z_i-z_j)(z_i-z_k)^{n-1}$ to isolate the value at $e_i$. Consequently
$$
 r=\binom{n+d-2}{d-2}-d \qquad(d\ge3,\ n\ge2).
$$
The cases $n=0,1$ are fixed. This proves uniqueness for two steps and three ports, and permits a change for three steps and three ports or two steps and four ports.

## Two explicit failures even with full reciprocity

Let $U=I+(i-1)J/d$ with $J$ the all-ones matrix in this section. This unitary multiplies the uniform mode by $i$ and leaves its orthogonal complement fixed. Its reverse is its complex conjugate. The ordinary number table $B$ is symmetric and invariant under common permutations of ports. In each example take the reverse table equal to the proposed forward table. Lower levels retain the ordinary probabilities.

* **Three ports and three steps.** Let $v$ have values $+1$ on $210,021,102$, $-1$ on $120,201,012$, zero elsewhere. It corresponds up to sign to the Vandermonde product of the three pair differences and spans $W$. Set $H=2vv^{\mathsf T}/81$. This is $4/27$ times the orthogonal projector onto $W$. Every negative change has magnitude $2/81$ and the smallest affected probability before subtraction is $4/81$ by [exact table](reverse-joint3.csv). Thus the prescribed half-limit rule is feasible. The outer product is unchanged by a simultaneous permutation since $v$ only changes sign. Every individual detector histogram and every comparison after deleting one step agrees. At input $210$, the probability of $210$ rises from $5/81$ to $7/81$. This failure persists even with no hidden labels in the table.
* **Four ports and two steps.** On the six different-port occupations, write a signed change as an edge weight on the complete graph of four vertices. Removal sums the incident weights at each vertex up to a factor of two. Hence $W$ consists of equal weights on opposite edges with the three opposite-pair values summing to zero. Its orthogonal projector has entries $1/3$ on the same or opposite edge, $-1/6$ on adjacent edges, and zero elsewhere. Add $3/16$ times that projector. For each different-port input, the ordinary probabilities of its own, opposite and each adjacent edge are $5/16,1/16,1/16$. Changes are $1/16,1/16,-1/32$ respectively. All probabilities remain nonnegative. [Exact table](reverse-joint4.csv).

These are legitimate stochastic alternatives for the stated finite comparisons. We have not constructed a reversible microscopic dynamics or an extension to all numbers and all networks for them. Assuming a full quantum amplitude for the many-particle system already excludes the alternatives. What is missing is a physical reason for the extra joint constraint.

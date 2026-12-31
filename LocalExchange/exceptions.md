# 61F · How often would a local explanation have to break optical order?

[Index](README.md) · [Prior work and test design](exceptions-protocol.md) · [Program](exceptions.py) · [Data](exceptions-data.csv) · [Exact cards](exceptions-cards.csv) · [Checks](exceptions-tests.csv) · [Replay](README.md#replay)

In the [nine-setting comparison](open.md), how much of the local explanation has to behave strangely? Imagine making both observers' instruction cards in advance. An exceptional pair is one in which at least one card says to click through a polarizer but stay silent with the path open. One exact answer for the weak source is **about 638 exceptional pairs in 100,000 draws**. No local instruction model of these data can use fewer on average. One model reaches the minimum with just one type of exceptional pair.

This number describes all possible mathematical explanations of a predicted table within a stated class. No experiment has observed a hidden card. On each trial the instrument tests only one entry per card.

![Exact minimum fraction in the three example tables and the illustrative statistical bound when measured scores equal predictions](exceptions.png)

## A lower bound and an exact construction

Use the settings $1,2,O$ of 61E, with $O$ the open path. Let $A_i,B_j$ be marginal click probabilities, $J_{ij}$ the coincidence probabilities and

$$
S=J_{11}+J_{12}+J_{21}-J_{22}-J_{1O}-J_{O1}.
$$

For a deterministic card put $h(a)=1$ when $\max(a_1,a_2)>a_O$, otherwise zero. In the stated local model the cards and any random seeds can be drawn independently of the later choices. Minimize the probability $e$ of at least one exceptional card over all such models reproducing every measured cell. An ordinary Bell-nonlocal table has no feasible model for this minimization.

For one pair the score is at most $h(a)+h(b)$. To prove it, raise each exceptional open bit from zero to one. The new score is nonpositive by [61E](open.md). The change in the two subtracted terms is at most one per raised bit. Consequently

$$
S\le \mathbb E[h(a)+h(b)]\le2e.
$$

For each of our three sources **both inequalities are equalities in an explicit model**.

| Mean pairs per mode | Optical score | Minimum exceptional pairs | Minimum expected number of exceptional sides per pump |
|---|---:|---:|---:|
| 0.08 | 0.01275346 | 0.63767% | 0.01275346 |
| 0.02 | 0.00387482 | 0.19374% | 0.00387482 |
| 0.37 | 0.02194984 | 1.09749% | 0.02194984 |

The key pair is **110 at A, 100 at B**. It scores two. Give it weight $S/2$ and subtract that contribution from every marginal and joint probability, including the total mass. The remainder has optical score zero. The following construction verifies that it can be made exclusively from ordered pairs.

## How to tell whether any remainder is ordered

This criterion also works before subtracting anything. Assume nonnegative, compatible cells of total mass $n$ with no dependence of a local marginal on the distant setting. For the remainder, use the same symbols for its unnormalized rates. Think of four groups according to the two hypothetical open bits. Their masses must be

$$
k=J_{OO},\quad l=A_O-k,\quad r=B_O-k,\quad z=n-k-l-r
$$

in order 11, 10, 01, 00. Each must be nonnegative. This is an algebraic construction of a hidden model. No observed trial is selected on the basis of an unavailable outcome.

1. **Neither open.** Assign mass $z$ to 000,000.
2. **One open.** In group 10 the A filtered marginals must be $A_i-J_{iO}$ in $[0,l]$. For group 01 use $B_j-J_{Oj}$ in $[0,r]$. These tests suffice within each group. For two click masses $x,y$ in a group of size $t$, set the double success mass to $\min(x,y)$, the two single success masses to the differences and the all-silent mass to $t-\max(x,y)$. The closed side has filtered bits zero.
3. **Both open.** For each pair of filtered choices the four cell masses in order 11, 10, 01, 00 have to be
$$
J_{ij},\quad J_{iO}-J_{ij},\quad J_{Oj}-J_{ij},\quad
k-J_{iO}-J_{Oj}+J_{ij}.
$$
They must all be nonnegative. These values follow since a filtered click requires the corresponding open bit. Marginals are consistent by construction. If $k=0$ all four must vanish. Otherwise form the four correlations in mass units
$$
C_{ij}=k-2J_{iO}-2J_{Oj}+4J_{ij}.
$$
By [Fine's theorem](exceptions-protocol.md), a joint distribution of the four filtered bits exists exactly when
$$
\left|\sum_{i,j=1,2} C_{ij}-2C_{ab}\right|\le2k
\quad \text{for each } a,b\in\{1,2\}.
$$
Here the sum ranges over the four filtered pairs. This is the ordinary theorem applied after division by $k$. Combining the four groups then yields the entire desired table. All singles and all coincidences have the required values and hence so do all four cells at every choice.

## Shortcut on the zero-score face

For $S=0$ the expression $C_{11}+C_{12}+C_{21}-C_{22}$ equals $2k$. Provided the reconstructed cells are nonnegative, explicit cards suffice. Ask for equal filtered bits at 11, 12 and 21, and unequal bits at 22. The total mass of failed requests over the four choices is $k-2S=k$. A deterministic assignment must fail an odd number of requests because the four parities sum to zero modulo two.

For each of the eight possible failed cells (two outcomes per choice) construct the unique card pair failing only there. The two bits in that cell are given. Two adjoining required parities fix the other bits, which then satisfy the remaining parity. Give that pair the mass in the failed cell. This reproduces the entire both-open table. To see why, the failed cells already agree and their sum has fixed the total. The difference between the constructed and requested tables is supported only on the two successful outcomes of each choice. Its local signed marginal differences must agree across each equality link and change sign across the single inequality link. Going around the four links therefore forces them all to vanish. With zero total and both marginals zero the remaining differences are zero too.

In the three benchmarks the [exact construction](exceptions-cards.csv) after subtraction passes all nonnegativity checks. Each mixture uses 15 pairs including the exceptional pair. The [program](exceptions.py) verifies all 36 input cells at each brightness as exact fractions, then independently minimizes both costs over the 64 pairs using numerical linear programming. Agreement is within $10^{-8}$. This proves sharpness for these tables, without assuming a special local model for the source.

## Where the shortcut fails

Give equal weights to the following four pairs.

| A | B |
|---|---|
| 110 | 101 |
| 001 | 001 |
| 011 | 101 |
| 101 | 111 |

The reconstructed cells are nonnegative and $S=1/4$. Yet $S/2=1/8$ is too low. Bob always clicks when open, which forces $h(b)=0$ in **every** exact fit. Therefore $S\le e$ and the displayed model achieves $e=1/4$. Also, interchanging Alice's labels in the original weak table makes our primary score negative but retains the violation on another face. One comparison does not test all inequalities.

[Independent checks](exceptions-tests.csv) compare the complete block criterion with direct feasibility on the 25 ordered card pairs. They agree for all 64 deterministic cases, 200 mixtures restricted to ordered pairs and 500 unrestricted mixtures, seed 614618, including empty blocks and the relabeled failure. The numerical checks support the algebra. The four-group proof and Fine's theorem supply the general result.

## What the apparatus can say

Reuse the [registered 61E test](open-protocol.md) with every scheduled pump, including the same penalties and calibration requirements. Under the null that the conditional exceptional probability never exceeds $e_0$, the conditional mean of the signed observation $X$ is at most $b+2e_0/9$, with the previous bias budget $b=10^{-5}$. With $\lambda=0.008$, replace the product denominator by $1+\lambda(b+2e_0/9)$. The same proof bounds the false rejection probability by 0.005 plus the calibration failure probability.

Equivalently write $L=\sum_j\log(1+\lambda X_j)$. Invert the nested terminal test to obtain a lower bound

$$
\left[\frac92\left(\frac{\exp((L-\log 200)/N)-1}{\lambda}-b\right)\right]_+ .
$$

For a fixed source model this bounds the smallest admissible exceptional fraction. With arbitrary drift it constrains a uniform upper allowance over the conditional distributions. The right panel uses **expected log scores**, with the fixed parameter above, to illustrate precision at different sample sizes. At 20 million pulses it gives 0.576% in the weak example. These are neither observations nor a guarantee of a limit from any particular run. The actual rule is a single terminal test, not a series of independent discoveries.

**Interpretation.** The score and the block argument measure how far a local explanation must depart from a specific ordering premise. The [older literature](exceptions-protocol.md) already established the role of enhancement. This exercise sharpens a particular comparison. It has no implication that any detector really fires less often on receiving more power. A very small time displacement can invalidate a pointwise power comparison even when integrated energy increases.

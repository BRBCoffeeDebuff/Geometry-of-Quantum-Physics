# 68T · Six weak returns protect the interference signal

[Index](README.md) · [Prior work and test design](smallreturns-protocol.md) · [Program](smallreturns.py) · [Data](smallreturns-data.csv) · [Controls](smallreturns-controls.csv) · [Grid](smallreturns-grid.csv) · [Budgets](smallreturns-budget.csv) · [Trials](smallreturns-trials.csv) · [Replay](README.md#replay)

**The difference port can stay bright even when the angles vary inside the filters.** Instead of assuming four perfect settings, measure six small returns. If each is at most one part in 10,000 of launched power, the [two-loop experiment](twoloops.md) must send between **2.938 and 5.010 parts per thousand** to the difference port, rounding outwards. This uses uniform illumination and filters that transmit the projected wave without a further turn.

To measure one return, illuminate all the directions of filter i equally and incoherently. At filter j keep both outputs coherent. Reverse the sign of one and put them back together. Measure how much enters the original i space. Perfect half-transmission in every direction makes this return dark. A half average alone can give a completely bright return.

![The power interval widens with amplitude error. Direct counting of a weak return can use fewer launches than estimating it from ordinary transmission records](smallreturns.png)

## What the apparatus has to do

Four rank-r orthogonal projections act in $2r$ dimensions, with no assumption on the distribution of principal angles. Compare six unordered pairs. For each, illuminate the positive space of i uniformly. In separate trials measure the chance $c_{ij}$ to pass j and the chance $Y_{ij}$ to pass j and then i, both relative to the launch. Write $P=P_i$ and $R_j=2P_j-I$. The reflected return power is
$$
 e_{ij}^2=\frac{\|P R_j P\|_F^2}{r}
 =1-4(c_{ij}-Y_{ij})
 =\frac{\|\{R_i,R_j\}/2\|_F^2}{2r}.
$$
For the first equality after the definition expand the square. For the last, on a two-direction principal plane the two diagonal entries of $R_j$ in the i basis are $2x-1$ and $1-2x$ for squared overlap $x$. The anticommutator divided by two is $(2x-1)I$ there. Matched ranks allow pairing the coincident and perpendicular axes at the endpoints too. Thus $e_{ij}^2$ is the mean of $(2x-1)^2$. Let $e$ be the largest of the six root mean square amplitudes. Use exactly the same filters for the comparison as for calibration.

There are two ways to obtain this number. Recording pass at j, fail at i gives a binary event of probability $(1-e_{ij}^2)/4$. No coherent reflection is needed. Direct reflection measures a weak signal instead of a small departure from a quarter. It requires an independently calibrated phase reversal, both outputs, and an inverse routing network. Either method estimates the same ideal quantity.

## Bound for the actual loop experiment

On $P=P_A$ write $B,C,D$ for the **reflections** of the other three filters and $Q=I-P$. Use $\|M\|_*=\|M\|_F/\sqrt r$ for blocks and for full matrices. Left or right multiplication by an operator of spectral norm at most one cannot increase it. In particular $\|P\|_*=1$. The diagonal blocks $X_B=PBP$ and $QBQ$ each have norm at most e in this convention. The same holds for C and D. For any distinct pair of these three reflections, $\|\{B,C\}\|_*\le2\sqrt2 e$ by calibration.

For $H_C=PBCP$, $E_C=X_B+X_C$ and the analogous D quantities, the projected loop amplitude on P is $4T_C=P+H_C+E_C$. The two balanced splitters give
$$
 32\sqrt{p_-}=\|[H_C+E_C,H_D+E_D]\|_* .
$$
Here $p_-$ is averaged over the uniform input on P. To bound the right side compare with $-2PCDP$.

1. Dropping the E terms costs at most $14e$. Each mixed commutator costs $4e$ because H is a contraction and $\|E\|_*\le2e$. The two E terms have three nonzero commutators between individual X blocks, each costing $2e$.
2. Replacing $[H_C,H_D]$ by $P[BC,BD]P$ costs at most $4e$. The missing products include $PBCQ$ or $PBDQ$. Inserting $P+Q$ between two reflections shows that each off-diagonal block of a product has norm at most $2e$.
3. Exactly
$$
 [BC,BD]=-2CD+\{C,D\}+\{B,C\}BD-\{B,D\}BC .
$$
The last three terms cost at most $6\sqrt2 e$. Finally $CD$ is unitary, so $\|PCDP\|_*^2=1-\|QCDP\|_*^2$ is between $\max(0,1-4e^2)$ and one.

The triangle and reverse triangle inequalities, with $K=18+6\sqrt2$, give
$$
 \boxed{\frac{[2\sqrt{\max(0,1-4e^2)}-K e]_+^2}{1024}
 \le p_-\le \min\{1,(2+K e)^2/1024\}} .
$$
Here $[x]_+=\max(x,0)$. At zero this recovers $1/256$. This conservative lower bound ceases to be positive between .074625 and .07475 in amplitude. That is a limit of the estimate. Ordinary waves and quantum mechanics give the same propagation law. No bound on dimension or reconstruction of a common basis is needed beyond the specified half ranks.

## Attempts to break it

* Make each of 16 orthogonal directions carry a different four-bit string. Each filter passes the eight directions with its own bit set. All six transmissions are half, all filters commute and $p_-=0$. All six reflected returns equal one.
* Put one defective block with four identical filters among 19,999 perfect blocks of the same size. Every calibration returns .00005. Uniform launch gives .00390605 at the port. A probe aimed only at the defect gives zero. Calibrating with one beam and testing with the other invalidates the conclusion.
* A phase of $\pi$ in one arm exchanges the output powers and gives .01171875 for perfect filters. Calibrate the actual arm delay, reference phases, coherence, loss, dark response and splitter balance. An unobserved change of the state after transmission is outside the proof.

The [program](smallreturns.py) compares the two calibration methods, the full anticommutator and separate propagation of waves down the two arms. It checks 1,260 trials of independently varied projections at three ranks with common basis changes, plus 120 general tuples in ambient dimensions 4, 6, 8 and 10. Algebra tolerance $10^{-9}$. The angle tolerance grid and the trial sampling are separate. The observed scatter is substantially narrower than the guarantee.

## A proposed test including the cost of calibration

Use independently prepared single excitations, a calibrated terminal binary detector and the following **one** rejection rule. All launches count. Suppose the absolute error in the observed event probability from the instrument and preparation is at most .000005 per reflected calibration and .0001 at the interference endpoint. These are engineering requirements, not measured accuracies.

* Run 300,000 trials per pair. Qualify only if every pair produces at most ten returns.
* With 8,000 fresh launches reject the projected transport prediction only if calibration qualified **and** at most six difference-port detections occur. A failed calibration is inconclusive.

For the binomial lower tail $F(k;n,p)$ a union bound on false rejection is
$$
 6F(10;300000,.000095)+F(6;8000,.0029388160756-.0001)<.000403 .
$$
Indeed any bad pair passes only with the first small probability. With all pairs good the second bound applies. Against a truly dark port with each actual reflected fraction at most .000001, the analogous upper tails at .000006 and .0001 bound the miss probability by .000040. These budgets assume stable independent trials and the stated systematic bounds. The [trial table](smallreturns-trials.csv) compares 50,000 simulations per case with binomial predictions, seed 68020, five standard errors. The largest budget is calibration, bringing the total to **1,808,000** launches.

For comparison, estimating the quarter-probability event by recorded passes gives a score $1-4\,\mathbf 1_{\rm event}$ of range four. Requiring its sample mean to be at most zero, allowing the same .000005 bias on this score and using a one-sided Hoeffding bound of .0006 divided by six costs $\lceil 8\log(6/.0006)/.000095^2\rceil=8,164,290,635$ trials **per pair**. This is an illustrative sufficient budget for false qualification, with low qualification probability even at the exact optimum. It is neither an optimum nor a matched-power comparison. A brighter source and continuous meters require a separate noise analysis. The large difference in costs comes from measuring a small positive power directly. The extra coherent apparatus is a real price for that advantage.

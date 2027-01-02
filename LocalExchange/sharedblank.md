# 66B · What does one shared blank buy?

[Index](README.md) · [Prior work and test design](sharedblank-protocol.md) · [Program](sharedblank.py) · [Data](sharedblank-data.csv) · [Hidden states](sharedblank-check.csv) · [Controls](sharedblank-controls.csv) · [Trials](sharedblank-trials.csv) · [Replay](README.md#replay)

Give the two detectors a single place to store a mark. It can show blank, A or B. There is no room for a double mark. Does this make the outcome depend only on how much light each path carried?

In the 70/30 example the chance of a **final A mark** is 24.74% with A first and 19.39% with A second. The loss of 5.35 percentage points exactly equals the increase in B. The probability of a blank stays at 58.99%.

![The first mark is protected during the other pulse. Separate parts of the blank can remove the order effect at a cost in efficiency.](sharedblank.png)

With several hidden ways to be blank, we can measure the extent to which both controls use the same ones. This is an inner product of two nonnegative lists. It has a simple operational meaning. The more the two pulses would both have succeeded from the same initial condition, the more it matters which pulse gets there first.

## Assumptions

The state space consists of a ready group $R$ and two disjoint records $A,B$. An A pulse is a stochastic matrix $K_A$ on $R\cup A$ that leaves B protected. B works conversely. All preserve the same strictly positive equilibrium distribution $\pi$. Start in $\mu=\pi(\cdot\mid R)$. Within a pulse, a raised mark may fall again. Read the final symbol on every launch.

Use row probabilities. The reversed pulse is the equilibrium adjoint
$$
 K_i^*(x,y)=\pi_y K_i(y,x)/\pi_x .
$$
For a sequence of equilibrium detailed-balance rate steps, this means reversing their schedule. A single constant step is self-adjoint. The reversal is [established physics](sharedblank-protocol.md). It is stochastic, and generally does not undo the writing on each launch. Maintaining a protected record during the other pulse requires an actual gate. These controls can be local to one receiver fed at two times. A shared ready state coordinating remote laboratories would require additional physics.

## An exact overlap from final marks

Define $h_i(x)=K_i(x,i)$ for $x\in R$, where $i$ in the second argument denotes the entire mark group. Write $f_i=E_\mu h_i$ and $L=E_\mu[h_A h_B]$. The output laws are

| Schedule | A | B | Blank |
|---|---:|---:|---:|
| $K_A^*$ then $K_B$ | $f_A$ | $f_B-L$ | $1-f_A-f_B+L$ |
| $K_B^*$ then $K_A$ | $f_A-L$ | $f_B$ | $1-f_A-f_B+L$ |

**Proof.** After the first reversed A pulse the probability of a ready state $x$ is
$$
 \sum_{y\in R}\mu_y K_A^*(y,x)=\mu_x[1-h_A(x)] .
$$
The missing mass $f_A$ is protected in A. Multiply what remains at each $x$ by $h_B(x)$ and sum. Interchanging the names proves the second row. Each formula includes every reverse jump internal to a pulse, including any active dark pathway consistent with the partition.

Thus $\max(0,f_A+f_B-1)\le L\le\min(f_A,f_B)$. The difference is exactly zero only if $h_Ah_B=0$ on the thermal blank. A single ready state gives $L=f_A f_B$. A dark path accessible from every ready state in each contact makes $L>0$. The probabilities unambiguously measure an overlap under the stated wiring and preparation. A pulse that starts with a hidden permutation need not be its own reverse. In the [permutation control](sharedblank-controls.csv) the prescribed reversed experiment leaves B at .10808 while simply applying both forward programs gives .08135.

### Price of order invariance

Suppose a family of positive pulse strengths changes each transition speed but leaves its nonzero support and order of contact windows fixed. For finite piecewise constant rate segments, every allowed finite path has positive probability. Thus the support of $h_i$ is independent of positive strength. This includes smooth rescaling of an enabled rate, with zero input allowed to close the link separately.

If one pair of positive strengths gives perfect order invariance for the reversed comparison, the two support sets must be disjoint. In particular
$$
 \sup_{x>0} f_A(x)+\sup_{y>0} f_B(y)\le1 .
$$
Demanding that each port alone can receive a full pulse with the same efficiency forces that efficiency to be at most one half. The same argument gives $1/m$ for pairwise disjoint supports with $m$ equal single-port efficiencies. This is an upper bound, with no claim of attainability at fixed gaps or finite rates. A calibrated 70/30 split alone cannot establish a law over all strengths. A control that changes which internal states are eligible as a function of intensity removes the support assumption and can defeat the inference. A separate latch reading the winning pulse changes the apparatus as well.

## Conventional comparison and test

Keep the one-bin rates of [66A](firstheat.md), now only on the addressed link. The protected alternative has zero rate, even for dark transitions. With one ready state the solo activation is $f_i=(1-e^{-4(.02+1.6I_i)})/4$. This elementary two-level formula and the table give the full answer. Any net retained mark has energy $\epsilon=k_BT\log 3$ by construction. The bath pays that energy. Blank preparation, protection, drives and readout require their own resource accounting. Neither exclusivity nor a quantum of wave action has been derived. The corresponding diagonal quantum process gives the same results. An ideal single photon in two path modes reaching ordinary independent equal-efficiency absorbers instead has signal-only terminal probabilities $\eta p,\eta(1-p),1-\eta$ regardless of arrival order. Those are different receivers. See 66A for dark attempts and coincidences.

Run **python3 -B sharedblank.py**, seed 66002. The program exponentiates the full rate matrices. It tests 101 input splits, [180 hidden-state schedules](sharedblank-check.csv) and the physical reversal of a mixing contact, to $10^{-10}$. In the two-blank example addressing the same substate costs .02674 in the second port, while disjoint substates cost zero. A deliberately biased blank produces unequal blank probabilities across schedules. An uncontrolled dark contact during the wrong program spoils the overlap formula even though the two blank frequencies happen to agree. Equality of that one pair of readings is therefore insufficient calibration.

Use the registered 70/30 symmetric one-ready-state comparison. Take 150,000 independent launches per order, score a final A as one and all other outcomes zero. Keep a separate tally of blank, B, failed, late and multiple outputs. Check the conditional preparation, equal gaps, gate isolation, independent pulse area, active dark rate, recovery, drift and measurement errors. Include them in combined bias .005. Reject order independence above .025 in absolute difference. The sampling bound is $2e^{-150000(.020)^2}=2e^{-60}$, plus calibration risk. The predicted .053476 change gives missed rejection below $e^{-82.6}$ under those assumptions. [Simulated A frequencies](sharedblank-trials.csv) were .24622 and .19311. This test excludes an order-independent terminal law for that device. It does not address all possible quantum or classical mechanisms.

Does the geometry of these measured overlaps change when the blank can preserve superpositions?

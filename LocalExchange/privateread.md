# 68V · How much can a fresh private record reveal?

[Index](README.md) · [Prior work and test design](privateread-protocol.md) · [Program](privateread.py) · [Data](privateread-data.csv) · [Dilations](privateread-random.csv) · [Grid](privateread-grid.csv) · [Trials](privateread-trials.csv) · [Replay](README.md#replay)

**A fresh private copy of the answer changes the interference.** Let the two routes be equally likely. A reader receives only what the device has written into a private memory on one use. How well can the reader guess the route? In separate runs compare [reading twice with copying the first label](readtwice.md), leaving the private memories untouched.

If a uniform beam stays uniform when we ignore its label, a reader who is 90% right sets a minimum of **5.279%** of launched power in the difference output, rounded to the nearest .001 percentage point. A perfect reader raises the minimum to **14.645%** to the same precision. Both limits are attainable. Even with perfect agreement of the visible labels, the second pass has written information that the bypass never wrote.

![The lowest possible power rises with the accuracy of an independent private record. Changing the phase reference can only worsen the aligned example](privateread.png)

**The word fresh matters.** A device can write a permanent record on the common first pass and leave it alone thereafter. A controlled second stage that only repeats the projection writes nothing new into private storage. It can then agree exactly with copying, giving zero while the first record is perfectly legible. That is a different implementation on the second pass. The proposed experiment tests a repeated interaction with fresh storage. It cannot establish whether a mark is ultimately reversible.

## A failed inference and a repair

The [earlier guarantee](readtwice.md) allowed one matrix per visible label. Dropping that assumption can destroy the inference even with a fresh memory. In four signal modes let the device act as follows.

| Signal in | Signal out | Visible label | Private output |
|---|---|---|---|
| 0 | 0 | 0 | blank |
| 1 | 1 | 1 | blank |
| 2 | 0 | 0 | marked |
| 3 | 1 | 1 | marked |

The output triples are orthogonal. The device can conserve total probability while moving information about the initial mode into storage. The second use always acts on modes 0 and 1 and leaves its new memory blank. The difference output is perfectly dark. Nevertheless the minimum mean squared error to an ordinary projection pair leaving memory blank is **one**. It costs at least one because half the inputs produce an orthogonal private state, and assigning modes 2 and 3 to either projection achieves that cost.

The smallest version with two populated labels uses the first three rows. On two modes, exact agreement forces both possible signal outputs to lie in fixed spaces where a fresh use returns the same wave, copies its label and leaves memory blank. Those two spaces are orthogonal by preservation of inner products and must fill the two modes. To see the fixed-space statement, resolve the first private label in any basis. Zero summed difference means every resulting output vector separately has the copying property. With only one occupied label there is already a two-mode reset example.

The missing check is simple in principle. Feed the signal uniformly, ignore the label and test whether the signal remains uniform. The four-mode reset concentrates all the light in two modes. Testing the populations in one arbitrary basis can miss concentration in superpositions. The qubit design below checks three bases.

## What the two measurements bound

Use a finite isometry V with amplitude matrices $K_{ih}$, visible label $i=0,1$ and private index h. Each use begins with the same fresh environment. Index 0 denotes the pure state of the unused register in the bypass, including any reference needed to purify it. The copied path label is the only new output in that arm. Keep the first private output common, and never measure a private output during interference. Write $\tau=\operatorname{tr}/n$ for n signal modes and define
$$
 \sum_{ih}K_{ih}^\dagger K_{ih}=I,\quad
 Q_i=\sum_h K_{ih}K_{ih}^\dagger,\quad S=Q_0+Q_1,\quad \beta=\tau(S^2).
$$
For uniform input the signal state is $S/n$, the label prior is $\pi_i=\tau(Q_i)$ and $\beta\ge1$, with equality just for uniform output. These output matrices need not be the effects acting on the input.

In the two arms compare $K_{jg}K_{ih}$ with $\delta_{ij}\delta_{g0}K_{ih}$. With squared norm $\|M\|_2^2=\tau(M^\dagger M)$, the power fraction p satisfies
$$
 4p=\sum_{ihjg}\|K_{jg}K_{ih}-\delta_{ij}\delta_{g0}K_{ih}\|_2^2
 =2-2\operatorname{Re}\sum_i\tau(Q_iK_{i0}).
$$
This is ordinary quantum propagation with the private registers traced out. A linear wave network with orthogonal paths carrying the same indices gives the same summed intensity. Neither computation selects an individual observed record.

### How close is the wave to a projection?

Let d denote the root mean squared distance of V to the nearest complementary projection pair with unused memory, minimizing over all ranks. When $S=I$ use $Q_0,Q_1$ as means of two complementary random projections as in [68U](readtwice.md). The displayed identity gives $d^2\le4p$ again.

For general S put $H=\|\sqrt S-I\|_2$. Then
$$
 d\le2\sqrt p+2H,\qquad H^2\le\beta-1 .
$$
Indeed write $Q_i=\sqrt S F_i\sqrt S$ with $F_i\ge0$ summing to identity, using the inverse on the support and any complementary split of the kernel. Let $J_i$ append label i and a blank private register. The sum of the squared norms of $(V-J_i)\sqrt S\sqrt{F_i}$ equals $4p$ by cycling the trace. Removing $\sqrt S$ costs at most $2H$ in the combined norm since $\|V-J_i\|_{\rm op}\le2$ and $\sum F_i=I$. The result without $\sqrt S$ is the average squared error over projections with means $F_i$. Finally $(\sqrt s-1)^2\le(s-1)^2$ for each eigenvalue s. The repair uses accessible statistics. It assumes stable repeated interactions, calibrated paths and no access by the private reader to the signal or the visible label.

### How legible can a private record be?

Let $a\ge1/2$ be the accuracy of any fixed binary guess based on the fresh private output alone. Use the single-pass experiment on the same uniform source. Put $b=\pi_0-\pi_1$. Then
$$
 \boxed{\displaystyle
 p\ \ge\ \frac12\left[1-\sqrt{\beta\min\left(1,
 \frac{1+\sqrt{1-(2a-1)^2+b^2}}2\right)}\right]_+ .}
$$
The outside positive part removes vacuous lower bounds. For instance a 75/25 prior alone lets a constant reader be right 75% of the time with a perfectly dark output.

To prove it, let t be the probability the fresh private register passes a projection onto the bypass state after one use. Then $t=\sum_i\tau(K_{i0}^\dagger K_{i0})$. Cauchy–Schwarz gives $1-2p\le\sqrt{\beta t}$ since $\sum_i\tau(Q_i^2)\le\beta$.

Write $q_{iy}$ for the joint probability of label i and guess y, and $h_y$ for the same reader's distribution on the blank state. Set $v_i=(\sqrt{q_{iy}})_y$ and $u=(\sqrt{h_y})_y$. Then $t\le\sum_i(v_i\cdot u)^2$. To verify this, purify the unnormalized private state for label i. The norm of its component along the blank equals its overlap in modulus with the blank tensored with a suitable unit auxiliary vector. Insert the reader's positive effects summing to identity in that overlap and apply Cauchy–Schwarz to each term. Summing the squared bounds over i proves the inequality.

The maximum over unit u is the largest eigenvalue of the two-vector Gram matrix. Its diagonal is $(\pi_0,\pi_1)$ and off-diagonal is $f=v_0\cdot v_1$. The reader's advantage satisfies
$$
 2a-1\le\sum_y|q_{0y}-q_{1y}|
 \le\|v_0-v_1\|\|v_0+v_1\|=\sqrt{1-4f^2}.
$$
Using the larger eigenvalue $(1+\sqrt{b^2+4f^2})/2$ gives the result.

**Sharp balanced example.** Keep the projected wave, and append memory states $\cos\theta|0\rangle\pm\sin\theta|1\rangle$ on the two routes, $0\le\theta\le\pi/4$. Use the plus/minus superpositions of the two memory basis states as the reader. Then $a=(1+\sin 2\theta)/2$ and $p=(1-\cos\theta)/2$. This realizes the full curve for $b=0,\beta=1$. The bypass is halfway between the two memory states. A misaligned reference raises this example's power.

## One proposed falsification test

Use two signal modes, two visible routes, an independent memory for each pass and a fixed private reader calibrated on separate data. Conceal the visible label until a guess is committed. Use 30,000 independent launches per binary mean, six means total, interleaved. Include all missing, blocked and incorrect trials in the log and bound their contribution along with phase, preparation, leakage and reader errors by .002 absolute bias per mean. A lost excitation cannot simply disappear from the denominator. Use a single conjunction.

1. The estimated first-route imbalance obeys $|2\widehat\pi_0-1|\le.04$.
2. The observed private reader is correct at least .915 of the time.
3. The three Pauli means of the signal after ignoring the label have magnitude at most .025 each. Each mean is twice a measured positive fraction minus one.
4. The difference port receives at most .03 of launches.

Reject the fresh identical interaction model only if **all four** hold. With probability at least $1-12\exp[-2(30000)(.013)^2]>.999526$ all six binary frequencies are within .013 of their expectations. Including bias gives $|b|\le.07$, $a\ge.90$, and $\beta=1+|\mathbf r|^2\le1+3(.055)^2<1.01$ for the signal Bloch vector $\mathbf r$. The floor exceeds .04998 while the observed cut implies $p\le.045$. This is a contradiction within the stated model. The primary design uses 180,000 launches.

For the ideal shared-once alternative with perfect reading, balanced prior, uniform output and zero power, even adverse .002 biases give a miss probability below .00085. For example a conservative bound on the six Pauli tail events is $6\Pr[\operatorname{Bin}(30000,.502)\ge15376]<.000845$. The two prior tails contribute less than $5\times10^{-10}$ and the reader and port tails together less than $10^{-12}$ by standard binomial tails. This power statement is specific to that alternative. Rejection could also expose feedback, drift, dependence of the copy operation on private data, or a different bypass. An inaccessible memory cannot itself be scored in the laboratory. In that case p, the priors and signal tomography merely bound what a hypothetical private reader could learn.

The [code](privateread.py) propagates all label and memory indices, measures private accuracy by optimal binary discrimination, and checks the two bounds on 750 complex dilations at several dimensions with basis changes. The reader is explicitly known in the sharp example. Grid refinement, exact mean calculations and 25,000 simulated batches per case are separate. Seed 68022, algebra tolerance $10^{-9}$ and five standard errors. No data were taken from a physical detector. [Earlier work](privateread-protocol.md) already links information and interference. The distinction here is between a new write on every use and a record already held in common.

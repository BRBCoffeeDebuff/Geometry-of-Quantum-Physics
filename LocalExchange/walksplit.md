# 89L · One exchange link at a time

[Index](README.md) · [Prior work and test design](walksplit-protocol.md) · [Program](walksplit.py) · [Data](walksplit-data.csv) · [Path gaps](walksplit-gaps.csv) · [Rows](walksplit-rows.csv) · [Audit](walksplit-audit.csv) · [Controls](walksplit-trials.csv) · [Budget](walksplit-budget.csv) · [Replay](README.md#replay)

Imagine two rows of tones. The only permitted move raises one tone one step and lowers the other by one step. Start from two randomly chosen tones. Leave that one coupling on for a randomly chosen time. Read both final tones. The total frequency stays fixed. Will the interaction try enough different pairs to reveal a bend in either energy scale?

**Yes, provided the available time grows with the number of tones.** A fixed-strength link can explore a long row one step at a time. It need never sample all the possibilities equally. In the 65-tone calculation, giving it a maximum of one time unit left a least visible error more than 500 times harder to detect in squared imbalance than giving it 528 time units. The latter duration is a conservative sufficient choice.

![As the rows grow, a short wait loses sensitivity. Linear waiting time keeps sensitivity close to the infinite time average.](walksplit.png)

There is also a simpler exact argument. A device that conserves measured energy and can connect every adjacent pair with the same frequency sum requires every step on one row to cost as much energy as every step on the other. **One missing link can break the argument.** The calculation below is for errors and incomplete mixing. It identifies a quantitative physical price for replacing the freely chosen redistributions in [89K](resplit.md).

## Dynamics, readings and limits

Use $d\ge3$ tones labeled $0,\ldots,d-1$ on each row with the same angular spacing. Write $S_+|i\rangle=|i+1\rangle$, zero at the top, $S_-=S_+^\dagger$. In the interaction picture let

$$
i\dot\psi=J A\psi,\qquad
A=S_+\otimes S_-+S_-\otimes S_+,\qquad J>0.
$$

Here $J$ denotes link angular rate in inverse seconds. It is unrelated to the quarter-turn operation in earlier notes. The coupling is local in **frequency index**. Its spatial implementation requires the systems to interact. Equal unit shift amplitudes are a model choice. Ordinary bosonic ladder operators have occupation-dependent factors.

Prepare independently uniform input labels $i,j$, choose an independent duration uniformly in $[0,T]$, then resolve $i',j'$ in the same basis. Every transition stays within $s=i+j=i'+j'$. Let $W=JT$. Use calibrated energy lists $e_i,f_j$ and define

$$
M_W=\mathbb E(e_i+f_j-e_{i'}-f_{j'})^2,\qquad
R=\min_{a,b,c}\frac1d\sum_{i=0}^{d-1}\big[(e_i-a-ci)^2+(f_i-b-ci)^2\big].
$$

Both have energy-squared units. The slope $c$ in this note is per step. An ordinary one-quantum response has $c=\hbar$ times the angular spacing. It predicts zero imbalance. Classical coupled waves on the pair array give the same transition intensities from a single input site. A classical field model still needs a prescription for the individual record.

**Finite-time theorem.** For $W\ge8(d+1)$,

$$
\tfrac13 R\le M_W\le4R .
$$

The constants are sufficient. The linear growth of time is necessary in order for a positive lower coefficient to survive at bounded nearest-neighbor strength. No uniform lower coefficient survives at $W=o(d)$. Neither assertion presumes a classical or quantum origin for the energy lists. The wave dynamics and the rule for reading populations are explicit inputs.

## Why the interaction can test the scale

At each total, the allowed pairs form an open path of length $n$ sites with the uniform conditional input. Write $m=n+1$, $A_n$ for adjacency and

$$
P_W(a,b)=\frac1W\int_0^W |\langle b|e^{-itA_n}|a\rangle|^2\,dt.
$$

It is symmetric and doubly stochastic. If $h$ lists the total energies on that path with their mean removed, conditional imbalance is $2h^\top(I-P_W)h/n$. Independent uniform resplitting gives $2\|h\|^2/n$. A one-site path contributes zero. We will show that $I-P_W$ lies between $1/4$ and $2$ on centered vectors for every other sector. The upper bound follows from stochasticity. Averaging over totals and applying the two sharp inequalities of [89K](resplit.md) then gives the theorem.

### Only a limited part of a diagonal observable can move slowly

The normalized real eigenvectors on sites $a=1,\ldots,m-1$ are $v_k(a)=\sqrt{2/m}\sin(\pi ka/m)$ with $\lambda_k=2\cos(\pi k/m)$, $1\le k<m$. Put $B_{kl}=\sum_a h_a v_k(a)v_l(a)$. Orthogonality gives $\sum_{kl}|B_{kl}|^2=\|h\|^2$. Direct time integration gives

$$
h^\top(I-P_W)h=\sum_{kl}|B_{kl}|^2
\big[1-\operatorname{sinc}(W(\lambda_k-\lambda_l))\big],
\qquad \operatorname{sinc} z=\sin(z)/z .
$$

1. The diagonal weight is $h^\top P_\infty h$. By the [known path average](walksplit-protocol.md), $P_\infty=(2\mathbf1\mathbf1^\top+I+F)/(2m)$ with $F$ the reversal. Thus at most $1/m$ of the weight lies on the diagonal. For $m=3$ it is zero by antisymmetry of a centered two-vector. In all cases here it is at most $1/4$.
2. For $k\ne l$, set $p=|k-l|$, $q=\min(k+l,2m-k-l)$. Then $1\le p<q\le m$ and
   $|\lambda_k-\lambda_l|=4\sin(\pi p/(2m))\sin(\pi q/(2m))\ge4pq/m^2$.
   For a gap below $1/(4m)$ both indices are less than $m/16$ since $pq<m/16$.
3. Let $C_j=\sum_a h_a\cos(\pi ja/m)$. Then $B_{kl}=(C_p-C_q)/m$. Each pair $p,q$ has at most four ordered preimages. Each index $j$ among the small gaps has at most $m/16$ partners. Hence by $(C_p-C_q)^2\le2(C_p^2+C_q^2)$ the total weight of small off-diagonal gaps is bounded by
   $8(m/16)\sum_{j=1}^{m-1} C_j^2/m^2\le\|h\|^2/4$.
   The last step is cosine orthogonality, $C_0^2+C_m^2+2\sum_{j=1}^{m-1} C_j^2=m\|h\|^2$, obtained by even extension with zero endpoints.
4. At least half the weight remains. For $W\ge8m$ its sinc arguments have magnitude at least two, so each bracket is at least one half. All other brackets are nonnegative. This proves the path bound for a single common stopping window.

The smallest spectral separation alone would suggest waiting of order $m^2$. It misses the constraint that the readings form a diagonal operator in the site basis.

### A short clock cannot do this job

Take $e_i=i/(d-1)$ and $f_j=-j/(d-1)$, adding arbitrary energy offsets if desired. Then $R=(d+1)/(6(d-1))$. The change of the total reading is $2(i'-i)/(d-1)$. Let $X$ be the first site index operator. The norm of $[A,X]$ is at most two by the two unit shifts. Integrating the Heisenberg equation gives $\|(X(t)-X)|i,j\rangle\|\le2t$ in link units. Its square is the mean squared displacement given the input. Thus

$$
\frac{M_W}{R}\le\frac{32W^2}{d^2-1}
$$

after averaging $t^2$ over the uniform interval. The same argument works for time-dependent nearest-neighbor rates of magnitude at most $J$ and arbitrary diagonal terms preserving the total. A fixed readout time replaces 32 by 96. Additional long-range links or changing the initial state invalidate this speed estimate.

## Audit of the path convergence argument

[Nagaj's public v3, Appendix A](https://arxiv.org/pdf/0908.4219#page=14) already states the stronger row error $O(n/W)$ in Lemma 1, Eq. A8. Equations A10–A11 as displayed do not supply that conclusion. For even $m$, a central start $c=m/2$ and $k=1,l=2$, the term $v_k(c)^2/|\lambda_k-\lambda_l|$ grows as $2m/(3\pi^2)$, violating A10. For start $c=1$, $k=m/2$, $l=k+b$ and any fixed positive integer $b$ above the chosen separation cutoff, the same term tends to $1/(\pi b)$, violating A11's inverse-length bound. The [audit table](walksplit-audit.csv) illustrates both. These calculations concern two proof steps. They alone do not decide A8.

Here is an independent sufficient estimate. For $\rho=W/m\ge1$, put $a_*=1+\log(4\rho)$. Then

$$
\max_c\sum_b |P_W(c,b)-P_\infty(c,b)|
\le\frac2\rho\sqrt{2a_*^2+2a_*+2}.
$$

Indeed, for fixed $c$ express the row difference as $m^{-1}\sum_{j=1}^m b_j\cos(\pi jb/m)$ using the same product formula. For pairs with one frequency index $j$ and the other $h$, there are at most four ordered contributions, $|v_k(c)v_l(c)|\le2/m$, and the sinc magnitude is at most $\min(1,m/(4\rho jh))$. Consequently

$$
|b_j|\le\frac8m\sum_{h=1}^m\min(1,m/(4\rho jh))
\le\frac{2}{\rho j}(a_*+\log j).
$$

The second bound integrates the decreasing function from 0 to $m$. Cosine orthogonality with half-weight endpoints gives squared row norm at most $\sum_j b_j^2/m$, so its absolute sum is at most $\sqrt{\sum_j b_j^2}$. Sum the decreasing squared bound using its first term and the integral from 1 to infinity. This proves the estimate and linear time at **fixed** accuracy. Its logarithm at high accuracy leaves an open question at this checkpoint.

## What one can claim about energy

The time labels add exactly. Conservation of an independent energy list is a further premise. For $E_{ij}=e_i+f_j$, the neighbor element of $[E,A]$ is the difference of the two step prices up to direction. Exact commutation forces the common slope and conversely. Cutting all links across a particular index on the first row permits an arbitrary energy jump there. In the nine-tone example a jump of 0.2 gives nonzero squared imbalance 0.003710 at time 0.79 with intact links and zero after the cut.

One cannot claim a closed conversion of nonconserving labels by simply postulating the same generator. Either the accessible dynamics changes or the missing balance involves other degrees of freedom or work. For the conventional equal-spacing Hamiltonian the interaction commutes with the free energy. Even the mean switch work of an ideal scalar pulse is zero for an initial pair basis state since the expectation of $A$ starts at zero and stays there. This does not account for building the coupler, operating the clock, measurement and resetting. A driven frequency array is an analogue. Its power distribution can test this kernel without making a two-particle event.

## Numbers and an instrument test

Run **python3 -B LocalExchange/walksplit.py** in the [pinned environment](README.md#replay). Calculations are deterministic. The code diagonalizes the actual adjacency and integrates transition probabilities, then assembles the full energy error matrix. It checks all sectors through 65 sites in one window and rows through 129 sites. Independent matrix exponentials and time quadrature for sizes 2, 3, 5, 9 and 13 meet $10^{-9}$ at order 384. At 13 sites even order 64 misses a probability by 0.0246. The held-out 26-tone minimum coefficient is 1.27624. The 65-tone minimum is 0.002579 at $W=1$ and 1.30952 at $W=528$. The errors at zero coupling, a cut and a perfectly timed two-site return confirm that counting elapsed time without checking the actual transitions can fail. The quadrature nodes are not independent trials.

For a prospective single comparison choose $d=17$, calibrate $J$ by two-site oscillations, verify the equal links, endpoint conditions and resolved total labels independently. Use a uniform wait with $JT=144$ or more, allowing for uncertainty. Measure the two incoming and two outgoing energies in a fixed external unit or use independently calibrated label lists. Record every launch including failed identifications. Account for them conservatively in the budget. With no bound on their contribution or on frequency drift between labels, the test is inconclusive.

* Suppose independent calibration gives $R\ge0.0012$. The intact model predicts $M_W\ge0.0004$. If $|D|\le0.1$ for each measured signed imbalance without clipping, the mean of $D^2$ is within 0.0001 of its expectation at two-sided 95% confidence with 18,445 independent launches by Hoeffding. This illustrative count assumes fixed systematic bounds. Allocate a further 0.00005 to calibrated energy errors, losses, timing and transition mismatch in squared units. Reject the joint claim if the observed mean plus 0.00015 is below 0.0004. Use a separate confidence allocation if $R$ itself is statistically estimated.
* Conversely a mean near zero with that budget implies $R\le0.00045$ under the model. Independently calibrate meter variance and subtract or bound it before interpreting a positive mean as imbalance. A fixed affine law, accurate autonomous conservation and ideal meters all predict zero. Offsets, common slope and arbitrary weakening of the preparation cannot be resolved by this experiment alone.

**Decision.** An explicit interaction plus one random duration replaces the freedom to select any second pair. The proof requires no time-resolved tracking or assumption of uniform final populations. The kernel still assumes coherent amplitude evolution, a squared readout, identical links and adequate time. It does not explain a universal value of action or a unique detector record.

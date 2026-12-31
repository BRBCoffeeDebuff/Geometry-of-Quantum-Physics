# 41E · An explicit approach to one

[Reader](several.md) · [Proof for arbitrary finite banks](several-proof.md) · [Predeclared controls](several-protocol.md)

## Preparation and count

On the ring with level energies $(j+1/2)\hbar\Omega$, start from the zero-temperature reference. In the first $m$ channels use
$$
 U=R\operatorname{diag}(z^{-1},z,\ldots,z),\qquad v=R e_1,\qquad p_a=|v_a|^2
$$
with $R\in SU(m)$. Balance the determinant with $m-2$ additional channels of shift $-1$, or one of shift $-(m-2)$ if $m>2$. The additional channels do not mix with the first group. They are in shifted charge vacua and give zero for every positive harmonic. Both designs have harmonic cost $S=m-1$ and exactly $m-1$ particles and as many holes. A shift by $k$ costs $k^2\hbar\Omega/2$ by summing the displaced energies, including holes. At fixed $\Omega$ the two energy costs in units of $\hbar\Omega$ are $m-1$ and $[m+(m-2)^2]/2$. The latter saves physical channels. The bounds are for these constructions. No optimal cost assertion follows.

After the shift, levels $-1,0$ in the first group each have occupied projector $I-vv^\dagger$. All lower levels are full and all higher ones empty. A first harmonic lowering operator can move a particle only from 0 to the unique vacancy at $-1$. The resulting level $-1$ is full. A second lowering is impossible, even in a different channel. The same reasoning applies to the reversed shifts with a shared particle at 0.

Take the $m-1$ orthonormal channel differences at harmonic one, rows of a real matrix $Q$ with kernel the constant vector. Denote their annihilators by $b_i$. Acting once with the $a$-channel current gives the vacancy overlap at level $-1$ times removal from channel $a$ at level 0. The Gram matrix on the full channel basis is
$$
 M_{ab}=(vv^\dagger)_{ab}(I-vv^\dagger)_{ba}
       =p_a\delta_{ab}-p_a p_b .
$$
The same-channel sum mode is silent since $M{\bf1}=0$. The measured Gram matrix is $Q M Q^\mathsf T$. Because the second factorial moment vanishes and all number probabilities are nonnegative,
$$
 P(N=1)=\operatorname{tr}M=1-\sum_a p_a^2,\qquad P(N=0)=\sum_a p_a^2 .
$$
Equal mixing maximizes this at $1-1/m$ by Cauchy–Schwarz. Every normalized difference then has probability $1/m$, even after a unitary change of basis within the bank. Conditioned on a single, the reduced one-particle state is maximally mixed in $m-1$ dimensions. This is an exact calculation for this family only. No selection on the unseen occupations is needed.

## Measurements

Use independent resonant number swaps at $\Omega$ for the orthonormal differences, as in [41D](resolved-check.md), and record the full vector of energies in $\hbar\Omega$ units. Keep each trigger including no signal, multiples and invalid readings. A pure density-quantum input randomized uniformly over the accepted basis can have the same conditional distribution and total one every time. A classical drive with conditionally Poisson counts in the bank has $P_1\le1/e$, even with correlated intensity noise. Ordinary quantum mechanics on the specified fermionic inputs gives the law above. A readout of net charge gives a different record.

For $m=3$, score one only for an unambiguous single anywhere in the bank. The alternatives give $2/3$ and 1. [One predeclared comparison](several-test.csv) uses 108 independent trials and the midpoint $5/6$. At least 91 singles favors the guaranteed preparation and rejects the balanced mixer. Otherwise reject the guaranteed preparation in this comparison. With absolute bias at most .02 for each model, the Hoeffding error in either direction is at most .00960. Include confidence in the bias bounds separately. The other settings are checks, without additional discovery tests.

Uniform uncalibrated loss of a third of the prepared singles would exactly imitate the balanced total and mode distribution. Measure efficiencies and crosstalk separately with known single-mode inputs, saturation with doubles, and detector background with vacuum. Check timing jitter, recovery, thermal population above the filled edge and the two shifted occupation projectors. Calibrate the probabilities $p_a$ by injecting the special input alone. Imbalance reduces the ideal single rate by $\sum_a(p_a-1/m)^2$. Combined errors exceeding the .02 budget invalidate this cut. This is a proposed engineering test. It cannot exclude all drives or demonstrate an alternative to quantum mechanics.

## Reproduction

From the root use Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8. There are no random draws.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/several.py
python3 -B OpticalStates/several_plot.py
~~~

* [Signed occupation calculation](several.py) expands the two occupied wedges by minors and explicitly applies every first and second lowering move. The independent calculation samples the rotated one-body multipliers on the circle and forms crossing Gram matrices. Normal-order means vanish because the initial rotated levels are energy diagonal.
* [Sixty cases](several-data.csv) include both orientations, a complex tilted rotation, a missing address and completely aligned input. The maximum residual from either calculation or a second move is below $4\,10^{-15}$ against a $10^{-10}$ tolerance. [Depth and clock sampling](several-grid.csv) vary independently. The symbol powers range from $-3$ to $1$, so at depth six and 16 samples none aliases into the queried indices 1 through 11. The four-sample grid aliases $-3$ into $1$.
* [Two copies](several-double.csv) are evaluated together in the occupation basis. At three mixed channels each, two counts reappear on $4/9$ of trials. The single shared vacancy was essential. [Resource table](several-cost.csv) extends the analytic law beyond the explicit occupation checks. Dots in the [plot](several_plot.py) identify the direct checks. There is no extrapolation from a finite grid to the theorem.

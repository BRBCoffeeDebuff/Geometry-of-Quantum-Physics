# 64L · How much arrived, and did it split?

[Index](README.md) · [Prior work and test design](twoerrors-protocol.md) · [Program](twoerrors.py) · [Data](twoerrors-data.csv) · [Record](twoerrors-record.csv) · [Tree](twoerrors-check.csv) · [Power check](checks/switch_power.py) · [Replay](README.md#replay)

Two alternating pulses of energy zero and two can average to one. Two half payments can add to one every time. We need to catch **both** failures, even if meters save part of today's energy and spend it later.

Imagine two deliveries $a,b$ already assigned to the outgoing paths. Send them together to a randomly chosen row of two meters. Independently toss a coin to swap the two paths before they arrive at that row. Keep all four meters in their physical positions. Record the switch settings, the energies paid out and their running totals. This requires physical switches after the proposed division. A permutation of an existing spreadsheet cannot perform the test.

* Subtract a reference unit in the chosen row each time and watch the difference between rows. If one unit really arrives every time this difference stays small, even if the payments lag.
* Compare left with right after random swapping. Two halves never pull this difference either way. A whole unit on either side makes the difference wander.

![A varying total makes the row comparison wander. Leakage of the swap can fool the estimate of how often the energy divides.](twoerrors.png)

Here is a finite bound on what was actually delivered, contingent on the routing assumption. It does not require independent preparations or a cap on incoming energy. It concerns the recorded run. No claim about future gates follows without further stability assumptions.

## Two errors that can be bounded separately

In units of a reference energy $E_*$ take $a_j,b_j\ge0$ and define $T_j=a_j+b_j$, $D_j=a_j-b_j$. Over $N$ gates consider
$$
 A=\frac1N\sum_j(T_j-1)^2,\qquad
 F=\frac1N\sum_j4a_jb_j.
$$
The first checks the amount. The second is a measure of division. Its contribution equals one for a balanced unit split, .4375 for a 7 to 1 unit split and zero for an undivided payment of any size. It can exceed one for larger energies. Both vanish together precisely at $(1,0)$ or $(0,1)$ on every gate. Neither assumes a particle or an integer amount.

The measured target is a single excitation at a common frequency through a balanced splitter, followed by energy-preserving routing to four meters. Ideal quantum mechanics predicts a unit at one physical meter. Permuting the optical paths permutes the joint number projections, so the same probabilities result by drawing the two logical energies and then permuting them. This is a representation of the measurement law. It does not prove that a photon carried a pre-existing address. The competing model assigns arbitrary energies before the new switches and accounts for meter payments by local conservation. Future incoming energies may depend on all earlier settings and records.

## The two identities

Write $r_j,c_j$ for independent fair row and swap signs drawn after the assignments. Let the true row and column walks start afresh at each block boundary. Their increments are
$$
 r_j(T_j-1),\qquad c_jD_j .
$$
Only the row walk uses the reference subtraction. The actual meter stocks are never reset by this mathematical convention.

For any such walk with committed coefficient $z_j$ and fresh sign $s_j$, let $U_{j-}$ be its position just before a step. Denote by $W$ the sum of the squares of the final positions in all blocks. Then
$$
 W-V=2\sum_j s_j z_j U_{j-},\qquad V=\sum_j z_j^2 .
$$
The cross terms have conditional mean zero when integrable. More usefully, for either fixed sign in the exponent and $t>0$,
$$
 \mathbb E\exp\left\{\pm t(W-V)-2t^2\sum_j U_{j-}^2 z_j^2\right\}\le1. \tag{1}
$$
Iterate $\cosh x\le e^{x^2/2}$ conditional on each past and input. The normalized exponential is nonnegative and the step argument needs only finite realized amounts. No second moments are assumed. The other identity is
$$
 NF=NA+2\sum_j T_j-N-\sum_jD_j^2 . \tag{2}
$$
Thus we need an upper bound from the reference walk and a lower bound from the column walk. Earlier [signed trace estimates](twoerrors-protocol.md) for a fixed vector would miss the dependence of later coefficients on earlier signs.

## Reconstruct bounds with finite storage

Use $B$ blocks of $n$ gates, $N=Bn$. In the primary design each meter can store one unit. All other flows and absolute calibration and reading errors summed over all meters in a block cost at most $.0001n$. Meter quiet intervals, unobserved loss, recovery and every other supply. Correct known flows at their actual meters. Include any unmeasured cross-transfer at both ends. Use $d=4+.0001n$. Each measured walk differs from its true value by at most $d$ at every prefix, by summing conservation. A missing record makes the test inconclusive. Keep all zeros.

Let $x,p$ be the measured row and column walks including the reference correction for $x$. Subscripts $b$ below mean block endpoints. Put $h_x=d+\max_j |x_{j-}|$, $h_p=d+\max_j |p_{j-}|$ and $L=\log 200$. Apply (1) with the negative sign on rows and positive on columns. By Markov's inequality and a union bound, both claims below hold except on an event of probability at most .01.

1. In the row walk the correction sum in (1) is at most $h_x^2 NA$. Thus
$$
 NA\le Q=\frac{\sum_b (|x_b|+d)^2+L/\alpha}{1-2\alpha h_x^2}.
$$
Require a positive denominator. Otherwise return inconclusive.
2. For columns $|D_j|\le T_j\le1+|T_j-1|$. The Euclidean triangle inequality gives
$$
 \left(\sum_j U_{j-}^2D_j^2\right)^{1/2}
 \le G=\sqrt{\sum_j (|p_{j-}|+d)^2}+h_p\sqrt{Q}.
$$
Consequently
$$
 \sum_jD_j^2\ge C=\max\{0,\ \sum_b (|p_b|-d)_+^2-2\beta G^2-L/\beta\}.
$$
With measured total energy $M$ **before** any reference subtraction, use (2) to obtain
$$
 \boxed{ A\le Q/N,\quad F\le [Q+2(M+Bd)-N-C]/N. }
$$
A negative upper bound signals inconsistency and receives no credit. The observed prefix maxima enter only after applying (1) at fixed rates. Picking exponential rates by inspecting the data would require a separate correction.

## Design and actual numerical checks

Take $n=4096$, $B=8192$, $\alpha=1/(32d^2)$ and $\beta=.000004$, in inverse squared reference energy. Certify only if the amount bound is below .01 and the division bound below .25. These are engineering thresholds. Calibration failures carry their own error probability. At one kilohertz the primary run would take about 9.3 hours before extra calibration time.

Run **python3 -B twoerrors.py** and **python3 -B checks/switch_power.py**. The latter is an [independent rational check](checks/switch_power.py). The former enumerates [all 512 paths](twoerrors-check.csv) of one adaptive toy process. The expectation identity holds within $10^{-10}$ and both exponential factors are below one. Seed 64012 generates the [measured summaries](twoerrors-record.csv) and [limits](twoerrors-data.csv). The fractional controls carry every stored remainder over block boundaries.

In the ideal simulation of 33,554,432 arrivals the upper bounds were **.00517 and .18211**. For instance no more than .00517 divided by $.5^2$, or about 2.07% of those arrivals, could differ from the reference by at least half a unit under the bound. At most 18.22% could put at least half a unit in **each** path. The latter is a bound on substantial divisions. A tiny split on every arrival is not excluded. A balanced continuous wave gives no column walk. The smaller 1,024-block controls for equal halves, unequal division and adaptive division all fail to certify. Alternating two and zero makes the amount comparison inconclusive.

**Power check independent of simulation.** For ideal payments $x=0$ and the true and observed column walk is a simple fair walk $S$. The following three conditions suffice for both upper thresholds by substitution. The row bound is below .00517. The split upper bound is below .247.

* Every absolute column prefix is at most 360. The maximal sign-walk inequality and a union bound give failure at most $2B\exp[-360^2/(2n)]<.0023$.
* The mean of $S_i^2$ over all block prefixes $i=0,\ldots,n-1$ is at most 2,300. Its expectation is $(n-1)/2$. The covariance for $i\le j$ is $2i(i-1)$ by independent increments and the fourth moment of a sign sum. Chebyshev gives failure below .011.
* The mean of $(|S_n|-4.41)_+^2/n$ over blocks exceeds .85. For this variable $Y$, the binomial law gives $B(1-\mathbb E e^{-.024(Y-.85)})>4.61$. The rational program bounds the exponential by its degree-four Taylor polynomial with a remainder allowance for negative arguments of the cost. Independence gives failure below .01.

Add .01 for the possibility of an inconsistent negative bound. Ideal certification probability exceeds .966. Real optical errors and imperfect capture may severely reduce this. These results use exact wave and record models, without laboratory data.

## Where the inference breaks

Leak the current column sign to the source. Let $T=1$ and $D=c_j/64$. Both paths now always receive almost a half, yet the measured signed step is always $1/64$. The apparent bound is .197 while the true split score is .99976. The example violates freshness. It is easily detected by an additional mean check, but it defeats this particular unguarded inference.

The energy reference here is calibrated. The geometric part consists of two physical interchanges and a squared length. This identifies a property of the amounts delivered under explicit assumptions. The remaining difficulty is explaining why those amounts should occur at all.

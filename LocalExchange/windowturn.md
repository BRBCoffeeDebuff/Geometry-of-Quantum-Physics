# 83F · A second clock exposes a hidden stream

[Index](README.md) · [Prior work and test design](windowturn-protocol.md) · [Program](windowturn.py) · [Data](windowturn-data.csv) · [Limits](windowturn-checks.csv) · [Singular case](windowturn-singular.csv) · [Random refinements](windowturn-random.csv) · [Trials](windowturn-trials.csv) · [Replay](README.md#replay)

**A full turn is blind to whole deposits. It can also be blind to continuous ones.** Suppose a meter advances a dial once for each candidate unit of action. To avoid relying on an empty reference, compare the hand positions from two equal time windows. If one window contains three units and the other contains none, the hands agree. If a steady stream deposits half a unit over the entire pulse, the hands also agree in any two equal windows.

We can expose that second possibility. Give the clock a different speed during different parts of the pulse. Keep the underlying deposits the same. Now two windows with equal numbers of ticks can have different durations. A steady stream no longer gives the same reading in each.

![Random windows can expose fractional atoms and smooth or singular distributions at different rates. The second clock joins two early windows, keeps middle windows unchanged and splits late windows.](windowturn.png)

Two conclusions follow. With a single clock we can identify the part of a positive record invisible to all these relative readings. With the two timing patterns in the picture there is a finite test of fractional amounts in individual windows. The conclusions are conditional on **what the dial measures**. Changing the clock must not change the underlying deposits.

## An experiment on a record

On each independent launch let $Q$ be a finite nonnegative measure on the time interval $[0,1)$, in units of a candidate action $a_0$. Time denotes the fraction of the duration. Intervals include the left endpoint only. No assumptions on the total, point counts or independence across time are needed. Use a classical additive record or the joint spectral law of strongly commuting additive readings. There must be one such law common to all choices, even if we record only one answer per launch.

Divide the pulse into $N$ cells. Pick two indices $i,j$ independently and uniformly with replacement, including equal choices. On a calibrated interferometer compare phases $2\pi Q_i,2\pi Q_j$ where $Q_i=Q(I_i)$. The probability of the nominally dark outcome conditional on these readings is
$$
 \tfrac14|e^{2\pi i Q_i}-e^{2\pi i Q_j}|^2
 =\sin^2\big(\pi(Q_i-Q_j)\big).
$$
This is also a classical two-wave intensity ratio. For an analog record simply evaluate the same bounded number. To use a qubit the relative phase operation and the equal-amplitude preparation and readout must be calibrated. A generic sequence of noncommuting measurements need not sample a positive joint law. No manipulation of the optical wave inside sharp time windows is assumed.

## The result for one clock

Let $P_N(Q)$ be the average dark probability on a fixed record, with equal-duration cells. Let $a_x=Q(\{x\})$. Then
$$
 \lim_{N\to\infty} N P_N(Q)=2\sum_{x:a_x>0}\sin^2(\pi a_x).
 \tag{1}
$$
A nonzero limit means that a localized deposit carries a fractional part. If the limit is zero, remove the whole atoms, which do not affect the reading. Let $\sigma$ be the remaining diffuse measure and $m$ its total. Then
$$
 \lim_{N\to\infty} N^2P_N(Q)=
 \begin{cases}
 2\pi^2\displaystyle\int_0^1 (u(t)-m)^2\,dt,
     & d\sigma=u(t)\,dt,\quad u\in L^2,\\
 +\infty,&\text{otherwise}.
 \end{cases}
 \tag{2}
$$
Thus $P_N=o(N^{-2})$ exactly for a uniform stream plus whole atoms. In fact such records give zero at every resolution. The stream can have a random intensity. For an ensemble the same characterization holds almost surely if $\mathbb E P_N=o(N^{-2})$. A mixture of a smooth ramp and integer atoms passes (1) and fails (2).

### Proof

Put $Z_i=\exp(2\pi i Q_i)$. Averaging the squared chord gives $P_N=(1-|\bar Z|^2)/2$, with $\bar Z$ the arithmetic mean. Hence
$$
 NP_N=2\sum_i \sin^2(\pi Q_i)
  -\frac{1}{2N}\left|\sum_i (Z_i-1)\right|^2 .
$$
The second term is bounded by $2\pi^2Q([0,1))^2/N$. Keep finitely many large atoms. For sufficiently fine cells they are separated, and the mass in each containing cell converges to its atom. Outside these cells the diffuse mass in any one cell tends uniformly to zero. The total mass of unkept atoms can be made arbitrarily small. Bounding the remaining sum by $\pi^2$ times maximum remaining cell mass times total mass proves (1). The limit also holds under expectation for integrable total by $\sin^2(\pi q)\le\pi q$ for $q\ge0$. Without a moment assumption Fatou's inequality still suffices to infer absence of fractional atoms from a vanishing scaled mean.

For the diffuse part the maximum cell mass tends to zero, so the sine divided by its argument tends uniformly to one, using the continuous value at zero. Averaging differences of cell masses gives
$$
 N^2P_N=(2\pi^2+o(1))\left[N\sum_i \sigma(I_i)^2-m^2\right].
$$
The first term inside the bracket is the squared norm of the histogram of heights $N\sigma(I_i)$. For an $L^2$ density these averages converge in $L^2$ by contraction and approximation by continuous functions, without a nesting requirement. If the norms had a bounded subsequence, weak compactness in $L^2$ and testing against continuous functions would give a square-integrable density for $\sigma$. This proves (2), including a singular continuous law. Again use Fatou for the implication from an averaged zero limit. Convergence of nonzero averages needs a domination argument of its own.

### What if only neighboring cells are available?

For density $2t$, random pairs give $N^2P_N\to 2\pi^2/3$. Consecutive cells away from wraparound give exactly $\sin^2(2\pi/N^2)$, of order $N^{-4}$. Worse, comparing only the two children of every dyadic interval misses a density equal to 2 on the first half and zero on the rest. At the top split the difference is exactly one. Inside either half the children agree. The pair choices are substantive.

## A second clock and a finite inequality

Let clock A have speed one, and B have speeds $1/2,1,2$ on $[0,1/2)$, $[1/2,3/4)$ and $[3/4,1)$ respectively. Both total one turn in time coordinates. Use $N$ divisible by four with equal ticks of each clock. Denote the dark probabilities by $P_A,P_B$ and the first-clock cell amounts by $Q_i$. Then
$$
 \boxed{\quad
 \left(\frac1N\sum_i \mathrm{dist}(Q_i,\mathbb Z)^2\right)^{1/2}
 \le 3\sqrt{P_A}+2\sqrt{P_B}.\quad}
 \tag{3}
$$
The probabilities may also be ensemble averages if the quantity inside the square root on the left is averaged. No upper bound on cell masses is needed. The result bounds the amount **modulo the proposed unit** and says nothing about how many whole units occurred.

To prove it, take an independent uniform A cell $R$, a random pair of successive A cells $i,i'$ making up an early B cell $G$, and a random middle cell $S$ common to both. Use $Z$ for A hands and $W$ for B hands. Then $W_G=Z_iZ_{i'}$ and $W_S=Z_S$. Thus
$$
 |Z_R-1|\le |Z_R-Z_i|+|W_G-W_S|+|Z_S-Z_{i'}|.
$$
The first term has root-mean-square at most $4\sqrt{P_A}$ because $i$ ranges over one quarter of the cells. The other two have root-mean-squares at most $8\sqrt{P_B}$ and $8\sqrt{P_A}$ because each restricts two independent choices to one quarter each. Apply the triangle inequality in $L^2$ and $|e^{2\pi i q}-1|\ge4\,\mathrm{dist}(q,\mathbb Z)$. This proves (3).

If both tests are exactly dark at every such resolution, almost every record is a finite collection of positive whole atoms, allowing coincident units. Indeed (1) and (2) leave only a uniform stream in addition to those atoms, and (3) forces its mass per cell to be an integer at arbitrarily large $N$. Equivalently, the two clock speeds are incompatible with the same nonzero uniform stream. At one resolution every cell can still contain a continuous deposit of integer total.

**What was gained and what was assumed.** The second timing pattern supplies an effective absolute comparison by composing the two shorter windows. A full relative turn in a single timing convention would not have supplied it. If the apparatus delivers half a unit uniformly *in whichever time variable is tested*, both tests are dark with no whole deposits. This deliberately broken control failed the initial common-record assertion in the code. The final program checks that the assertion fails for this model. Selecting the windows from a previously recorded analog history is one way to ensure a common record. It does not establish the physical conversion of the readout.

## A prospective finite rejection test

For a distinct hypothesis about a detector, suppose each raw record consists of any whole atoms plus an arbitrary nonnegative remainder of total $m=1/2$ in calibrated units. The remainder can be spread or concentrated. Choose the clock by a fair coin. With $N$ a multiple of four,
$$
 P_{\rm mix}=\tfrac12(P_A+P_B)\ge \frac{8 m^2}{11N^2}.
 \tag{4}
$$
Indeed all remainder differences have magnitude at most $1/2$, so each dark probability is at least four times the squared difference. Write the three block masses as $m_r$. The proportions of the three blocks in A and B are $a=(1/2,1/4,1/4)$ and $b=(1/4,1/4,1/2)$. For each clock, summing the cell squares within a block is minimized by equal masses. Thus
$$
 N^2P_{\rm mix}\ge
 4\left[\sum_r m_r^2(1/a_r+1/b_r)-2m^2\right]
 \ge 4m^2(24/11-2).
$$
The last inequality uses $\sum_r a_rb_r/(a_r+b_r)=11/24$. The least visible smooth allocation for the quadratic approximation divides the mass in the proportions $4:3:4$. It is not claimed to minimize the exact sine loss at finite $N$.

Set $N=8$. The floor is 0.00284091. Reject this **specified half-unit remainder model** on at most one dark outcome or missing report in 2,351 independent randomized launches. At an independently bounded absolute rate uncertainty of 0.000020 the one-sided size is at most 0.009987. Ideal whole deposits give power about 0.998929 with the adverse shift. A nonzero dark rate would need to be checked first for phase offsets, gate effects, timing error, losses, missed reports and record changes. Calibration must include the physical conversion $a_0$, phase gain, zero signal, correct window weights, and invariance to setting choice. The rejection rule tests neither all continuous models nor fundamental quantum theory. It is one prospective test, with the other grids and laws used as controls only.

Run `python3 LocalExchange/windowturn.py` in the [replay environment](README.md#replay). The [grid table](windowturn-data.csv) checks direct amplitude recombination through $N=256$ against the mean-chord method within $10^{-10}$. [Scaled limits](windowturn-checks.csv) include two fractional atoms for which $NP_N=1.999939$ at $N=32{,}768$ against 2. A held-out sinusoidal density gives $N^2P_N=2.46740109$ against $\pi^2/4$. The [Cantor measure](windowturn-singular.csv) gives a vanishing first scale and diverging second scale. [640 random refinements](windowturn-random.csv) check (3) and (4). The [trial table](windowturn-trials.csv) uses exact binomial tails and 30,000 simulated runs per model, seed 83006. No physical outcomes were collected.

**Assessment.** A distribution of time deposits can be tested without assuming in advance that the deposits count photons. A dimensionless whole turn still needs a calibrated coupling. A unit multiple can mask a larger elementary step. No permanent outcome or scale has been derived. Before using the same test on the incident wave, ask whether the time-history geometry even permits a local phase control with the assumed action and cost.

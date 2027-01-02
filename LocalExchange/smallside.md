# 82A · When the smaller arm tells us more

[Index](README.md) · [Prior work and test design](smallside-protocol.md) · [Program](smallside.py) · [Data](smallside-data.csv) · [Profiles](smallside-memory.csv) · [Controls](smallside-controls.csv) · [Precision](smallside-power.csv) · [Trials](smallside-trials.csv) · [Replay](README.md#replay)

Take two units of energy. Split two equal pieces at random, or split three pieces of sizes 1/3, 1/3 and 4/3. The average and the noise on a meter agree exactly. The unequal pieces give a slightly higher score if we watch the smaller arm and give more weight to larger readings.

**One extra average can suffice in an ideal experiment. The experiment is expensive.** The difference in this example is only 0.143%. Even a very small store hiding some energy between launches can make this particular estimate impractical.

![The function lies above its tangent at 20 percent, with source correlations changing the size of the signal](smallside.png)

## What is gained, and what it costs

Use the single-frequency action accounting of [81Z](stillcurve.md) with two bounded local inventories. Allow arbitrarily correlated pulse sizes. Require each launch to have the same marginal incident spatial profile law with finite mean total $\mu>0$, and finite block exponential moments at the chosen weights. A known upper bound on total per launch suffices. The symmetry below concerns the incident measures, before meter storage.

Assume arbitrary refinement of equal spatial cells, compatibility of the laws under grouping, and invariance of the **joint** law under permutations chosen separately inside each launch. The cells have equal incident intensity in the wave description. These are strong physical assumptions about division of action. One may equivalently use the resulting description for the ports being tested. On each launch there is a diffuse amount $d\ge0$ and a finite or countable list of positive sizes $w_j$ of finite sum. The unreported profile $d,(w_j)$ can vary and correlate across launches. Given all profiles, the diffuse part divides in exact proportions and each lump chooses a position uniformly and independently across all lumps and launches. Assume each $w_j\le B$. No basic step is assumed.

This is the [interchangeable increment representation](smallside-protocol.md). For a direct argument, rank the cell amounts on increasingly fine grids. For any finite set of launches one may take a joint subsequential distributional limit of the totals and all ranked entries by tightness, since each entry is bounded by its own finite total. The missing sum in the coordinate limit is $d$. Conditional on the ranked rows, randomize ties and permute independently. Any fixed number of largest entries then approaches independent uniform placement, by sampling without replacement. The tail variance in a fixed group is at most twice the remaining sum times its largest entry by the finite sampling variance formula. This vanishes upon keeping more ranked entries, first truncating the total and then removing the truncation, since entry $k$ is at most total divided by $k$. The tail mean follows the group proportion. Joint convergence for finitely many groups follows by a union bound. Grouping compatibility recovers their given law. The ranking argument applies at compatible rational fractions and extends to limits by the mean mass of the shrinking difference. Sharing a phase operation alone supplies no such spatial symmetry.

## Noise and one exponential score

Use a known $0<p<1/2$ and $q=1-p$. Let $S=d+\sum_j w_j$ and $Q=\sum_j w_j^2$. For left and right incident amounts $X,Y$, $qX-pY$ has conditional mean zero and variance $pq Q$. Its correlations across times vanish even if the profiles are linked. For observed block totals $A_L,B_L$ the finite inventory bound of [81Z](stillcurve.md) gives

$$
 b=\frac{E Q}{\mu}=\lim_{L\to\infty}
 \frac{\operatorname{Var}(q A_L-p B_L)}{pq E(A_L+B_L)} .
$$

If $b=0$ the incident measure is diffuse. Otherwise $0<b\le B$. Fix **one** positive $t$ with $tB<\log(q/p)$. In inverse units put

$$
 f(w)=\frac{\log(q+p e^{tw})}{w},\quad f(0)=pt,\qquad
 Z_L=t A_L-f(b)(A_L+B_L).
$$

Then

$$
 \frac{\log E e^{Z_L}}L \ge
 c\,E\left[d b^2+\sum_j w_j(w_j-b)^2\right]-
 \frac{(t-f(b))W_A+f(b)W_B}{L},
 \quad c=\frac{t^3p(1-r_B)(1-2r_B)}6,
 \quad r_B=\frac{p e^{tB}}{q+p e^{tB}}.
$$

Consequently zero limiting growth, even zero lower limit, is equivalent to a pure list of equal amounts $b$ allocated independently given the totals. This gives both an integer total and the conditional binomial law. The total process can have arbitrary memory. The finite bound also limits the expected action carried at sizes more than $\eta$ from $b$ by dividing the upper bound on the bracket by $\eta^2$. Diffuse action counts as size zero. For a fixed trial $b$ different from the true noise ratio add $f'(b)(EQ-b\mu)$ to the right side, provided $b\in[0,B]$.

### Proof

Write $h(v)=\log(q+p e^v)$ and $r(v)=p e^v/(q+p e^v)$. Then $h'=r$, $h^{(3)}=r(1-r)(1-2r)$. Since $f(w)=t\int_0^1 h'(stw)\,ds$,

$$
 f''(w)=t^3\int_0^1 s^2h^{(3)}(stw)\,ds\ge 2c>0.
$$

The smaller arm stays below half under every tilt used. Thus $f(w)\ge f(b)+f'(b)(w-b)+c(w-b)^2$ even at zero. Conditional on the profiles, the log exponential mean at the **incident** ports on one launch is

$$
 d(f(0)-f(b))+\sum_j w_j(f(w_j)-f(b)).
$$

Apply the tangent inequality. The linear correction is $f'(b)(Q-bS)$ and vanishes in expectation at the inferred scale. Conditional logs add, then $\log E e^V\ge EV$ handles the profile randomness. Bounded local inventories subtract at most the stated error. Conversely for equal pieces and no diffuse part each conditional log is zero and storage changes the result by at most that same error. This proof uses the sign of a third derivative without estimating a third derivative of long records.

## Attempts to break it

At 20% with $B=2,t=0.6,b=1$, direct enumeration gives log growth 0 for two units and 0.001426108 for the unequal triple. Both have $Q=2$. The analytic floor for the second is 0.00016241. [Direct checks](smallside-data.csv) agree with log products and finite differences within $10^{-7}$ including held-out fractions 10% and 30%. For a mixture of four halves with probability 2/3 and one double with probability 1/3, [keeping the profile for the whole train](smallside-memory.csv) increases the score relative to independent redrawing. The theorem permits both.

**The first attempted balanced counterexample failed.** At total two both fractional controls gave negative log growth. In fact at $p=1/2$ the centered left reading $D=X-1$ is symmetric with $|D|\le1$. At matched variance $ED^2=1/2$, strict convexity of $\cosh(t\sqrt v)$ in $v\in[0,1]$ gives $E\cosh(tD)\le(1+\cosh t)/2$, with equality only at $D^2=0,1$. Thus the ordinary two-unit law is already extreme.

At total four take two copies of the unequal triple. Alternatively, use eight halves with probability 2/3 and two doubles otherwise. Both have mean $Q=4$, but their log scores now have **opposite** signs. Mix the first with probability 0.66845521, defined precisely by linear interpolation of the two exponential means to one. This [false positive](smallside-controls.csv) passes both tests. The bound on individual sizes also matters. At 20% one lump of 100 and 39,600 halves have $Q=S=19,900$ yet strongly negative growth. Replace that profile by the unequal triple plus 19,898 units most of the time, interpolating as in the table. The two averages again pass. These are exact counterexamples with independent profile draws, without detector memory.

## Measurement decision

At known $b=1$ and total two, compare the specified alternatives at 20%, initially without stores. For each independently prepared pulse record both analog amounts and average $\exp Z_1$. Known supply gives a range of length $e^{-2 f(1)}(e^{2t}-1)$. The predeclared midpoint rule rejects the equal-unit law above 1.000713563. The conservative Hoeffding sizes for 1% error in each direction require **13,241,187** independent pulses. This is a sufficient sample size. Smaller samples may work. [Simulated experiments](smallside-trials.csv), seed 82001, used multinomial sampling of the complete enumerated outcomes. Run `python3 LocalExchange/smallside.py` in the [replay environment](README.md#replay).

With width $W$ on each side and independent reset blocks, the packet log mean is at most $tW$, the other at least $L(0.001426108\ldots)-tW$. The [precision calculation](smallside-power.csv) uses the first length with separated bounds, the midpoint on the exponential scale and the enlarged range from both storage errors. Even $W=0.01$ gives a sufficient bound above $10^{14}$ blocks this way. These figures assess this design only. Calibrate angle, step, energy range, gain linearity and any detector saturation independently. A systematic shift of order 0.0007 in the mean can erase the separation. Include the confidence cost of estimating $b$ if it is fitted. No experiment is reported here.

**Decision.** Keep the theorem and reject this as a practical first experiment. The ordinary quantum prediction and the independently scattered classical equal pieces coincide. A known scale and accurate raw meters would let us inspect the readings much more directly. Try a bounded, periodic score for accumulated payments next.

# 81Q · Sort the smallest payments first

[Index](README.md) · [Prior work and test design](lightestfirst-protocol.md) · [Program](lightestfirst.py) · [Data](lightestfirst-data.csv) · [Measurements](lightestfirst-laws.csv) · [Optimization](lightestfirst-grid.csv) · [Unequal gains](lightestfirst-gain.csv) · [Controls](lightestfirst-controls.csv) · [Curves](lightestfirst-curves.csv) · [Trials](lightestfirst-trials.csv) · [Replay](README.md#replay)

A small flash can be shared just as often as a big one. It costs less energy to do it. That distinction changes the answer to our [single-payment question](pursemeter.md).

Suppose the two calibration beams put 5% of their combined energy in the wrong pads. Call a launch shared when both pads get at least a quarter of a nonzero total. For a balanced test beam at most **25⅓% of its energy** can belong to shared launches in the one-qubit model. If every launch pays the same, that is also the maximum fraction of launches. Let the payment be half a unit or one and a half units with equal probability. Now the fraction can reach **50.22%**. The small flashes use a quarter of the total energy, with a little left for sharing large ones.

![Sorting the launch totals from smallest to largest, and the largest count allowed by a measured spread](lightestfirst.png)

**Perfect darkness answers a different question.** No launches can split at all. Yet the active pad could receive a uniformly random amount between zero and twice the mean. It could instead receive a hundred units once in a hundred starts, leaving all other starts empty. A dial measuring only the mean misses this completely.

## One instrument and two kinds of probability

The fixed instrument sees one unknown qubit. It gives two nonnegative deposits $A,B$ in the same units, possibly both zero. For light of common angular frequency $\omega$ one can divide both energies by $\omega$ to use action. Denote by $S=A+B$ the total and set $r=(A-B)/S$ on nonempty launches, zero otherwise. Fix $0<a\le1/2$, $u=1-2a$ and $k=1-u^2$. Use the event indicator $H=\mathbf 1\{S>0,|r|\le u\}$.

Use the pole and opposite balanced probes $+,-,x,y$ of [81O](pursemeter.md). With the same positive operator measure throughout, allow any nonnegative finite-mean weight $W$ of the outcome, zero on empty launches. Define

$$
 s_j=\mathbb E_j W,\quad
 \Gamma=\tfrac12(\mathbb E_+ Wr-\mathbb E_- Wr),\quad
 C=\frac{2\Gamma}{s_++s_-}.
$$

Assume $s_x>0$ and take the absolute contrast for a two-sided theoretical bound. The weight for the physical interpretation is $W=S$. For this choice, $C=1-2d$ with $d=(\mathbb E_+B+\mathbb E_-A)/(s_++s_-)$, the wrong share of aggregate energy for equally frequent poles. It is not the mean of per-launch ratios.

### Perfect poles

If both wrong means vanish, each nonnegative wrong amount is zero almost surely at its pole. Any event with $A>0$ has an effect whose minus diagonal is zero, hence supported on the plus ray by positivity. Similarly $B>0$ requires the minus ray. An event with both positive has zero effect. For the **pair of amounts**, the remaining singleton $(0,0)$ has a diagonal effect by normalization. Its probability includes every empty launch. Thus the pair law on any input of plus population $p$ is exactly $pP_++(1-p)P_-$. Additional tags that distinguish different kinds of empties could still carry coherence. We make the claim only for the two amounts.

Equivalently one may measure the pole and then draw an amount from the corresponding nonnegative law. A positive result at A occurs with probability $p\eta_+$ where $\eta_+=P_+(S>0)$, and likewise $(1-p)\eta_-$ at B. The empty probability is the remainder. Perfect mean energy at both poles does not set $\eta_\pm$. An independently powered random amplifier gives all the examples above. A passive source with known per-launch energy and no borrowing imposes another constraint.

### Noisy poles

The contrast numerator $\Gamma$ is the real part of the $y,x$ matrix element of $\int Wr\,dE$. Apply Cauchy–Schwarz to the effect density with amplitudes $\sqrt W y,\sqrt W r x$. Since $r^2\le1-kH$,

$$
 \Gamma^2\le s_y\mathbb E_x Wr^2
 \le s_y(s_x-k\mathbb E_x WH).
$$

Moreover $s_x+s_y=s_++s_-$ by the two decompositions of identity. Consequently $s_x s_y\le (s_++s_-)^2/4$. We obtain

$$
 \boxed{\frac{\mathbb E_x WH}{s_x}\le b=\min(1,(1-C^2)/k).}
$$

If $s_y=0$ then $C=0$ and the displayed result is trivial. Otherwise a stronger version uses $|\Gamma|/\sqrt{s_xs_y}$ for the contrast. **Equal gains on all inputs were unnecessary.** For any fixed real $t$ the linear form is

$$
 2t\Gamma+k\mathbb E_x WH-s_x-t^2 s_y\le0.
$$

There is a second route. Multiply each label score of [81P](fourtilts.md) by $W$ in its signed chord identity. The first three preparations contribute $t^2(s_++s_-)+(1-t^2)s_x-2t\Gamma-k\mathbb E_x WH$. When the two opposite mixtures have equal mean $W$ this gives exactly the same linear inequality, with the same additional nonnegative tilt terms and the same weighted error allowance. This route needs only the indicated equalities for the chosen $t$. It does not presume a qubit law for all records.

## Counting actual launches

Now set $W=S$ and let $Z=S/s_x$ on the balanced input. Its mean is one. Include empty launches in this distribution. Put $f=P_x(H=1)$ in this section. The energy budget is $\mathbb E_x ZH\le b$.

**Given the full distribution**, sort the positive values of $Z$ in increasing order. Include as many as their combined expected cost $b$ buys, breaking ties fractionally. Zero never counts. Equivalently,

$$
 f_{\max}=\inf_{\lambda>0}
 \frac{b+\mathbb E_x[(\lambda-Z)_+\mathbf1_{Z>0}]}{\lambda}.
$$

To see the upper bound, write $\lambda H=ZH+(\lambda-Z)H$. The cutoff rule gives equality by taking $\lambda$ at the last included size and randomizing on an atom if needed. Use limits for $b=0,1$. This is the usual [testing-region construction](lightestfirst-protocol.md) for ordinary and energy-weighted probabilities. It operates on a population distribution. A sample histogram alone has uncertainty.

**Given only $\operatorname{Var}_x Z\le V$**, the answer for $b>0$ is

$$
 f_{\max}=\frac{2b+V+\sqrt{V^2+4Vb(1-b)}}{2(1+V)}.
$$

Indeed if $f>b$ then $f-b\le-\operatorname{Cov}(Z,H)\le\sqrt{Vf(1-f)}$. The positive root is attained, for $0<b<1$, by sizes $b/f$ on the band and $(1-b)/(1-f)$ off it. Both are positive, have mean one and realize the variance limit. For $V=0$ they coincide. For $b=1$ a constant, always shared payment works. **At $b=0$ the answer is zero.** The upper root $V/(1+V)$ would require counting empty pulses as splits. For positive variance the discontinuity as $b$ tends to zero arises because arbitrarily small positive amounts qualify. A real instrument needs a noise floor. If it also requires $Z\ge z_{\min}>0$, then $f\le b/z_{\min}$ immediately.

### Can one measurement actually do this?

Yes, when only the pole contrast, normalized probe histogram and band are specified. Here is a simultaneous construction. Choose units so $s_x=1$, let $C\ge0$ by pole exchange, and let $\nu$ be the requested law of $Z$. Write $m=\nu(Z>0)$. On the positive part assign magnitude $v=u$ to the cheapest mass $f$ of cost $b$ and $v=1$ to the rest. Atoms may be divided. For $C>u$ give each sign the following effect in the $(x,y)$ basis, reporting total $Z$ and imbalance $\pm v$,

$$
 dE_{v,\pm}=\frac{d\nu}2
 \begin{pmatrix}1&\pm v/C\\ \pm v/C & v^2/C^2\end{pmatrix}.
$$

Here $d\nu$ denotes the allocated mass. The summed nonempty effect is diagonal with entries $m$ and $(m-kf)/C^2$. The cheapest proportion $b$ of positive launches costs at most $b$ of the energy, so $f\ge mb$. The second entry is therefore at most $m$. Give the positive remainder to the empty record. The total-energy operator has entries $1$ and $(1-kb)/C^2=1$ and no off-diagonal term. The signed-difference operator has off-diagonal $(1-kb)/C=C$, giving the prescribed contrast. Thus the desired fraction occurs in a **single fixed apparatus**, even with unit mean on every input.

For $0\le C\le u$ choose all positive outputs in the band. Use the two matrices with diagonals one and off-diagonals $\pm C/u$ multiplied by $d\nu/2$, and the remaining empty effect. At $C=u=0$ report equal shares for every positive amount. This completes the limiting cases. Extra information such as a histogram at the opposite input, bounds on available energy, or a restriction to a particular optical circuit may lower the optimum.

## Measurements and failures

For the half-or-one-and-a-half law the exact count is $.5+(19/75-.25)/1.5=.502222\ldots$. Variance .25 alone allows .503328. With 75% empty and 25% paying four, the histogram cap falls to .063333 even though the variance bound alone allows .857966. A separate linear program optimizes nonnegative rank-one effect weights over angles and amounts with the balanced histogram, unit mean operator and contrast imposed. The 1,024-direction maximum absolute discrepancy over all eleven cases was below .000019. Direct sampling gave .503066 of 500,000 balanced launches in the primary case, energy .253791 per launch in the band. Different complex isometries and fluctuating gains checked the upper inequalities separately. Seed 81017. The variance curve uses the proof, independently of these simulations.

An ordinary classical polarimeter on an intense pulse can report $A=p,B=1-p$ in mean units on every trial. This gives dark poles and all splits at the balanced point. The single-qubit restriction fails for that instrument. Conversely a projective measurement and a powered random multiplier can reproduce the ideal pole means and zero split rate with arbitrarily large payment fluctuations. None of these observations alone shows that the incoming field supplied the measured energy.

### A bounded test without a tail model

Use fresh interleaved pole and opposite balanced polarizations in the same spectral and spatial mode. Measure both prompt pad energies in independently chosen reference units. Check backgrounds, additional copies, leakage from the preparation, saturation, time windows and recovered energy separately. Fix $a=.25,t=.9$ and $W=\min(S,2)$ in these units. Keep the measured ratio on valid launches and set $Wr=0$ at zero. Average the four terms

$$
 t\mathbb E_+ Wr-t\mathbb E_- Wr+\mathbb E_x W(.75H-1)-.81\mathbb E_y W.
$$

The one-qubit prediction is at most zero. The ideal intense-wave example gives .74. The primary simulated meter gave .000503 with 500,000 starts per input. For $n=50{,}000$ independent launches per input the one-sided .01 margin is $\sqrt{(32t^2+4+4t^4)\log(100)/(2n)}$, about .0388. Reject the calibrated one-copy model only if the observed lower score clears the margin. Minimize each signed term over calibration intervals, including band uncertainty. Give missing or saturated outcomes the least favorable value in the corresponding range. Charge independently bounded input trace distances times each term's range, with separate uncertainty allocation for estimated tolerances. No clipping argument gives an upper confidence limit on an unbounded mean without extra tail information.

**Assessment.** The sharp count follows from a single geometric overlap, ordinary sorting and a constructive positive measurement. The usual quantum theory supplies this geometry already. A mean budget fails to determine the amount. The next issue is whether long-run conservation plus limited storage can force equal payments without assuming them on each trial.

Run `python3 -B LocalExchange/lightestfirst.py` in the [replay environment](README.md#replay). See the linked tables for the controls, independent optimizer and simulated releases.

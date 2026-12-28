# 31F · The exact half-period deadline on a single total-energy sector

[Reader's explanation](menu.md) · [Literature and frozen comparison](menu-protocol.md) · [Code](menu.py) · [Clock settings](menu-weights.csv)

## A restricted conclusion with unrestricted inputs

Use the independently randomized [30Z field test](../Absorption/unit-proof.md) and [31A energy and switch assumptions](pad-proof.md#state-at-the-boundary). In particular the prepared receiver starts empty, all work is accounted for, the energy is an additive sum of nonnegative terms at isolation, and the complete capture map preserves input energy spectrally. Denote by Q the projection onto one total unit $E_*=\kappa\omega$. Its probability exceeds $s=.62667914-.005=.62167914$ on the input coverage event. Here $\kappa=a A_0$ in the earlier notation. We need neither the numerical value of a nor a state supported exclusively on Q.

Let F denote exactly one pre-existing mark and D the energy of that pad. The target G is F inside Q with $D>.99E_*$. On Q the ratio $v=D/E_*$ lies in [0,1]. Require the clock effects to be functions of the marked pad's energy on Q, preserving the flags and not mixing Q with its complement. The [controlled local evolution](advance-proof.md#what-is-actually-controlled) has this property when D commutes with the total energy. Control that also advances a leaking ancillary system need not test D. We do not assume local conservation at each lamp as in 31D. The marked pad is checked directly, so global spectral balance suffices.

## Which settings work?

Take first a general integer $K\ge2$, with tolerance $1/K$. Each tick is $\pi/\omega$. At tick j the ideal alarm probability is $(1-\cos(jx))/2$, where $x=\pi(1-v)$. Thus on the bad single-flag portion of Q we need a cosine average nonpositive for $x\in[\pi/K,\pi]$. Choosing a time independently with probabilities $p_j$ gives a polynomial $P(x)=\sum p_j\cos(jx)$. The following is the relevant [Gilbert–Smyth sign extremum](menu-protocol.md), expressed in clock terms.

**Sufficiency.** Set $\alpha=\pi/K$, take $j=1,\ldots,K-1$ and set $p_j=\tan(\alpha/2)\sin(j\alpha)$. The sine sum is $\cot(\alpha/2)$ by the geometric series. Multiplying the cosine polynomial by $2(\cos x-\cos\alpha)$ and shifting the indices cancels all interior terms. The two boundary terms give

$$
P(x)=\frac{(1-\cos\alpha)(1+\cos Kx)}{2(\cos x-\cos\alpha)} .
$$

At $x=\alpha$ the value is zero by continuity. On $[\alpha,2\pi-\alpha]$ the denominator is nonpositive and the numerator is nonnegative. This proves the alarm bound. Symmetry gives mean tick K/2. At K = 100 the mean and latest times are 25 and 49.5 periods.

**Necessity, even allowing zero delay.** Suppose the last tick is $n<K-1$, let $m=n+1$, and evaluate P at the m odd multiples of $\pi/m$ in one circle. Every sample lies strictly inside the extended nonpositive arc $[\pi/K,2\pi-\pi/K]$ by evenness and periodicity. Their average is the constant coefficient $p_0\ge0$ since all harmonics up through n sum to zero. Thus every sample must vanish. Each is a local maximum and hence a double zero or higher. Multiplying by $e^{inx}$ turns P into an ordinary polynomial in $e^{ix}$ of degree at most 2n, yet it has at least $2m>2n$ zeros with multiplicity. This contradicts $P(0)=1$. At n = 0 a constant one is already impossible.

The result fixes the **latest half-period tick**, not the number of distinct times for arbitrary controllers. In fact for K = 100 choose the 50 weights from the same formula with K replaced by 51. Use delays $j(100/51)\pi/\omega$ instead. On the required deficit interval the new angle runs from $\pi/51$ to $100\pi/51$, covered by the nonpositive arc through $101\pi/51$. The latest time is only $2500/51=49.0196\ldots$ periods. This is a counterexample to any unrestricted claim about the 49.5-period deadline. We do not know the shortest possible deadline for arbitrary times on this finite band. Whole-period ticks alone fail completely at v = 0.

## Calibration and coherence

For the main half-period design assume the actual relative phase at each setting deviates from $jx$ by at most .010 radians for every component on Q. The absolute derivative of the alarm probability with respect to this phase is at most 1/2. Independent settings drawn with total variation error at most .0025 change a probability by at most .0025. Thus every bad single mark within Q has alarm probability at least $.5-.005-.0025=.4925$. Use the slightly smaller $\eta=.49$. Phase errors may be setting dependent within that envelope. Coherent mixing of energies or an uncontrolled shift of the conditioning flag is outside it.

A controller rounding the cumulative setting probabilities to multiples of $2^{-16}$ by nearest rounding incurs at most $99/(2\cdot 2^{16})<.00076$ total variation error, allowing additional checks of the random choices. The time tolerance is demanding. With perfectly tracking compensation, $|\omega\Delta t|\le .010$ suffices on Q. If only the fractional clock rate is wrong, the longest tick requires a relative error no larger than $.010/(99\pi)$, about 32 parts per million. Check the pad and reference separately against a common clock over the full gain range. Known offsets, trigger delay, loss of coherence, leakage into phase-sensitive modes, timing tails and setting disclosure require independent measurements or explicit error allocation.

Assign $Z=1$ on $F^c$, and $Z=A/\eta$ otherwise, where A is the alarm. The effective score operator is positive everywhere and at least $Q-G$ on Q. By block diagonality it is at least $Q-G$ on the complete space. Thus

$$
P(G)\ \ge\ P(Q)-E[Z]\ >\ s-E[Z].
$$

No projection onto Q is performed on a launch. A three-unit alias can have zero alarms, but cannot reduce the contribution from Q under these assumptions. If the effect is allowed to mix sectors, verifying its diagonal blocks is insufficient. For example on a bad Q vector and an outside vector, take the alarm projecting onto their normalized difference. Both diagonal responses equal .5. A coherent state with positive amplitudes $\sqrt{.65},\sqrt{.35}$ gives mean score .0470 despite .65 bad weight. This [operator control](menu-controls.csv) invalidates the argument from the sector weight alone. It does not assert that this particular state would pass all field checks. A complete dephasing between sectors would also remove the offending terms if physically justified.

## Comparison, errors and reproducibility

Use the same pre-capture ensemble and flag logic as [31E](advance-proof.md#forecast-and-verification). Record all receiver launches, local marks and times, setting, outcome and misses. Inspect unconditional records before any coincidence analysis. Include bad gates and failures in a worst-case additional .004 allowance on the score mean. Verify reset, clock independence and stability and the switched preparation assumptions. With 16,384 independent launches challenge $E[Z]\ge.130$ for a sample mean below .095. Passing under these assumptions supports $P(G)>.49167914$. The conventional quantum output and a classical wave with exactly the postulated frequency responses give the same clock interference law. They do not derive the source or control from a geometric distance.

At the [nominal forecast](menu-model.csv) the mean is .06533555, compared with 1.40092 for .015 loss on each nominal capture. For power only, assume the same .010 phase budget on the vacuum as well. A matched branch has alarm at most $.010^2/4$, and all the other single flags have alarm changes bounded by .0075. Weighting by the forecast populations gives at most .000194 upward drift in the score before the .004 additional allowance. [Hoeffding tails](menu-test.csv) with width $1/.49$ give size below .000521 and miss below .00608. The 30Z and 31F joint false certification probability is below .00433 excluding external calibration failures. Across the alternative 30V–31F designs the union remains below .00728 under their respective conditions. All other numerical options are diagnostics. Results at other settings have no separate discovery threshold.

[Replay](README.md#replay) uses menu.py and menu_plot.py. [Trigonometric identities](menu-data.csv) agree within $2.9\times10^{-15}$ on both grids, including K = 37 and 101. [Coherent two-port calculations](menu-direct.csv), seed 3106002, agree with weighted sums within $10^{-15}$. [Simulations](menu-sample.csv) at 16,384 and 131,072 launches on each of the two devices meet simultaneous 99% Hoeffding bands, seed 3106001. [Other schedules](menu-options.csv) report sampled minima. The fixed-time minimum is exactly zero between samples. The 98-tick sine design fails at a 1% deficit, reaching only .4938. Equal probabilities on all 99 ticks dip below .439.

**Failed optimization shortcut.** [Discrete linear programs](menu-opt.csv) use all nonnegative weights including a possible zero-delay choice. At K = 100 with latest tick 98, even the coarse problem requires a positive maximum cosine. With latest tick 99 the optimum on both design grids is zero to the stated tolerance. Nevertheless the solver's [returned weights](menu-lp.csv) at four subdivisions per unit error violate the continuum cosine ceiling by at least .0061 on a denser check. At 24 subdivisions a violation above .00013 remains. The linear feasibility residual is small in both cases. A finite angular test grid can miss small positive arcs. The exact sine identity covers them. These are simulations and proofs only.

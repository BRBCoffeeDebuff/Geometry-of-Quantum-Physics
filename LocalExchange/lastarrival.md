# 73H · When to stop listening for a delayed pulse

[Index](README.md) · [Prior work and test design](lastarrival-protocol.md) · [Program](lastarrival.py) · [Data](lastarrival-data.csv) · [Optimization](lastarrival-steps.csv) · [Controls](lastarrival-cases.csv) · [Late pulse](lastarrival-tail.csv) · [Power](lastarrival-power.csv) · [Trials](lastarrival-trials.csv) · [Replay](README.md#replay)

**A detector with half a second of listening time per launch can do better than always listening for the first half second.** Flip a fair coin. On heads, listen from launch to a random time uniformly distributed between zero and two seconds. On tails, skip the observation and record zero. This spends half a second on average. It still needs the ability to run for two seconds.

Suppose the sum of all photon delays averages at most one tenth of a second per launch, including empty launches. If 10% contain any photons, the proposed gate catches at least a quarter of those nonempty launches before efficiency losses. A fixed stop at half a second could miss every photon. Just let all nonempty pulses arrive at the one-second mark.

![The gate is most likely to be open early, with a steadily decreasing chance of listening later. The second panel compares the best randomized schedule with a single fixed cutoff.](lastarrival.png)

This is the [known continuous General Lotto game](lastarrival-protocol.md) in the language of a receiver. There is a serious limitation. Watching finitely many pulses does not establish the assumed bound on mean delay. It must come from the apparatus or another physical constraint.

## Precise version

Use the [73G optical counter](movinggate.md) with constant efficiency $\eta>0$ and arbitrary photon number. All outgoing modes are observable in arrival time $t\ge0$ relative to a calibrated start. Assume an ideal time-of-arrival model with a joint symmetric detection distribution in each photon sector. Equivalently in the traveling-wave envelope model the one-photon gates multiply by time indicators. For a times list $t_1,\ldots,t_n$ the click probability in set S is $1-(1-\eta)^{\#\{i:t_i\in S\}}$. Integrate against the full distribution. A coherent pulse instead gives threshold probability $1-\exp(-\eta\int_S I(t)\,dt)$ in mean photon units. Neither law follows from a shortest path.

Write $q=1-a$ for the probability the field is nonempty. The physical premise is
$$
 \mathbb E\sum_{i=1}^n t_i\le B.
$$
Count an empty launch as zero. This differs from the mean of the observed timestamps, which can be biased by censoring. Assume the schedule is independent of the launch with mean open time at most $L>0$. This counts the time programmed in the absence of a detection. Fix $R\ge L$ **before** drawing data. Open with probability $L/R$, and when open, stop at a uniform time on $[0,2R]$. Otherwise never open. Mean open time is L, maximum is $2R$. The gate is open at t with probability $w(t)=(L/R)(1-t/(2R))_+$.

On a nonempty launch choose the first photon mathematically. Its delay is no greater than the sum of all delays. Success on that photon suffices for a click. Therefore the pooled click rate c obeys
$$
 c\ge\eta\frac L R\left(q-\frac B{2R}\right),\qquad
 \boxed{q\le\min\left(1,\frac{R c}{\eta L}+\frac B{2R}\right)} .
$$
This uses the randomized Markov argument. The same estimate holds under the weaker premise that the unconditional delay of the first photon, set to zero on empty trials, has mean at most B. All terms in the box are dimensionless. If B is zero we can choose $R=L$ and a zero-delay photon is always in the open gate. If efficiency or the time budget vanishes there is no inference from counts alone.

### Sharpness and dependence on a design value

Choose a particular nonempty fraction $q_*>0$ to challenge. Put $\mu=B/q_*$ and $R=\max(L,\mu)$. At $q=q_*$ the sharp guaranteed fraction of nonempty launches covered before efficiency losses is
$$
 v(L,\mu)=
 \begin{cases}L/(2\mu),& L\le\mu,\\
 1-\mu/(2L),& L>\mu.
 \end{cases}
$$
The preceding proof attains this guarantee. For the reverse inequality allow arbitrary random observation sets with holes. Their open probabilities obey $0\le w\le1$, $\int_0^\infty w\le L$. It suffices to challenge them with single photons.

* If $L\le\mu$, a uniform arrival on $[0,2\mu]$ has coverage at most $L/(2\mu)$.
* If $L>\mu$, put probability $1-\mu/L$ at zero and the rest uniformly on $[0,2L]$. Coverage is at most $1-\mu/L+(\mu/L)/2$. For $\mu>0$, replace the atom by a narrow initial packet of mean $\epsilon<\mu$ and the uniform weight by $(\mu-\epsilon)/(L-\epsilon)$ to approach the same upper limit with ordinary pulse densities.

These arguments extend Hart's deadline comparison directly to arbitrary listening sets with a cost in open time. The extremizers require a sufficiently rich arrival model. A strictly band-limited source or a switching time constraint can change sharpness. A fixed stop at L guarantees only $(1-\mu/L)_+$ by ordinary Markov, with limiting equality from arrivals at zero and just beyond L, or a pulse entirely beyond L. The optimal random gate depends on the **specified challenge**. Inverting the bound on an observed count uses the actual R. Optimizing R retrospectively would silently change the experiment.

### What the instrument would measure

Set $B=.1$, $L=.5$, $q_*=.10$, $R=1$ in common time units. With $\eta=.8$ the least click rate at the target is .02. For the simulated case put the nonempty weight in one photon uniform over $[0,2]$. The source and the reversal are as in [73F](blankmode.md), encoding the residual in that temporal mode. The fixed gate happens to give the same rate for the uniform case, but fails on the concentrated case above. Equal counts in this comparison cannot identify the schedule.

As in [73G](movinggate.md), split .001 across one-sided exact binomial limits on clicks, acceptance and joint return. Use efficiency floor .78, raise the click upper limit by .0005, lower acceptance by .002 and raise the joint return upper limit by .003. Clip probabilities. With $q_U$ from the box, reject the specified model if $F_U<(1-q_U)\max(0,p_L-q_U)$. Include skipped gates, misses and failures in all denominators. Test clock offsets, switching delays, uniform efficiency, all spatial channels and independence of the gate from the source. This is one fixed design. Preallocate error across additional confirmatory choices of R or sample size.

[Simulation](lastarrival-trials.csv) at 100,000 launches per arm gives 2,017 clicks and 93,004 acceptances. The inferred $q_U=.106992$ gives a .730716 minimum return. The intact model yielded 74,728 joint returns. An escaped copy yielded 37,160 and upper limit .37982. The [sufficient power bound](lastarrival-power.csv) exceeds .998 at 1,000 per arm against the complete-copy control using adverse biases, nominal efficiency .8 and the independent binomial quantiles of 73G. This assumes B is valid. No real device was tested.

### Can we check the delay premise by waiting?

Replace a probability $\epsilon$ of empty launches by a photon at time D beyond the largest listening time. All gate outcomes are unchanged. The new mean increases by $\epsilon D$. Even with complete uncensored timing on N independent trials, the two samples can be coupled to coincide with probability at least $(1-\epsilon)^N$. With $\epsilon=10^{-9}$ and $D=10^{12}$ time units the increase is 1,000, yet 100,000 launches miss it with probability above .99989. See [the tail table](lastarrival-tail.csv).

More generally mix any base law with probability $\epsilon$ of a single delayed photon. Suppose a purported distribution-free upper confidence limit on the mean is finite with probability exceeding its allowed error on the base law. Choose a finite threshold C above the reported limit on a set of probability still exceeding that error. Choose $\epsilon$ so small that the probability of that set times $(1-\epsilon)^N$ still exceeds the error. Now take D so large the mixture mean exceeds C. This violates coverage even if every individual distribution has finite mean. The failure is in the proposed calibration, independent of the clock precision.

### Independent optimization and controls

[Program](lastarrival.py), seed 73008, compares explicit gate sampling with the analytic mean cost and [deterministic photon times](lastarrival-cases.csv). The informed source can place a photon .01 after the announced stop, including a skipped gate interpreted as a zero stop. An omitted polarization also invalidates the guarantee.

[Linear programs](lastarrival-steps.csv) allow a different open probability in every time bin of width h, zero after time 6. For a fixed schedule the adversary can move each arrival to the left edge without increasing its delay. Minimize coverage over such probabilities under the mean constraint. The dual maximizes z with $w_i\ge z+b(\mu-t_i)$, $b\ge0$, including the uncovered tail edge. Optimize the schedule under its time budget and solve the opposing problem independently. Rounding the optimal continuous gate down to its right-edge values loses at most the effect of replacing $\mu$ by $\mu+h$ in this grid range. It stays within budget and the largest required endpoint is below 6. At $L=1,\mu=1$, 32 and 2,048 bins give .45791 and .49927 approaching .5. Duality errors are below $10^{-9}$. The bins have no statistical interpretation.

**Decision.** The game supplies a sharp timing design under an external moment bound. It does not explain why light or the apparatus obeys that bound. Timing data alone cannot generally certify it. The more direct alternative is to check whether the emitter can still send anything after a finite stop.

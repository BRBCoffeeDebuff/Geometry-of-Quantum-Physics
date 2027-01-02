# 90L · A layer that fills and a thermometer

[Index](README.md) · [Prior work and test design](hotlayer-protocol.md) · [Program](hotlayer.py) · [Data](hotlayer-data.csv) · [Words](hotlayer-words.csv) · [Integrator](hotlayer-ode.csv) · [Controls](hotlayer-controls.csv) · [Counts](hotlayer-law.csv) · [Balance](hotlayer-ledger.csv) · [Traces](hotlayer-path.csv) · [Leaks](hotlayer-leaks.csv) · [Replay](README.md#replay)

**One thermometer suffices.** Suppose an absorbing layer fills quickly. Once full, adding much more light barely increases the heat released each second. When the light vanishes the layer empties. A slowly cooling thermometer behind it can then measure approximately how long the light was present. A pulse with a dark interval can leave less heat than a uniformly illuminated pulse of exactly the same energy.

This gives a physical mechanism for the [ten-window example](everytable.md) without a clock that checks ten separate times. In the model below one threshold on the temperature suffices for all 256 possible lists of count flags at the eight ports. Passivity, cooling and a single threshold therefore do not imply the [convexity of the silent signals](threequiet.md) used in our shortest test.

![Equal light energies with different heat histories, and the incoming energy at a fixed temperature crossing](hotlayer.png)

There is also a warning for the action question. With the same trip temperature, the [worked examples](hotlayer-ledger.csv) use about 247 and 949,000 units of incident energy before the flag appears. Both readings show 9.4 units of stored heat. The apparatus supplies that number.

## Energy accounting

Use a slot of duration $\Delta$ as time unit and $S=P_s\Delta$ as energy unit, where $P_s$ is a saturation power. Write $u=t/\Delta$, $p=P/P_s$ and $h=H/S$ for time, incident power and stored heat in those units. A layer of capacity $aS$ has filling fraction $x$. Consider the lumped equations
$$
 a x'=p(1-x)-x,\qquad h'=x-g h,\qquad
 a=\tau_a/\Delta,\quad g=\Delta/\tau_h .
$$
The upper and lower boundaries point inward for $0\le x\le1$, $p\ge0$. The layer absorbs fraction $1-x$ and releases energy to heat at power $P_s x$. Transmitted and bath powers are $P_s p x$ and $P_s g h$. Thus
$$
 (ax+h)'=p-px-gh .
$$
All the outgoing terms are nonnegative. This is a phenomenological passive energy budget based on the [known saturation equation](hotlayer-protocol.md). It specifies neither a chemical material nor the energy needed for an electronic latch. An ideal nonloading comparator reports whether $h$ ever reaches 9.4 during the ten slots. Clearing its flag is a separate operation.

A **linear** alternative with the same relaxation times has $a x'=p-x$ and $h'=x-gh$, with $x$ now unbounded and no transmitted power. At any time the field-dependent heat is an integral of squared amplitudes against a nonnegative kernel, the convolution of two causal decaying exponentials. Any fixed residual heat adds an offset. The field may already have passed through a complex linear filter. A subthreshold condition at time $u$ is a ball under a weighted norm, pulled back through the filter. Silence over the whole gate intersects those convex phase-invariant regions. This establishes the [90G comparison](threequiet.md) for that linear uptake law. Its positive kernel and the first-crossing rule do the work. Passivity alone says less.

## Finite rates give a strict separation

Use $a=0.01$, $g=0.002$, initial $h\le0.04$ and any filling in $[0,1]$. For one constant-power interval,
$$
 x(u)=y+(x(0)-y)e^{-r u},\quad y=p/(1+p),\quad r=(1+p)/a .
$$
When every slot has $p\ge100$, the integrated release in each is at least $(100/101)(1-a)$ even if it starts empty. At the end of ten slots
$$
 h(10)\ge 10 e^{-10g}(100/101)(1-a)>9.60 .
$$
When one slot is dark, the other nine release at most nine units in total and the dark slot at most $a$, including any leftover filling. Since heat loss can only reduce the reading, at **every** time $h\le9+0.04+a=9.05$. This covers a dark slot at the very beginning or end. An extra $0.1S$ of leakage into that slot can add at most 0.1 to the bound by the layer balance. The strict inequalities leave room for timing or amplitude errors that meet these same energy conditions.

For repetition, after the gate $h\le10.04$. During a blank period $v$, its upper bound is $e^{-gv}(10.04+a/(1-ag))$ from the two exponential solutions. Waiting seven heat lifetimes suffices to restore $h<0.04$. That costs 3,500 slot lengths for a ten-slot signal. A continuously monitored comparator left on after a missed gate cannot be lifted to threshold by the remaining layer energy in the dark-slot case.

### Applying this to the entire count table

Take [90J's fixed-integrated-coherence pulse construction](everytable.md#statement-and-construction). Each desired click has every slot energy at least $B$, while each miss has a zero. For the four tested coherence matrices the smallest guaranteed $B$ is $4.125\times10^{-7}$ in the original input energy units. Use $S=4.125\times10^{-9}$ throughout, with the same two rates and trip level. Rectangular time slots turn each positive lower bound into $p\ge100$. The recovery law never reads the chosen route.

The [four-outcome table](hotlayer-law.csv) follows by using the waveform weights of 90J. They were fitted to the [ordinary matched photon predictions](threequiet-records.csv) including loss and dark counts. There is no difference in gate-flag probabilities at any sample size. These are jointly designed classical inputs with an extreme dynamic range. They are no model for verified independent single-photon sources or separate noise calibrations. Unresolved material noise, finite optical bandwidth or imperfect cancellation may make the construction impractical.

## A direct way to break the example

Use calibrated flat pulses at $100P_s$ for ten intervals. Compare a pulse of the same total energy with one blank interval and $1000P_s/9$ in each of the other nine. The saturated model predicts a count on the first pulse and none on the second. The linear comparison crosses on both at this threshold. Scan the position of the gap. Independently measure the layer response, cooling time and threshold, minimum bright power, leakage into the dark slot and pretrial heat. The sharp model supplies bounds on individual triggers, so one verified reading on the wrong side, with heat error below $0.1S$ and the stated input conditions, refutes that deterministic specification. A probabilistic detector needs its own error law. This is a calibration proposal for an analogue.

## Where the fixed amount entered

The heat at first passage is fixed by continuity and the chosen threshold. The layer inventory, bath losses and transmitted light belong to different accounts. In units of $S$, the total energy absorbed to the first crossing in the two worked cases is 9.50273 and 9.49948. Even these are unequal. For a narrow band of angular frequency $\omega$ the action corresponding to the threshold would be $9.4S/\omega$. Holding apparatus parameters fixed while doubling the frequency halves that action. To make a common step one would need to explain why the threshold tracks $\omega$ and why the rest of the energy budget leaves a definite individual deposit. The model has neither property.

## Reproduction and decision

Run **python3 -B LocalExchange/hotlayer.py** in the [pinned environment](README.md#replay), seed 90012. The program constructs the waves by a positive matrix square root and a two-dimensional unitary completion. All 1,024 words pass, including the complex case, with minimum terminal heat on the intended hits above 9.82. Exact propagation agrees with separate implicit Radau integration to $10^{-7}$ or better. Energy residuals relative to input plus one unit are below $10^{-9}$. The [broken controls](hotlayer-controls.csv) report terminal flags separately. Linear uptake at this gain and overly fast cooling both reduce the number of distinct terminal words to one. Slow layer release leaves only two.

**Decision.** A smooth passive absorber with one heat store is enough for the classical imitation. Its continuous absorption and externally chosen threshold leave the quantum of action unexplained.

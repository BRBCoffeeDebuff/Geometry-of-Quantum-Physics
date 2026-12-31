# 61I · How much of a pulse survives the gate?

[Index](README.md) · [Prior work and test design](remaining-protocol.md) · [Program](remaining.py) · [Data](remaining-data.csv) · [Controls](remaining-tests.csv) · [Replay](README.md#replay)

A counter can be ready to make another comparison while a trace of the last pulse is still present. If both possible settings start with the same stored signal and the next contribution simply adds to it, the larger signal stays larger. Erasing the old contribution is unnecessary for that particular comparison. Predicting the **actual rates** of the next clicks is a different problem.

For the [61H example](memory.md), an ordinary time-independent response that always respects the optical ordering must leave at least **13.26% of its area after 100 ns**. To get below one part in a thousand takes more than 341.92 ns. Those are statements about a normalized impulse response. They give neither a probability of a false click nor an energy required to clear a memory.

![Responses at different closing times on the left. On the right, a reset clears the earlier pulse before the delayed pulse has arrived.](remaining.png)

## Sharp remaining area at any chosen time

Assume the causal nonnegative response $k$ of unit area in [61H](memory.md). With filtered throughput at most $0<w<1$ and every additional lag between zero and $D>0$, assume $k(t+\tau)\ge w k(t)$ for every allowed shift, almost everywhere in time. This protects every pointwise monotone decision for all time. Define $K(H)=\int_H^\infty k(t)\,dt$. Write $H=(n+r)D$ with integer $n\ge0$ and $0\le r<1$. Then

$$
\boxed{K(H)\ge \frac{w^{n+1}}{w+(1-w)r}.}
$$

Rescale time to set $D=1$ and let $h(s)=\sum_{j\ge0}k(j+s)$ for $0\le s<1$. This folded density has area one. As in [61H](memory.md#the-fastest-protected-response), $h(t)\ge w h(s)$ for almost every $s<t$. Integrate over $0<s<r<t<1$ to get

$$
r\int_r^1 h(t)\,dt\ge w(1-r)\int_0^r h(s)\,ds .
$$

Consequently $\int_0^r h\le r/(r+w(1-r))$. The largest-delay comparison gives $k(j+s)\ge w^j k(s)$, hence $k(s)\le(1-w)h(s)$. Thus $K(r)=1-\int_0^r k\ge w/(w+(1-w)r)$. Integrating the shift inequality $n$ more times proves the result, including $r=0$.

**Attainment.** Use the [staircase in 61H](memory.md) with first drop at $rD$ instead of the mean-optimal point. Within the first block take constant heights proportional to $1,w$ before and after the drop, then multiply by $w$ each period. Normalize to area one. Every bound above is an equality. At a whole number of intervals any such breakpoint works. For $0<r<1$, equality forces equality almost everywhere in the rectangle comparison, which fixes a two-level folded density with its jump at $r$. Two distinct interior fractions cannot have a common exact optimizer. The lower envelope in the figure is therefore a collection of optima for different horizons.

For the exponential with decay time $D/(-\log w)$ the tail is $w^{H/D}$. At $w=0.98,D=1$ ns the optimal and exponential times for area 0.001 are 341.92153 and 341.92226 ns respectively. Both give about 0.00099843 at 342 ns. This difference offers little reason to abandon the simpler response.

## What changes when a clock clears the receiver?

For an open input $x$ confined to one gate starting at time zero, take output $y_O=m+k*x$. For the filtered setting use $y_F=m+k*x_F$ with $x_F(s)\le w x(s-\tau)$ and a common pre-existing contribution $m$. The old contribution may vary with the entire past. Condition on that past, including the local detector state, before choosing fresh settings. The common term cancels from the comparison. Within the gate it suffices for the shift inequality to hold only for the impulse ages that can be compared there. In particular, cutting off the stationary kernel after the longest observed age is invisible within that gate. A clocked reset at the end is a time-dependent operation and can clear that stage before the next gate. The infinite-time lower bound on remaining area does not prevent it.

If all possible arrivals are inside the current gate, a scheduled reset after it preserves the within-gate comparison. For pulses supported through $U$, a closing time greater than $U+D$ leaves room for both inputs. Readout and recovery can require more time. If a reset separates the possible arrivals the **cross-gate** comparison can fail. In the figure a unit impulse would arrive at 5.5 ns through the open path and at 6.5 ns through the filtered path. Clearing the stage at 6 ns leaves a later response of zero or 0.98 in relative units. A later observer cannot infer what was stored before the reset. A common early readout still obeys the ordering. Assigning the late signal to a new pump as if it were a fresh preparation changes the benchmark.

Uniformly choosing the settings after fixing the old state permits the [61E signed test](open.md#independent-calculations-and-failure-conditions) by conditioning on each past, as in the [memory literature](remaining-protocol.md). This argument does **not** permit the choice to change $m$, light left in the analyzer to be rerouted, or two coherent amplitudes to be added before squaring. Even a 0.01 excess of initial signal on the filtered path breaks the comparison at equality in the [numerical control](remaining-tests.csv). Past-dependent dead time can change the source's predicted click table even if the one-sided null still holds. The conventional quantum benchmark of [61E](open.md) applies to independent binary measurements with the specified recovery. With physical afterpulsing or dead time, use a multi-gate detector model and re-evaluate power.

## What could be checked?

Send isolated short pulses into the common stage in its linear regime and integrate its output before and after 100 ns with any active reset disabled. Verify the unit area, instrument bandwidth, signs, time origin, pulse duration, response to a second pulse, missing late signal and the same normalization for both paths. With absolute uncertainty at most 0.002 in the late fraction, a reading below 0.1306 would contradict the full-time premises at $w=0.98,D=1$ ns, provided those calibrated comparison requirements apply. This threshold uses the most favorable error direction and a deterministic uncertainty budget. Testing a weaker attenuation requirement or a shorter delay range requires recalculating it. A larger tail alone establishes no such ordering. Digitizing only threshold clicks cannot supply this analog measurement.

For the original all-pump comparison retain the 20 million trials, product threshold 200 and signed bias ceiling $10^{-5}$ only with the specified conditional premises. Do not discard the first trial after a reset or any anomalous late gates. The stationary tail alone gives no bound on the bias from a past state that changes with the new setting.

## Checks and assessment

The [program](remaining.py) minimizes tail area by linear programming over four freely varied blocks of bin masses. The fourth repeats with factor $w$ indefinitely, including its full mass in the normalization. This restricted comparison contains the exact optimizer at grid cuts. It uses 4, 12, 36 and 72 bins per $D$, two transmissions and five cuts at each resolution. Agreement is within $10^{-8}$. An independent time recursion tests 300 random pulses with and without clocked reset and common old signals up to 200, seed 611921, tolerance $10^{-9}$. It retains the straddling and unequal-history failures. [Curves](remaining-data.csv) and [checks](remaining-tests.csv) are calculated values.

**Decision.** The time inequality gives a sharp cost in remaining response area. A common past cancels in this additive model. No work or heat of the scheduled reset has been specified. [54F](../OpticalStates/blankprice.md) already rules out a general inference from an ideal reset to a unique energy payment. The next question is whether the signal can really be treated as a sum of powers when the receiver itself stores phase.

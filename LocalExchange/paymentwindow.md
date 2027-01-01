# 77S · How long can a payment take?

[Index](README.md) · [Prior work and test design](paymentwindow-protocol.md) · [Program](paymentwindow.py) · [Data](paymentwindow-data.csv) · [Examples](paymentwindow-examples.csv) · [Optimization](paymentwindow-checks.csv) · [Mesh](paymentwindow-mesh.csv) · [Sampling](paymentwindow-samples.csv) · [Trials](paymentwindow-trials.csv) · [Replay](README.md#replay)

**A mark on the clock need not be the moment the whole payment changes hands.** Imagine a flat pulse bringing two action units in one microsecond. The meter flashes at .10 and .30 microseconds. Paying a whole unit instantly at each flash requires a store of at least 1.60 units. Allow each payment to spread within 120 nanoseconds either side of the mark. A store of **1.16 units** now suffices, even with a limit of ten units per microsecond on the combined transfer rate.

![Left shows one schedule for two payments. The white line at right separates the possible and impossible pairs for capacity 1.25.](paymentwindow.png)

Why 1.16? The second payment must finish by .42 microseconds. Only .84 unit has arrived by then. The rest must have been available at the start. The plotted schedule works even though the first payment starts just before the incident pulse. The model grants a prefilled store and full knowledge of the schedule. A meter forbidden to begin early would face a stronger restriction.

A second example runs the other way. Flashes near opposite ends of the pulse put a long interval between the payments. At .02 and .98 microseconds the capacity must reach 1.44. If the device can throw away surplus action between the payments and end with less than its initial fill, .72 suffices. A long quiet stretch tests the assumption that the store cannot discard action.

## An exact capacity rule

Use a fixed angular frequency $\omega$ and a proposed action unit $J_*$, so the energy assigned to each mark is $\omega J_*$. Work in units of $J_*$ for the rest of this note. These are calibrated inputs. Neither a phase turn nor a voltage pulse establishes that this amount was transferred.

On a padded interval $[0,T]$ take absolutely continuous nondecreasing $A(t)$, the incident action, and $R(t)$, the integral of the **maximum aggregate payment rate**. Both start at zero. Each of $n$ marks requires one nonnegative, divisible unit of payment in $[a_i,d_i]$. The starts and deadlines are each in nondecreasing order, with $a_i\le d_i$. Overlap and equality are allowed. Payment may be interrupted. There is no extra per-mark rate constraint. The store has initial fill $c$ and capacity $B$. There is no other source, loss, leakage or auxiliary use. We ask whether **any** schedule fits, allowing knowledge of all times and optimizing $c$ separately on every launch.

Write $D(t)=\#\{i:d_i\le t\}$ and $E(t)=\#\{i:a_i<t\}$. At the instant of release a continuous transfer has not yet paid anything on that job. At a deadline it must already be complete. For two functions define
$$
M(F,G)=\sup_{s,t\in[0,T]}[F(t)-G(s)-(R(t)-R(s))_+].
$$
This measures the largest demand at one time that cannot be reached from the allowance at another. It tests both time orders.

* If $M(D,E)>0$ the allowed rate cannot meet the deadlines with **any** store.
* Otherwise put $p=M(D,A)$, $q=M(A,E)$ and $z=M(A,A)$. The exact criterion is
$$
\boxed{B_{\min}=\max\{p+q,z\},\qquad p\le c\le B-q\quad(B\ge B_{\min}).}
$$

Here $p$ pays early deficits, $q$ provides empty space before later payments can begin and $z$ handles a burst that even a continuously active meter cannot process fast enough. They are all nonnegative by the endpoints. In the [burst example](paymentwindow-examples.csv) the first two require only .8 but the burst requires 1.8. When no light arrives a precharged store can still pay. When nothing is paid it must retain the entire input. When $A(T)=n$ the store ends at its starting level automatically.

### Proof and construction

Cumulative payment $Y$ must stay between
$$
L(t)=\max(D(t),A(t)+c-B),\qquad U(t)=\min(E(t),A(t)+c).
$$
It satisfies $Y(t)-Y(s)\le(R(t)-R(s))_+$ for every ordered pair, which means both monotonicity and the rate limit. Hence $M(L,U)\le0$ is necessary. It is sufficient too. Take
$$
Y(t)=\inf_s [U(s)+(R(t)-R(s))_+].
$$
Choosing $s=t$ puts it below $U$, and the pairwise condition puts it above $L$. Every function in the infimum is nondecreasing with increments bounded by the increments of $R$. These properties pass to the infimum and imply absolute continuity. The endpoint bounds give $Y(0)=0$ and $Y(T)=n$. Allocate the part of $Y$ between $i-1$ and $i$ to payment $i$, that is $\min(1,\max(0,Y-i+1))$. Ordered starts and deadlines ensure it is zero at $a_i$ and complete at $d_i$. The balance $c+A-Y$ stays in $[0,B]$.

Expanding $M(L,U)\le0$ gives precisely four inequalities, $M(D,E)\le0$, $p\le c$, $q\le B-c$ and $z\le B$. Eliminate $c$. This uses a [standard rate-limited envelope](paymentwindow-protocol.md) with two store constraints. It is feasible scheduling, with no claim of a microscopic optical process.

For piecewise-linear $A,R$ evaluate all pairs of breakpoints, starts, deadlines and endpoints. Within a rectangle away from the diagonal the variable terms are affine. Split diagonal cells into triangles. The one-sided values of $D$ and $-E$ at each boundary are at least their adjoining limits where a jump matters. The maximum occurs at knots. If incident rate never exceeds the rate ceiling, $z=0$, $p=\max_t(D(t)-A(t))$, $q=\max_t(A(t)-E(t))$. Degenerate payment windows fail at finite rate. The [instantaneous balance](../WaveHistory/wheel-proof.md) instead permits jumps.

## A test with two recorded times

Use a one-microsecond gate for the incoming flat pulse and pad at least .12 microseconds each side for the payments. Write times in microseconds from its leading edge. Take $A(t)=2\min(1,\max(0,t))$, rate limit 10, and each payment window $[t_i-.12,t_i+.12]$ around the recorded time, extending the ledger across the full windows. Keep the record gate $[-.12,1.12]$. With $t_1\le t_2$ the rate condition always passes, even for coincident marks. The rule simplifies to
$$
B_{\min}=\max(0,1-A(t_1+.12),2-A(t_2+.12))
+\max(0,A(t_1-.12),A(t_2-.12)-1).
$$

For a capacity of 1.25, score an alarm on exactly two reports with separation strictly between .05 and .13, or greater than .87. Keep **every scheduled launch**. A short separation leaves at most $2(.13+.24)=.74$ unit arriving in the entire payment interval, so the store must supply at least 1.26. A long separation leaves more than $2(.87-.24)=1.26$ arriving in a gap in which nothing can be paid. Thus both events violate the proposed bound on a good launch. The short test alone tolerates dumping. The long test needs the closed ledger.

A common temporal mode containing exactly two photons gives two unordered independent times drawn from the normalized intensity in ideal quantum photodetection. For flat intensity $P(\text{gap}>u)=(1-u)^2$ for $0\le u\le1$. A wave with externally powered timing logic could simply draw those same times. We test **payment**, not all classical electronics.

* Independently calibrate the source, pulse flatness on each good launch, physical amount per payment, absence of auxiliary recharge or dumping, capacity and payment interval. Use a clocked absorber with separate action or calorimetric readout on calibration runs. A click alone cannot verify these assumptions. Use the [earlier timing controls](../WaveHistory/wheel-test.md), including 40 ns recovery, guards, dark triggers, afterpulsing, multiphoton contamination, empty launches and time walk. Use the single padded gate for the pair. Missed or extra reports are never discarded. An altered number of physical payments or mistiming that can create a false alarm counts against the .015 conditional fault ceiling.
* For the power comparison, each resolved mark is independently detected with probability at least .79. A true gap in $(.07,.11)$ or above .89 survives timing errors of 10 ns per reported time and clears recovery. Before additional faults the guaranteed alarm rate is $.79^2(.93^2-.89^2+.11^2)=.05298609$. Allowing .015 arbitrary conditional faults leaves .03798609. The stricter assumption of independent replacement would leave .05219.
* Reject the specified closed-payment model at **29 alarms in 1,000 scheduled trials**. [Exact tails](paymentwindow-trials.csv) give null probability below .000780 at the .015 ceiling, plus .001 calibration risk. The [conditional argument](blankchoice.md) permits earlier memory. Conservative power is **.9466**, short of .95. Independent replacements would give .99987, but this stronger premise is unnecessary and was not assumed. Keep the original decision. Other examples are diagnostic.

## Reproduction and assessment

Run **python3 LocalExchange/paymentwindow.py** with seed 77019 in the [replay environment](README.md#replay). A second method assigns one variable per payment per eligible time segment and optimizes storage by linear programming. Any such finite assignment can be paid at constant rates within its segments. Conversely integration preserves every feasible segment total. On [400 independent generated schedules](paymentwindow-checks.csv) both methods agreed on 88 infeasibilities and all 312 finite minima within $10^{-8}$. [Time refinement](paymentwindow-mesh.csv) and [random arrival draws](paymentwindow-samples.csv) are separate. At 262,144 ideal samples about 30.06% of the histories exceed capacity versus 74.94% under instant payments. Only 16.25% are in the registered alarm region in the exact ideal arrival law. Fifty thousand synthetic batches check each decision probability.

A longer payment allowance or an auxiliary store weakens the conclusion, as [the held-out cases](paymentwindow-data.csv) illustrate. The formula does not require a specific mechanism for how a meter chooses a time. What remains unexplained is why it would make a payment of a fixed size in the first place. The next comparison should use both timestamps, since a gap alone leaves much of the forbidden region unused.

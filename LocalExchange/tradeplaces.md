# 90V · When the counters differ

[Index](README.md) · [Prior work and test design](tradeplaces-protocol.md) · [Program](tradeplaces.py) · [Data](tradeplaces-data.csv) · [Optics](tradeplaces-optics.csv) · [Checks](tradeplaces-check.csv) · [Coordination](tradeplaces-coordination.csv) · [Replay](README.md#replay)

**The two counters can have quite different sensitivities if each keeps its own response curve.** Dim the left beam, then on other launches dim the right one. Occasionally recombine the undimmed pair and send the difference to one or the other counter. These four choices can test a classical explanation even if the incoming waves differ unpredictably.

There is a simpler experiment when one can guarantee a single input with the other input empty. Split the light once. Both signals then grow with one brightness. Steady independent counters should click together at least as often as the product of their separate rates. That familiar anticorrelation test saves three settings. The comparison here allows two arbitrary, correlated incoming waves.

![The comparison is sensitive to extra photons, interference leakage and missing trials](tradeplaces.png)

## A common intensity hidden in two arbitrary waves

Retain [90U](onefilter.md)'s input energies $E,L$ and difference $Z=\|A-B\|^2/2$. Draw the switch independently after preparation. Let $f$ and $g$ be the unknown nondecreasing conditional probabilities of firing in response to integrated power over the gate, in consistent energy units. Require fixed functions, unchanged with setting, and conditionally independent direct responses. Include coincidences in every individual rate.

| Powers at the two counters | Use in the inequality |
|---|---|
| $tE,L$ | First rate $a$ and double rate $c_1$ |
| $E,tL$ | Second rate $b$ and double rate $c_2$ |
| $Z,0$ | First rate $w_f$ |
| $0,Z$ | Second rate $w_g$ |

For $0<t\le3-2\sqrt2$,
$$
 \boxed{(a-w_f)_+(b-w_g)_+\le c_1+c_2.}
$$
Set $X=\min(t\max(E,L),E,L)$. If $tE>X$, then $L<tE$ and [the triangle comparison](onefilter.md) gives $Z\ge tE$. Thus $f(tE)\le f(X)+f(Z)$, and likewise for $g(tL)$. Next, dimming the stronger arm leaves **both** powers at least $X$. Therefore the two conditional coincidence probabilities sum to at least $f(X)g(X)$. For an independent copy $X'$,
$$
 2\operatorname{Cov}(f(X),g(X))=
 \mathbb E[(f(X)-f(X'))(g(X)-g(X'))]\ge0 .
$$
Averaging gives the result. For fixed hard thresholds the higher-threshold detector's corrected rate alone is bounded by the sum of doubles. If we do not know which threshold is higher, the minimum of the two corrected rates is a valid lower bound on that sum.

The transmission ceiling is necessary for the displayed general inequality. Above it, send amplitudes $1,\sqrt2-1$ in either order fairly. Set both energy thresholds strictly between $3-2\sqrt2$ and $t$. In both direct settings only the stronger arm fires. The corrected rates are each one half, with no doubles or difference clicks.

### What if sensitivities fluctuate?

[30N](../Absorption/locality.md) and [66W](watchedtap.md) already settle the ideal two-counter escape. For any normalized wave with fractions $x,y$ reaching the counters and $x+y\le1$, draw one independent uniform number $U$ on each launch. Fire for $\eta_f x>U$ and $\eta_g y>1-U$. The two intervals never overlap, and the marginal probabilities are exactly $\eta_f x,\eta_g y$. This works simultaneously for all passive settings. A fresh pair of such thresholds per launch gives the entire ideal one-photon count process. Their marginal laws can look stable. The conditional independence of the two fixed response functions in our proof has failed. The construction also handles vacuum and independent extra dark flags. It does not pay the energy of a full record.

## Size and calibration of the proposed test

Use the [90U photon law](onefilter.md) with nominal efficiencies .8 and .75. Keep the same propagation, $t=.16$, difference probability .001, vacuum, single and two-photon probabilities .09, .90 and .01, and independent false rate .001 in each recovered detector per gate. The four pairs of arrival probabilities are $(.08,.5),(.5,.08),(.001,0),(0,.001)$. The unused outputs go to isolated dumps. At each setting define $B(q,j)=.999^j\sum p_n(1-q)^n$. For efficiency-weighted arrival probabilities $u,v$, neither fires with probability $B(u+v,2)$, the first alone with $B(v,1)-B(u+v,2)$, similarly for the second, and both with the remaining probability. This is standard photodetection. It predicts a positive difference of .001376 between the two sides.

Use 200000 independent attempts per setting in randomized order. Before looking at the records check transfer ratios on all admitted modes, power dependence of the individual responses, common noise, cross talk, late records and recovery before each fixed coincidence window. Measure leakage and extra photons independently. Missing direct records count zero for singles and one for doubles, missing audit records count one. Take lower Clopper–Pearson bounds for $a,b$ and upper bounds for the other four rates, each one-sided at $.005/6$. Insert these in the difference. Reject only when it exceeds the independently certified .0002 total upward bias allowance. The union bound covers correlated summaries of the same trials. Stability and noise independence remain joint premises. Agreement on calibration averages cannot establish them for every hidden pulse.

In 6000 forecasts per condition, all nominal runs rejected, but the rejection frequency fell to .0422 (standard error .0026) when difference probability rose to .01. With 2% two-photon launches only one repetition rejected. A null result with that contamination is weak evidence. The proposal gives no advantage over the ordinary split test if an empty second input is independently assured.

Run **python3 -B LocalExchange/tradeplaces.py** in the [pinned environment](README.md#replay), seed 90022. The conditional bound was checked on 1500 random ensembles with one stepped curve and one smooth curve. Full energy routing probabilities were independently enumerated with dark events, and 100 exact interval partitions checked the coordinated-threshold escape. Tolerance $10^{-8}$. These are simulations.

**Decision.** Matching was removable. Receiver stability and independence are consequential. With arbitrary shared thresholds even the complete two-counter single-photon count law alone leaves the underlying mechanism undetermined.

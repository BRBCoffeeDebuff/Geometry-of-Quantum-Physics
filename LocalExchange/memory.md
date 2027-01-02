# 61H · How fast can a receiver forget the pulse?

[Index](README.md) · [Prior work and test design](memory-protocol.md) · [Program](memory.py) · [Data](memory-data.csv) · [Checks](memory-tests.csv) · [Replay](README.md#replay)

Can we protect the optical comparison even if the counter switches abruptly? Yes, if we know how it remembers incoming power **before** it makes a decision. A receiver that forgets slowly can still hold a stronger trace of the open pulse when a weaker filtered pulse would arrive. This works when the filtered path is never earlier.

Suppose the filtered path transmits at most 98% and adds between zero and 1 nanosecond. For a particular guarantee covering every waveform and every later monotone decision, the least possible average lag of the power response is **49.4975 nanoseconds**. A simple exponential needs **49.4983 nanoseconds**. The difference is less than one picosecond. The exponential is the simpler design here.

![An optimal staircase and a single exponential, with the cost in response time over a range of transmissions](memory.png)

The guarantee is about a hypothetical receiver. It does not say that a photon takes 49.5 nanoseconds to arrive, nor that a commercial counter has this response.

## The one comparison that matters

Follow the [delayed optical paths](delayed.md). Let $x(s)$ be any nonnegative input power. An open setting presents $x(s)$ to a common linear stage. A filtered setting presents at most $w x(s-\tau)$, with $0<w<1$. Exact equality is possible for a polarization transmitted completely apart from the specified attenuation. Assume both settings pass through the same linear stage, with causal nonnegative impulse response $k$ and unit area. The output $(k*x)(s)$ has units of power. A common downstream law sees only that output history and is pointwise monotone. It may be an abrupt threshold, or a more complicated rule with memory. The smoothing has to happen **before** this nonlinear response. Smoothing a list of clicks afterwards cannot establish the premise.

For every delay in $[0,D]$, with $D>0$, the required and sufficient condition for full waveform order is

$$
\boxed{k(t+\tau)\ge w k(t)\quad\text{for almost every }t\ge0,\qquad 0\le\tau\le D.}
$$

Indeed the difference of the two responses is bounded below by convolution of $x$ with $k(s)-w k(s-\tau)$, taking $k=0$ at negative times. The displayed comparison makes the latter kernel nonnegative. Conversely if that kernel is negative on a set of positive measure, an approximate impulse in the transmitted polarization reveals a reversal. Formally convolution with a nonnegative approximate identity converges in $L^1$ and hence cannot stay nonnegative. A monotone threshold on energy over a subset with negative difference can distinguish the two possibilities. This is the [standard external positivity test](memory-protocol.md). Necessity assumes arbitrary nonnegative pulse shapes and the ability to observe any time. A fixed gate, bandwidth cap or specified decision rule can weaken the requirement.

The sign is essential. If the filtered path can arrive strictly earlier, a causal nonzero response cannot enforce order at **all** times. For an advance of $d>0$ the requirement $k(s)\ge w k(s+d)$ forces the response to vanish on $[0,d)$ by causality, then on every successive interval of length $d$. Similarly, a hard finite cutoff at late times fails for any allowed positive lag by repeated forward comparison. For $w=1$ and $D>0$ no nonzero integrable kernel qualifies. At $D=0$ there is no constraint beyond nonnegative response.

## The fastest protected response

Measure speed by the first moment $\bar t=\int_0^\infty t k(t)\,dt$. No phase, signed power or absolute clock frequency is part of this definition. Under the displayed comparison,

$$
\boxed{\bar t\ \ge\ \frac{D\sqrt w}{1-w}.}
$$

The constant and optimal staircase coincide with the positive half of a [known two-sided optimum](memory-protocol.md). Here we prove the result using only the causal, one-sided constraints, without assuming the response decreases.

**Separate the whole intervals.** Regard $k$ as a probability density for calculating its moments. Write a time as $ND+R$ with integer $N\ge0$, $0\le R<D$. Integrating $k(t+D)\ge w k(t)$ shows that $\Pr(N\ge j)\ge w^j$. Consequently $\mathbb E N\ge w/(1-w)$. This part alone needs only the largest delay.

**Look inside one interval.** Fold the response onto $[0,D)$ by summing $h(r)=\sum_{n\ge0}k(nD+r)$. Its integral is one. Whenever $r<s$ within that interval, $h(s)\ge w h(r)$ for almost every pair by the shift conditions and Fubini. Put $a=D\sqrt w/(1+\sqrt w)$ and let $M$ be the essential supremum of $h$ before $a$. It is finite since the entire later portion has density at least $wM$ almost everywhere. Then

$$
\int_0^D(r-a)h(r)\,dr
\ \ge\ \frac M2\left[w(D-a)^2-a^2\right]=0 .
$$

Adding $\mathbb E R\ge a$ to the bound for $D\mathbb E N$ gives the result.

**Attain it.** Let $C=(1-w)/(a+w(D-a))$. Use

$$
k(nD+r)=Cw^n\begin{cases}
1 & 0\le r<a,\\
w & a\le r<D .
\end{cases}
$$

The jumps are spaced by $D$ and each jump multiplies the height by $w$. No shift up to $D$ can cross more than one drop. The area is one, the interval count has exactly geometric tails and the within-interval mean equals $a$. Both lower bounds are attained. If only one positive delay $D$ needs protecting, very narrow identical responses repeated every $D$ with weights $(1-w)w^n$ approach the smaller mean $Dw/(1-w)$. They leave gaps at intermediate delays. This is why checking only the largest shift need not suffice.

## Why a simple circuit is enough in this example

For $k(t)=e^{-t/T}/T$ on the causal half-line the requirement is just $e^{-D/T}\ge w$, or $T\ge D/(-\log w)$. Its mean is $T$. With $v=-\log w$ the ratio of this mean at threshold to the optimum is

$$
\frac{2\sinh(v/2)}v=1+\frac{v^2}{24}+O(v^4).
$$

At 98% transmission the relative overhead is 0.00170%. At 50% it is 2.014% and at 10% it grows to 23.6%. The choice of a simpler response has a calculable price. The mean alone cannot certify it. A uniform density on $[0,2T]$ has mean $T$ and fails at its trailing edge. A common additional nonnegative convolution **preserves** the protected ordering by positivity, so a finite rise stage after an adequate exponential is allowed.

## Independent controls

The [program](memory.py) optimizes nonnegative bin masses by linear programming. Three successive delay intervals vary freely. After the third it repeats the last interval with factor $w$ per period, summing that entire tail in the normalization and first moment. It checks the joining inequalities. This restricted numerical class contains the staircase at grid breakpoints. It does not prove optimality over all responses. The [data](memory-data.csv) vary resolution from 4 to 64 bins per $D$ and compare the largest lag alone, two and four equally spaced lags, and all grid lags. At 98% the final full-grid mean is 49.49747475 in units of $D$. The largest-lag-only value is 49.0078125. Agreement with direct optimization over staircase breakpoints is within $10^{-8}$.

The [separate convolution checks](memory-tests.csv) use impulses and random nonnegative pulses, seed 618116, with tolerance $10^{-9}$. They retain a 1% too-fast exponential, an equal-mean rectangular response, a truncated exponential and an early path. An initial control put the impulse at the very beginning of the sampled window, hiding the early part of the response and failing the intended negative check. Moving the impulse inside the window exposes the reversal. A forward-only random test is not a test of an advance.

## Instrument and interpretation

For the [single 61E test](open-protocol.md), independently verify that both filtered choices are later by between zero and $D$, with worst throughput ratio $w$ at every relevant polarization and frequency. Probe the common power stage with short pulses, check superposition, its timing reference, tail, reset and dependence on previous gates. An independently certified exponential with $T\ge51$ ns, $D\le1$ ns and $w\le0.98$ gives $e^{-1/51}\simeq0.98058$. This illustrates the required calibration margin. A fit to the mean lag alone is inadequate. A finite calibration scan cannot demonstrate arbitrarily late behavior without a physical model. For a known finite observation interval only the kernel comparisons needed up to the observation horizon enter, assuming identical prehistory.

If the order is certified, the [ordered score bound](open.md) holds irrespective of downstream gain. The same all-pump statistic, 20 million trials, terminal threshold 200 and signed bias allowance $10^{-5}$ give error at most 0.005 plus calibration failure. The predicted quantum score of 0.01275346 carries over **only** for a receiver still realizing the calibrated binary measurement. For instance a conventional counter in which every detected absorption produces a positive unit-area electrical impulse, with no additional losses or false triggers, can still record whether at least one absorption occurred. Adequate recovery and a complete observation window are essential. A classical linear response to incident power and an electrical response to already discrete absorptions are different physical premises. Measuring an electronic time constant after a click cannot verify the former. A changed detector requires its own quantum response calculation.

**Decision.** A one-sided impulse response comparison can replace a hidden gain bound for this specific model. It relocates a substantive assumption to the conversion of optical power into the receiver's internal signal. The exponential nearly minimizes one mean time at high transmission. It gives no reason for a unique discrete record, a unit of action or a preferred spacetime path. The cost of a finite reset is the next check.

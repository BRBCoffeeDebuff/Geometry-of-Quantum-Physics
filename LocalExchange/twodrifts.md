# 88K · The brighter port and the wrong count

[Index](README.md) · [Prior work and test design](twodrifts-protocol.md) · [Program](twodrifts.py) · [Data](twodrifts-data.csv) · [Checks](twodrifts-trials.csv) · [Replay](README.md#replay)

**One phase difference gets the brighter port right and the average count wrong.** For two branches the first wins exactly when its hidden share $x$ is below its gain $p$. Let two equal waves drift apart at a rate proportional to $p-x$ and recombine. At 70/30, the brighter port names the right winner for every nontied launch with a suitable waiting time. Yet a photon counted directly at the outputs goes to port 1 only **67.72%** of the time for the best single fixed scale across all gains.

Across the full gain range the unavoidable worst discrepancy for one such interaction is **13.77 percentage points**. A conventional analyzer prepared with amplitudes $\sqrt p,\sqrt{1-p}$ has probability $p$ immediately. Putting the gain into a phase difference and reading one photon has made that comparison harder.

![The sign of the intensity contrast identifies the winner but the average intensity misses the target](twodrifts.png)

## Which physical inputs are being supplied?

Here the probe is distinct from the preparation registers. Start with equal amplitudes and a calibrated relative phase. Take the branch shifts about a common carrier to be $-\Omega(p_i-X_i)/2$, a **new** law controlled by separately normalized classical registers. In the binary case, free propagation for time $\tau$ gives the two amplitudes $e^{ia(p-x)/2}, e^{-ia(p-x)/2}$ divided by $\sqrt2$, with $a=\Omega\tau$ dimensionless. Apply the fixed mixer with rows $(1,\pm i)/\sqrt2$. The first fraction is

$$
 f(p-x)=\frac{1+\sin(a(p-x))}{2}.
$$

If $0<a<\pi$ the larger output gives the correct sign for every nonzero difference. At $\pi$ the extreme differences also tie. Beyond that the sign can wrap. Interfering a single photon gives this same fraction as a probability. Integrating over uniform $x$ gives
$$
 A(p)=\frac12+\frac{\sin(a/2)}{a}\sin(a(p-1/2)).
$$
At the best scale and $p=.7$ the photon disagrees with the hidden label in 22.21% of trials despite only 2.28 percentage points of net bias. At $p=.5$ the net bias vanishes even though 24.01% of photons disagree.

This removes the center oscillator, inverse, swept clock and ratios from a *comparison*. It also removes the action-transfer mechanism. A direct frequency control or a physical coupling to the two classical intensity registers is still required. No quantum nondemolition transfer from a single unknown input to those registers has been derived. For three or more branches subtraction does not generally preserve ratios. For example $p=(.1,.6,.3)$, $X=(.02,.4,.58)$ has the first minimum ratio but the largest $p_i-X_i$ is the second.

## The endpoint obstruction for any bounded response

Let the only readout dependence on the preparation be through $y=p-x$, with one measurable response $0\le f(y)\le1$, independent of $p$ otherwise. It can include extra noise, arbitrary controls or many visits. For uniform independent $x$,

$$
 A(p)=\int_{p-1}^{p} f(y)\,dy,\qquad
 \frac{d}{dp}(A(p)-p)=f(p)-1-f(p-1)\le0\quad\text{a.e.}
$$

The bias is absolutely continuous. Its worst magnitude is exactly
$$
 B=\max\left\{\int_{-1}^0 f(y)\,dy,\ \int_0^1(1-f(y))\,dy\right\}.
$$
The result also follows without derivatives by subtracting the two translated intervals. The two nonnegative integrals are the two endpoint errors. If $B=0$, the response must be a step almost everywhere, impossible for a continuous finite-time readout. Conversely the step works. Even if only active positive gains are used, continuity of the average recovers the endpoints as limits. The disagreement with the hidden winner at any $p$ is the sum of two subintegrals of these terms, hence at most $2B$. No monotonicity of $f$ was assumed.

This conclusion uses exactly the **same** translated rule at all gains. A separate input giving the receiver $p$ would allow it to ignore $x$ and return the desired probability directly. Independent variables that change the shape of the response with $p$ also require a new comparison.

## Best single interaction

Allow any initial state, ancillary modes and final two-outcome measurement, fixed independently of the two inputs, and exactly two signal eigenphases with separation $ay$. Expanding the probability shows
$f(y)=c+u\cos(ay)+v\sin(ay)$. Because this is a physical measurement for every phase, $\sqrt{u^2+v^2}\le\min(c,1-c)\le1/2$. Averaging the two endpoint errors cancels the constant offset and cosine contribution. For $a>0$,
$$
 B\ge\frac{1-A(1)+A(0)}2
   \ge\frac12-\frac{1-\cos a}{2a}.
$$
The quadrature mixer attains equality. Negative scales exchange orientation. Zero scale is uninformative. On $(0,\pi)$ the optimal positive scale solves $\tan(a/2)=a$ uniquely by strict convexity and the initial slope. For $a\ge\pi$, $(1-\cos a)/a\le2/\pi$, already smaller than its value at $2\pi/3$. Thus $a=2.3311223704\ldots$ and $B=.1376943231\ldots$ are globally optimal within these premises. The ordinary qubit and classical wave calculations are identical.

## Tests and limits

Run **python3 -B LocalExchange/twodrifts.py**. The two-wave calculation agrees with the analytic mean to $10^{-14}$ on the test grid. A bounded scalar search got the objective right but its location missed the $10^{-8}$ target by returning a difference of $1.067\times10^{-8}$. A five-point derivative of the independent quadrature located it within $10^{-12}$. The nonmonotone control obeys the general endpoint bound. The wrapped scale $1.8\pi$ reverses 888 of 2,000 diagnostic signs. Grid points are not trials.

For a new programmed test use $p=.01$ and the optimal phase scale. First-port probability is .14142 versus .01 in the separately prepared standard analyzer. With matched .72 detection efficiency, no dark counts and well-separated heralded gates, the first-click probabilities per scheduled gate are .10182 and .00720. Second clicks have probabilities $.72$ minus these numbers, empty gates .28 and coincidences zero. With 3,000 independent gates per arm reject equality in the specified direction above .03161 plus certified differential bias. Verify phase scale, visibility, launch uniformity, injection, accidentals and full recovery. This checks two **different preparations**. Standard quantum mechanics predicts both. It is not a proposed violation.

A single comparison teaches the sign but cannot supply exact output rates under a continuous difference-only rule. The next issue is the best approximation possible with a prescribed number of identical phase visits.

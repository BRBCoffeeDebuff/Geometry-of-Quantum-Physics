# Why the leading edge of a wave is only half the story

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](light-on-an-expanding-sphere.md) · [Studies and replay](README.md#replay)

**Why should light have a frequency exactly proportional to its wave number?** Our earlier work found that this straight line makes a particular clock change as quickly as possible. It also makes a family of waves agree as strongly as possible along an expanding sphere. A calculation of what would be best leaves a question. Why should nature attain either maximum?

We found a conditional answer. Two physical requirements, one on the field and one on the observer, squeeze the visible waves onto that line. The answer already uses a causal speed, local laws for electric and magnetic fields and positive spectral weights. It explains one link in the chain from a wave to a detector.

## Try to disprove it first

Give two media the same localized push. The first disturbance travels out as a shell. The other leaves a faint oscillation behind. Their leading edges move at exactly the same speed.

![Identical outer fronts with and without an interior tail, and their different matched responses](causalfront.png)

The second medium obeys the massive wave equation. It defeats a tempting argument from the first arrival alone. A different [two-speed example](curlcontact.md) has a stationary uniform mode, the right leading edge, the same local magnetic calibration and a slower component. Knowing all of those first three facts together still leaves a choice.

## The short version of the proof

Consider the frequencies visible when probing one transverse polarization at one spatial wave number r. Give each frequency the positive weight with which it contributes to a calibrated response and normalize those weights to sum to one. Put $X=\omega/(cr)$.

1. **From the field.** A finite signal front limits how rapidly a response can vary with wave number. When its normalized uniform mode stays still, this limits how fast it can fall in time. The short-time change measures the mean squared frequency. In the chosen units the [upper bound](onequarter.md) is $E X^2\le1$.
2. **From the observer.** Follow a wave with a moving phase reference. Going along the wave subtracts $v r$ from its frequency. Require a positive-frequency excitation to keep a nonnegative frequency for every speed below c. Any wave with $X<1$ would fail for some such observer. That gives [the lower bound](movingvacuum.md) $X\ge1$.
3. **Together.** A quantity at least one on every draw whose mean square is at most one must equal one. All visible frequencies obey $\omega=cr$. The observer requirement also excludes the hidden slow component above. The massive example passes the observer test but fails the stationary response condition.

Here is the shortest technical check of step 1. For an even normalized cosine response $f_t(k)$ on one line, support of the spatial impulse in $[-ct,ct]$ and $|f_t|\le1$ imply $|f_t''|\le c^2t^2$ by Bernstein's inequality twice. With $f_t(0)=1$, the first derivative is zero. Taylor's bound gives $1-f_t(r)\le c^2t^2r^2/2$. The same holds for a real asymmetric response with maximum one at the origin. Divide by $t^2/2$ and take the lower limit inside the positive frequency integral. This proves the moment bound. No shortest physical trajectory was assumed.

## Why electric and magnetic fields need extra care

A transverse wave has two polarizations at right angles to its direction. Simply projecting out the longitudinal part can produce a spatially nonlocal response. [70Q](fourrays.md) works with a local curl at each end of the experiment and divides by the spatial weight only along a fixed line.

[70S](curlcontact.md) explains what can supply this normalization. Assume Faraday induction, two divergence constraints, finite equal-time brackets, a nonzero electric–magnetic bracket with at most one spatial derivative, and positive response weights. Then the magnetic contact has weight $a r^2$ per transverse component. Its change at fixed time is at most of order $r^4$ near zero. After normalization the long-wave response tends to one. The derivation leaves a free coefficient a. A local higher derivative can admit a massive sector even with observer positivity.

[70T](movingvacuum.md) combines the two bounds. On the visible transitions the other Maxwell curl equation follows from Faraday and linear dispersion. For the quantum ground-state version, [70U](travelfrequency.md) uses locality of the magnetic self commutator to fix the split between the two traveling directions. The result has the standard Maxwell two-point weights for both helicities, up to a. This statement is about field correlations. A prepared beam can still be polarized and directed.

## What can be tested at finite resolution?

An alternative route uses signed measurements with a reference arm. It does not require physically moving a laboratory close to the speed of light. Independently establish the response and front assumptions. Choose a wavelength and ask whether the field has zero projection on its initial displacement after the predicted quarter period.

| Question | Result | Failure to keep in mind |
|---|---|---|
| Does the first arrival determine the law? | [70M](causalfront.md) leaves one rest frequency for a single scalar oscillator. | A [24,000-launch proposal](causalfront-decision.md) missed its power target. |
| What about many visible modes? | [70N](fullspeed.md) and [70O](onequarter.md) replace a long-wave limit by a finite quarter-period comparison given a static uniform response. | A moving uniform mode can produce a false zero. Long waves can evade approximate agreement. |
| How many directions? | [70P](threedirections.md) needs three independent directions for a scalar in three dimensions. [70Q](fourrays.md) needs four lines with any three independent for the transverse model. | An unseen polarization can pass all three axial tests. The global speed bound still needs separate justification. |
| Which directions tolerate noise? | [70R](skybound.md) proves the peak transverse curvature trace is at most four times its average over six icosahedral lines. | The factor is optimal for the angular step only. A bound on an individual frequency costs additional factors. |

For a worked example, consider the three-axis control in [70Q](fourrays-data.csv). A hidden half-speed component vanishes on each axis. Along the body diagonal it carries one third of the polarization-averaged weight. The bright output probability of a calibrated equal-arm comparison changes from 50% to 61.8% before losses. This proposed experiment would expose a particular error in a programmed field. It would give the same result in conventional coherent wave optics and single-excitation quantum evolution with the stated readout.

## What the result costs

The standard calculation starts from both Maxwell curl equations and substitutes a plane wave. It is shorter. The reverse calculation starts with a common speed c, Faraday induction, the two source-free divergence constraints, a local response of restricted derivative order, positive spectral weights and a condition on moving observers. These premises constrain an entire response rather than fitting one frequency per mode. They need independent justification. Established spectral and field theorems overlap parts of the result, as recorded in each linked protocol.

The [minimum waiting time](fastlight.md) and [boundary maximum](fronttrace.md) follow for the earlier single-sign, isotropic preparation. The variational pictures are consequences in this account. The argument supplies no shorter path for a photon through spacetime and no gravitational reconstruction from a boundary.

**Where the chain stops.** Quantum commutators and a ground-state spectrum entered as assumptions. Rescaling the fields changes a. Neither a universal amount of action nor an irreversible individual record has been derived. There are no experimental data or demonstrated departures from quantum mechanics here. Next, check which hypotheses are needed to pass from the two-point matrix to higher correlations, and how far a classical ensemble can reproduce the same observations.

[Full research record and reproducible tests](README.md#research-record) · [End-to-end assessment](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us)

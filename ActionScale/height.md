# 33U · What the energy of a pulse can tell us about its probability

Picture a light pulse drawn along one edge of a sheet. The horizontal direction marks time at one sensor. Let the sheet relax away from that edge. Farther in, the pulse looks smoother. Every slice of the sheet is a pulse we could prepare separately. The boundary fixes all the slices. This is the [boundary geometry](boundary.md) at work again.

There are two ways to change the drawing a little. Slide it in time or move a little deeper into the sheet. By the geometry of harmonic smoothing, both change the drawing equally fast.

Now suppose the **quantum state** changes no faster than the drawing in either direction, in independently calibrated units. The clock that advances the pulse measures energy through its generator. Its mean above the vacuum cannot exceed the wave energy. And if it reaches that ceiling for the original pulse, the probability of matching the vacuum is fixed. It is the exponential of minus the pulse action in those units.

Why? As the pulse smooths away, its energy must fall to zero. How rapidly the state can move limits how much energy it can shed at each depth. At the ceiling it must use the entire allowance everywhere. That pins down how its resemblance to silence grows. [The proof](height-proof.md) gives the accounting identity and a bound for a near miss. This argument requires a family of preparations with the two speed bounds. Equality of mean energy alone fails.

![The ordinary pulse reaches the energy ceiling. A bent preparation has the same two local speeds but a different probability of matching silence.](height.png)

## One pulse, two preparations

Use a smooth pulse with squared norm one and mean wave energy one. Its positive-frequency squared amplitude in the action coordinate falls exponentially. The usual coherent preparation gives a .36788 chance of passing a perfect vacuum test. Encode part of each sample as a point on a circle as in [33T](pulse.md). The local rates of change are identical. The bent preparation gives .46653 instead and its mean energy falls to .84750. All numbers are calculated, with [independent checks](height-checks.md).

Both models are ordinary quantum sources. A conventional coherent-state calculation gives the result directly from the outgoing spectrum. A classical wave meter can also see this energy loss. A vacuum probability requires a detector model. The geometrical result is that any pure-state preparation reaching the ceiling under the speed conditions must give the same vacuum probability, even if we never specify a coherent-state construction.

## A possible measurement

Use a repeatable multimode source with the [specified pulse](height-checks.md#1-a-pulse-with-no-frequency-cutoff). Collect all output modes with a broadband energy measurement. For a chosen time unit $t_*$ and action calibration $I_*$ report energy above the blank in units $I_*/t_*$. Conventional quantum comparison uses $I_*=\hbar$. Independently verify pulse normalization, frequency response, energy scale, gain, source fluctuations, drift and missed energy. Include every launch. Bound the total systematic error by .01 and variance by 2.1 per launch, including instrumental noise. Ideal clock variance is 2 for both. Correlated errors or missing high frequencies outside that budget make the comparison inconclusive.

For the [single primary decision](height-test.csv), take 47,847 independent launches. A mean below .92374997 rejects the unit-energy model against the specified bend. A mean at or above it rejects that bend against the linear specification. Chebyshev gives error at most .01 under either calibrated prediction. This is a conservative two-model decision. Neither model need describe an actual instrument. Other depths and vacuum probabilities are descriptive. Certifying the continuum speed inequalities is a separate task.

## What changed

The one-tone clock argument failed on the time axis. Here the least-slope sheet links **two** local response bounds and **one** mean energy to a finite probability. Neither an empty-port division law nor a unique ground enters the proof. A measured speed at a few points cannot certify the hypotheses. Full pair probabilities need more information, for example invariance under adding the same wave to both inputs. The source of the absolute action unit, the rule for comparing rays and the production of one irreversible record remain open. No extra time coordinate for light is inferred.

[Derivation](height-proof.md) · [Numerical checks and counterexamples](height-checks.md) · [Prior work and protocol](height-protocol.md) · [Research record](README.md)

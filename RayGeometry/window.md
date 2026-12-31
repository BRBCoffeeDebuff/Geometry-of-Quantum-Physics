# 34D · Can a tiny calibration error erase the one-unit direction?

Yes. Imagine a source that ignores the first sliver of motion of its control knob. Once past that point, the emitted amplitude follows the knob with a fixed small offset. Make the sliver narrow enough and the absolute energy error can be as small as desired at **every** input. But at silence the state initially does nothing. Its derivative is zero.

The [exact result](basis.md) needs its exact premise. What survives in practice is a bound at a small, finite amplitude.

![A small dead zone can suppress the weak response completely. False flags matter at very low intensity.](window.png)

## How to keep a useful signal

Use several tones of the same frequency. Keep the assumptions about the clock, pure states and the distance limit on all changes of input. If the separate energy calibrations have a known error, choose a pulse weak enough to suppress multiple units but strong enough to exceed that error. From two energy moments we can bound the one-unit part of each basis pulse. The distance limit then controls their superpositions. This establishes an approximate linear description at that strength.

For two modes, assume each unit-amplitude energy is within one part per million of its ceiling. At amplitude .02236 the squared overlap with the common one-unit model is guaranteed to be at least 99.12% for an ideal flag. If the instrument reports 95% of genuine units and falsely reports one in a million other pulses, the bound is 98.87% among reports. It takes up to 11,794 independent launches for the conservative 99% guarantee of at least one true report. The instrument does not tell us which reports are genuine.

We assumed the flag preserves the state within the correct energy sector. Destruction of a pulse, detection of its path, or loss of phase would change the result. At 16 modes with the same precision the proof gives no useful guarantee. See the [full table](window-data.csv), including unsuccessful settings.

## What would it cost to detect the dead zone?

Consider a less demanding error of one part in ten thousand. At full strength the specified source then gives .99990 in place of one energy unit on average. A direct test on the first mode rejects the ordinary reference in favor of this alternative if the mean is below .99995. At or above that value reject the specified alternative. Use independently calibrated energy units and a common external gate. Keep every launch, including misses and blank readings. Validate pulse size, frequency, detector response, missing energy, drift and total absolute bias no larger than .00001. Require independent readings with variance at most one.

A [variance-only calculation](window-test.csv) gives 61.875 billion launches for at most 1% error under each fixed prediction. At a sustained million per second that is about 17.2 hours, before addressing drift or the other modes. It is a sufficient count, not an optimum. This one comparison cannot establish the tighter calibration used in the example above. The premise must be supplied by separate simultaneous checks.

## Decision

Abandon the claim that approximate energy calibration guarantees a nonzero limiting tangent. Retain the finite-amplitude inequality. The conventional account of a source with a specified response is shorter. The inequality asks what is still certain when we do not know the precise response. It continues to require a bound on the distances between **all** preparations. Explaining why this should hold for a physical source is the next gap.

[Derivation and numerical controls](window-proof.md) · [Earlier results](window-protocol.md) · [Record](README.md)

# 29H · Two light levels can check a later report

[Plan](../RESEARCH_PLAN.md) · [Prior work and design](pulse-protocol.md) · [Proof and counterexamples](pulse-proof.md) · [Replay](README.md)

A broken meter can get a histogram exactly right simply by drawing a fresh answer from the expected distribution. Suppose we secretly vary the brightness from one trial to the next. The frequencies of the hidden clock levels shift by known amounts. Can we now tell whether the meter recognized the level in the actual pulse?

**Two ordinary phase-randomized preparations suffice for a bound on the error rate.** A perfect score, measured exactly, would imply correct reports at every populated level. For finite data the bound can be very loose. This requires trusted preparation statistics and a meter whose response at a given level is the same for both brightnesses.

## Try the test on paper

Use pulses with mean occupation 2.25 or 1.50. The intended test population has mean 1. All three have the usual Poisson probabilities. Choose the brighter calibration pulse with probability .4942028, otherwise the dimmer one. Use the unrounded probability in [the code](pulse.py). Keep every trial. For an integer answer y, assign this score.

| Answer | Brighter pulse, $(4/9)^y$ | Dimmer pulse, $1-(2/3)^y$ |
|---|---:|---:|
| 0 | 1 | 0 |
| 1 | .44444 | .33333 |
| 2 | .19753 | .55556 |
| 3 | .08779 | .70370 |
| Missing or invalid | 1 | 1 |

Compute the average over all launches. A perfect device scores .340607165. Subtract that baseline and divide by .023598578. The result, capped at one, is an **upper bound** on the fraction of wrong integers on the independent mean-one population, using exact averages. The constants come from a guaranteed penalty for every wrong assignment, even a one-step error. No other single bounded score of these two settings can guarantee a larger penalty per unit error under the stated model.

For example, .342967023 implies at most 10% errors. A meter adding one on 10% of trials reaches that limit. A meter occasionally replacing three by zero gives the **same score** with only .318% errors. This is why large scores alone do not measure a particular error rate. The raw output distributions can contain additional information.

Keep the unrounded energy reading too. A [second identity](pulse-proof.md) measures a transformed squared error even for continuous outputs. A quarter-step offset is invisible to nearest-integer rounding but gives a nonzero signal there.

## The hidden catch in the word “pulse”

![A fixed coherent pair is unchanged by a particular reflection. On another phase-randomized mixture that same meter reports 74.12 percent of the levels incorrectly.](pulse.png)

Two fixed-phase waves occupy at most a plane in the space of wave states. A mirror can leave both unchanged while reflecting directions outside that plane. Put this mirror ahead of the meter. It passes both calibration histograms perfectly, yet on a phase-randomized mean-one input it is wrong **74.12%** of the time. The [construction](pulse-coherence.csv) uses only the first three occupation levels for the reflection. On the right of the plot each grid is tested against a different mirror. Uniform randomization washes out the interference the mirror exploits. Finite phase grids need a tail allowance.

A second failure needs no mirror. Let the electronics learn the brightness through a timing signal. They can redraw the correct histogram at each setting. Both scores pass while the meter is wrong on 69.15% of the target trials. Never transmit the random choice to the device except through the prepared mode. Match spectra, paths, timing, pulse shape, spectator states and preparation history. Interleave settings and check memory and recovery separately.

## Which design is worth using?

The ordinary quantum calculation randomizes the phase, expands in number levels and applies the meter's response probabilities. An ordinary classical lottery with those same conditional probabilities yields the same data. We have used the assumed populations to simplify **calibration**, with no evidence for a new law of single events.

| Design | Extra requirement | What it can distinguish under its budget |
|---|---|---|
| [29B controlled reference](clock.md) | A trusted phase gate on the actual pulse | At most 1% versus at least 10% wrong, 290 launches at .005 bias |
| Two brightness settings here | Two independently calibrated phase mixtures and response stability | Perfect versus at least 10% wrong, 924,200 launches at .0002 bias |

The two-pulse procedure cannot do the 1% versus 10% task with its single score, even with exact averages. At .005 bias it also loses the second distinction. The [counting protocol](pulse-cost.csv) converts each score to a binary alarm by comparing it with an independent uniform random number. With the .0002 budget reject a perfect meter at **316,035 or more alarms**. Size is below .01 and power above .95 against at least 10% error. Randomization makes the binomial decision simple. It need not be statistically efficient. This is a proposed test conditional on calibrations, with [sampled checks](pulse-trials.csv).

**Decision.** Prefer the reference when its gate can be trusted. The two-pulse method removes that gate at a substantial statistical cost. A correct answer could still be an electronic label paid for by an external power supply. Next test energy that actually moves between systems.

# What the first click changes

[One pulse](../ONE_PULSE.md) · [Previous guide](what-one-meter-keeps.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Can we build the best meter allowed by the wave geometry?** A fixed network of ordinary mirrors, splitters, coherent reference light and photon counters has a stricter limit. Letting a click change what the network does next helps.

Imagine a coherent light pulse with one of three equally spaced phases. Each launch has the same intensity, with a quarter photon on average. A trial can yield no counts or several. Keep every trial. Compare the distributions of the records. A smaller overlap means the phases are easier to tell apart. Zero means perfect discrimination.

| What the receiver can do | Smallest overlap at this brightness |
|---|---:|
| Tune to just one pair at a time | 0.687289 |
| [Use any one complete quantum measurement for the three](sharedtriple.md) | 0.711961 |
| [Cancel one candidate at a time with ideal feedback](firsthit.md), taking the limit of fine slices | 0.758930 |
| Use four optimized slices with that feedback | 0.765952 |
| [Use a fixed passive network and enough coherent reference light](passivephase.md) | 0.778801 |
| Count photons without any phase reference | 1.000000 |

Except for the first line the score is the mean over pairs. The symmetric designs also achieve that value for their worst pair, using a recorded random choice of order for feedback. The feedback rows assume ideal displacements. A real device needs reference power and time to adjust.

## What the designs do

**The abstract meter.** One outcome contains no information. Each of the other three rules out one phase. A paper on [state exclusion](https://doi.org/10.1103/2k5d-bprn) already gives the best chance of an inconclusive result under an exclusion constraint. A [Fourier identity](sharedtriple.md#lower-bound-in-one-identity) proves optimality for a different question, even among meters that never try to rule a phase out. This closes the [earlier numerical gap](phasecircle.md). The three equally spaced inputs are special. The result does not give a common optimum for a whole circle.

**The fixed receiver.** Divide both the signal and a matching reference among three ports. For each candidate phase one output is dark by destructive interference. A click there rules out that phase. All three pairs are treated alike. More reference power cannot improve the best possible overlap with static optics.

**The controller.** First try to cancel one candidate. Continue while the detector is quiet. At the first click, switch the cancellation to another candidate. This is a known strategy. The proof of the [optimal timing for this score](firsthit.md#schedule-and-limit) needs only the history in which every detector was quiet. Early portions should contain less energy than late ones. Record which phase was tried first or the record may be useless.

![How feedback and the pulse division affect the measurement at mean one photon](firsthit.png)

## The end-to-end question

The time history and its [minimum over interior fillings](what-one-delay-fixes.md) give a continuous action. The phase direction of a prepared oscillator and the overlap of measurement distributions live in different spaces. Keeping those spaces separate explains why a single receiver cannot automatically carry all wave distances into its records.

The geometric calculations have become shorter and sharper. They still use standard state overlaps, quadratic measurement probabilities or Poisson detection. No choice of measurement in this table derives the common unit of action, produces an irreversible individual event from a continuous wave, or establishes a physical spacetime or holographic shortcut. An interferometer built from the same classical fields with Poisson readout agrees for the coherent optical controls.

The next step is to relax **exact cancellation**. Give the controller one initial setting at which all three inputs could produce a click. After each possible result, evaluate the best exact-cancellation continuation. Compare the entire record with the best previous design at fixed signal energy.

# 30G · A rounded pulse makes three levels enough

[Research record](README.md) · [Sources and test plan](roll-protocol.md) · [Derivation and verified bounds](roll-proof.md)

Send a pulse either now or a fixed time later. The two versions are perfectly distinguishable to an analyzer with an outside clock. Give our receiver a smaller clock of its own and allow a blank whenever the time cannot be identified without error. How many different energies must that clock use?

**The answer changes when we round the edges of the pulse's spectrum.** For one standard shape, precisely three energies suffice. In the earlier flat example no discrete set of energies, even a countable one, attained the best rate.

| Same mean energy, two arrival times and clock range | Flat density | Fully raised cosine density |
|---|---:|---:|
| Occupied energy interval | 5.5 to 6.5 | 5 to 7 |
| Initial clock range | 0 to .75 | 0 to .75 |
| Best correct reports per launch, with zero mistakes | 58.22% | 66.00% |
| Clock attaining the optimum | Requires some weight spread beyond point masses | 0, .375 and .75 |

Energy is in units $B=2\pi\hbar/\tau$ set by the delay $\tau$. The rounded pulse uses twice the bandwidth. The receiver can make the same sharp payment of $5B$ in either comparison. It must also have room to accept the leftover energy. These are theoretical optima with the reader calibrated separately for each pulse.

![The spectra and a fixed three-level clock at several roll-off settings](roll.png)

On the right the clock populations are fixed at approximately **30.52%, 38.96% and 30.52%** from low to high. These are coherent weights. Only the fully rounded endpoint is claimed optimal for this clock. At the flat end it achieves 55.28%, below the best flat-band result. At one-quarter roll-off, a fourth small weight already improves this particular design.

## Why the earlier argument fails

Think of the phase arrows drawn on the surface at one total energy. With a flat band, each arrow comes into view at full length and drops out just as abruptly. Splitting one contribution into two close energies softens that jump. [That helped the flat pulse](split.md). With the new pulse the arrows already grow and fade continuously. Splitting the middle level of the best three-level design makes the reading worse.

There is a simpler way to picture the gain. The new pattern of arrow sums averages shifted copies of the old pattern. Different directions can cancel. Their leftover length, integrated over all totals, cannot increase. Less leftover length means fewer unavoidable blanks. This argument compares ideal coherent preparations and allows the instrument to match each pulse. Adding random delays to the source does not implement it.

## A test that allows wrong answers

Use independently heralded single excitations with the fully rounded spectrum and two equally likely delays. Test a clock initially confined to a quarter of B against an equal coherent pair half of B apart. A pair is sufficient for this comparison. Pay $5B$ to just one of two time-labeled meters. Score +1 for the correct payment and empty outgoing signal, −4 for a wrong but otherwise valid report, and zero for everything else. Log failed energy checks, coincidences, blanks and late results. Keep every launch.

The smaller clock has mean score at most .39053. The larger design gives .52492 in the ideal model. With at most .005 adverse mean-score bias, a **sum of 7,360 or more over 16,000 independent launches** challenges the quarter-width restriction. The one-sided false rejection probability is at most .00489 and design power at least .9900. [Calculations and 50,000 simulations per example](roll-cost.csv). Unlike the [withdrawn zero-error proposal](split.md), an occasional wrong report need not invalidate the test.

Calibrate the spectral envelope and phase, relative delay, incoming number distribution, clock support, vacuum check, meter resolution and error classification against known signals and blanks. Watch especially for a hidden phase reference or correlation with the preparation key. A .001 chance of changing a +1 into a −4 already consumes the entire .005 bias allowance. Cancel this comparison if that allowance or isolation cannot be verified. No other setting is a confirmatory test.

**What changed.** The demand for a non-atomic clock followed from a particular spectral shape. We cannot infer it from the two arrival times alone. These rates follow from the same quantum probabilities and apparatus constraints as before. Classical waves can reproduce the coherent sums. The selection of a single permanent outcome and the frequency-to-energy scale remain physical inputs. The next question is whether the apparatus needs to know the incoming phase profile to achieve an error-free reading.

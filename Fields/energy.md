# 26M · Why should a turn have a fixed energy?

28 December 2026 UTC · [Research record](README.md) · [Prior results and frozen tests](energy-protocol.md) · [Proof and checks](energy-proof.md)

Imagine a converter that can trade one high note for two notes an octave lower, with no energy lost to the instrument. Suppose a perfect balance shows that the total energy has the same distribution before and after every trade. Must a single note always carry the same amount?

**No.** A meter can give a different reading on every trial and pass every exchange test. But one additional comparison of energy against frequency forces a fixed amount under the conditions below. We can use ordinary pulses, including those with many steps, to make that comparison.

![Three modeled energy meters. Each has the same mean. Independent noise fails the scale test. Scaled noise fails the conversion test.](energy.png)

## Three ways to read an octave

Use one unit for the mean reading of a low step. In each model the high step averages two units.

* **Sharp meter.** Every low step gives 1. Every high step gives 2.
* **Independent shares.** A low step has a positive, exponentially distributed reading with mean 1. A high step gives the sum of two independent such readings. Converting one high step into two low ones changes nothing about the distribution of the sum.
* **Doubled share.** The low meter works as above. The high step gives twice one random reading. A high reading of this kind is more variable than a sum of two independent readings. Conversion reduces the scatter.

The last two cases illustrate a simple principle. Doubling one random amount carries its fluctuations along. Adding two independent amounts partly averages them out. **If both methods agree exactly in the right comparison, there is no fluctuation left to average out.**

## An instrument could make four readings

Start with [the phase ladder](ladder.md). Its steps label the rate at which components of a wave turn. The probability of zero steps fixes the strength of the pulse. At our main setting this probability is about 37%, and the mean number of steps is one.

Use one meter score that is easy to bound even when a rare pulse has enormous energy. For a total reading $E$, score $\exp(-E/E_*)$, with $E_*$ a fixed reference energy. Zero energy scores one. High energy gives a score near zero. Keep all launches, including the empty ones. Average on separate trials for each column.

| Meter | Low pulse | Low with reading doubled | High pulse | High after conversion |
|---|---:|---:|---:|---:|
| Sharp | 0.53146 | 0.42119 | 0.42119 | 0.42119 |
| Independent shares | 0.60653 | 0.51342 | 0.47237 | 0.47237 |
| Doubled share | 0.60653 | 0.51342 | 0.51342 | 0.49203 |

[Computed expectations](energy-data.csv) for a converter with a 50% chance to change one high step into two low ones. Doubling the reading means changing the exponent, without increasing the amount of light sent in.

Compare columns two and three for **scale** and columns three and four for **conversion**. Independent shares fail the scale comparison by 4.11 percentage points of the score range. The doubled share fails conversion by 2.14 points. A [simulation with 200,000 launches per setting](energy-sample.csv) using independent shares found a 4.09-point scale difference with a simultaneous uncertainty of 1.02 points including a provisional calibration allowance. No physical measurement was made.

## Why it works with pulses

Suppose a passive equal split into two independent outputs leaves the distribution of total energy unchanged for a whole range of input strengths. Suppose also that the meter is insensitive to the phase origin, vacuum gives zero and each meter reads its own mode independently. Then the response at level $n$ has the same distribution as adding $n$ independent single-step readings. The [derivation](energy-proof.md#1-what-does-a-passive-splitter-conserve) uses how a pulse divides and the Poisson weights from the splitter argument in Note 26L.

Only the high input of the converter is illuminated. A pulse with many high steps can convert any number of them. Every such replacement shifts the average score in the same direction, so different numbers of replacements cannot cancel a failure. Conversion with any positive probability for a single step suffices. If the two comparisons pass exactly, the **low** step gives a definite amount. One bounded comparison at one frequency cannot certify the whole high distribution.

To extend the conclusion, require balance of the whole distribution across a sufficient network of frequency conversions. Energy then takes the form
$$
E_{\omega,n}=n\,\kappa\omega .
$$
The common action $\kappa$ needs one independent measurement. [Which frequencies must be linked?](energy-proof.md#2-which-frequencies-share-one-constant) Even a connected network can leave two calibrations free.

**Two limits matter.** First, the simpler way to measure the low step's scatter is to use just the two low columns. The converter checks consistency between different frequencies. Second, a random gain common to both meters on a trial can pass all the comparisons. Without independent calibration, a reading that fluctuates tells us little about the energy actually delivered.

## What changed in the physical explanation?

In conventional quantum mechanics one writes $H=\hbar\omega\,a^\dagger a$ after subtracting vacuum energy and uses a sharp energy measurement. That is shorter. In a classical deterministic wave at fixed brightness with energy proportional to intensity and calibrated in the same units, the mean can be identical, but every low pulse here would score $e^{-1}$ and every high pulse $e^{-2}$. A classical Poisson source with the stipulated random readout can reproduce the table if given the same conversion statistics. An ordinary noisy quantum meter can do so too.

The geometric route now identifies the work done by each assumption. One complex amplitude and the splitter give a clock ladder under the assumptions of Note 26L. A stationary meter and independent passive division constrain its energy law. Closed conversion links the frequencies. An additional scale test rules out fluctuating individual steps. Those premises are substantial. This route is more informative about calibration and longer than the conventional prediction.

The result still leaves open how one particular detector gets the energy on one trial. Neither the time taken by the pulse nor an extra distance traveled by light entered the argument. [The limitations and failure cases](energy-proof.md#4-attempts-to-break-the-inference) are part of the result.

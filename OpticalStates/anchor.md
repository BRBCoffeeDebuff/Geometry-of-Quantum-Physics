# 38H · What if the detector must get empty trials right?

[Previous comparison](binary.md) · [Prior work and plan](anchor-protocol.md) · [Proof](anchor-proof.md) · [Numerics and design](anchor-check.md) · [Guide](chain.md)

An earlier result had a catch. A detector listening for just one second could do as well as a processor given the exact mean field during that second. Both tried to mimic the probability that a receiver with a longer memory would stay blank. For the arch-shaped pulse, the solution changed the blank probability on vacuum from 70.71% to 52.00%.

**Keep the original vacuum calibration and the two competitors separate.** The result below uses the same unit action budget, short recording and arch comparison as [38G](binary.md). Errors are the largest absolute differences in blank probability over allowed inputs.

| Receiver | Free vacuum calibration | Fixed at 70.71% (rounded) |
|---|---:|---:|
| Processor given exact mean field in the window | 22.00 points | 23.52 points |
| Best single quantum measurement in the window | 22.00 points | Between 27.11 and 28.70 points |
| Best rule on one measured field component matched to the arch | 22.00 points | About 28.69 points |

The middle interval brackets an unknown optimum. The fixed test specified before the calculation already gives a 26.85-point lower bound. A separate mathematical scan improves that lower bound. None of these figures is a measured frequency.

## Why does the equality break?

Take a wave largely outside the receiver's reach. Add a faint visible signal that reinforces its match to the arch. Then flip the entire sign at random. That leaves the desired response unchanged because the device cares about a squared match.

The perfect processor sees the faint piece exactly. The quantum receiver must also respond correctly to vacuum. For a sign-randomized signal it can change its mean response only in proportion to the **square** of the small visible amplitude near zero. The full match changes in proportion to the amplitude itself, because it contains a cross term with the missing signal. This is enough to create a strict gap when the calibration has already used up the error allowance on invisible inputs.

![The fixed comparison exceeds the error of an exact field processor. For a matched homodyne meter the optimized acceptance includes the central region and two remote tails.](anchor.png)

## A surprising control

For a meter measuring one matched component, the best rule in this example accepts a blank on very small **and very large** readings. It reports a signal only in between. The target probability is a function of an entire history. A very large reading of one visible component alone can give too many reports. Putting some of those readings back into the blank category balances the two largest errors. This design assumes an adjustable decision rule, a known action cap and a precise target. It is not a proposed fundamental law of detectors.

The same test did not establish a gap for the balanced template or a longer recording. Certifying vacuum calibration to the stated precision is also costly. The [prospective test](anchor-check.md) would require about 2.4 million vacuum launches under the chosen conservative guarantee.

**What the geometry explains.** The angle found in 38F determines how much action can hide beyond the recording. The extra obstruction comes from how coherent states overlap with vacuum and how measurements turn states into probabilities. Those quantum ingredients are still supplied. No experiment here shows a departure from ordinary physics.

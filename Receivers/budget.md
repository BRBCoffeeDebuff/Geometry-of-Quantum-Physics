# 32D · How much energy could have arrived at one detector?

[Research record](README.md) · [Literature and predeclared comparison](budget-protocol.md) · [Proof and instrument](budget-proof.md)

A wave can power a signal directly, or a tiny signal can trip a switch connected to a battery. Hearing one beep does not tell us which happened. We need an energy measurement.

Imagine two pulses arriving at a boundary. Sometimes we absorb them separately in two isolated pads and read how much energy each pad gained. On other launches a randomly chosen switch brings the two pulses together. One exit adds the waves and the other subtracts them. Measure the energy in **both** exits.

If the difference exit is perfectly dark, the two incoming classical waves must have been equal. Each then carried half the total energy. A pad gaining the whole amount needs the other half from somewhere. Nothing in this argument depends on how the detector was selected. It could be the nearest, the first, a global minimum over the whole history or a draw from a distribution.

## A picture that gives the number

Take the square roots of the two exit energies. Add them, square the result and divide by two. That is the most energy either incoming arm could have carried. If the exit energies are .9 and .1, the answer is .8. With arbitrary phases it could be less.

![The most one arm can contain versus dark fraction and the energy costs of a pair of simulated distributions](budget.png)

The two measurements destroy the pulse in different ways. We never compare them on the same actual launch. The random choice after preparation lets us compare two **distributions** under the hypothesis that the same incoming wave would be available for either choice.

In the right panel pick any threshold on the horizontal axis. Count how often exactly one marked pad gained more than that threshold. In the recombination sample, count how often the classical wave could have supplied that much to one pad. When the first fraction is higher, some launches need help. Adding those positive differences across thresholds gives the **least average extra energy** compatible with the marked-pad data. The calculation allows arbitrary changes in brightness, including rare intense flashes.

## A worked photon example

Use one reference unit of energy per photon for the quantum prediction. Start with 2% empty preparations, 97% single photons and 1% pairs. Give each photon 90% survival to the switch. Adjust the phase so that the nominally dark exit receives .5% of the surviving light on average. Assume ideal subsequent capture. Score a sole marked pad by its energy, a miss or double mark by zero.

| What we keep from the two settings | Minimum average energy from outside a pad's own arm, in reference units |
|---|---:|
| Only mean marked energy and the two mean exit energies | At least .37455 |
| Mean marked energy and the mean of the wave limit computed separately for each pulse | At least .43732 |
| Distribution of marked energy and both recombined readings | Exactly .43934 for this reduced record |
| Both direct pad readings as well | **Exactly .44137 for this full example** |

The pay-off from keeping both direct readings is a particularly short proof. The larger of the two pad gains averages .88695. The largest available arm energy averages at most .44558. Subtraction gives .44137. Even a perfectly coordinated choice of the winner cannot close the gap.

## How to fake every energy record

Here is the most informative failure. Allow half a unit to move between the two pads whenever a single unit of light, divided equally, would have to appear in just one pad. For two units, sometimes keep one on each side and sometimes move one across. A small adjustment covers the cases where both recombined exits would have contained energy. The [explicit list of wave pairs and transfers](budget-assisted.csv) reproduces every specified two-pad and two-exit energy probability. Its average transfer is exactly the lower limit. This construction needs cross-feed and a particular preparation. It makes no claim about how fast an actual apparatus could transfer the energy.

Standard quantum mechanics does not assign these two different sets of readings simultaneously to one pulse. It evolves the same input through the chosen apparatus and predicts different distributions. No actual inter-pad flow of .44137 is inferred in that theory. Even [a coherent optical source](budget-coherent.csv) with discrete absorption can produce an excess over the classical continuous-energy budget. This is a test of **local energy delivery by an ordinary field**, independent of whether the source is an especially good single-photon source.

## What an instrument would have to measure

On each herald choose the two pads or the calibrated recombiner. Read integrated energies in a fixed window, including both outputs, missed launches and double responses. Account for losses, stored heat, readout bias, inter-pad motion and any energy delivered by controls. A calibrated estimate of incoming pulse energy inferred from counting clicks would put the desired conclusion into the apparatus. Measure the actual energy change of a defined system instead.

In the [simulation](budget-test.csv), even after allowing conservative errors of .01 per reading, a bounded score on 4,096 launches per setting gave a one-sided 99% lower limit of **.270** extra reference units per launch within the classical model. The noisier bounded test was fixed before computation. The .44137 figure uses exact distributions and the additional full-pad comparison. No instrument has been shown here to meet the assumed energy errors.

**What geometry explains.** Two wave arrows and energy conservation constrain the cost of a proposed localized payment. This statement uses a calibrated energy scale of any size. It does not choose a size. Dividing energies by a common angular frequency gives action units for a narrow band. The identification of one photon with $\hbar\omega$ remains a premise in the quantum example. The result gives no evidence for a new direction of time or a departure from quantum mechanics.

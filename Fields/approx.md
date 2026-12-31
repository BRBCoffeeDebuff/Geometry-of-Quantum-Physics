# 26J · How much of a rapidly turning wave can the receiver follow?

28 December 2026 UTC · [Research index](README.md) · [Prior work and frozen tests](approx-protocol.md) · [Mathematical proof](approx-proof.md)

**The exact failure in [26I](receiver.md) survives as a speed limit. It still allows arbitrarily good approximations.** Both earlier wave patterns keep turning faster near the ends of a fixed listening time. They also become extremely faint there. Stop following the pattern a little early, use the time left to calibrate the receiver, and the lost signal can be very small.

There is a catch. Preparing and reading the oscillator within those small margins can demand enormous temporary energy. The examples below allow instantaneous changes of frequency. They are ideal control sequences, with no claim of an available laboratory implementation.

![Waveform error versus control frequency and the effect of omitted calibration on vacuum readings](approx.png)

## One worked example

The listening window is two pulse times wide. Use a receiver at rest frequency one, and let its own initial fluctuations account for 1% of the final canonical area. This leaves 10% of an initial displacement. Keep that fraction fixed throughout the comparison.

The [single Gaussian](sensitivity.md) turns at a constant rate on a stretched clock $s=\log[(1+t)/(1-t)]$. Begin fading the receiver response at $|s|=4$ and silence it at $|s|=5$. That leaves just 0.01339 pulse times on each side of the active part. In those margins change the spring to prepare the oscillator and then translate its output back into ordinary position and momentum. Assume an ideal second measurement that reports whether the oscillator has any excitation.

| Calculated probability | Empty incoming wave | One specified photon |
|---|---:|---:|
| Full single Gaussian with the same attenuation | 0.009900% | 4.167626% |
| Clipped single Gaussian, calibration included | 0.009936% | 4.167778% |
| Full five-component profile with the same attenuation | 0.009900% | 5.268561% |
| Five components, taper starts at 4 | 0.011850% | 5.269703% |
| Five components, taper starts at 6 | 0.009900% | 5.268555% |

Each row is one oscillator, including the coherent five-component sum. The full profiles are benchmarks with a matched loss channel. They are unavailable exactly to the bounded receiver. The five-component example at cutoff 4 **misses** a strict one-in-10,000 vacuum target. A slightly higher signal rate does not rescue it. The rates above are conditional on a specified quantum field and a final projector. See [the full table](approx-rates.csv) for another attenuation and the sensitivity to clipping and numerical resolution.

**What if the receiver simply stops at the end?** For the single example at cutoff 4, leaving out the final calibration sends the predicted vacuum excitation probability to **84.64%**. The oscillator is left strongly squeezed. The measurement then asks about the wrong combination of position and momentum. Taking the cutoff farther out makes this mistake worse. The comparison requires the physical transformation or an equivalently changed measurement.

## Why a limit remains

Picture the response to a tap at each possible arrival time as an arrow with two components. Inside a sufficiently short final slice of time each oscillator component can cross zero at most once. The target keeps turning through all four quadrants. Switching the sign of the coupling flips both components and leaves their product unchanged. That trick cannot reproduce the alternating signs of the product. Some part of the wave must be missed.

The [proof](approx-proof.md) measures the mismatch of the two wave components by how much vacuum fluctuation their difference carries. For peak oscillator frequency $\Lambda$ in resting units, the best error $E$ obeys

$$
\log(1/E)\sim \frac{\sigma^2}{2}(\log\Lambda)^2 .
$$

The width parameter $\sigma$ is 0.75 in the first example and 0.55 in the second. This leading law describes extremely precise matching at fixed attenuation. It gives no lower bound on matching just two count probabilities. The result follows from ordinary oscillator zero spacing, the shape of the pulse and exact area normalization.

## Temporary energy and net work

For the single example at cutoff 4, the largest frequency in the active part is about 163. The [explicit calibration](approx-switches.csv) uses frequencies up to 3,590. Its first jump raises the instantaneous mean oscillator energy to about **3.22 million** units of $\hbar/\tau$. Most of that must be recovered in later changes. A separate calculation of an upper bound on the net energy left at the end in the oscillator and outgoing wave gives about **23.33** units for vacuum input. This is an estimate of a bound. The actual net work could be considerably smaller. The model omits control losses.

There are two different limits here. In 26I we tried to remove the entire contribution of the starting state. That drove up the outgoing energy for a specific pulse. Here we keep some of the starting state and try to match the waveform more accurately. Net energy stays bounded in this construction. Temporary energy and switching speed still present serious problems. No claim is made that the particular jumps are the cheapest way to do it.

## A possible instrument check

If the controls can be characterized independently, use the clipped single Gaussian with cutoff 4. Randomly interleave an empty incoming line with and without the final calibration, always starting from a separately verified ground state. Keep 1,400 launches per setting. Count the fraction of runs with a nonempty result. With independent launches the simultaneous 95% Hoeffding half-width is $\sqrt{\log(80)/(2\cdot1400)}=0.03956$ per rate. Add 0.002 absolute systematic allowance per rate. Reject this implementation if either predicted rate lies outside its interval. Count missing launches in both extreme ways before rejecting. This distinguishes a large calibration failure. It is far too coarse to certify a probability near one in 10,000.

Measure spring timing, loss, initial temperature, readout fidelity and the two-coordinate response on separate calibration runs. The leading concern is a phase or amplitude error during a rapid, high-frequency step. If the waveform and uncertainty budget cannot be established, the test is inconclusive. Ordinary coherent displacements can test the linear response first. The vacuum comparison itself uses conventional quantum mechanics.

## Where the larger question stands

The geometric account reduces a control search to an arrow, its area, and how often its components can change sign. Conventional dynamics uses exactly the same field and oscillator coordinates, two control functions and calibrations. Neither picture predicts an additional observable. The stretched clock labels parts of the wave inside the gate. It gives no extra direction of travel for light.

The quiet-mode calculation still imports the field commutator, the action scale, the ground state and an ideal test of excitation. The next useful question is how an interaction could actually carry that last yes-or-no distinction into another system. Faster control alone cannot explain why a single record occurs.

# Two photons and one unknown start

[One pulse](../ONE_PULSE.md) · [Previous guide](how-bright-is-close.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

The last guide described a meter that reads the square of the intensity of a pulse. What happens if we turn the source down to **exactly one photon**? An ideal detector that needs to absorb two photons at once always gives zero. Can we save any of the underlying geometry?

## What disappears with the clock?

Prepare a photon with equal probabilities at three equally spaced frequencies. Reverse the sign of its last component. This changes the pulse shape. But if we hide the start under a freshly chosen delay uniform over a beat period, both preparations give exactly the same one-photon state to the receiver. An independent reference uncorrelated with that delay cannot restore the missing information.

Now send two independent preparations with the same hidden start. For the two photons, adding one step in frequency to the first and removing one from the second gives the same total. Their phase comparison survives the loss of the clock. This works even if we randomize the common start again before the next pair.

Put a frequency mixer with five labeled outputs in each arm. Calibrate the mixers to the same relative convention. Count how often the two labels agree. The [calculation and simulator](pairarrival.md) predict a fall from 42.22% to 24.44% with the sign reversal in both photons. With separate uniform delays the probability stays at 20%. Here is the same comparison including loss.

![Probability and simulated frequency of all detection records for shared and independent starts](pairarrival.png)

The name of the output is a port label. A real time tagger with finite windows would require its own response model. Ordinary Fourier optics predicts the same overlap of normalized powers. Conventional quantum mechanics additionally gives the individual tag probabilities once a one-photon source and a detector model are specified.

## How much pulse information survives?

A more demanding joint instrument can ask a sharper question. For each total frequency it compares the different ways the photons could have split that total. If all the amplitudes within each sum agree, the instrument always accepts. Separate local measurements followed only by comparing labels cannot give a useful flag with exactly zero false alarms on every aligned pulse.

When the two sources are independent and have equal probabilities across their frequency bands, [a stability proof](samepulse.md) translates rare rejection into a bound on the probability of missing the best common pulse mode. The calculation allows a small record left behind in either source. Such a record can be harder to detect than a simple change of phase.

## One check that does several jobs

A blind spot remains. Increase the amplitudes from one frequency to the next by a factor of 1.1. The product for frequencies $i$ and $j$ contains $1.1^{i+j}$. Every split of the same total still agrees perfectly. The source has shifted the mean frequency upwards. [The pooled mean result](onecentroid.md) shows that one measurement of this mean over many attempts can replace knowledge of every individual line strength. The finite guarantee is proved near perfect performance and demands high precision.

| Apparatus | Inputs and calibration | What it can tell us |
|---|---|---|
| One photon with a fresh random start | One frequency band, no system correlated with the time | The spectral weights remain. Their relative phases are lost. |
| Two separate mixers | A product pair given a common delay, calibrated relative phases and complete flat bands | One coincidence rate measures the fourth moment of the ideal pulse shape. |
| Joint measurement plus a pooled mean | Independent sources, a full calibrated analyzer, no assumed line strengths | Two measured numbers bound the probability of missing a common pulse mode after fitting one delay. |

**The most important failure** is a source that always sends a coherent equal superposition of all pairs summing to the middle total. It passes the joint test every time and the pooled mean is centered. Each photon by itself is completely mixed. The joint preparation mattered. Merely observing the two pass conditions cannot prove independence.

## Where the end-to-end picture stands

A common displacement of two wave histories can leave observable information on their boundary, even after a single history has lost all its phase information to an unknown clock. This provides a precise meaning for the time variable in this comparison. It gives no physical path for a photon to minimize through spacetime. The shortest forward calculation remains the ordinary quantum projection rule. The geometric work adds inverse guarantees and identifies which calibrations we can remove.

Everything here assumes the photon number, independent preparation where stated, and the probability rule. A complete account still owes a reason for the action per detection and a mechanism for an individual record. The next question is how a shared source could imitate the timing comparison over more than two emissions.

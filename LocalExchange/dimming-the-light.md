# What does dimming tell us that phase misses?

[Follow one pulse](../ONE_PULSE.md) · [Research plan](../RESEARCH_PLAN.md) · [Previous guide](one-meter-two-ports.md) · [Research record](README.md#research-record)

**Two very different pictures can agree at every angle.** The blue curve below comes from the quantum calculation for two photons traveling together in a superposition of the left and right paths. The orange circles come from an ordinary wave with constant total brightness, a random phase and a meter that clicks above one fixed threshold. Every launch counts. The agreement between the circles is exact too.

![The same probabilities at all angles, followed by a difference when the total light is dimmed.](halfsum.png)

The wave model in this example assigns nine tenths of the intensity to one arm at random and one tenth to the other. It picks the phase from a particular distribution before we choose what to measure. The chance of a flash is the fraction of these directions that put the resultant wave over threshold. A moving angular window gives the required squared cosine. [See the construction and both calculations.](halfsum.md#the-entire-fringe)

## The experiment is simpler than the explanation of the fringe

Set the mixer at 90 degrees. Quantum theory puts one photon in each exit. Choose one connection at random for the same meter on the next pulse.

| What reaches the meter | Ideal photon prediction | Matching threshold example |
|---|---:|---:|
| First exit | 100% | 100% |
| Second exit | 100% | 100% |
| Both exits, kept distinguishable | 100% | 100% |
| Both exits, transmitting half from each | 75% | 100% |

Why does a one-quarter chance of silence appear? If each photon independently has a one-half chance of being lost, both are lost one time in four.

Why can't an unknown threshold do the same? **Half the total intensity is at least as large as the smaller intensity.** The full total is at least as large as the larger one. If a brighter signal never reduces the chance of a click, the two total settings together must score at least as many clicks on average as the two individual ones. This proof allows any fluctuations of the incident fields and any shape of the increasing response. Each launch still has to use one common response to a single additive intensity.

[The proposed four-setting test](halfsum.md#a-single-fixed-decision) can dispense with the mixer entirely by starting with one photon per path. That simplification also tells us what it tests. It challenges a model of wave detection. It cannot by itself establish entanglement. At exactly 80% matched efficiency the predicted advantage disappears. With deliberately unequal transmissions of 92%, 94% and 48% for the single, full and dim settings, the predicted difference of the two sums is 11.286 percentage points including 1% dark probability. No experiment has been run.

## What can we learn when we trust the detector model?

| Question | What the proof gives | What can go wrong |
|---|---|---|
| [How much simultaneous signal must accompany a fringe?](fringeandblank.md) | A change of 80 percentage points between two opposite phases requires at least 30.55% overlap for arbitrary coherent mixtures under standard counting. | A different conversion law can copy the photon probabilities. |
| [Does a local quantum source help?](oddprofile.md) | The same sharp limit holds for every separable state under the stated quantum measurement. Comparing the parts of two phase-space pictures that change sign proves it. | Truncating the number of photons can give a false entanglement claim. |
| [What happens with a pair?](pairturn.md) | A quarter-turn exposes coherence missed by a sign reversal. | Six photons can imitate the sequence of signs. |
| [Can separate quantum sources beat ordinary waves?](twolevels.md) | Two independently squeezed waves can cross the sharp classical four-phase limit while staying within the separable bound. | The proposed 20,000-gate test reached only 94.83% conservative power before calibration failure. |
| [Can a more flexible classical detector copy the full curve?](halfsum.md) | One explicit threshold does. A new optical connection gives a test using only intensity ordering. | A detector that distinguishes input modes or histories can fall outside this comparison. |

## Where the geometry stands

The shortest proof here uses one average of two intensities. The phase-space picture explains the more difficult entanglement bound without needing a maximum photon number. Those are useful simplifications inside their respective models. The classical example still stipulates the phase distribution and a threshold. The quantum calculation still stipulates the state, independent losses and the counting rule.

No result selects a unique physical history of light, requires an extra time direction, or converts the action of a wave into a universal count. For the broader program, the [time and boundary arguments](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us) still need a physical reason for that conversion. The next test asks how much information about the two paths can reach a real meter besides the total intensity.

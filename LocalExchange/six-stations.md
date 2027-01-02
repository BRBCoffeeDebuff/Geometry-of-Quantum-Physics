# Could the detectors agree in advance?

[One pulse](../ONE_PULSE.md) · [Previous guide](who-kept-the-phase.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**The smallest useful picture is a set of six slips of paper.** Each stands for a detector. Before each launch let the detectors agree on any pattern of yes and no answers, using whatever they know about the wave. Now draw three slips at random. Only those stations are illuminated, each by an equal third of the wave.

If a selected station receives exactly the same pulse whatever the other two choices, its local answer could have been written on its slip in advance. The slips can be different on every launch. The model lets the stations share randomness and remember earlier trials. The present statistical forecast uses independent launches.

## Try to match these four probabilities

Half the launches are empty. Half send two photons in the same mode. In ordinary optics each photon has four equally likely possibilities in this example. It reaches the first, second or third active detector, or it is lost. If the two photons reach the same detector, it flashes once.

| Active detectors flashing | Probability per launch | Points |
|---|---:|---:|
| None | 17/32 | 0 |
| One | 9/32 | −1 |
| Two | 6/32 | +3 |
| Three | 0 | −18 |

The empty half explains 16 of the 17 parts in the first row. Losing both photons supplies the last part. Of the sixteen possible ordered routes on a two-photon launch, six send the photons to different detectors. That is the entire conventional calculation.

How would you mark the slips? If you mark three or more yes, sometimes all three drawn will say yes. If you mark only two, the chance of drawing both is at most one in five, and you get too many single flashes along the way. The [exact count](threeslips.md) shows that for **every** number of yes slips from zero to six the average score is at most zero. Therefore no mixture of those lists can win. The optical prediction scores $9/32$ of a point per launch.

The large penalty for a triple matters. Allowing an average change of just **1.34% of the probability mass** can erase the conflict. In fact a suitable mixture of lists with zero, two or three yes answers does exactly that by moving probability from doubles to triples. A missed gate must be kept in the accounting. With the registered conservative score, 1% missing logs defeated the test in all 10,000 simulated repetitions at that setting.

![A score for three active sites separates the models. It ceases to be the best choice when eight stations are available.](threeslips.png)

Why choose three? With a balanced choice of two the same source can be imitated by shared instructions no matter how many stations are available. [Sampling without replacement](stationurn.md) lets us answer the question at each size. With a growing active group selected from a vastly larger pool, exactly mixtures of ordinary Poisson counts can match the full family of tables in this one-input experiment. This still allows a laser whose brightness varies randomly from pulse to pulse.

## Where the phase went

We reached the slips by trying to explain interference using less knowledge of the detector.

1. **Swap the two paths before recombination.** A receiver with a record of a random preparation reversal can [hide the absence of a fringe in the pulse alone](pathmirror.md). Even every lossless two-path mixer can miss that trick.
2. **Sometimes insert a known plus wave.** For one photon in two matched paths, keep the memory intact, privately swap the paths with probability one half, and ask the receiver to detect a fresh reversal. [Add the two error rates](freshplus.md). At 3.94% on signal and 1% on calibration, at most 4.94% of the original photon probability can occupy the minus port. This statement concerns the pulse itself.
3. **Interfere the original pulse and block the minus port.** A [secret choice of two destinations](plussort.md) for the remaining field and a separate whole-input monitor can test for one photon in the plus port and none elsewhere. [Many destinations](manyroutes.md) can dispense with the phase dial, but extra gates introduce false alarms and losses.
4. **Challenge the count law.** A [continuous brightness distribution](capwaves.md) and a different detector response match every one-live-port record in the simulated route experiment. [Complementary random thresholds](threecaps.md) even match the two-port coincidence table. A third detector exposes that response law with an ordinary laser. This failure prompted the more general six-slip comparison, which assumes no particular threshold.

These are different experiments. The last one tests the joint answers to repeated local inputs. It does not measure the phase or the deposited action of an individual photon.

## Which physical assumptions matter most?

**Loss.** At 75% efficiency, choosing at least three quarters of the available stations lets prearranged answers fit every source in this family. A potential mark can miss out either because its station is not selected or because the detector misses a photon. [The exact relationship](activeshare.md) depends on which losses could already be present in the source statistics.

**False alarms.** In the half-active example, [an average of .6 independent background events](totaldark.md) across the active gates suffices to allow a list accounting for all raw counts. That is the exact large-array boundary. If the same independent background is physically applied after the signal answers on both sides, the conflict persists for any finite total background in the limit. A measured blank rate alone cannot justify that independence.

**Which stations were chosen.** A tiny timing or phase change might tell a detector who its partners are. It could then recover the whole pattern from a shared random seed. Equal mean intensities and matching timing histograms do not exclude that possibility. A source dispatching actual particles also need not give a station an identical local wave in every setting. This is a restricted test of local wave responses. It cannot rule out all classical models or establish a Bell violation.

## What if the stations can tell who else was chosen?

A detector that can resolve a tiny phase shift could learn the identity of its partners. A random offset shared with that detector can make every phase histogram at an outside meter identical. This breaks the argument from the six slips. We can ask how much the identity of the other stations would actually have to change the chance of a flash.

* **Limit the change on every launch.** [92T](partnerclue.md) proves an exact allowance of 17.2673 percentage points for the ideal table. This compares the ten possible groups for a given site at fixed prior information. Its planned two-million-launch test with a 15-point allowance had inadequate precision.
* **Allow bigger changes on some launches.** Average the range over stations and prior states and the [least average](tenpaths.md) falls to 3.90625 points. Averaging over pairs of groups gives yet another number. The constructions reproduce the full ideal pattern law. The proofs require independent fresh responses once group and prior information are given.
* **Try measuring the difference between inputs.** [92U](tenpaths.md) splits a single calibration pulse ten ways and recombines the outputs for one site. Differences show up in the nine ports that would be dark for identical routes. A little private random light on separate measurement trials sets a resolution limit. It also produces extra marks. The forecast passes a different test with two million signal launches and **twenty million extra comparisons**, at an assumed one monitor alarm per hundred million comparisons. A route hidden from the monitor invalidates the inference.

The 1.34% change earlier in this guide concerns a distribution of observed counts. The 17.27 and 3.91 points concern possible changes inside a receiver. They are different questions. None measures how much energy the detector receives when it lights.

## End-to-end assessment

| Question | What the geometry simplifies | What remains assumed |
|---|---|---|
| Where is the phase? | In two paths a private exchange reduces a worst-case angle bound to addition of two measured errors. | A known replacement, matched modes, a fresh reversal and no disclosure of settings. |
| What can a boundary record contain? | The six-site test replaces all possible shared records by seven weights, one per possible total. Only six are independent. The fixed score needs no fit. | The local waveform including timing and phase must be reproducible for every group. A general holographic boundary description could carry more information. |
| What does light minimize? | Overlaps of wave histories bound how well their destinations can be distinguished. | Nothing in these records selects a shorter path in spacetime or requires a signal from the future. |
| Why one fixed amount? | We can separate a count of marks from a measurement of their size. | The optical forecast assumes number statistics, splitting and detector response. No calibrated action or energy appears in the slip score. |

The conventional optical calculation is shorter for the four probabilities. The geometric and sampling arguments clarify which alternative explanations survive. All results here are mathematical or simulated. **There is no demonstrated departure from quantum mechanics and no end-to-end derivation of a physical action unit.** The [next assignment](../RESEARCH_PLAN.md) asks if measuring the work to reverse a change can tell us how different two records can be.

## Replay the twelve comparisons

From the repository root in an isolated Python 3.12.14 environment, install the pinned packages with `python3 -m pip install -r LocalExchange/requirements.txt`. The following shell commands copy the twelve studies into a temporary directory. The checker rebuilds their outputs separately and compares the 59 tables and twelve figures byte for byte. The original files stay untouched.

~~~sh
set -eu
subset=$(mktemp -d)
cp LocalExchange/common.py LocalExchange/verify.py "$subset/"
for study in pathmirror freshplus plussort manyroutes capwaves threecaps stationurn threeslips activeshare totaldark partnerclue tenpaths
do
    cp "LocalExchange/$study.py" "LocalExchange/$study.png" LocalExchange/"$study"-*.csv "$subset/"
done
python3 -B "$subset/verify.py"
~~~

The short route through the evidence is the four probabilities above, the proof for the score in Note 92Q, and its table of all 64 lists. The other studies ask what changes if a different part of the apparatus is trusted. Each note links its own test design in the repository. These are design records made before the respective simulations, with no external registration.

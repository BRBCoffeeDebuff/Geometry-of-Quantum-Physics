# What do three lamps tell us about a wave?

[Plan](../RESEARCH_PLAN.md) · [Follow a pulse](../ONE_PULSE.md) · [Previous guide](what-the-receiver-keeps.md) · [Reproduce the work](#evidence-and-replay)

**A simple geometry predicts how the apparatus responds to changes in the wave. We still start with a single excitation.** The most useful improvement is a way to distinguish three questions experimentally. Which lamp lights? What wave comes out? How much energy stays at the site? Different tests are required for each.

## A short experiment to picture

Three isolated sites receive a single excitation with weights 60%, 30% and 10%. They can share an apparatus prepared in advance. They cannot exchange further messages. Assume each launch gives exactly one lamp on this reference wave and its frequencies match those weights.

Cover the source, keeping the same launch clocks and receivers active. Suppose three quarters of empty launches are silent. The remaining quarter produce one report in the familiar proportions. Now send the excitation down the last arm only.

| Record | First | Second | Third | Silent |
|---|---:|---:|---:|---:|
| Reference | 60% | 30% | 10% | 0% |
| Vacuum | 15% | 7.5% | 2.5% | 75% |
| Last arm alone | 15% | 7.5% | 77.5% | 0% |

**Keep the vacuum reports and fill the silent part according to the new wave.** This predicts every one-excitation label distribution under the exact assumptions. The site that does not receive light sees a local vacuum. The difficult step is showing that getting one report on the reference guarantees one on all the other waves. Two unwanted amplitudes can cancel in a pair. With three paths, all three pairs cannot be opposites unless each amplitude vanishes. [The count proof](weakarm-proof.md) makes that argument quantitative. [The rate proof](vacuumvote-proof.md) covers even prearranged or entangled detector memories.

This helps design a test. Use a well-balanced calibration wave. A reference weight of one part in 100,000 on the third path can conceal a device that fails on half the launches for another input. [Finite sample design](weakarm-check.md).

## Change the time history

A stronger check asks for the original coherent wave after the sites act. Suppose that succeeds perfectly on the reference input. Then all other one-excitation waves come out as if the apparatus passes them unchanged with probability $1-b$ and substitutes a copy of the original with probability $b$. [The proof](thirdport-proof.md) applies even when another system is entangled with the new wave. It does not require an actual coin toss.

Attach a different external timing wave $e_i$ to each arm, normalized and phase referenced. All the joint geometry needed for two tests is the number

$$
L=\sum_{i<j}p_i p_j\|e_i-e_j\|^2 .
$$

This is the weighted spread of the marks. For pure shifts in a calibrated clock it is a sum of squared chords traced by its frequency components. If we can also test the original joint environment output separately, the predictions are

| Test | Failure probability |
|---|---:|
| Recombine the signal and look for the original wave | $(1-b)L$ |
| Look for the original environment state | $b(2-b)L$ |

For $b=1/4$, a reversal on arm two gives $L=1-(.6-.3+.1)^2=.84$. The signal passes 37% of the time and the apparatus passes 63.25%. The separate lamp frequencies stay at 60/30/10. A reference of three ordinary intensity readings does not establish the stronger coherent premise.

With only two arms [even the entire phase scan can be ambiguous](armexchange.md). The extra path changes which cancellations are possible. The time comparison is a distance in the space of records. A [minimum filling of a time history](route.md) still requires a physical account of which mark a surface actually acquires. Prescribing the marks does not derive them from the optical pulse or establish a physical higher-dimensional dual.

## Where did the energy go?

A single excitation in the field does not specify what an energy meter outside a returned reserve must read. [Two thirds of a field unit every time](thirds.md) survives exact reuse in a communication example. A [seven-level cycle](levelcycle.md) simplifies the energy accounting and a [tetrahedral state](tetraflow.md) reduces the construction to two optical modes. The receiver and its reserve already have a finer energy spectrum. The tetrahedron fixes correlations without choosing an absolute energy.

An actual surface record changes the experiment. [Recording the travelling energy](numberprint.md) can prevent perfect recovery. [A faint mark](faintprint.md) reduces the search for the best correction in this example to finding one point on a sphere. That is a geometric simplification within quantum mechanics.

For separate sites, a [weak independent mark and exact pure reserve return](portwitness.md) can force deposits to match arrivals. A 99.404% pass rate can still coexist with a left input flag on 70% of launches and a left energy receipt on just 0.035%. Accounting for both [energy levels](portprice.md) and [memory inside each level](levelmemory.md) is essential.

## How far is this from an end-to-end explanation?

| Question | What the work establishes | What is still supplied |
|---|---|---|
| Wave geometry | A weighted distance predicts two responses on unseen probes | The prepared amplitudes, timing marks and one device parameter |
| Counts | One reference and a vacuum table constrain all single-excitation reports | A quantum excitation, fixed local instruments, the norm rule and an initial calibration |
| Individual amount | Exact support constraints and counterexamples to inferring energy from a flag | Local spectra, energy balance and the scale of action |
| Physical discovery | Specific apparatus models can fail by large amounts | No experimental discrepancy with standard quantum physics |

For a specified ideal one-photon counter, the conventional calculation $P(i)=|\psi_i|^2$ is shorter. The geometry earns its place here by explaining which **unknown** readers a calibration permits. The next question is whether source measurements can establish the single-excitation premise without assuming it in the detector model. Even a successful certification would leave the physical origin of that sector open.

## Evidence and replay

Notes [54O](thirds.md), [54P](levelcycle.md), [54Q](tetraflow.md), [54R](numberprint.md), [54S](faintprint.md), [54T](portwitness.md), [54U](portprice.md), [54V](levelmemory.md), [54W](armexchange.md), [54X](thirdport.md), [54Y](weakarm.md) and [54Z](vacuumvote.md) link their protocols, proofs, numerical controls and data. These are calculations and proposals. No laboratory measurement was made and the literature checks establish no priority.

From the repository root in the [recorded environment](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_sitecounts.py
~~~

The clean replay reproduced 23 tables and 12 figures byte for byte.

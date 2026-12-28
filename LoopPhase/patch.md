# 29R · Can a failed reversal tell us when the wave chose?

[Research plan](../RESEARCH_PLAN.md) · [Prior work and test](patch-protocol.md) · [Proof](patch-proof.md) · [Calculations](patch-data.csv)

**A failed reversal cannot by itself date a choice.** One part of the recording surface may simply be out of reach. Even if the experimenter knows how much interference can be recovered from every pair of arrival times individually, a single device may be unable to achieve all those results together.

## Try three times

Choose two of three possible times and send a wave spread equally across them. A recorder leaves the times in place while making marks in two patches. Hand the signal and the first patch to an experimenter who wants to undo the recording. Lock the second patch away. Only after the recovery is finished, align the two times in the analyzer and ask whether the wave exits on the bright side. Vary its initial relative phase secretly and compensate it at the analyzer. This prevents a device that simply emits a fixed wave from simulating a recovery.

Imagine testing two recorders. They send back **the same raw signal for every input**. An experimenter told which two times are in play can do equally well with either recorder. Now require a single recovery without that information.

| What reaches the recovery device? | Device A | Device B |
|---|---:|---:|
| Untreated signal, no recovery | 62.500% | 62.500% |
| Signal, one patch and the identity of the pair | 81.250% | 81.250% |
| Signal and one patch, pair kept secret | **71.875%** | **78.738%** |
| Signal and both patches | 100% | 100% |

These are optimal or raw bright fractions for the ideal devices. Each has a fully coherent, reversible realization. The locked patch remains physically present.

![An exact interval of common recovery contrasts at fixed pair performance. The two illustrated devices separate only when the tested pair is hidden from the recovery.](patch.png)

## Why a loop changes the answer

For a pair of waves one can turn a phase dial until their marks align as well as possible. For three times there are three adjustments to make. First align 1 with 2. Then align 2 with 3. The setting for 3 against 1 is now constrained. The adjustments preferred by the three pairs can fail to close around the loop. This is already possible with ordinary phase shifts. A missing quantum register adds more ways for marks to disagree.

There is a shortcut in this model. The hidden patch has two parts in its state space. One stays still and the other turns by a third of a cycle between arrival times. Ask the accessible patch to distinguish those two possibilities. Use the answer to undo the turn, keeping the time alternatives coherent. The [proof](patch-proof.md) shows that this binary comparison reaches the best possible common reversal, even among channels allowed to reroute or lose signals. For Device A it succeeds in guessing the rotating part 62.5% of the time. For B the corresponding figure is 71.65%. These are guesses about a phase rotation, **not guesses about when the wave came**.

The conventional calculation uses a unitary coupling, a partial trace and a channel optimization. Geometry reduces the last step to distinguishing two alternatives, or to the angle around a loop for pure marks. The clock and its coupling are supplied. The result places no time coordinate outside spacetime and derives no physical trajectory by distance minimization.

## A specific early choice we could challenge

On a quarter of launches suppose something makes an unrecoverable, exact record of the arrival time, independently of the input. On other launches Device B acts normally. This destroys a quarter of the available interference. Test Device B with its optimal common recovery. In the ideal calculation the bright fraction falls from 78.738% to 71.553%.

A possible circuit has a three-level time input and two four-level registers. Prepare the two patches together and apply the controlled rotation in the [recipe](patch-proof.md). Independently check the calibrated source, lost-patch coupling and the recovery using known preparations. Physically isolate the missing register. Secretly choose each neighboring pair uniformly, and choose the relative phase from four quarter turns. Record one bit per launch. Assign independent fair bits on missing and out-of-pair outcomes. Never discard a launch. With 90% registration and 2% symmetric decision errors, the predicted means become 74.830% and 68.622%.

**Primary test.** With .003 absolute residual bias allowed on each probability, at least **749 bright bits in 1,036 independent launches** rejects this calibrated model with an early record on at least a quarter of launches. The [binomial design](patch-cost.csv) has size below .01 and worst-case power above .952 at the coherent target. Extra calibration trials are separate. Verify timing isolation, changes of basis, phase drift, loss, reset and bit assignment with independent controls. An extra signal carrying the pair identity can overstate recovery. Treat the test as inconclusive if these budgets cannot be certified.

A null has several explanations. Ignoring the accessible patch altogether loses more interference. Device A, with no irreversible decision, gives nearly the same bright rate as the quarter-record hypothesis for B. A random phase operation on a quarter of trials can duplicate the early measurement **exactly** in all accessible statistics. A hidden winner with no effect on any accessible state, control or readout also has no experimental signature. The test can exclude a specified amount of irreversible loss under calibration. It cannot identify a unique cause or a precise moment of selection.

## Does this explain a detector event?

The laboratory analogue predicts normalized powers over modes. The quantum model assumes states, amplitudes, probabilities and a final binary instrument. Both distinguish the two recoveries. Neither establishes a universal unit of action or a physical reason why a single permanent outcome occurs. An interpretation of a mark as a real change must say which future observations change with it.

[Code](patch.py) · [Figure](patch_plot.py) · [Basis and rank checks](patch-random.csv) · [Negative controls and synthetic trials](patch-trials.csv) · [Independent optimizer](patch_sdp.py) · [Optimizer table](patch-optima.tsv)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/patch.py
python3 -B LoopPhase/patch_plot.py
python3 -B LoopPhase/verify.py
# Optional independent check with CVXPY 1.7.5 and SCS 3.4.0
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/patch_sdp.py
~~~

Seeds 2912181–2912183. [Versions and clean replay](README.md). These are proofs, calculations and simulated tests. No detector data were used.

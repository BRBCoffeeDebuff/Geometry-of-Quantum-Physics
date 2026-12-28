# 26N · Does storing one excitation settle the outcome?

28 December 2026 UTC · [Research record](README.md) · [Prior work and test design](choice-protocol.md) · [Proof and numerical audit](choice-proof.md)

**One excitation can be stored across several receivers, give exactly one occupied receiver when read, and still retain the relative phase needed to reverse the transfer.** These are all predictions of ordinary quantum mechanics. The fact that a later readout is exclusive does not establish an earlier irreversible choice.

Suppose the receivers really had produced a classical label during storage. Allow each receiver to retain as much additional quantum information as it can. Let every failed transfer preserve the entire input. How much of the original phase could still be recovered? There is a sharp upper limit, calculable from a few calibration rates.

![Three receiver directions and their opposite probes. The conservative early-record limit is below the recovered contrast in a simulation.](choice.png)

## A test in two stages

Prepare a single excitation traveling in a combination of two paths. The paths have the same frequency. The two ways of adding the waves, with equal or opposite signs, give perfectly distinguishable inputs if the phase is preserved. Directly measuring which path is occupied would give the same 50–50 odds for both.

Transfer the wave into the receivers. Then choose at random what to do next.

* **Read the receiver labels.** Use these trials to measure how selective the receivers are. Include one label for failure to store. The arrows in the figure are directions of the prepared state, unrelated to the positions of detectors in space.
* **Undo the transfer.** On other trials reverse the couplings without reading the labels. Test for the equal-sign input. Subtract the fraction of positive answers for the opposite-sign preparation from the fraction for equal signs. Keep empty trials and all other failures in the denominators.

A perfectly copied label left in a place the reversal cannot reach limits the recovery. This remains true even if nobody reads the copy. Erasing a copy by coherently reversing the copying interaction requires access to the copy itself.

## A worked example

With two perfectly selective receivers, each stored label tells us which path supplied the excitation. The relative phase has disappeared from those branches. If a tenth of the launches bypassed storage, that tenth alone could account for up to ten percentage points of recovery.

With **three** receivers, each is tuned to a different combination of the two paths. For each receiver in turn, prepare the input it should almost never accept. In our example, receiver A accepts its opposite input on 1.2% of launches. So do B and C with their respective opposite inputs. Add these three rates to get $e=0.036$. Separately the active fraction on a fair mixture of paths is $s=0.9$.

The [geometric bound](choice-proof.md#2-the-optimal-ceiling-and-a-reduced-calibration) on the absolute recovery difference is
$$
1-s+\sqrt{e(2s-e)}=0.352 .
$$
The first term credits all the bypassed trials. The square root gives the largest remaining contrast that could fit inside the recorded labels. A receiver rules out part of the input space whenever it responds very differently to two opposite states. Each record leaves less room for the other phase to survive. A model that preserves the maximum permitted phase in each label reaches this limit.

A reversible transfer instead predicts **0.792** after allowing for an 80% efficient final counter and a 1% false positive rate. In our [simulated experiment](choice-rates.csv), even after allowing simultaneous uncertainty and calibration bias, the recovery was above **77.5%** and the classical record ceiling below **42.8%**. This is a test of the design. No apparatus was run.

## What could fool us?

If a control wire tells the final reader which sign was prepared, the test can appear to succeed with complete loss of phase in the receivers. The [deliberate failure](choice-failures.csv) gives exactly the same 79.2% contrast. The input and its isolation must be trusted. Ordinary loss or a forgotten copy can also spoil recovery without establishing any fundamental collapse.

The conventional calculation uses a unitary exchange followed by either a projection or its inverse and a final test. A classical wave can reproduce the same fractions of returned power. Quantum theory adds the single-excitation preparation, occupation measurements and their probability rule. The geometry makes the limit on recovery easy to calculate. It supplies no mechanism for choosing which outcome we experience.

**Implication for the original minimum rule.** A hidden winner that leaves all the other coherent amplitudes available for later use can evade this argument. A winner that creates an ordinary classical receiver record before the reversal is constrained by it. To advance the theory we must say exactly when, if ever, those other amplitudes physically stop contributing.

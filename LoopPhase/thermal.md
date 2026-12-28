# 29G · Warm the same device

[Plan](../RESEARCH_PLAN.md) · [Search and commitments](thermal-protocol.md) · [Proof](thermal-proof.md) · [Reproduction](README.md)

Imagine two little devices. When cold, each is empty half the time. Every nonempty reading comes with a clock label of one. One device always contains one unit of energy on those trials. The other contains half a unit or one and a half, equally often. The cold labels and the average energy cannot distinguish them.

Warming the devices gives a clue. States of higher energy gain more statistical weight. In the second device, warming favors the one-and-a-half-unit states by more than the lower ones lose. With a specified temperature change, the first device is empty **20%** of the time and the second **16.67%**.

![The same cold labels can conceal different energies. A late reporting error mimics a fixed step and a drifting clock mimics a split. The right panel is the minimum thermal score for a proposed error fraction.](thermal.png)

## What is established?

Assume equilibrium with the same set of states at both temperatures. The physical energy determines how warming changes their weights. Assume an unchanged clock readout, that the empty label always means zero stored energy, and an independently calibrated mean energy in the cold preparation. No assumption of one energy per nonempty label is needed.

We can predict how much the clock histogram must change **at a minimum**. If the change is exactly this small, then the physical energy must equal one fixed step times the indicated label on every occupied state, up to sets of probability zero. For a binary clock the calculation uses only the ratio of occupied to empty readings at each temperature. In the worked example divide the warm odds by the cold odds and then by four. The result is one for a fixed step and 1.25 for the split. With the exact mean and empty reference, a score below 1.12336 rules out half or more of the nonempty cold preparations being wrong by at least half a step. The [sharp bound](thermal-proof.md) also covers more than two labels.

**The conclusion concerns energy in the device during preparation.** It does not tell us how much enters a detector later. Even a report wrong on every nonempty trial can survive this test. In [one simulation](thermal-trials.csv), a fair coin chooses a report of .5 or 1.5 only after a genuine unit energy state was prepared. Warming still gives precisely the fixed-step prediction.

## An experiment and two ways it can fail

Use a single localized device with an independently read binary clock label. Isolate it after equilibration, measure the label with the same apparatus at both temperatures, and use a separate energy balance on fresh cold preparations. Keep fixed the Hamiltonian, clock, gain, gate and accessible states. Switch only the bath temperature. Calibrate thermometers independently of the predicted step. Check equilibration by varying dwell time and approach direction. A clock frequency used to infer its own energy through an assumed Planck law would make this test circular.

* If the clock falsely calls one sixth of warm empty preparations occupied, the fixed-step device gives **the same two histograms** as the split one. Temperature-dependent dark counts and metastable states must be independently bounded.
* A second [counterexample](thermal-data.csv) stores some energy even in the apparently empty state. It agrees exactly on both label histograms and the overall cold mean. Its nonempty energies vary. Energy in a bath, reference or hidden mode cannot automatically be assigned to the clock.

Pair one cold and one warm preparation independently. Compare the pairs in which only the warm member is occupied with those in which only the cold one is occupied. The fraction pointing toward warmth among such pairs is .8000 for fixed energy and .8333 for split energy. Record all four combinations, missing readings and timing. The method uses the total number of disagreements as well as their directions. The [design](thermal-cost.csv) uses **17,352 pairs** for this distinction with the stated .002 direction bias, size .005 and at least .95 power. It tests the entire equilibrium and readout model. Excluding broad classes of errors is harder. The conservative second design needs 393,432 temperature pairs and another 505,768 pairs for a separate cold energy check. See the [exact decision rules](thermal-proof.md). The counts are calculations, not experimental observations.

## Why retain this?

In ordinary quantum mechanics a specified Hamiltonian gives the Boltzmann weights by summing over its levels. That is the shortest forward calculation. Here we reverse a small part of the inference. One independent mean and a change of preparation replace the assumption of a definite energy for each clock label. We add a thermal preparation law, a trusted empty state and temperature-independent labeling. The proof also works for classical equilibrium ensembles with continuous energies. It establishes neither a universal step size nor an origin for individual choices. The [29A energy calibration](loop.md) still supplies the candidate step. A direct check of subsequent reports remains necessary.

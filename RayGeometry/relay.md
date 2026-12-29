# 34T · All the energy can arrive in the wrong state

[Research record](README.md) · [Question and precedents](relay-protocol.md) · [Proof](relay-proof.md)

The [previous calculation](collect.md) explained how to transfer a wave when the storage device is a known set of oscillators. Can we remove that assumption? Build the memory from exactly the same kind of system as the source instead. Both systems give the expected wave states in every equilibrium test. Both have one additional internal state.

**In this model all the energy can arrive in the memory, yet no allowed direct exchange can make the intended pair appear more than 75% of the time.** This is a limit even if we change the coupling strengths and phases throughout the transfer, or wait as long as we like.

## Why the mismatch?

Start with one low and one high excitation. The high one carries three times as much energy. Both can move between the two systems, but only between matching frequencies. The extra internal states make two groups of possibilities that never mix. One group connects through a stage where only the low tone has moved. The other connects through a stage where only the high tone has moved. Nobody has to measure which came first.

The initial state has a quarter of its weight in the first group and three quarters in the second. The desired state in the memory requires the reverse. The allowed interactions cannot exchange weight between those groups.

![Starting and intended states have reversed weights in two invariant groups. At frequency ratio three the best pair match is 75 percent even with complete energy transfer.](relay.png)

Give each group its best possible match. Multiply the lengths of its starting and target components, add the two products, then square. This gives $(\sqrt{.25\times.75}+\sqrt{.75\times.25})^2=.75$. A particular constant interaction reaches the bound. On this pair, every trial then stores all four energy units. A separate test of the stored state finds a 25% chance of the extra internal state. It has exactly the same energy.

This result also matters for waves prepared by the original steady forces. With mean number one in each mode, the one-of-each part alone bounds the chance of a perfect whole-wave match by **96.41%**. That is an upper bound. We have not shown that it is attainable.

## What failed, and what works?

* **Using the same source assumptions on both sides failed.** The common sheet schedule still transfers each tone separately with certainty. With the pair and both internal states present it gives only a 45.22% exact match. Even the most favorable direct control cannot reach 100%.
* **One known intermediate bank works.** Transfer through the [sheet schedule](collect.md) into ordinary oscillators. Then run the receiving device's version of the same schedule in reverse from that bank. It writes the state correctly into the second system, with the bank empty again. This takes two operations, coherent storage of every participating mode, known control phases and the extra hardware. It restores the missing physical assumption.

## How to check the distinction

In an engineered simulation of the two systems, compare the best direct pair transfer with a transfer via the calibrated bank. Use the same one-of-each preparation and the same final analyzer. Check total stored energy in separate trials. To test the state, transfer the receiver output into a fresh calibrated ordinary bank by the sheet rule. Look for the original pair there with the receiver and source empty. Calibrate this analyzer independently with the intended pair and the orthogonal extra state. Perfect transfer of the known pair forces the orthogonal state to fail that exact projection. An energy-only meter cannot tell them apart.

Use [175 independent launches per design](relay-test.csv) with total probability bias at most .01. Reject the direct upper bound if the entire possible range of measured fractions exceeds .875. Reject perfect transfer through the bank if the entire range falls below .875. Each preselected direction has risk below .01 under its law. Include unresolved records and failures to reset in those ranges. Control number preparation, link signs, unwanted mixing of the two equal-energy states, loss, memory reuse and analyzer errors. Extra mixing could break the bound by changing the allowed operations.

The two models and the analyzer use conventional quantum mechanics. The result is a counterexample to an inference from the source geometry. It gives no evidence of extra levels in actual light and does not explain how an endpoint measurement becomes one stable record.

[All control settings](relay-data.csv) · [Single excitations](relay-single.csv) · [Bank test](relay-bank.csv) · [Solver](relay.py)

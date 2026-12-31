# 54I · How often can the light be absent at a mean of one photon?

[Proof](vacuumcap-proof.md) · [Checks](vacuumcap-check.md) · [Literature and protocol](vacuumcap-protocol.md)

Suppose the light must carry an unknown qubit well enough for a receiver to recover it perfectly. The source has one state at each energy step, and it can start in a coherent combination of steps one through eight. A second experiment counts photons instead of trying to recover the qubit.

**Even at the minimum average cost, the counter can be empty on seven runs in sixteen.** At that extreme eight runs in sixteen give one photon and one in sixteen gives eight. Those are probabilities for an equal mixture of the two logical inputs. Counting can destroy the very phase information the receiver needs. It would be wrong to say that an empty pulse by itself delivered the qubit.

![Maximum empty fraction and compulsory bright tail as the store grows, with a plot of the two routes through the store](vacuumcap.png)

Follow the dots at right. For one input, the store usually keeps its energy and occasionally spends everything. For the other, it always drops one step. In both cases the remaining energy is uniformly spread from zero to seven. The receiver can undo the encoding without asking the store which happened.

The limiting histogram is forced by perfect recovery and the maximum empty fraction together. A source that emits exactly one photon is equally economical. And if we allow two internal states at one energy, [a control](vacuumcap-extra.csv) **beats the one-photon mean**. We need to ask how much of the apparent unit came from counting the hidden states of the source.

This is a prediction of ordinary quantum dynamics with a specified energy ladder and a coherent receiver. It takes the photon energy and probability rule as inputs.

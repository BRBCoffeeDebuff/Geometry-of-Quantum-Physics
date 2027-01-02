# 56R · Giving the reader the whole surface still misses weak light

[Proof](extralight-proof.md) · [Checks](extralight-check.md) · [Literature and protocol](extralight-protocol.md)

Suppose the [random sheet](sheetstrength.md) really contains everything an ordinary detector can know about a pulse. Let the pulse move the sheet by exactly the shape that minimizes its cost. Give the detector every value, including the hidden interior, perfect computation and its own random choices.

Send either a blank or a weak pulse. On pulse launches choose its sign secretly with a fair coin. The two signs carry the same action. Allow one false alarm per hundred blanks. Use a pulse of one quarter of the calibrated action unit, as in an ordinary coherent state with mean photon number 0.25.

| Apparatus or rule | Predicted fraction of pulse launches with a click |
|---|---:|
| Best possible classical reader of this sheet at that false alarm rate | 5.77% |
| Ordinary photon counter at 80% efficiency with independent 1% background | 18.95% |

There are three preparations, one binary report and no discarded launches. The [checks](extralight-check.md) explain what would have to be measured. The numbers are population predictions.

## Why extra access fails

Once the edge is known, the statistics of the rest of the sheet are identical whether we sent the pulse or left the source off. The optimal classical decision is simply to look for an unusually large component along the prepared pulse shape, of either sign. A real photon counter need not work that way.

![The best reader misses the counter response at weak power. Matching the full response by adding a linear interior signal requires a larger sheet cost as the blank rate falls.](extralight.png)

An escape is to let the source write a second signal into the interior while holding the edge fixed. If the extra signal varies **linearly** with the wave and has finite squared-gradient cost, we can calculate the minimum needed to reproduce the full quiet-probability curve. In this example with one mode it multiplies the total two-sided cost by **40**. The finite pulse test alone gives a weaker constraint. This quantity is an abstract cost of writing information on the sheet. There is no conversion here to joules spent by a detector.

The [one-mode phase-space obstruction](extralight-protocol.md) is known. Its significance for this project is that deriving the correct noise spectrum has left out something essential to detection. A phase-sensitive quantum detector, a change in the source encoding, or a different physical description of the sheet requires its own test. The negative result challenges this specific classical reading of the minimum. It gives no violation of quantum mechanics.

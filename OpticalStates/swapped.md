# 45J · Change which detector gets the light

[Plan](../RESEARCH_PLAN.md) · [Previous test](brightcover.md) · [Literature](swapped-protocol.md) · [Proof](swapped-proof.md) · [Checks](swapped-check.md)

Send everything to one counter. Now turn a dial until half the power goes to each. Suppose each counter's firing rate follows the measured power, with the same efficiency on both sides. If the chance of **neither** firing stays the same, the chance of **both** firing has to stay the same too. At the first setting one port was dark. Under ideal background conditions there can be no double there. The same must then hold at balance.

That looks much simpler than [fourteen routes](brightcover.md). But what ensures the chance of silence is unchanged? With the individual rates already fixed, assuming that silence transfers exactly amounts to assuming that the double rate transfers. We have learned where to test the model. We have not explained the missing piece. Ordinary matched optical detectors have a [known reason](swapped-protocol.md) for the constant blank rate. They can see the same total number of photons whichever way the light is divided. Two photons still give doubles because the *individual* threshold rates now bend away from proportionality.

## A useful calibration result

Suppose one detector sees 75% of arriving photons and its neighbor 85%. With a single photon, merely steering the input from one side to the other can change the chance of silence by ten percentage points. Try a fair coin on each launch. On heads, switch which detector receives each optical output. Switching the names on the data afterward cannot do this.

With this interchange, even for arbitrary incoming photon numbers, the change in silence is at most **half a percentage point** under a standard loss model. With only one populated input it is at most **a quarter of a point**. Both limits are reached with two photons. With exactly one photon the mismatch effect vanishes.

![Blank probability spans before and after the interchange, at high efficiency and at much lower efficiency. The left scale expands the region near zero.](swapped.png)

The high-efficiency conclusion fails for weak detectors. The right panel uses 6% and 14% counters. Some twenty-photon inputs matter more than two photons can. The blue curves bound any two inputs by the spread of the possible readings at fixed total photon number. A particular optical rotation may cover less of that spread.

This result helps design a test of detector response. It uses the optical counting law in its proof and therefore cannot explain the origin of that law.

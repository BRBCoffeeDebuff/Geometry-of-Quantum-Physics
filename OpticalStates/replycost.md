# 39S · The cost of an adequate reply

[One signal](one-signal.md) · [Question and literature](replycost-protocol.md) · [Controller](replycost-proof.md) · [Limits](replycost-bounds.md) · [Checks](replycost-check.md)

**A meter can be too precise for the job.** We asked a receiver to listen to light for one pulse duration, remember five bits and use them to send a reply. The incoming wave reverses halfway through. The receiver knows the shape but has to estimate how strongly the wave pushed, including its sign. A good reply reduces the action of the combined history without spending too much energy on the return.

A reading near the upper end of the allowed range is a clue. A reading *beyond* that range must include some noise. We can use this knowledge when choosing among 32 possible replies. Changing the thresholds and the strength of each reply lets a less precise meter do the job.

## A worked comparison

Send fifteen preparations, each containing one photon on average at full strength. Measure energy in units of $\hbar/\tau$ for a pulse duration $\tau$. A movable pointer coupled to the field adds noise to the outgoing line, even when no light is sent in. The [previous precision target](effort.md) required over 2,010 units of that mean energy. A revised table succeeds at **195**. At the new design precision, the earlier table misses the target for an input about a quarter of full strength.

The required average accuracy is the same at every possible input strength. Individual replies can still be wrong. The plot on the left shows how much difference a small improvement makes close to the required accuracy.

![At effective strength 10.65 the revised decoder beats the earlier one. Charging both signal and meter energy selects eighteen preparations for a Gaussian position reading.](replycost.png)

## How much light should we send?

The meter can listen more gently to a brighter signal. Pay for the incoming signal at full strength as well as the meter's radiation on a blank. For a Gaussian pointer reading with five bits available to select the reply, **exactly eighteen** preparations give the lowest required field budget. The [bounds](replycost-data.csv) cover every allowed time weight and every five-bit table. Seventeen cost over 92.40 units. Eighteen can do the job for less than 92.09.

Allow a more general quantum measurement on the same kind of probes and we can narrow the best count to **seventeen or eighteen**. We have yet to decide between them. Charge twenty units per signal instead and the best count for the Gaussian receiver drops to sixteen. With freely adjustable brightness even the integer choice goes away.

**What survived?** One distance on the time sheet still sets the precision of a weighted reading. The best decision also depends on the range of possible inputs and the price of mistakes. The count comes from buying identical pulses one at a time. We supplied the quantum state, the action unit, the instrument and the rule for recording results. The calculation gives no reason for a detector to accept a fixed packet of action. A classical instrument given the same noise law would use the same table.

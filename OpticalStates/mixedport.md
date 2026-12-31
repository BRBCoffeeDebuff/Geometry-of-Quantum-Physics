# 59I · Two tests even when phases change

[Proof](mixedport-proof.md) · [Checks](mixedport-check.md) · [Literature and protocol](mixedport-protocol.md)

A meter can hide some of its information or flip a sign. The [first unused-output test](unusedport.md) then overstates what we know about the price. We can recover a sharp comparison near a dark output by using two settings after the report arrives.

* Recombine **all paths** and count the fraction $D$ outside the original equal wave.
* Choose one path with the reported probabilities, leave it aside, and recombine the others. Count the unused fraction $W$.

Suppose three paths retain half their average interference. Then $D=1/3$. If the second test gives at most **1%**, the mean squared movement of the three estimated shares must be at least **0.23429**. With aligned pure waves the earlier guarantee was 0.32667. A meter that sometimes flips the sign of one path really can achieve the lower price.

![A sharp lower limit at three paths and the limits of the construction at eight](mixedport.png)

With exactly zero unused light, the report must leave either the undisturbed equal wave or one definite path. This holds even when we have access to only part of the meter’s record. The choice of arm must use the true conditional intensities after the available report. A meter that merely prints some numbers does not satisfy that premise automatically.

The bound is tight for every sufficiently small leak, with any finite number of paths above two. At three and four paths the same construction covers the entire plotted type of comparison. The shaded part of the eight-path panel is where that construction would require probabilities greater than one. The numerical search suggests a gap. The proof below does not assign an optimum there.

This is a test of a wave and a classical report. A fully definite path in this mathematical sense does not tell us why a detector receives a fixed physical amount.

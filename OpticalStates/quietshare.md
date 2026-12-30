# 45K · A price for agreeing which lamp lights

[The plan](../RESEARCH_PLAN.md) · [Previous](swapped.md) · [What is known](quietshare-protocol.md) · [Proof](quietshare-proof.md) · [Tests](quietshare-check.md)

A wave divides between two counters. Each can miss a signal. Suppose each responds to its own wave, a local instruction prepared in advance and fresh private noise. How closely must the instructions be related if we want the two lamps never to light together?

**Allow part of the light to go to a dump.** The left lamp can then receive a quarter of the light while the right lamp receives a quarter, a half or three quarters. The local instruction for the left lamp must work with all three neighbors. It may even tell the lamp to switch off again as the light gets brighter.

Here is the picture for two counters each 80% efficient. A lamp receiving a quarter of the light must fire on 20% of launches. Try to pair two instructions that both say yes that early. If we send one quarter to each lamp and dump the rest, both will fire. Such a pair is forbidden. In the picture every white square has this problem.

![The forbidden lower triangle of two threshold bins and the least mutual information as more powers are tested](quietshare.png)

The least possible overlap of information in the two instructions is **0.722 bits for steps of one quarter, 1.034 bits for steps of one sixteenth and 1.168 bits for every possible fraction**. For perfect counters every halving of the step costs one more bit. We can achieve these numbers, using a correlated pair of thresholds, and prove that even arbitrary local rules cannot improve on them under these assumptions. The continuum calculation for already ordered thresholds is an application of [known probability theory](quietshare-protocol.md).

This is mutual information, a measure of how much knowing one instruction reduces uncertainty about the other. It is neither the number of wires nor a count of physical bits stored in a hologram. A physical source carrying an exit label chosen **after** seeing the split falls outside the model.

## Where the time geometry enters

The [minimum filling of a light history](clock-proof.md) assigns an action to the incoming wave. When a passive device sends a fraction $x$ of that action to a port, its amplitude scales by $\sqrt{x}$. That gives us a precise local label. With independent responses and invariance of silence under all divisions, the usual exponential law follows. That is a good model for a coherent wave, but at half power independent clicks at rate .4 give 16% doubles. A single photon seen at efficiency .8 gives the same .4 at each counter and zero doubles.

Allowing correlation repairs the local imitation at a measurable price in the model. A physical boundary theory now has to say where the correlated records come from or which local premise fails. There is still no reason here for a universal action spacing.

**Simplicity verdict.** Standard optics needs one excitation, a passive splitter and calibrated counters. That calculation is shorter. The local model is useful for identifying exactly how much hidden coordination the optical fractions leave unexplained. [A finite six-setting test](quietshare-check.md) asks whether even a quarter of a bit suffices in a noisy example.

# 48B · The meter says one. Did it also learn when?

[Proof](quietsum-proof.md) · [Checks](quietsum-check.md) · [Sources](quietsum-protocol.md) · [Plan](../RESEARCH_PLAN.md)

Take a source in a coherent combination of two alternatives. One pushes the meter early, the other late. Either way the total is one. After reading the meter, bring the alternatives back together. If no trace of the time remains, a suitable output stays dark.

**Two meters can agree about every total and still give very different interference.** With ordinary vacuum in the modes that can reveal timing, the dark port lights on 31.6% of starts in this example. Prepare those modes with a wide spread in position and a narrow spread in momentum, and that rate can fall to 2.5%. Both meters have the same readout guarantee for the sum.

![Same sum response, very different source fringes. The necessary and sufficient prices per time bin converge as the allowed loss shrinks.](quietsum.png)

The hidden record is in the unused light. Subtract two times to isolate the part that tells us the schedule. Combine the same difference measurements on the discarded beam. Anyone with that beam could learn something about the arrival even when the displayed sum is unchanged. That limits how much interference we can recover from the beam we kept.

## The price of keeping a secret

Suppose the largest allowed total is one unit of coherent displacement. Ask for at least 99% interference visibility between every pair of equal-total histories. In a large device the leading preparation cost for protecting those histories is about **25 oscillator excitations per possible time**, rising inversely with the allowed loss of visibility. That estimate is asymptotic. The [finite bounds](quietsum-data.csv) show how close it is for other budgets.

In the opposite direction, if we have access to both beams, we can reverse the mixer, measure the sum and correct the phase using the remaining waves. That procedure requires a working memory of the wave and control of the original source. We cannot make the information disappear simply by ignoring it.

The shortest quantum explanation is that the two source alternatives multiply their interference by the overlap of the two meter states. The geometry helps us separate one common direction from all the directions that reveal differences. We still assume the controlled shift, the ability to prepare the source and a rule for reading the detector. The next check is whether preserving every pair is enough for a whole quantum measurement.

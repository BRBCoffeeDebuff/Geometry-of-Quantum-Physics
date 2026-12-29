# 35U · What changes when light comes from both sides?

[Derivation](reverse-proof.md) · [Joint test](reverse-check.md) · [Research plan](../RESEARCH_PLAN.md)

Send one identical photon from each side into a balanced splitter. Independent tokens would go to different outputs half the time. The photons go together every time in the ideal experiment. This is the established Hong–Ou–Mandel effect. [Earlier work](reverse-protocol.md) already obtained it from probability rules for two identical particles.

**A useful way to see it is to run the preparation backward.** Start with both photons on the left and run the reversed mixer. The [one-input calculation](order.md) gives one photon on each side half the time. Now assume the probability of this transition equals that of its reversed transition. In the original experiment both photons must go left half the time. The same argument gives half the time on the right. Nothing is left for a split.

This added symmetry is about the chance of a whole transition between specified preparations. Ordinary independent tokens keep track of which token was which. There are two distinguishable ways to split them, and the symmetry on the list of energy readings fails. Real photons with different polarizations can also split half the time. The preparation matters.

## A second condition for more light

Erase one randomly chosen unit from the final list of readings. Compare the resulting probabilities with repeating the experiment after leaving one random unit out at the source. If these agree for each total, reversing the experiments where all remaining units go to one side gives every detector's full histogram. [The proof](reverse-proof.md) uses the chance that a sample of one, two, three or more units all land there.

With just two outputs this solves the allocation problem at a fixed total. Once we know how much went left, the rest went right.

![Coalescence of two identical particles and six joint outcomes that can hide in three individual histograms.](reverse.png)

## Where the argument fails

With three detectors, start with two units in the first input, one in the second and zero in the third. For the mixer in the [test](reverse-check.md) two possible rules pass all the comparisons above, including reversing every transition. One rule gives an output of two, one, zero about 6.17% of the time. The other gives it 8.64% of the time. **Every detector's own histogram agrees.** The difference is in which readings occur together.

A joint measurement can expose the difference. [1,774 independent launches](reverse-test.csv) would suffice for this pair of models if the systematic errors fit the stated budget. This is a proposal. The alternative is a probability table satisfying the specified checks. Its physical implementation remains open.

The ordinary quantum calculation works at any number of ports. It adds amplitudes for indistinguishable paths before squaring. The reversal argument makes the two-output effect easy to understand but at three outputs it still needs another principle. The next test asks what is lost when we deliberately scramble the phase.

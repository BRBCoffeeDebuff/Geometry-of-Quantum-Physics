# One amplitude for several paths of light

[Plan](../RESEARCH_PLAN.md) · [Prior work and test design](jointscan-protocol.md) · [Proof](jointscan-proof.md) · [Reproduction and instrument](jointscan-check.md)

Imagine two colors of light made in pairs. Each color has a dial that can be turned through a cycle. Reverse the sense of the second dial, keeping its zero fixed. Every pair count still agrees. So does any test built from probes set along the real axes. Is the reversal just a convention?

It would be a convention if we changed the mixing apparatus along with the dial. Hold the apparatus fixed. The reversed rule now demands a **negative chance** for a permitted combination of quiet and responding outputs. This is a useful failure. The way two paths can mix carries information missing from their separate geometries. For practical passive mixing use two paths at the **same** frequency, or specify and calibrate a frequency converter.

![A reflected pair scan needs a negative probability after mixing. Fixed and randomized pair phases give two different physical curves.](jointscan.png)

**Left.** Make two independent copies. Compare corresponding paths by adding and subtracting their waves. Require quiet on both sum outputs and all remaining difference outputs, with a response in one sampled direction. Use a 40% tap. Sampling the two basic paths individually misses the mistake. Sampling their difference would require a probability of $-3/32$ under the reversed rule. This is a mathematical exclusion. No source is expected to emit negative counts.

**Right.** Compare two realizable sources with exactly the same pair statistics. One keeps its phase. The other chooses a fresh phase independently on each launch. Ignore the sum beams. Ask how often both main difference paths are quiet and at least one of the taps responds. At the mark the ideal rates are **3.125% and 8.705%**. Full counting statistics of the inputs in their original basis cannot separate these sources. A suitable coherent reference also separates them and can be simpler if readily available.

## What the argument buys

A quiet scan asks how often a detector stays silent as we change a known reference wave. Impose a small number of rules about blanks, independent copies, mixers and ignoring outputs. For a sufficiently regular scan, suppose the probability on the right initially rises more slowly than the sampled fraction. In ordinary counting language exactly one quantum is absent in the total difference beam. Consistency with a fixed choice of mixed samples forces the entire joint scan to have the form of **one pure quantum state**. The state can be entangled. Its shape is learned from the scan, never from that missing count alone.

Ordinary quantum theory gets the null immediately. Exchanging identical pure inputs changes the sign of all difference waves. A term with one excitation changes sign and therefore vanishes. The reverse argument costs a continuum of reference settings and a rule for their marginals. For two paths four tap outputs suffice to inspect all the relevant curvatures at once. A source allowed to reuse a secret phase on both copies breaks the inference.

The result explains why the phases must fit together for this class of preparations. It still presumes how physical modes compose in the apparatus, a calibrated vacuum and a rule for probabilities. It supplies no universal action scale or selection of one record. All plots are calculations.

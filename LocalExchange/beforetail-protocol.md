# 67A · Can switches during a pulse close the leading-edge loophole without discarding late trials?

31 December 2026 UTC · [Source 1330a679](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1330a679dff3ff826243691cc4867495fd9d8124) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior

Retain the [66Z](earlypiece.md) delay of one slot and equal pair settings at $a=.25$. Allow programmed downstream phase shifts between occupied slots. Match the **entire complex waveform up to a deadline** at each selected lamp. Keep every launch in the probability denominator, including those with late arrivals and missing marks. Test whether any causal local history reader with arbitrary prior randomness can reproduce the complete count record. Unlike 66Z the phase need not be constant through the pulse.

* [30N](../Absorption/locality-proof.md) and [66W](watchedtap.md) already give the triangle obstruction for identical fields. The remaining question concerns an optical implementation with a delayed arm, a switch, later distinguishable tails and a causal deadline.
* [Specht et al., Figs. 1–3](https://arxiv.org/pdf/0905.4583#page=2), [Nature Photonics](https://doi.org/10.1038/nphoton.2009.115), demonstrated within-packet phase control. [Aerts et al., pp. 3–4](https://arxiv.org/pdf/quant-ph/9912064#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.83.2872), already use switching on the delay scale in a Franson comparison. [Vedovato et al.](https://arxiv.org/pdf/1804.10150#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.121.190401), address a time-bin Bell test without the intrinsic postselection loophole. They concern two parties measuring entangled pairs. Here one input and three local fields are tested against prior instructions, with no Bell claim.
* Searched subsequent time-bin, pulse manipulation, interferometry and postselection work. Public results and accessible full text only. No priority claim.

## Fixed design

Prepare one coherent train of $n$ equal, nonoverlapping, identical pulselets in a single normalized temporal mode. Slots are one arm delay apart. The prompt arm starts with the same phase in every setting. Try the 66W phases only when the delayed arm becomes present. Read the three lamp latches at the end of slot $n$ before the tail. Score the 66W pair disagreement without discarding late arrivals. Hold out $n=1,2,3,4,16,32$ in addition to the primary $n=8$. Compare with unswitched phases, a phase change applied one slot too late and independent dephasing. Verify complex matches to $10^{-10}$ and the noisy generating-function predictions by an independent enumeration of photon arrival bins to $10^{-10}$.

Use the 66W number mixture (.03, .96, .01) in the train mode, efficiency .85 and dark probability .0001 over the **whole** latch gate at each output. Randomize settings uniformly. Count all eight deadline patterns and late records separately. In 20,000 independent launches at eight slots, seed 67001, reject the causal local assignment at mean score above .726 with adverse uncertainty allowance .018. Include a gate-margin and switching error discussion. Any bound for imperfect optical matching requires a separate premise.

## Search log

~~~text
site:arxiv.org time dependent phase modulation unbalanced Mach Zehnder pulse overlap central time bin postselection loophole time-bin single photon interference switching phase causal
site:arxiv.org temporal Bell inequalities postselection loophole active phase switching time bins Franson interferometer crossed paths feedback late choice
site:arxiv.org single photon Mach Zehnder fast phase switching which path delayed choice temporally shaped waves time resolved delayed recombination late choice interference
site:arxiv.org time bin interferometer gates loophole-free time-bin measurements active switching late phase modulator three events noncontextuality Specker
site:arxiv.org hidden variable temporal postselection phase switching delayed Mach Zehnder matched pulse histories causal detectors time arrival memory delayed pulse distinguishability
site:arxiv.org "delayed choice" noncontextuality causal interferometer time bins delayed phase settings 2026 quantum physics
site:arxiv.org single photon coherent control pulse shaping emission temporal modes interference cancellation one port variable delay intensity visibility unbalanced interferometer
~~~

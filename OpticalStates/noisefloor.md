# 42S · How much Gaussian noise would help?

[Research plan](../RESEARCH_PLAN.md) · [Literature and predictions](noisefloor-protocol.md) · [Proof](noisefloor-proof.md) · [Tests and costs](noisefloor-check.md)

A kick at one time and its opposite at another gave a beautiful picture of a fluctuating boundary. It reproduced the variance of the quantum vacuum. It [failed a test with two different receivers](pairweyl.md). Can extra random fluctuations repair the picture?

Think of adding independent hiss with the spectrum of the vacuum. Measure the amount by **variance**, with one unit corresponding to an entire vacuum contribution. Three standards give different answers at the conventional commutator scale.

| Question | Answer for the paired law with fixed positive jump size |
|---|---|
| Could all linear measurements describe a state of the abstract quantum field? | Below .445139 units of added hiss, no. At and above one, yes. The interval in between remains open. |
| Could we make this by superimposing classical random signals on vacuum? | Exactly one or more units suffice if we allow idealized signals of unlimited bandwidth and energy. |
| Could we have the exact law at every resolution in an ordinary finite-energy channel? | No amount suffices. Even the law with a full extra unit fails. |

Here is why the last question matters. Listen with a gate half as wide at every step. The paired law sounds statistically identical at each resolution. For a finite-energy excitation the shorter gate eventually registers the vacuum distribution. The signal cannot keep the same strength at ever higher frequencies on a fixed budget. This is also true for the bounded score obtained by wrapping each measured value around a circle and keeping its horizontal coordinate.

![Necessary noise for increasingly long test pulses, and the short gate limit for a pulse of bounded energy](noisefloor.png)

On the left, a wave that makes almost a complete turn looks much smaller to the paired process than its actual amplitude suggests. Compare its statistics to those of a second wave whose shape changes slowly over many scales. The [inequality](noisefloor-proof.md) limits how much both readings can concentrate. The horizontal axis is already logarithmic in physical scale ratio, so the extreme tests are theoretical.

On the right, at the highlighted energy and gate width the average score must be at least .313. The model with one extra vacuum contribution gives .145. Simulating the latter on a single measured mode is easy with a classical random displacement. That consumes energy. Claiming the same statistics for every gate with the same finite budget fails.

**What changed.** We can quantify how much of a conventional quantum input is missing. Supplying the vacuum ourselves works algebraically and takes its action scale as an input. The simpler account of the vacuum remains the ordinary free field. An auxiliary paired construction can still help us understand [how reflection builds a Hilbert space](chords.md). A particular apparatus always has a finite bandwidth.

# What one meter can keep

[One pulse](../ONE_PULSE.md) · [Previous guide](two-readings-one-total.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Can a detector carry the geometry of a light wave into its record without losing anything?** For some chosen sets of inputs, yes. For a whole circle of phases, no. There is a simple way to see the obstacle. Three phase differences taken around a loop can add up to something measurable. At any one detector output reached by all three waves, three ordinary differences between the output phases always cancel.

### One test of the amount

A [control fringe](fringesum.md) measures how much coherence survives when two possible amplitudes are prepared. A second experiment combines two copies of the same pulse and measures their total amount. The fringe gives a lower bound on how much the amount distributions overlap.

If a suitably calibrated meter reaches this bound, one payment size follows with the assumptions in the proof. The fringe by itself cannot impose this. A meter that pays either half a unit or one and a half can leave the fringe unchanged. The probability of a lower-brightness report below 1.25 drops from 40.60% to 33.83% in the worked example. The higher-brightness test of the same threshold misses the difference entirely.

### Three choices of phase

Keep one meter fixed. Make the inputs differ only in the phase of one component. Overlap one means that the readings cannot distinguish the inputs. Overlap zero means that they distinguish them perfectly. Preserving the wave overlap means doing as well for each pair as a separately tuned meter could.

| Preparation | Best possible reading |
|---|---|
| [Two modes](trinecost.md), with 75% of the intensity in the first and 25% in the second, phases one third of a turn apart | Separate meters can reach 0.66144 for each pair. The smallest average and the smallest worst-pair overlap for a shared meter both equal 0.75. A triangle at each output proves the bound. |
| [Full coherent oscillator](phasecircle.md), same three phase choices | Above or at 0.462098… mean excitations, an ideal three-output meter can preserve all three overlaps. Each output rules out a particular phase. Below that mean, any nonzero signal incurs loss. |
| All phases of a coherent oscillator at any fixed nonzero intensity | Three sufficiently close phases always have a loop that forces some loss. A single fixed meter fails somewhere on the circle. |

![One shared readout compared with a separate choice for each pair of two-mode inputs](trinecost.png)

A two-mode wave with a specified intensity split and a coherent state of a quantum oscillator are different preparations. Their coordinates and permitted measurements differ. Comparing them shows why discarding higher oscillator levels is risky even when their probability is small.

### Where geometry earns its place

One picture explains the failure of a universal meter. At an output touched by all three preparations the phases must close. If the ideal overlap phases do not close, information must be lost there. Sufficiently distinct preparations can sometimes use outputs that each rule out one preparation, leaving no three-way phase conflict at a single output. This picture gives both a constraint and a design.

The derivation assumes positive quadratic measurements. Conventional quantum mechanics predicts the same limits. They constrain which meters a geometric explanation can consistently require. They do not choose an outcome on an individual trial, set the size of a unit of action or establish a shortcut for light through time. The [minimum over fillings of a time history](what-one-delay-fixes.md) still gives a continuous quantity. No physical holographic storage law has been established.

### Resume the calculation

For three equally spaced coherent phases at mean excitation 0.25, the [proved minimum loss bound](phasecircle.md) is 0.006797. The [finite search](phasecircle-grid.csv) finds a meter with loss about 0.024780. To improve this comparison, use the three Fourier rows and the sparse two-coordinate rows as starting points for a continuous optimization. Test any proposed optimum against individual rows before claiming a lower bound. Keep the source intensity fixed independently of the optimization.

# 85B · After the first mark, can one independent yes-or-no probe read the remaining wave?

2 January 2027 UTC · [Source 33ebcdb4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/33ebcdb4afaadc8fb1884b90ec7d0a3407a1fd45) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior

Keep the [all-contact schedules](allzeros.md) and speed cap. Drop the timing measurement and the precise analog readout. Suppose only the label and a single later probe with calibrated probability linear in remaining power at contact are available. Compare unconditional joint frequencies on two equal density matrices. This probes whether suppressing extra readings suffices to interpret the residual wave as a physical output state.

* [Pellonpää, Example 2](https://arxiv.org/pdf/1206.2506#page=3), [Foundations of Physics](https://doi.org/10.1007/s10701-013-9764-y), and [measurement theory §6](https://arxiv.org/pdf/1202.5905#page=22), [J. Phys. A](https://doi.org/10.1088/1751-8113/46/2/025303), give measure-and-prepare structure for rank-one observables. [84V](latebit.md) and [74N](gaincurve.md) already exclude proposed nonlinear records with equal mixtures. No novelty claimed for this constraint. The remaining question is whether even the **first moment** of an arbitrary scheduled residual violates it without a timestamp, and how much survives losses and preparation errors.
* Searched conditional posterior states, compatibility, unsharp label calibration, later probes and steering. Access limited to selected papers, preprints and index extracts. No assumption that a classical intensity automatically causes a count.

## Comparison fixed before testing

Use the two 85A settings and their balancing pure-launch weights $(.001,.001,.998)$ and $(.001,.998,.001)$ respectively. Mix with the unique common weight that cancels the population difference, with independent random signs on the input components to cancel coherences. Test only the frequency of **label 1 and probe yes**, without sorting by time or conditioning on accepted records. For an explicit probe illustration set independent efficiency .82 and dark probability .001 per isolated gate. Include .002 arbitrary failure mass per arm on the scheduled side, bound preparation and readout differences on the conventional side separately at .004 on the difference. Use a one-sided .001 comparison. Check an exact integral, a second numerical method, $2^{18}$ independent trials per lottery with seed 8502, and a controller targeting only the winner. Use six marginal errors for populated simulation cells as a diagnostic. Do not assume independent port probes or convert deposits to photons.

## Search log

~~~text
quantum instrument rank one effects measure and prepare outcome posterior state independent input Pellonpaa complete measurement
instruments compatible with sharp observable approximate rank 1 projective instrument classical postprocessing robust conditional dependence measure prepare
quantum conditional state output measurement instrument no-signalling sharp rank one operations quantum foundations hidden residual measurement record response extra data
quantum measurement complete projective measurement rank one phase randomized effects postmeasurement memory bounds input independence sharp detector calibration
quantum measurement theoretical instruments hidden variable coupling generalized measurement initial state postselection conditional output rank one projectors no-signalling prepare and measure
classical nonlinear photodetection fair lotteries steering distinguish ensemble rank one detector residual quantized single excitation imperfect efficiency
~~~

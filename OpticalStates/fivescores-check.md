# A predeclared full-record comparison

[Reader](fivescores.md) · [Proof](fivescores-proof.md) · [Protocol](fivescores-protocol.md)

Use [49U's single-copy and isolation controls](sixrays-check.md) with the [49V diagonal probes](unanimous-check.md). Each analyzer outputs one of plus, minus or missing in a preassigned per-launch window. Fix ambiguous multi-registration as missing before starting. Preserve the raw tags, including early, late and duplicate events. Score all launches by the [fixed table](fivescores.md). No readjustment of weights after observing the data.

## One primary design for fresh launches

* The idealized instrument independently registers each sign with probability .80 and input transverse visibility is .995. The specified channel predicts .31970898. The earlier classical record has ceiling .29289322 before calibration allowance. The quantum prediction includes the misses. No speed or extra path is inferred.
* Independently check source purity, leakage, extra modes or extra copies, the timing and randomness of both choices, analyzer phases and balance, efficiencies, accidental signals, crosstalk and recovery. Measure both local and joint mask frequencies on controls. The two hypotheses each get .005 of score error. For example the range is $2\sqrt2$, so input trace distance below $.005/(2\sqrt2)$ without other errors suffices on the classical side. If the .995 visibility is trusted source depolarization, it can only decrease the optimal classical bound by data processing. A more general source error must be covered independently. These are design requirements, not measured properties of a laboratory.
* On **189,843 independent launches** reject the early classical record for a mean greater than $1-1/\sqrt2+.005+2\sqrt{\log(100)/189843}\simeq .307744$. Hoeffding gives one-sided size at most .01. With a .005 downward forecast allowance the power is at least .90. Counts follow the [49V formula](unanimous-check.md). Conditional independence is required across launches for this guarantee. A null result with verified sensitivity challenges the assumed source or transfer or readout forecast, and cannot identify which part failed.
* Use this single design in place of treating each earlier variant as another chance to reject. If several are tested on the same data allocate error across them first. A violation agrees with ordinary quantum mechanics and rejects only the specified one-measurement replacement under the trusted preparation.

## Reproduction

From OpticalStates with the [pinned environment](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fivescores.py
OPENBLAS_NUM_THREADS=1 python3 -B fivescores_plot.py
~~~

The [classical check](fivescores-bound.csv) enumerates all 100 signed flag pairs including different answers and reporting rates on the two choices. Repeating the same axis breaks the bound, as expected. [Quantum checks](fivescores-data.csv) sum all eight ideal outcomes and all eight erasure masks from the channel independently of the reduced formula, including total loss. At the primary calibration the three-matching score falls short by .1150, matching pairs plus triples exceed by .00450 and the weighted score exceeds by .02682. The [unequal efficiencies](fivescores-unequal.csv) show that assuming the same arithmetic mean is insufficient for the forecast. Absolute tolerance $10^{-10}$. Three tables and a figure reproduced byte for byte.

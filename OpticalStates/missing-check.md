# 36R · A finite test of two sources

[Read first](missing.md) · [Derivation](missing-proof.md) · [Protocol](missing-protocol.md)

## Primary

In one selected optical mode prepare a squeezed vacuum of parameter $\lambda=\tanh s=.6$ or a thermal input with mean $.25$. The latter is also a circular Gaussian mixture of ordinary coherent waves. Both have blank probability $v=.8$ at zero displacement. Place a calibrated vacuum splitter of tap power $b=.25$ after the source. In a common fixed window record both bits on every launch, including missed events. Use one statistic, tap click together with main quiet.

Conventional optics gives $p_{2j}=v\binom{2j}j(\lambda^2/4)^j$ and no odd weights for the squeezed vacuum. The thermal probabilities are $v(1-v)^j$. For the two recipes the total generating functions are
$$
G_s(b)=v(1-\lambda^2 b^2)^{-1/2},\qquad
G_T(b)=v/[1-(1-v)b].
$$
The chance of the specified event is $G(b)-v$. The same answer follows from the measured quiet function alone. In complex coordinates $x+iy$ the two scans are $v\exp[-(1+\lambda)x^2-(1-\lambda)y^2]$ and $v\exp[-v(x^2+y^2)]$. Integrate against the added blank as in [36M](silent-proof.md#a-weak-tap-gives-the-local-inequality). The identical probabilities also hold for a phase-randomized squeezed input since the detector event is diagonal. An ordinary Gaussian ensemble with independent Poisson registration gives the thermal answer by averaging $e^{-(1-b)I}-e^{-I}$ over exponentially distributed intensity $I$. There is no ordinary coherent mixture for the squeezed recipe by the missing-slope argument.

The [blinded comparison](missing-test.csv) assigns thermal above .0256300 and squeezed otherwise. Probabilities .00915478 and .04210526 differ by .03295048. For independent launches with absolute systematic bias at most .001, Hoeffding's directional error $\exp[-2n(.03295048/2-.001)^2]$ is at most .01 at **9,615 launches**. This rejects a misclassified calibrated recipe only. It cannot prove an exact zero, certify purity, distinguish phase scrambling of the squeezed pulse or verify a theory of spacetime. All other variants are diagnostics.

Calibrate the split, displacement null, source spectrum, dark events, recovery, timing and background independently. Monitor phase and source drift out of band. Include missed gates and correlated loss or withdraw the budget. For equal transmission $\eta$ before perfect readout put $G_\eta(z)=G(1-\eta+\eta z)$. At independent dark probability $d$ per detector the event probability is
$$
(1-d)[G_\eta(b)-(1-d)G_\eta(0)].
$$
Two percent loss alone moves the squeezed prediction to .01025066, outside the nominal bias allowance. With known nonidealities recompute the hypotheses and uncertainty before using any rule.

## Auxiliary and timing checks

At $b=.001$ in the herald port and $t=1/16$ retained, require tap click and silence in a third guard port. Among accepted trials the probability of one retained excitation is .98994 at ideal transmission, with only $1.8183\,10^{-5}$ acceptance per launch. At .99 transmission those numbers become .85272 and $2.0693\,10^{-5}$. Losing a member of a pair creates a false herald. The success rate alone can improve while the retained pulse deteriorates. Use independent retained-arm characterization and keep the joint rates. Do not count the primary trials as successful heralds.

The [gain example in 36J](minimum.md) corresponds to $\lambda=\sqrt{.0576/1.0576}$ if the emitted state actually is an ideal single-mode squeezed vacuum. In the primary splitter it gives .00165921. The source law is an assumption in this example. Calibrating two mean wave shapes alone does not verify it. The decision rule above does not concern this smaller signal.

## Reproduction

Run [missing.py](missing.py) and [missing_plot.py](missing_plot.py) as in [Replay](README.md#replay). No randomness. Absolute target $10^{-8}$.

* [Three calculations](missing-data.csv) compare generating functions, explicit sums through occupation 160 and [Gaussian integrals](missing-integral.csv) with 4–64 Hermite nodes per real direction. The largest omitted tail is bounded by $\sum_{j>80}.36^j$ for the pair sources or $.2^{161}$ for the thermal one. The final scan integrals and paths agree with the formulas within $10^{-11}$.
* [Loss](missing-loss.csv) and [heralds](missing-herald.csv) separately thin each occupation with the binomial law before allocating it to three ports. Check the joint numerator and denominator to $2\,10^{-14}$ absolute, and the conservative bound in the proof. Low acceptance magnifies uncertainty on their ratio. The simulations use analytic input probabilities, not observed frequencies.
* [First relative term](missing-purity.csv) propagates each pair of components by binomial splitter amplitudes and also takes the Wronskian coefficient. A complex held-out mixture has first probability .10325 and total odd probability .17855. Compare parity with the purity identity to $10^{-12}$. In the [escaping family](missing-escape.csv) at amplitude 4 the first probability is about $2.0\,10^{-13}$ even though the odd probability is nearly .25.

This proof needs independent repetition of a one-mode source, an exact absent slope, a nontrivial vacuum deficit and calibrated passive operations. The primary uses two on/off outputs, one split ratio and two specified one-parameter source families. The state inferred on arbitrary inputs has the same number of coordinates as in quantum optics. There is no new count law.

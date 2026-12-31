# Where the geometry of a light pulse works and where it breaks

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Replay these nine studies](README.md#replay) · [Earlier comparisons](local-light.md)

**We can use a drawing to choose how sensitive a detector should be. The same drawing cannot represent all the preparations that a reversible apparatus can make.** These are conditional mathematical statements. The experimental designs below have not been carried out here.

## A square sets a dial

Start with a signed wave recorded over time. Integrate it and put the resulting trace around a circle. Fill the circle with a surface of least integrated squared slope. Its cost is the wave's [action](route.md), the sum of its spectral energies divided by their angular frequencies. Apply the same construction to the difference of two traces. For coherent waves the chance of passing an ideal test for a match is the exponential of minus that cost in calibrated action units.

Send a pulse to the left, to the right, equally to both, or to a separate weak monitor. Choose randomly, after the pulse has been prepared. Measure the two full-power click rates, the chance of two reports at balance and the monitor click rate on their respective trials. Keep misses.

![The distance from the corner of a unit square to the nearest point on a quarter circle sets a detector sensitivity.](matchcost.png)

In the drawing, each axis is the height of the field at one station. Half power gives height $1/\sqrt2$. The far corner represents giving each station a full copy. It is a useful mathematical comparison. The apparatus never has to copy the input. The squared distance from that corner to the balanced pair is
$$
 2(1-1/\sqrt2)^2=3-2\sqrt2\simeq 17.16\%.
$$
For aligned, mode-matched waves even a weak monitor of 18% effective efficiency can cover that difference. No absolute brightness calibration enters this ratio. Opposite phases at unchanged power can ruin the calibration.

At the imagined corner, if both receivers individually answer on 80% of launches, at least 60% must be joint answers. Suppose at actual balance there are no doubles. How much can the joint response change? With the [same local receiver operations and coherent inputs](matchcost-proof.md), it can change by at most the monitor click probability. If the monitor reports on only 18%, the mean full response is at most **59%**. A split single photon in idealized lossy detectors can give **80%** with the same two other readings. It fails the hypothesis that the two local waves were coherent probes. Standard quantum optics supplies both predictions.

The formula uses population probabilities. [A finite trial design](matchcost-check.md) handles nonzero double rates, losses, backgrounds and calibration. It makes one decision on four thousand launches. A [trusted counter at two attenuations](onewatch-check.md) may be simpler if its response is known at both strengths.

## A triangle rules out an extension

Can every possible preparation just be a more elaborate time trace? Let the initial state divide evenly between two alternatives. Dim one side twice, or dim the other side twice, passing one third of the power each time. For this calculation compare the normalized surviving preparations to the original and to one another.

| Pair | Match as two-path states | Required by a single Gaussian history law |
|---|---:|---:|
| Original and first variation | 80% | 80% given |
| Original and second variation | 80% | 80% given |
| The two variations | 36% | At least 40.96% |

A single trace for each state fails because the two distances to the original cannot add up to the required distance between the outputs. Even allowing the whole triple to vary randomly between trials fails. At a 36% mutual match, [the sharp sum bound for common mixtures](threewaves-proof.md) is 154.92%, below the required sum of 160%. That bound is a statement about two separate test probabilities.

![Balanced filter matches exceed the allowed sum for mixtures of histories. A fixed score has its largest gap near 15 percent transmission.](threewaves.png)

The photon calculation takes three arrows proportional to $(1,1),(1,3),(3,1)$. Square the cosines of their mutual angles. [Reciprocal filtering](twodimmers-proof.md) also forces these answers under specified return postulates, even without starting with photon amplitudes. An ordinary classical beam can give the same fractions of power. The failed idea is the **universal conversion of one distance into a verification probability**. Geometry remains possible, and ordinary quantum theory is already geometric.

[Existing three-photon data](threewaves-check.md) give one central score above the proposed limit but uncertainties that reach below it. The published experiment tested a different inequality. A new design compares directly prepared targets and retains every launch. It cannot by itself establish a physical collapse or identify hidden paths.

## What the nine investigations changed

| Question | Result | Limitation |
|---|---|---|
| [45R · What about darkness?](vacuumtest.md) | Quiet unused receivers tighten the joint bound. | Even a small dark probability affects an amplitude estimate. |
| [45S · Can phase hide information?](separate.md) | Independent random phases force at least 15.56% doubles in the worked example. | A common phase defeats that guarantee. |
| [45T · Can brightness vary?](pulsebudget.md) | The minimum falls to 15.23% with the stipulated action budget. | The budget still needs calibration. |
| [45U · Can we replace the budget?](onewatch.md) | A fourth monitor setting suffices. | The monitor must cover every admitted mode. |
| [45V · Can we remove the random phases?](matchcost.md) | The square gives a sensitivity directly. | The full waveform difference and coherent overlap must be justified. |
| [45W · Does repeating an answer explain its return?](branchreturn.md) | A hidden finer record changes the return while preserving the displayed answer. | Repeatability alone fails. |
| [45X · Is one setting enough?](onesign.md) | One signed attenuation gives a weaker score. | The operation is hypothetical for a destructive detector. |
| [45Y · Why the square root?](twodimmers.md) | One reciprocal, reversible dimmer implies three decay rates and limiting shutters. | A unit-norm geometry is assumed. A sign remains free. |
| [45Z · Could every preparation be a history?](threewaves.md) | Three matches disprove that extension of the Gaussian law. | This does not exclude other geometries. |

## What this says about holography

The entire minimum surface follows from the boundary trace. That is a precise sense in which the boundary contains interior information. Enlarging that surface or adding extra coordinates while retaining the Gaussian distance rule still leaves a triangle inequality. A physical recording surface also needs a coupling, an energy supply and stable distinguishable states. Gravitational holography needs its own dynamics and units. None follows from the harmonic extension alone.

We retain the distance as a way of comparing **coherent inputs**. The filter calculation adds record weights, a reversible transformation, verification probabilities and reciprocity. The time trace and the single scale alone do not supply these. The conventional calculation uses two complex amplitudes modulo normalization and overall phase for the two-path state, a calibrated transmission and the projection rule. It remains shorter. Neither calculation supplies a new measurable departure from quantum mechanics or derives a universal unit of action.

**Next question.** A filter separates the empty input from all other responses. Does knowing the returns and phases of every coherent input fix how that filter acts? Start with the [research plan](../RESEARCH_PLAN.md) and look for two distinct extensions with the same boundary data. A single working quantum construction would establish existence only.

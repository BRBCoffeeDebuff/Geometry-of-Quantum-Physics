# 77Z · The price of seven silent receivers

[Index](README.md) · [Prior work and test design](priceofquiet-protocol.md) · [Program](priceofquiet.py) · [Data](priceofquiet-data.csv) · [Patterns](priceofquiet-patterns.csv) · [Laws](priceofquiet-laws.csv) · [Checks](priceofquiet-checks.csv) · [Transport](priceofquiet-transport.csv) · [Controls](priceofquiet-controls.csv) · [Sampling](priceofquiet-trials.csv) · [Replay](README.md#replay)

**The proposed shortcut fails.** Remove the measurement of light outside the target in [77Y](masklocal.md). Count every mark at every port instead. Even with the very same receivers, no stored energy, no outside power and a precise measurement of what arrived at the target, an ordinary wave can now imitate the whole record in the proposed optical settings.

Imagine one receiver getting exactly one unit of action, with each of the seven others getting .06823. Only the first reports. When we put the mixer in the way, the one-unit spot moves to the requested output. All seven other receivers still get .06823 each. A photon would leave no such remainder in the ideal experiment. **Silence loses that information.**

![One large input among seven small ones and the least cost of making a chosen receiver respond for either of two analyzers](priceofquiet.png)

## One field before any switch

Use the calibrated unit $J_*$, energy $\omega J_*$ at one angular frequency. Each isolated meter issues one mark if the incident action in that gate is at least one, pays one irreversibly, and discards everything else. On a subthreshold input it discards everything. There is no precharge, amplification or exchange. This nonlinear rule is assumed. The usual Poisson model for coherent light has a different response.

Let $u=(1,\ldots,1)/\sqrt8$. For each delivered trial draw $i$ uniformly and prepare the real amplitudes
$$
 f=\frac{e_i+u}{1+1/\sqrt8}.
$$
One amplitude is one, the other seven are $1/(1+\sqrt8)$. With the receivers directly attached the sole paid receiver is $i$. With any of the sixteen settings in 77Y, the normalized Walsh mixer maps signed $u$ to the target ray and signed $e_i$ to an equal-magnitude vector. At the target the terms add in phase. The target receives exactly one unit. Every other receiver gets $1/(1+\sqrt8)^2$. This calculation includes the overall reversal. Every switch sees only its own sign.

For the quantum reference a single photon in $u$ gives a uniform direct port and a certain target on a check. The identical threshold bank gives these same two laws with a larger input. The target reading is the **incident** action at the absorber, which can include the unit that makes the mark. Counting it twice in the budget would be wrong.

For the loss example send the above field to the analyzers with probability .60, and zero otherwise. This represents the field **at the measurement plane**. With a fixed common .60 optical power transmission, the source can supply the nonzero field divided by $\sqrt{.60}$ on those launches. No independent source limit has been imposed. Apply independent .79 reporting efficiency after payment on both sides. Each direct port reports with probability .05925. The check record gives a reported target with probability .474, an unreported unit at the target with probability .126, and zero target action with probability .40. There are no coincidences. These are also the ordinary predictions for .60 photon transmission, unit absorption at arrival and the same readout loss. Keep all scheduled launches. Applying the same further stochastic corruption to identical records, including common rules for dark reports and recovery, preserves equality. Arrival-time or spectral records would require additional models.

**No sample size can distinguish these two hypotheses on those records.** Any rejection rule has the same power as its false-positive rate. The respective mean incident actions in this construction are .88656 and .60. A measurement of total action, discarded heat or even one suitable non-target power would add information.

## Exact price for two analyzers

Take two orthonormal bases and two requested unit rays $x,y$, one from each. Let $c=|\langle x,y\rangle|$. Rotate the representative of $y$ to make this overlap nonnegative real. A common field must have at least unit action on each requested ray in its corresponding experiment. The [known projection inequality](priceofquiet-protocol.md) gives
$$
 2\le|\langle x,f\rangle|^2+|\langle y,f\rangle|^2
 \le(1+c)\|f\|^2 .
$$
Indeed the sum of the two rank-one projectors has largest eigenvalue $1+c$. The least cost to meet both lower limits is exactly
$$
 C(x,y)=\frac{2}{1+c},\qquad f=\frac{x+y}{1+c}.
$$
Each selected amplitude is one. For $c>0$ any unselected amplitude is at most $1/(1+c)<1$, guaranteeing exclusive marks. For $c=0$, an unselected amplitude can reach one only if a selected ray coincides with an unselected ray in the other basis. In that case the requested pair of sole marks is impossible under the identical threshold rule. Otherwise the construction works also at zero. A shared selected ray costs one. These optimal costs refer to trials requiring a unit in **either** choice, with no precharge. The equality example uses the inclusive threshold. A slightly larger field works for strict thresholds if the target reading may have a tolerance.

For any two bases without shared rays this supplies a field for **each pair of desired outcomes**. To reproduce specified no-blank marginal probabilities $p_i,q_j$, draw a pair from any joint distribution $\pi_{ij}$ with those marginals. The exact minimum mean cost is the minimum of $\sum_{ij}\pi_{ij}C_{ij}$ over these joint distributions. For shared rays remove impossible pairs. Necessity follows because a deterministic common field giving one outcome almost surely in each setting induces just such a joint distribution. Sufficiency is the constructive field above. For the eight-path case all relevant overlaps are $1/\sqrt8$, so the least incident action on a guaranteed pair of responses is $1.47759225\ldots$ units. The statement about complete records above constructs one noisy mimic. The optimum with arbitrary missing events is a separate question.

**Where this stops.** For two modes choose the direct and real sum/difference analyzers. Every least-cost paired field is real up to global phase. A third analyzer with rays $(1,\pm i)/\sqrt2$ then receives equal intensities, each below one. Every trial is blank. This breaks extension of the minimum-cost construction. It leaves open whether a more expensive ensemble can match more settings. The explicitly higher-cost [qubit hemisphere model](../Receivers/hemisphere.md) is relevant to testing this.

## Checks and assessment

Run **python3 LocalExchange/priceofquiet.py** in the [replay environment](README.md#replay), seed 77026. Propagation of all eight inputs through all sixteen signed transformations and independent photon probabilities agree within $10^{-9}$ on the stated observables. The [spectral checks](priceofquiet-checks.csv) cover 698 requested pairs, Fourier and random complex bases through dimension 16. The [cost optimizer](priceofquiet-transport.csv) agrees with exhaustive permutations for uniform marginals through dimension seven. The [controls](priceofquiet-controls.csv) include a shared-ray contradiction. [262,144 synthetic launches](priceofquiet-trials.csv) give .47309 recorded against .474, standard error about .00098. The ideal laws, rather than simulated near-agreement, establish indistinguishability.

The earlier sixteen labels select just one input ray for the target, with different output names. The optical price comes from the angle between that ray and a direct path. This is a useful simplification, but the mechanism still inserts the amount, the threshold and the input ensemble. Can a genuinely varied analyzer rule out the same payment law using just multiplicities?

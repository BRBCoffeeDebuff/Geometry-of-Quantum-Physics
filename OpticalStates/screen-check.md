# 36L · Why the second port matters

[Picture](screen.md) · [Proof and assumptions](screen-proof.md) · [Predeclared comparison](screen-protocol.md) · [Replay](README.md#replay)

## A distribution that passes every local test

With $t=|z|^2$, take the normalized screen density $Q=e^{-t}\sum_{j=0}^3 h_j t^j/j!$, with $(h_0,h_1,h_2,h_3)=(.50,.25,-.01,.26)$. It is positive. For $t\le4$ the negative quadratic term is smaller than .50. For $t\ge4$ the cubic dominates it. Its integral is one by the gamma integral.

The displaced first-mark rule gives
$$
p_1=e^{-t}\left[.50t+.25(1-t)^2-.005t(2-t)^2+\frac{.26}6 t^2(3-t)^2\right].
$$
For $0\le t\le4$ the negative term in brackets costs at most $.02t$. For $t\ge4$, $(t-3)/(t-2)\ge1/2$, so the ratio of the last term to the negative magnitude is at least $.26t/(6\cdot .005\cdot 4)>1$. Also $p_0+p_1\le .76$. To see this, use the signed diagonal matrix with entries $h_j$ as an algebraic device. The sum is its trace against the displaced rank-two projection onto the first two levels. Its diagonal weights lie between zero and one and sum to two. The largest two entries of $h$ sum to .76. Thus the [two outcomes and remainder](screen-local.csv) are legal at every displacement.

With a vacuum at the other port of a balanced mixer the first–first probability is $h_2/2=-.005$. In the [polynomial proof](screen-proof.md) extract the joint coefficient from $h_2 |(z_1+z_2)/\sqrt2|^4/2$. Equivalently only two incoming units can give the stated pattern, and half their ordinary paths give one on each side. This rules out the candidate. A negative number in the table is a prediction of a deliberately inconsistent set of rules, never an observed frequency.

## An actual positive comparison

Take the signal $(|0\rangle+e^{i\theta}|2\rangle)/\sqrt2$ or its equal incoherent mixture and a coherent auxiliary $w=e^{i\phi}$ in the same calibrated mode shape. These two signal preparations have the same mean energy $\hbar\omega$ above vacuum. Use a balanced real sum-and-difference mixer. Keep all launches and mark one joint success when both arms show exactly one. In the usual quantum calculation only two alternatives can pass. The output amplitude from the occupied signal has the opposite sign from the one coming from the reference. The probabilities are
$$
p_{\rm coherent}=\frac{e^{-1}}4 |e^{i\theta}-e^{2i\phi}/\sqrt2|^2,\qquad p_{\rm mixture}=\frac3{8e}.
$$
An incoherent randomization of the relative phase gives the second prediction. A global phase shift common to both inputs leaves the result unchanged when the two-unit phase advances twice as much. Relative phase must be controlled.

At $\phi=\theta=0$ the [registered pair](screen-test.csv) is .00788977 versus .13795479. Classify below .07292228 as coherent and above as mixture. For 580 independent evaluation gates with total adverse absolute probability bias at most .002 per point, Hoeffding bounds each directional risk by $\exp[-2n((p_{\rm mixture}-p_{\rm coherent})/2-.002)^2]<.01$. The other settings are diagnostic. A null contrast would challenge this combination of state preparation, phase reference, interference and metering. Neither result would distinguish the representation theorem from ordinary quantum optics.

Verify reference brightness and phase independently, bound source impurity including the higher occupations and verify equal temporal, spectral and polarization modes. Use separate calibration for number resolution, efficiency, false triggers, recovery and coincidence windows. Lost high occupations can imitate exactly one. A binary nonempty counter is insufficient. Count missed and ambiguous gates against the systematics. Bound finite calibration uncertainty separately. The calculation assumes the stated bias ceiling is achievable. No experiment or calibration was performed.

## Checks and conditioning

Run [screen.py](screen.py) and [screen_plot.py](screen_plot.py) as in [Replay](README.md#replay). The independent photon-path check reuses the occupation recursion in [rays.py](rays.py). The derivative evaluation never uses this recursion. No random seeds or statistical trials.

* [Five two-input tests](screen-data.csv). Act directly on the measured two-coordinate density with the product of two local curvature operators. For the coherent signal the polynomial factor is $(1+t^2/2)/2+\operatorname{Re}(e^{-i\theta}z^2)/\sqrt2$ times the Gaussian. Use the rotated coordinates and a translated Gaussian on the reference. The [eighth-order finite-difference stencil](screen-mesh.csv) on each real coordinate is refined from .4 down to .003125 in amplitude units. At .025 the direct response and path calculation agree to $10^{-8}$ absolute including the held-out complex setting. Roundoff grows at very small steps. The opposite phase gives .26802. The results use NumPy extended precision for the stencil on this Linux build.
* [Added Gaussian jitter](screen-jitter.csv) of variance $v$ in one complex reading smooths the signed candidate. At $v=.005$ the impossible joint rate is still negative. At .01 the same event becomes positive. This is a failure of that one diagnostic at fixed resolution. It gives no guarantee for other tests. For a closed check let $b=v/(1+v)$ and $c=1/[v(1+v)]$. Gaussian convolution of the $j$th term followed by multiplication by $e^t$ gives $b^j e^{bt} L_j(-ct)/(1+v)$ by completing the square and taking the complex Gaussian moment. The joint rate is its $t^2$ coefficient summed with weights $h_j$.
* Independently integrate the translated Gaussian expansion against the input density. Its radial second coefficient has factor $(1-1/v)^2/2+(1-1/v)t/v^2+t^2/(4v^4)$ before Gaussian integration. At $v=.0001$ ordinary double-precision Laguerre quadrature loses accuracy by cancellation, missing the target tolerance at 12 nodes. This failed check is retained. Direct monomial integration in 40-digit decimal arithmetic agrees with the closed expression to $10^{-12}$ on every case. Increasing the node count alone is not a cure for cancellation.
* [Multiple modes](screen-many.csv). Replace the four-unit source of [36A](rays.md) by four independent first-mark sources contributing equally to that input and require blanks in unused outputs. The resulting nine-port device gives the same polynomial with an event probability reduced by $4!/4^4=.09375$. A unit real signal in the first mode gives .000234957, versus .00250621 in the earlier circuit. A quarter-turn cancels both. More generally the [penalty](screen-cost.csv) is $q!/q^q$ for the replacement, from squaring the ratio of the two coefficient factors. It is also the chance that $q$ units entering a single port split singly into $q$ equal outputs. This cost can become prohibitive.

Two local responses require many independent preparations and tests when extended to joint circuits. The simpler conventional amplitude calculation still wins for predicting the specified event.

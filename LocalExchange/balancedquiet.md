# 71V · Match a quiet port to an energy meter

[Index](README.md) · [Prior work and test design](balancedquiet-protocol.md) · [Program](balancedquiet.py) · [Data](balancedquiet-data.csv) · [Fock check](balancedquiet-fock.csv) · [Trials](balancedquiet-trials.csv) · [Replay](README.md#replay)

**Send a pulse to an energy meter, to a click counter, or equally toward both.** Choose at random after committing the pulse. For every launch write zero if the counter clicks. Otherwise write the exponential of minus the energy reading in calibrated units. Compare the middle setting with the average of the two extremes.

There is a way to match the instruments so the comparison is immune to fluctuations in the number and colors of photons, even when those vary together. A hidden change in the amount per photon can bend the response. But one photon can draw only a straight line. The measurement can miss an entire ensemble of wrong one-photon amounts.

![The three-setting test cancels brightness and misses a one-photon example](balancedquiet.png)

## Match the two ports

Use independent loss and binary routing for each occupied quantum, an empty second input and fraction t sent to the calorimeter. On an accepted photon of angular frequency $\omega$ that meter adds $J\omega$ to its nonnegative reading E. Fix a target action $J_0>0$, inverse energy $s>0$ and known calorimeter capture efficiency $\eta(\omega)$. Set the probability of a click for one incident quantum on the other port to
$$
b(\omega)=\eta(\omega)(1-e^{-sJ_0\omega}).
$$
This is possible with attenuation if the available efficiency covers the required band. The energy calibration must come from an independent standard. Building a meter that assigns $J_0\omega$ from a measured color would make this test circular.

Write $Y=\mathbf1_{\rm quiet}e^{-sE}$. Both instruments remain live. Given any finite list of incoming frequencies and positive actions, set $a_i=\eta_i(1-e^{-sJ_i\omega_i})$. Direct routing gives
$$
F(t)=\mathbb E[Y\mid t,\text{list}]=c\prod_i[1-b_i+t(b_i-a_i)] .
$$
The constant $0<c\le1$ allows an independent no-dark probability times a common background Laplace factor. It can vary with the pre-existing condition but must be the same for all choices on that trial. No click requires all trials on that side to miss. Each captured energy multiplies the other score. This is the [standard generating-function rule](balancedquiet-protocol.md). For the ordinary quantum comparator, splitting one number state with vacuum gives squared amplitudes $\binom nk t^k(1-t)^{n-k}$. For frequency-diagonal detection the input number coherences are immaterial because mode totals are preserved by the splitter and the readout is diagonal. The hidden action list outside that comparator is a proposed response model.

Choose 0, 1, 1/2 with probabilities 1/4, 1/4, 1/2 and let $\sigma$ be +1 at the endpoints, −1 in the middle. The observed score $Z=\sigma(Y-1/2)$ is in $[-1/2,1/2]$ and
$$
\mathbb E[Z\mid\text{list}]=[F(0)+F(1)-2F(1/2)]/4 .
$$

* For the target, $a_i=b_i$ photon by photon. Even a source adapting to the past cannot create a mean score if the fresh switch and calibrated conditional model hold.
* If all changes in a pulse go the same way, every pair of slopes has nonnegative product. The second derivative is twice the sum over these products times all remaining factors and c. Thus the response is convex and the score is strictly positive when at least two slopes are nonzero and all factors are positive in the interior. For a two-photon input it is exactly $c(b_1-a_1)(b_2-a_2)/8$. In a monochromatic coherent input of mean count m it is $c(e^{-ma/2}-e^{-mb/2})^2/4$.
* Opposite changes on different photons can instead give a negative score. Vacuum and a single photon always give zero. With unit frequency, $s=\log 2$, let a single photon have action .10 with probability $(.5-2^{-1.90})/(2^{-.10}-2^{-1.90})$ and 1.90 otherwise. Even the **whole mean curve** then equals the target one-photon curve. This is a failure of this score. The energy histogram can differ.

## Controls and experimental limit

[Full curves at the three settings](balancedquiet-data.csv) include a two-color source switching between Poisson and fixed occupations. At target action the expected curvature vanishes. A counter with efficiency .70 in place of .45 produces .007656 on a correct two-photon input, large enough to trigger the primary rule. A source choosing five photons only after seeing the middle setting produces .46534. The trigger must precede an independent switch. Control spectral matching, losses, dark events, recovery, saturation, residual signals and the unused input.

The [two-photon comparison](balancedquiet-protocol.md) uses $J_0=\omega=1$, $\eta=.90$, $b=.45$ and .98 probability of no dark count. Give both photons the same .10 or 1.90 action with equal chances. The expected score rises from zero to .011975. With 240,000 independent launches and .001 absolute bias, reject above .006. Hoeffding gives both risks below $7\times10^{-6}$. Missing records must be included with their worst effect in the bias budget. This is a proposed comparison in calibrated units, not a preparation of anomalous photons. Only the specified change has a power guarantee.

[Independent Fock sums](balancedquiet-fock.csv) agree within $10^{-10}$ for four occupations. [Direct trials](balancedquiet-trials.csv), seed 71022, give .00019 versus .01150. The 24,000-shot diagnostic lacks the guarantee. A classical random packet source with the same conditional routing law reproduces this statistic.

**Decision.** One matched quiet port removes the fixed-brightness assumption in [71U](onecalorimeter.md). The extra calibration buys a distinction between brightness and common changes of action on multiphoton launches. We have yet to remove both the single-photon loophole and cancellation between opposite changes.

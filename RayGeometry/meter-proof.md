# 34Z · A finite test of how much a meter learns

[Start with the meters](meter.md) · [Sources and design](meter-protocol.md)

## What is a share in this argument?

Let $I$ be the true label, $p_i$ its prior and $W_i$ the law of the complete current message $M$ on definite input $i$. The same laws must apply at all priors. Suppose the joint probability of $I=i,M\in B$ is $p_i W_i(B)$. This is ordinary conditioning on classical preparations. For a quantum meter that fixes all path states, each Kraus operator of every recorded operation must preserve each basis ray or annihilate it. Indeed a sum of positive operators supported on one ray forces this for every summand. Hence all these operators are diagonal in this basis and the joint law holds for coherent inputs followed by a sharp path reading. More generally see [26R](../Fields/chords-proof.md). A hidden dynamical variable is not automatically the conditional state.

Set $Y_i=\Pr(I=i\mid M)$. These are genuine forecasts. With any common dominating measure on records, writing $w_i$ for the densities,

$$
 Y_i=\frac{p_iw_i}{\sum_jp_j w_j},\qquad \mathbb E Y=p .
$$

Ignore only null sets of messages. In particular no physical loss event can be deleted. All derivations hold for continuous message spaces by using densities with respect to a sum of the path laws.

## A binary identity

Write $x=p_1\in(0,1)$, $t=2x-1$. Use the balanced law $\mu=(W_1+W_2)/2$ and the contrast $d$ defined by densities $1+d,1-d$ of the two laws relative to $\mu$. Thus $|d|\le1$ and $\int d\,d\mu=0$. The message has density $1+td$. Its posterior is $Y=x(1+d)/(1+td)$. Divide the optimal mean squared bit error by the prior variance. Conditional variance gives

$$
 R(t)=\frac{\mathbb E[Y(1-Y)]}{x(1-x)}
     =1-\frac{\operatorname{Var}(Y)}{x(1-x)}
     =\int\frac{1-d^2}{1+td}\,d\mu .
$$

This local $R$ is residual error, unrelated to the minimum adjustment in Note 03. For any $0<h<1$ the measured difference has an exact sign,

$$
 K_h=\tfrac12\big[R(-h)+R(h)\big]-R(0)
    =\int\frac{h^2 d^2(1-d^2)}{1-h^2d^2}\,d\mu .
$$

Thus $K_h=0$ iff $|d|$ is zero or one almost surely. A message is then either common with equal likelihood or exclusive to one path. Common mass is the same on both inputs. An exclusive message reveals the label and a common message leaves the prior unchanged. The extra detail within each class can be simulated from the class alone. This is an erasure channel up to reversible statistical postprocessing. Three arbitrary distinct prior checks with equal ratios suffice as well, since the integral is strictly convex in $t$ whenever any partly informative mass exists. The two outside checks alone can agree for any symmetric noisy bit. They cannot replace the middle check.

For the noisy control $d=\pm1/\sqrt2$ with equal probability at balance. Hence $R(t)=1/(2-t^2)$, yielding $K_{.8}=4/17$. A half-reveal meter has constant $R=.5$. The formula uses a different quantity from the optimal classification error. The two devices are matched in squared forecast error at balance only.

## Stability with a direct interpretation

For $0<a\le b<1$, write $g(u)=h^2u(1-u)/(1-h^2u)$. It is concave on $[0,1]$ by differentiation. Then

$$
 \mu\{a\le |d|\le b\}\ \le\ K_h/\min(g(a^2),g(b^2)).
$$

A second estimate compares entire experiments, with no threshold on $d$. Let $\alpha=\int |d|\,d\mu$ be the total variation distance of the two input laws. A meter revealing with probability $\alpha$ can simulate the original exactly. On silence sample the common density $1-|d|$, normalized. On a revelation sample the remaining density $|d|\pm d$, normalized for that bit. Zero-weight cases need no sampling.

In reverse, on receipt of a message announce the path favored by its sign with probability $|d|$ and be silent otherwise. To bound the error, compare the joint distributions including the original message in these two constructions. On input with sign $s=\pm1$ the target silent density $1-|d|$ changes to $(1-|d|)(1+sd)$. The remaining mass at each message goes to its favored label in both constructions. Integrating the absolute change in the silent part therefore gives the joint total variation distance on **either** input. Discarding the message can only lower it. The distance satisfies

$$
 \int |d|(1-|d|)\,d\mu\ \le\ \sqrt{K_h}/h .
$$

Use Cauchy–Schwarz and $(1-|d|)^2\le(1-d^2)/(1-h^2d^2)$. This is a bound on simulating messages, with a possibly different revelation rate from the best fit at balance. It says nothing about the disturbance of the returned wave.

## More than two paths

Suppose covariance of the forecast vector commutes with all groupings at fixed time, including permutations, in the sense $\operatorname{Cov}_{Sp}Y'=S(\operatorname{Cov}_p Y)S^\top$ for each grouping matrix $S$. At uniform input the diagonal entries are equal and the off-diagonal entries are equal with zero row sums. Group equal parts, use common multiples and then continuity as in [34X](diffusion-proof.md). Continuity follows here by bounded convergence with respect to the sum measure, since a product of posteriors times the message density vanishes when that density does. Hence covariance is $\lambda(\operatorname{diag}(p)-pp^\top)$ with a common $0\le\lambda\le1$ by total variance.

For each label $i$ compare it against the equal mixture of all other labels. Set $p_i=x$ and distribute $1-x$ equally among the others. The bit forecast has variance $\lambda x(1-x)$, so $K_h=0$. In fact just these $m$ three-prior checks are sufficient for the following structural conclusion even without assuming all groupings.

At a message with at least two positive likelihoods, every positive $w_i$ must equal the mean of the others by the binary test. It therefore equals the mean of **all** likelihoods. If fewer than $m$ were positive their sum would be too small. Thus every message is common to all labels with equal likelihoods, or exclusive to exactly one. Normalization forces a common reveal probability, which is $\lambda$ under the covariance premise. The forecast law is precisely

$$
 (1-\lambda)\delta_p+\lambda\sum_i p_i\delta_{e_i}.
$$

Conversely this channel gives the stated covariance and forecast law under grouping. Two-path restrictions alone fail. Uniformly name a pair containing the true path. Given either of two fixed alternatives, a report includes both with equal likelihood or identifies one. With all paths present, each list excludes some and leaves two. [The computed contrasts](meter-many.csv) for a label against the others are positive at each tested size.

## Why two hidden draws fail

At prior $x$ the first share from two independent draws has law on $0,1/2,1$ with weights $(1-x)^2,2x(1-x),x^2$. It has exactly the required covariance with $\lambda=1/2$. At $x=.5$ it even has the full law of half revelation. At $x=.1$ the apparent intermediate forecast is .5 with mass .18. A fixed calibrated meter with those same covariances must instead have forecast .1 with mass .5. See the [two laws](meter-history.csv). Random phases do nothing to this contradiction. The argument depends on the *same* record mechanism for all priors and on interpreting the shares as the posterior given its full message. A private simulation of two draws, or a device told the prior, escapes it.

## Calculation and precision

[Solver](meter.py) · [Plot code](meter_plot.py) · [Ratios](meter-data.csv) · [Forecasts](meter-log.csv) · [Sweep](meter-curve.csv) · [Random controls](meter-random.csv) · [Support search](meter-search.csv) · [Design](meter-test.csv)

The solver sums losses for each bit and message explicitly and checks the positive integral independently to $10^{-11}$. Seed 340261 tests 1,500 additional calibrated channels. A linear program on 401 contrast values with zero balanced mean maximizes mass in $.2\le |d|\le .9$. At zero tolerance it finds all mass possible using only the two outside priors, none with the center added. Each ratio compared to the high-prior value has its own tolerance. A tolerance .001 can admit 5.95% intermediate mass on this grid. These numerical tests are not confidence bounds.

Freeze forecasts from independent calibration. For a forecast $q$ the excess expected squared error over the true posterior is $\mathbb E(q-Y)^2$, so calibration errors must be bounded after division by $x(1-x)$. For independent trials with $n$ at each prior, the sum of squared ranges for the contrast is $[2(.5/.09)^2+4^2]/n$. The directional Hoeffding bound at margin $u=2/17-.01$ is $\exp[-2nu^2/(2(.5/.09)^2+16)]$. The reported sample size rounds up for risk .01. Use confidence limits for calibration separately if the systematic allowance itself is statistical. The calculations compare conditional laws. No trials were performed.

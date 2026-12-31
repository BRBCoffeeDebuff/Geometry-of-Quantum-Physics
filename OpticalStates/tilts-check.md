# Measuring a squared discrepancy without squaring detection noise

[Question](tilts.md) · [Design](tilts-protocol.md) · [Proof](tilts-proof.md) · [Replay](README.md#replay)

## Measurement

For a chosen phase, tilt, assignment of tilts and single path, measure four unconditional probabilities. Denote the reference by $A$, the four tilted contributions by $B$ and the single untilted weak path by $C$. Use separate settings to form
$$
 R_{\rm obs}=p(A+B)-p(B)-p(A+C)+p(C).
$$
All branches including the blocked ones use the same incident preparation, one excitation per launch. Keep unregistered events as zero. Ordinary reversible splitters, delays and number measurement give the incident power result. Constant dark probability $.002$ and efficiency $.80$ transform it to $.002+.7984p$. A coherent power measurement gives a wave comparison only.

Use each gate once per launch, space trials beyond recovery and independently calibrate frequency drift, loss, dark events, phase offsets, blocker back-action, source purity and path intensities. Repeat the **same** programmed settings for each independent batch. A source varying with the later choices, slow drift correlated across batches, or electronic postselection can bias this inference. The statistical hypotheses refer to the observed RMS including all systematic effects. To test a physical model, separately bound their contribution in that norm. For example .001 worst-case bias at each probability contributes at most .004.

## Single decision

At one draw of all settings let $Y$ be the contrast of four independent sample means with $L$ launches each. Repeat independently at the same settings to get $Y'$. Average $Z=YY'$ across independent draws. With $\theta=E R_{\rm obs}^2$ we have $EZ=\theta$, whereas reusing the same counts adds conditional variance. The paired estimate may be negative. Do not clip it before testing.

Since $|Y|\le2$ and $\operatorname{Var}(Y\mid{\rm settings})\le1/L$, we have $|Z|\le4$ and
$$
 \operatorname{Var}(Z)\le L^{-2}+(4+2/L)\theta .
$$
Here $E R_{\rm obs}^4\le4\theta$. Compare RMS at most .01 to at least .10. Declare large above .00505 in **mean squared** units. At each endpoint $g=.00495$ from the cut, the one-sided Bernstein exponent for $n$ independent blocks is at least $ng^2/[2(L^{-2}+(4+2/L)\theta+cg/3)]$, with $c=4$ for the upper tail and $c=4+\theta$ for the lower. On the small side this is worst at the upper endpoint. On the large side the exponent increases with the distance from the cut since the denominator is a positive quadratic in that distance with nonnegative coefficients.

With $L=4$, 42,896 fresh settings, **1,372,672 launches** suffice for both risks below .01. [Budget](tilts-test.csv) compares allocations by this bound only. The interval between the hypotheses has no power guarantee. A small reading does not certify .01 RMS by itself. It rejects the large-error class at this resolution. The 4-turn control falls between the hypotheses. No multiple testing on the harmonic scan.

## Computation

[Solver](tilts.py) and [plot](tilts_plot.py) use the repository Python environment. The [exact rational certificate](tilts-exact.csv) is compared to [Gauss quadrature](tilts-data.csv) with 8 to 1,024 nodes. At more than $k$ nodes the degree $2k$ integrand is resolved and low-order checks pass $10^{-8}$. Coarse rules are retained. A quadrature grid is neither a random angle source nor a sample of launches.

[Independent propagation](tilts-check.csv) uses the [five-path preparation](fourcopies-check.md) with an orthogonal mixer and shutter weights, NumPy seeds 45020 through 45028. Random phase and tilt samples are refined from 2,048 to 131,072. Each row's standard error is for the **squared** discrepancy. The RMS for the triple test is .15726 and for the formerly invisible 882,768-fold response .14008 at the largest sample. Moving .03 of the path probability from the third weak path to the first gives .01952 even with ordinary phase. This diagnostic can detect imbalance as well as anomalous oscillations.

[Simulated counts](tilts-count.csv) compare the paired estimator to reusing data. The truth column averages exact conditional discrepancies for the drawn settings. Four repetitions in the ordinary model give −.000257 paired versus .0601 reused, with paired standard error .000178. These are simulations and finite-sample bounds, without evidence for a modified physical detector.

# 42K · A two-bit experiment with no stored optical pulse

[Explanation](twoprobes.md) · [Proof](twoprobes-proof.md) · [Prior results](twoprobes-protocol.md)

## Same sign or opposite signs?

Use the [two translated packets and compensating tails](twowindows-check.md#a-reproducible-preparation) of 42J at $D=4$ and plateau magnitude .25 in current units. Randomly invert **both** on every launch with probability one half. The source is promised to keep the relative sign fixed. Use two spacetime regions on the same forward channel. The two real current observables have disjoint supports and commute. Implementing them requires calibrated local quadrature references and mode matching. The second instrument must receive the prescribed field without disturbance by the first. This is a model of two separated temporal modes. No inference about spacelike signalling follows from it.

Use the [semicircle weights](twoprobes-proof.md#2-two-fixed-receiver-shapes). Loss at each site is modeled by independent vacuum admixture of fraction $1-\eta$, $\eta=.8$. The two standardized readings are jointly Gaussian conditional on the common sign, with unit variances, correlation $\rho=\eta\rho_4=-.02770529$ and means $(\mu,\pm\mu)$ up to global reversal, $\mu=.25\sqrt{2\pi\eta}=.56049912$. This is also a classical correlated-noise model. It uses a real reference orientation at each receiver and nonzero correlation in the blank. A mean-only wave theory needs an extra noise model for the bit frequencies.

Each receiver emits the sign of its weighted reading. Let $G(x,y;\rho)$ be the probability both readings are positive with respective means $x,y$. Then
$$
 G=\int_0^\infty \phi(u-x)\,\Phi\left(\frac{y+\rho(u-x)}{\sqrt{1-\rho^2}}\right)du,
 \qquad P_{\rm agree}=G(x,y;\rho)+G(-x,-y;\rho)
$$
for the standard normal density $\phi$ and distribution function $\Phi$. The common sign leaves agreement invariant. After randomization $++$ and $--$ each have probability $P_{\rm agree}/2$, while $+-$ and $-+$ each have probability $(1-P_{\rm agree})/2$. Thus each marginal is exactly fair. Save every trigger, both bits, gate times, saturation and missed-read flags. Preassign an independent fair bit to each missing reading and include the induced change in the bias. Do not discard it.

| Preparation | Agreement | Mean analogue product |
|---|---:|---:|
| Equal | .583840 | .286454 |
| Opposite | .403277 | −.341865 |
| Independent signs | .493558 | −.027705 |
| Vacuum blank | .491180 | −.027705 |

These are [predicted values](twoprobes-bits.csv). A wrong reference in the first receiver changes equal-sign agreement to .416160 because it reverses the noise too. At amplitude .025 even actual equal signs predict only .49221 agreement. A rule that interprets any value below .5 as opposite would fail, and ignoring the blank would give the wrong sign for the raw analogue product. The weak-signal gap .001999 is below twice the bias allowance. This control is inconclusive under that budget.

## Fixed decision and controls

The primary binary test uses only $D=4$ and .25. Require an absolute allowance of .01 on each predicted agreement probability. Choose equal signs for **204 or more agreements on 412 triggers**. The cutoff is the ceiling of the midpoint times the launch count. With independent launches Hoeffding at the adverse means gives each error at most .00494. [Exact binomial tails](twoprobes-test.csv) are smaller. Other scans are diagnostics. This binary test does not classify a blank or a drifting source.

One conservative calibration design uses separate known equal, opposite and vacuum launches with 141,802 trials per condition. A two-sided Hoeffding bound for each and a union bound give simultaneous errors below .005 with failure probability at most .005. Require each calibration frequency to be within .0025 of the design prediction. Independently bound drift and mismatch between calibration and test by .0025. Otherwise return inconclusive. Conditional on correct calibration bounds and the drift assumption the total bias is at most .01. Overall chance of a wrong conclusive decision is below .01. The 412 test launches exclude this substantial calibration cost. Independent evidence for the efficiency law, a shared timing convention, no gain drift, bandwidth, offsets, cross talk, source repeatability, recovery and correlated technical noise is needed to attribute a discrepancy to the receiver model. Polarity and timing should be reversed in known controls. This experiment assumes the ability to prepare both signs for calibration.

## Numerical audits

* Independent sign probabilities use $G(x,y;0)=\Phi(x)\Phi(y)$ plus the integral of the bivariate normal density at thresholds over correlation from 0 to $\rho$, by [Price's formula](twoprobes-protocol.md). Discrepancies were below $10^{-7}$. The zero-shift probability also equals $1/2+\arcsin(\rho)/\pi$. The small blank offset is predicted only under the ideal Gaussian model.
* [Initial simulation](twoprobes-sampling.csv) uses seed 4208 and 300,000 individual trials per case. The equal-sign frequency .586567 exceeded its prediction by 3.03 standard errors. This fluctuation is retained. A [follow-up](twoprobes-followup.csv) after seeing it uses independent sum and difference Gaussians and compares their absolute values. With seed 42081 and two million trials per alternative, both deviations are below 1.2 standard errors. [Decision simulations](twoprobes-trials.csv) use seed 42082 and 20,000 binomial experiments per sign. None of these simulations is independent laboratory evidence.
* [Analogue divergence comparison](twoprobes-data.csv) uses unit plateaus and no loss, **without** the sign randomization, to match the entropy comparison of 42J. Evaluate the blank covariance independently by integrating one semicircle exactly, using $\int_{-1}^1 h(t)/(a-t)^2\,dt=\pi(a/\sqrt{a^2-1}-1)$ for $a>1$. Compare with the double sine transform and the [projection sequence](twoprobes-grid.csv) up to 64 modes. At $D=3$, four quadrature nodes miss the cross covariance by $4.37\times10^{-6}$, while the refined comparison agrees within $10^{-10}$. The largest optimum improvement on the sampled equal-sign cases is .00259 nats at 3. Both held-out leading gap coefficients are within .1% of $2\pi$. The high-order improvement is computed by the Schur formula to avoid losing it to subtraction.

Run [twoprobes.py](twoprobes.py) and [twoprobes_plot.py](twoprobes_plot.py) per [Replay](README.md#replay). Seven tables and a figure reproduced byte for byte.

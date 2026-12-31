# 43L · Precision and a deliberate failure

[Protocol](foldbound-protocol.md) · [Proof](foldbound-proof.md) · [Code](foldbound.py) · [Plot](foldbound_plot.py) · [Replay](README.md#replay)

## Independent methods

Compute the Fourier coefficients of the actual phase and the variance of the folded drive. Compare the single-axis Gaussian prediction with the occupied-to-empty singular values of the evolved Slater orbitals. For a second noncommuting operation use only the product matrix and compare resolutions. Its sensitivity is bounded by the sum for the two gates. There is no fitted map or random seed.

* [Fixed cases](foldbound-data.csv) for two and three winds, including the negative ripple, agree with the Gaussian prediction below $10^{-8}$. The two-axis product has a different record and also obeys the bound. A missing independent prediction is marked nan.
* [Resolution](foldbound-resolution.csv) separates Fourier and level cutoffs. At $m=8$ with 2,048 Fourier points the absolute error in the blank drops from .03845 at depth 24 to below $4\times10^{-13}$ at depth 192. For [two axes](foldbound-product.csv) the depth 192 and 256 results differ by less than $10^{-8}$.
* [Fixed sensitivity](foldbound-fixed.csv) exhibits the square-root asymptote. [Increasing the harmonic](foldbound-fast.csv) uses variance integrals to reach 1,024 cycles. The excess falls to .00023914. Its square root .01546 is much smaller than the unchanged blank difference .08347. The proof gives the limiting counterexample irrespective of truncation.

## What can be certified?

For a tolerance of .01 in event probability and sensitivity at most one, (1) guarantees the target if the upper confidence bound on $\Delta$ is at most $2\times10^{-4}-5\times10^{-9}$. This comes from solving $\Delta/(1+\sqrt{1-\Delta/2})\le10^{-4}$. More conservatively $\Delta\le 10^{-4}/L^2$ suffices for nonzero $L$ and $\Delta<2$. Use the two variance measurements of [43K](foldcopies-proof.md), known winding, measured phase response and an independent upper bound on the gate sensitivity. A finite sampling bandwidth can miss the negative-frequency tail. Bound its cost separately, for example with a measured upper bound on the squared derivative integral divided by the cutoff harmonic.

## One test of the failure case

Take $d=2,m=8,c=.35$ in [§4](foldbound-proof.md) and use the sole spin-axis rotation with peak angle .5. Resolve return to the full blank pattern as in [43C](twodrives-check.md). The exact-copy approximation predicts .606531 and actual warped dynamics .689999. The excess is .0287043 and the rigorous bound .33946. Reject the copy approximation above .648265 on 2,066 independent preparations. With a separately validated hard bias below .008347 per model, one-sided Hoeffding bounds are below .01 for false rejection and miss. Use the unrounded values in [the table](foldbound-sampling.csv). Bound wrong winding, finite drive bandwidth, temperature, missing levels and failed readout without postselection. Allocate any statistical calibration failure separately.

This tests a specific failed approximation. Standard current theory predicts the discrepancy and an ordinary filter can respond to clock harmonics. The guaranteed bound applies to controls of measured sensitivity and total excitation counts. It does not predict absolute clock accuracy.

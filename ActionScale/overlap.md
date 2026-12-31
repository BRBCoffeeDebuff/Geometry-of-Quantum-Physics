# 33K · The closest possible futures tell us what we can learn now

[Research record](README.md) · [Prior work and protocol](overlap-protocol.md) · [Proof](overlap-proof.md) · [The stretched sheet](boundary.md) · [The running account](credit.md)

A receiver has to distinguish two possible pulses by noon. It has access only to the wave up to noon. Imagine finishing each of the two histories in whatever way makes them as similar as possible. **How close can they still come?**

For coherent light, that question has an exact experimental meaning. The closest possible completions determine the smallest overlap between the two distributions of readings that any causal quantum measurement can produce by noon.

![A finite voltage measurement nearly reaches the minimum squared overlap. Its weighting starts in the quiet time before the pulse.](overlap.png)

## One distance, three calculations

1. **A surface.** Subtract the two signed fields and integrate the difference in time. Draw that history along the edge of a sheet. Let the rest of the sheet relax, including the part of the boundary after noon. The least possible stretching cost is the action distance squared. Sometimes only a sequence of finite-energy waves approaches that value.
2. **A memory.** Instead, weight the signed difference at each moment by the inverse square root of its age, with the normalization in [33H](credit.md). Square this running memory and add it up to noon. The answer is exactly the same.
3. **A measurement.** Use one weighted field measurement chosen for the pair and deadline. On repeated preparations it gives two bell curves. Their smallest possible squared overlap is the exponential of **minus** that same cost in units of $\hbar$.

Here overlap means summing the square root of the product of the two probabilities over all readings, then squaring the sum. Identical distributions score 1 and perfectly distinguishable ones score 0. Lower is better for separating the signals. It is a property of two distributions, not the fraction of launches on which the receiver makes a mistake.

The reason for considering possible futures is simple. Any instrument that reports by noon must give the same statistics if the future is changed. It therefore cannot separate the histories better than it could separate their closest completions. The remarkable part is that one allowed measurement reaches this bound. No assumption that the actual light knows its future is needed.

## Try a pulse against vacuum

Compare an empty line with a coherent pulse whose mean field is +1 for one unit, −1 for the next, then silent. Use units where $\hbar=1$. By time 2 the cost is .81326. The lowest possible squared overlap is therefore **.44341**. A separately optimized meter listening for a finite time gives **.44448**. It uses the ordinary correlations of vacuum fluctuations to choose its sensitivity even before the mean pulse begins. A meter weighted just like the signed pulse misses much of the available separation.

The conventional calculation gives the same answer. Two complete coherent states have squared overlap equal to the exponential of minus the mean number in their difference wave. Project that difference onto the available real field directions. One quadrature aligned with the projection has unit vacuum variance and a mean shift twice the projected length. That is the whole calculation once the relevant real directions are known. The temporal construction tells us exactly which projection to use for the traveling wave.

## What fails

When asked to make **one binary guess** after an entire signal, the best overlap measurement need not make the fewest mistakes. For two equally likely inputs, vacuum and a coherent pulse with mean number 2, a simple threshold on the quadrature errs **7.86%** of the time. An ideal counter declaring vacuum on no click errs **6.77%**. The best unrestricted quantum measurement errs about **3.51%**. The [control table](overlap-controls.csv) uses complete modes.

A single photon and vacuum both have zero mean electric field. Their complete quantum states are perfectly distinguishable. Using only the mean history would predict identical records. The hypothesis of a coherent input with vacuum noise is essential.

## A finite test

Use the [511 weights](overlap-smear.csv) of the specified piecewise linear field test from time −14 to 2. They specify one quadrature. Build or approximate that observable with a calibrated phase reference. Measure its vacuum variance, response to the signed field, timing, mode leakage, transmission and bandwidth separately. The expected mean shift is **1.7942 vacuum standard deviations** at full transmission and **1.4354** at 64% power transmission into a vacuum bath.

With independent unit-variance Gaussian readings use 2,463 vacuum launches and 2,463 signal launches at each of these two settings. Record all 9,852 outcomes. Reject the calibrated model if either absolute mean-contrast discrepancy exceeds .10. This allows at most .02 systematic error per contrast. The statistical allowance .08 divided by $\sqrt{2/2463}$ exceeds the normal .9975 quantile, giving at most 1% family error by the union bound. Verify the distribution and variance assumptions independently. Means alone cannot certify optimality against all receivers. No experiment has been performed.

A classical Gaussian instrument with the same noise gives the same individual quadrature readings. The geometry helps explain what is accessible at one time. It assumes the quantum scale, coherent states and the measurement law. It does not explain why exactly one detector fires. It also leaves open whether the best records at two different deadlines can coexist on a single run.

[Data](overlap-data.csv) · [Receiver convergence](overlap-grid.csv) · [Covariance](overlap-covariance.csv) · [One photon](overlap-number.csv) · [Design](overlap-test.csv) · [Time scan](overlap-curve.csv) · [Solver](overlap.py) · [Plot](overlap_plot.py) · [Replay](README.md#replay)

# 64L · Can delayed readouts bound both variation in amount and actual division?

31 December 2026 UTC · [Source 751f48dc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/751f48dcf1da49ca3713fc699f9a3fff1b50e84d) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Test two **arriving** energies already assigned to two paths, before two independent random permutations of the paths among four meters. One fresh sign chooses the row for both arrivals. The other independently swaps columns. Allow unlimited history dependence before those choices, no pulse cap or probability law, and four bounded stores. Estimate two actual run averages, squared deviation of the total from one energy unit and four times the product in the two paths. A balanced unit split contributes one to the second average. Both quantities vanish precisely for a whole unit on one path at every launch.

* [Sekatski et al., Eq. (21)](https://arxiv.org/pdf/2112.11370#page=5), [Quantum](https://doi.org/10.22331/q-2022-12-13-875), give a lower bound on one-photon probability from intensity correlation measurements using quantum detector models. [55 series, fluctuation check](../OpticalStates/commonheight-proof.md) assumes a sharp sum and consistency over bases. Here neither premise is available. [64J](pairroute.md) uses two physical differences to test a continuous wave. This time test arbitrary assigned amounts by subtracting the known switch signs for a reference payment.
* [Roosta-Khorasani and Ascher, Eqs. (1)–(2)](https://arxiv.org/pdf/1308.2475#page=2), [Foundations of Computational Mathematics](https://doi.org/10.1007/s10208-014-9220-1), discuss the Hutchinson trace estimate on **fixed** matrices. The all-signs expectation of a squared projection is standard. Sums can depend adaptively on previous choices here. [Tropp, Theorem 1.1](https://arxiv.org/pdf/1101.3039#page=2) reviews Freedman's bounded-jump approach. Use the [exponential method](twotilts-protocol.md) with known conditional signs instead. Search includes older and later work on energy recovery, adaptive signed sums and shot noise. Indexed results and available papers only. No priority inferred.

## Fixed comparison

Take $B=8192$ blocks of $n=4096$ launches, with each meter holding one unit and summed absolute error and other flows below or equal to $.0001n$ per block. Measure both physical contrasts and total. Subtract a reference of one unit times the known row sign at each gate. Do not subtract any presumed column result. Use $d=4+.0001n$. Use the exponential bound on the difference of realized squared steps and sum of squared block totals. Fix the row rate $1/(32d^2)$ and column rate $.000004$ in inverse squared energy units. Assign each one-sided error risk .005. Any missing data makes the certification inconclusive. Credit only a joint upper bound below .01 for mean squared amount error and .25 for mean split product score. The preselected comparison is one horizontal photon through a balanced splitter with ideal capture. Compare equal halves, unequal shares, an alternating bright and blank source, and an adaptive example. Try leaking a switch.

Use seed 64012. Verify small adaptive trees by enumeration, conditional mean and exponential inequalities to $10^{-10}$. Simulate a full reference run with real sign choices and compare with the exact reference limits, reporting power or the limits of sensitivity. Preserve failures. This tests an energy allocation under routing, with no inference of a fundamental unit or intrinsic particle without other assumptions.

## Search log

~~~text
site:arxiv.org "quadratic variation" "martingale" estimate sum squares random signs total trace estimator Hutchinson adaptive Rademacher concentration realised variance
site:arxiv.org "Hutchinson" adaptive martingale quadratic form random sign energy sketch vector feedback adversarial streaming
site:arxiv.org nonclassicality energy fluctuations per photon Hanbury Brown Twiss autocorrelation beam splitter shot noise detection energy split conservation intensity second moment detector dead time
site:arxiv.org shot noise charge quantization Fano variance effective charge discrete individual transfer second moments partition beam splitter residual splitting
site:arxiv.org random sign modulation energy calibration packet indivisibility photon single particle divided energy spatially separated optical absorption storage signal memory
site:arxiv.org time uniform martingale empirical Bernstein quadratic variation two sided 2026 bounded martingale adaptive Freedman
site:arxiv.org conditional moment variance witnesses single photon probability multiphoton number statistics HBT loss energy threshold splitters 2026
~~~

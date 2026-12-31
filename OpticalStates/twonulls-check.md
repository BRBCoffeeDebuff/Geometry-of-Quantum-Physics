# Four rates in one time gate

[Reader](twonulls.md) · [Proof](twonulls-proof.md) · [Literature and protocol](twonulls-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B twonulls.py
OPENBLAS_NUM_THREADS=1 python3 -B twonulls_plot.py
~~~

[904 rows](twonulls-data.csv) · [Code](twonulls.py) · [Plot](twonulls_plot.py) · [Protocol](twonulls-protocol.md)

**Instrument.** Randomize vacuum versus a phase-locked coherent pulse of mean one photon at the proposed surface, then independently choose a displacement of zero or minus one in the transmitted mode. Record the input tag separately, the setting and every gate, including silence. Allow full recovery between launches. Use a separate power standard, mode matching and reference interferometry to bound the actual input distance including stray distinguishable modes. Measure extinction, dark gates, dead time, afterpulsing and drift independently. The largest practical threat is a preparation tag leaking around the surface or a setting affecting what was written. A power measurement alone cannot exclude these. Loss and imperfect cancellation enter the four measured rates. The design example uses $\eta=.8,d=.002$, giving $p=.551570$.

**Decision.** Use a fixed randomized balanced schedule with 20,000 independent runs per cell and stable rates. Compute one-sided Clopper–Pearson upper limits for the two null rates and lower limits for the two bright rates, each at .001 tail probability. Take the larger upper plus .002 and smaller lower minus .002 as $x,y$. Require $0\le x<y\le1,\ x+y\le1$ or report inconclusive. Only challenge the geometry if $1-(\sqrt y-\sqrt x)^2<e^{-1.01^2/2}\approx0.60047$ and independent calibration supports $h\le1.01$ and the rate error allowances jointly at .001 failure probability. Family error at most .005 for this single comparison by a union bound. If those budgets or independent trials are unsupported, withhold that inference. A null result leaves the common-record model open under this test.

**Checks.** Seed 55705. Two freely varying joint intersections, corner checks and 2,000 random couplings per example agree with the optimum or lie below it within $10^{-7}$. Four cells of 200,000 draws each from the optimal classical surface and separately the Poisson field agree within six standard errors. The exact field record violates the geometric premise despite matching the rates. Across 10,000 simulated repetitions per size, the nominal model crossed the decision boundary in 184, 8,438 and 10,000 repetitions at 2,000, 5,000 and 20,000 launches per cell respectively. Zero observed design misses gives a one-sided 95% upper bound $1-.05^{1/10000}$ on their probability, conditional on the specified design. All of this is simulation. No experimental exclusions or independent estimates of the calibration budgets have been obtained.

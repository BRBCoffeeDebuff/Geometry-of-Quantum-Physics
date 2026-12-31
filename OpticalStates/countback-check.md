# A two-instrument forecast and a simpler baseline

[Reader](countback.md) · [Proof](countback-proof.md) · [Literature and protocol](countback-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B countback.py
OPENBLAS_NUM_THREADS=1 python3 -B countback_plot.py
~~~

[Binomial tails](countback-data.csv) · [Mixture tests](countback-mixtures.csv) · [Monitor response](countback-monitor.csv) · [Power](countback-power.csv)

Predeclare a single claim, $p_1>.80$. Require **both** at most 1,811,094 accumulated clipped counts on two million random monitor launches and at least 45,790 correct answers in 50,000 independent score launches. The first condition is a calibration gate. Under the null, either the true clipped mean exceeds 1.010, making gate passage unlikely, or the binomial upper-tail risk is at most .03928. Reserve .005 each for the monitor interval and simultaneous physical calibration failures. Their sum with .04 is .05. No reliance on conditional data selection. All heralding, failed resets and vetoed gates are part of the counts. If the trusted phase average, mode coverage, random assignment or calibration cannot be justified, report the raw score only.

For a one-photon forecast use the reference and two real modes with equal signal and reference weight. At the [four-port mixer](fourlamps-proof.md) the ideal port probabilities are $(1+s\cos\theta+t\sin\theta)^2/8$ for the four labels $(s,t)$. Record a port, then choose the endpoint projecting positively onto $(s,t)$, breaking ties consistently. Integrating gives $1/2+\sqrt2/\pi$. A blank gets a fair guess. With efficiency .96, phase and grid allowance, four dark probabilities of .00025 and missing probability .001, even counting every contaminated record adversely yields at least .928960. A randomly chosen clicked port on coincidences suffices for the clean single input. With the stipulated independent .901 monitor efficiency, joint power exceeds .99 in this forecast. Double precision rounds it to one. It is not an observed rate.

Separate calibration must bound efficiency over every occupied spectral, polarization, path and timing mode, phase error by interferometry, and recovery effects with paired gates. Verify uniform random labels and global phase averaging without retained source information. The forecast excludes monitor losses beyond ordinary thinning. Branch-dependent source drift is a leading systematic. A single rare bright event can change the unbounded mean dramatically while the clipped inequality remains valid.

The code integrates 8,192 endpoints, checks the mixture bound by linear programming through count 50 and checks monitor thinning through count one million. It compares binomial tails with an adjacent-mass recursion to absolute error $10^{-8}$. The recursion truncates extremely small tails. The model and trial budget leave a simpler source-only test attractive under a trusted false-count calibration.

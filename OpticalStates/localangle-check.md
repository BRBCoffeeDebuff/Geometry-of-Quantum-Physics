# 44B · Resolving small misses and long arcs

[Reader guide](localangle.md) · [Proof](localangle-proof.md) · [Prespecified tests](localangle-protocol.md)

Run from the root with the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/localangle.py
python3 -B OpticalStates/localangle_plot.py
~~~

[Code](localangle.py) · [Response table](localangle-data.csv) · [Figure](localangle.png)

## Independent checks

* [Near match](localangle-local.csv) shrinks the step to $2^{-13}$ radians and includes the held-out cosine $2/5$. The normalized small-step miss coefficient tends to one for both the qubit and the smooth false table, three for the cube and four for the plateau. The qubit comparison uses the half-angle amplitude separately.
* [Finite chains](localangle-chain.csv) use linear optimization over distances from the first vertex. Consecutive differences in either direction are bounded by the independently imposed finite-edge cap, and the last vertex must meet the opposite calibration. For $n$ equal steps on each side of the target, the analytical outer bounds are the sums of the respective edge lengths in [the proof](localangle-proof.md). The numerical extrema agree to $10^{-9}$ or better. This is a relaxation of the full set of triangle constraints. At $n=128$ and exact calibration the 70% interval is [0.69999818, 0.70000908]. A 1% speed allowance instead gives [0.69467, 0.70905]. A 0.02 radian endpoint loss gives [0.69999818, 0.70913]. The need to certify each edge is an additional experimental cost.
* [Random triples](localangle-triples.csv) with NumPy seed 4402 use a direct eigenvalue test and an angular detour comparison on generally noncoplanar points. A longitude warp by $\pi z^2$ supplies a smooth nonisometric control with genuine Gram matrices. The smooth false law produces a negative minimum eigenvalue below $-10^{-9}$ in 29.38% of 30,000 draws, estimated standard error 0.26 percentage points. No negatives at this tolerance occur in the other laws. The sample cannot prove positivity.
* [Singular example](localangle-singular.csv) uses finite polygonal approximants to the staircase. At depth 13 the exceptional fraction of longitudes is 0.00514, with speed about 97.81 there. At every depth these regions account for the missing motion. They shrink to zero measure in the limit. The counterexample is analytic.

## One prospective binary test

Prepare a single calibrated two-level input. Set a binary analyzer at a fixed sphere separation $\pi/12$ on a great circle, equivalent to a $7.5^\circ$ rotation for linear polarization. Independently verify the alignment, input purity and sign identification on standards. Under the conditional theorem the miss probability is $\sin^2(\pi/24)=0.0170371$, agreeing with the usual projection law. Classical waves give the same rejected fraction of intensity. The [competing plateau table](threepoints.md) gives $\sin^2(\pi/12)=0.0669873$. It is a response model and has no proposed fundamental implementation.

Bound the combined absolute probability error by 0.0049950 per hypothesis, including angle jitter, extinction, drift, source failures and missing events. Assign all unclassified launches to miss. Use independent, freshly initialized trials. At **21 or more misses in 528** reject the first prediction toward the plateau. [Exact binomial tails](localangle-sampling.csv) at adverse bias give size below 0.00778 and miss below 0.00983. Other angles and synthetic tests are diagnostics. This single experiment can reject one predicted finite response. It cannot verify the infinitesimal cap, all triples, or the actuator model everywhere. No laboratory data were taken.

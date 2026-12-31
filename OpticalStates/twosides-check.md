# 43X · Radial mesh, chords and counting precision

[Picture](twosides.md) · [Derivation](twosides-proof.md) · [Screen](twosides-protocol.md)

Run from the root in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/twosides.py
python3 -B OpticalStates/twosides_plot.py
~~~

No random seed. [Numerical implementation](twosides.py) and [figure](twosides.png).

## Three determinations

* [Radial mesh](twosides-mesh.csv) minimizes $\int(r^2 u'^2+l(l+1)u^2)\,dr$ by piecewise linear finite elements at unit trace, separately on either side. A tridiagonal solve gives each field. Integrate both energies from the nodal values and minimize their sum with unit jump. The regular origin is approximated by a free inner edge at $2^{-12}$. At 512 intervals per factor of two and a fixed zero wall at 4096, the largest relative error on $l=1,2,3,7$ is $4.45\,10^{-6}$, within $10^{-4}$. The constant costs less than $10^{-22}$.
* [Outer boundary](twosides-outer.csv) varies only the exterior radius and boundary rule at that mesh density. At radius two the rigid mode gives 0.70833 with a fixed wall, 0.58333 with a sealed wall, against 0.66667 in the infinite problem. An initial check shrinking the inner domain along with the outer one also biased the interior term. Holding it fixed isolates the exterior error.
* [Chord integration](twosides-chord.csv) uses Gauss nodes for chord length and input height with equispaced bearings. For the squeeze it uses a two-column determinant, for the twist the change of transverse phase. Compare the [direct phase scan](raycost.py) using 48 nodes on each cosine and 128 phases shifted by 0.31 bin. All discrepancies at 64 by 64 by 128 are below $10^{-12}$, target $10^{-6}$. Four to sixteen bearings can be inadequate. The held-out scale-four squeeze has cost 0.41608. The grid is deterministic.

## Prospective short-distance cutoff

Draw an initial pure qubit setting uniformly, draw $r$ on $[1,2]$ with density $2(r^{-2}+1/4)/1.5$, then a uniform bearing to the second setting at that chord. Make independent copies of the two programmed outputs and count a singlet projection as one. Here independent copies means one fresh system per setting. This is an idealized joint analyzer with a binary record on every attempted pair. Calibrate settings, bearing and length distributions, purity, singlet readout and independence on separately prepared standards. Misidentification, drift and failures to resolve the binary outcome must fit together within 0.00119270 absolute probability error for each model. Keep all failures in a fixed reporting category.

For the rigid response the rate is $19/72=0.2638889$, since the retained integral is $19/48$ and its normalization is $3/2$. An initial hand check had $17/72$ and failed against the quadrature. Integrating $1+r^2/4$ from one to two corrects the arithmetic. For the $\pi$ twist the [rate](twosides-data.csv) is 0.2758159. With independent trials reject the rigid prediction toward the twist at **12,683 or more singlet results in 47,000 attempts**. [Binomial tails](twosides-sampling.csv) at the worst bias give size 0.009803 and miss 0.009993 or less. An initial search capped below 40,000 was inadequate. The extended search uses blocks of 100 and makes no minimality claim.

This is a single model comparison with fixed cutoff. Other cutoffs illustrate bias only. Even in an ideal experiment the cutoff misses 0.27083 and 0.79705 of the respective costs. For distinguishing these two specified responses use the more efficient [fixed pair](raycost-check.md). In both tests ordinary quantum mechanics gives the same probabilities for the same preparations. Classical polarimetry can measure the pair overlaps and requires its own intensity error budget.

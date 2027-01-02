# 69H · Why mistakes come in groups

[Index](README.md) · [Prior work and test design](commonclock-protocol.md) · [Program](commonclock.py) · [Data](commonclock-data.csv) · [Checks](commonclock-checks.csv) · [Grid](commonclock-grid.csv) · [Mistakes](commonclock-errors.csv) · [Trials](commonclock-trials.csv) · [Replay](README.md#replay)

**A 75% reliable reader gets four routes right together 49.22% of the time in this model.** If the four errors were independent, the answer would be only 31.64%. The common reference produces both more perfect reports and more completely wrong ones.

Here is the change from [69G](halftrain.md). Prepare one extra two-level marker with a known plus sign while the same energy source is still connected. It now provides a reference for reading the others. Take away the source and let the reader compare all five markers. This recovers information about individual routes that a separate clock brought in later would miss.

![Distribution of errors and difference between common and independent references](commonclock.png)

The surprising point is that the joint error law is **forced** by achieving the maximum mean accuracy. The conclusion applies to any joint reader of these states. It does not specify the reader's internal construction.

## Reference and signals

Write n independent fair route bits into two-level markers of equal excitation probability one half, as in [69F](relativebits.md). Add a known token with positive real amplitudes $c_0,\ldots,c_{L-1}$ of squared norm one. Start the common source in a definite energy of at least $(n+L-1)D$. Each marker costs zero or D. The token costs $lD$ on level l. Lower the source by the total using the equal-shift isometry. The token may equally be the first write. After discarding the source, the unnormalized conditional vector in total sector s has components
$$
 2^{-n/2} c_{s-|j|}(-1)^{x\cdot j}
$$
in the basis of marker words j and token labels $s-|j|$ in range. Here x is the route word and $|j|$ is Hamming weight. The state is the sum of sector projectors on these vectors. The known extra token is correlated with the markers. The outgoing route signals themselves are unavailable to the reader.

Let B be the expected fraction of correct bits and A the probability all are correct. Average a decision measurement over translations of guesses and corresponding sign operations on the states. This preserves the **distribution of the error string** $u=x\oplus\hat x$ for uniform x, even if it does not preserve the errors conditional on x. Drop inter-sector coherences of the effects. In each sector the averaged effect for the zero answer is $2^{-n}G_s$ with $G_s$ positive semidefinite and unit diagonal by completeness. Conversely such matrices define valid measurements by sign conjugation. With $w_j=c_{s-|j|}$ in sector s and $d=2^n$,
$$
 \Pr(u)=d^{-2}\sum_s\sum_{j,k} w_jw_k (G_s)_{jk}(-1)^{u\cdot(j\oplus k)} .
$$

## The edge test

The mean of $(-1)^{u_i}$ retains exactly the terms differing at bit i. Since $\mathrm{Re}(G_s)_{jk}\le1$, the all-ones matrices maximize B. For each bit, summing the other $n-1$ bits and the reference levels gives
$$
 B_*= \tfrac12(1+\sum_{l=0}^{L-2}c_lc_{l+1}).
$$
For a free choice of token on L levels the maximum is $(1+\cos(\pi/(L+1)))/2$ by the path adjacency eigenvector $c_l=\sqrt{2/(L+1)}\sin((l+1)\pi/(L+1))$. This step is [prior work](commonclock-protocol.md). Each position attains its separate optimum with the **same** measurement. We allow a joint operation once on the block. No claim about sequential reuse without disturbance follows.

For $L\ge2$, every nonsingleton sector contains consecutive weight layers with at least two layers. Its cube edges form a connected graph. Descend to its bottom layer by removing ones. Any two bottom words can be joined by exchanges of one occupied position for another, going up one layer then back down. Positive weights and equality in the bound on B require real part one on every edge. Unit Gram vectors with real inner product one coincide. Connectivity forces all entries to be one. Thus any reader reaching $B_*$ yields exactly the same averaged law. With L=1, a layer has no edges and the claim fails. At four bits, random guessing and the projected Fourier measurement then give $A=.0625$ and $.2734375$ at the same $B=.5$.

## Equivalent ordinary phase noise

Expand the sector condition by Fourier integration. For the all-ones matrices the error law is that of independent mistakes **conditional on a common angle**. Draw t with density
$$
 \left|\sum_l c_l e^{ilt}\right|^2/(2\pi),\qquad 0\le t<2\pi.
$$
Each position then has mistake probability $\sin^2(t/2)$. Indeed the sum over marker words factorizes into $\prod_i(1+(-1)^{u_i}e^{it})$ before squaring. Integration enforces equal total energy. In particular
$$
 A_*=\sum_{l,h}c_l c_h\,4^{-n}\binom{2n}{n+l-h},
$$
with out-of-range coefficients zero. This follows by expanding $\cos^{2n}(t/2)$. The same matrices optimize A at fixed c. Optimizing c for A instead of B uses the largest eigenvalue of this binomial matrix. The sine state generally serves only the B objective exactly. The shared-angle representation makes the error pattern transparent and an ordinary common phase fluctuation can imitate it. Observing the law would not establish a new physical time coordinate.

## A bound that tolerates errors

Within a sector put $Q_F(v)=\sum_{\{j,k\}\in F} w_jw_k(v_j-v_k)^2$ for a real scalar function v, and take F to be the edge set or all unordered pairs. Let R be the maximum of $Q_{\rm all}/Q_{\rm edge}$ over nonconstant vectors in all nonsingleton sectors. Apply the scalar inequality to each real and imaginary coordinate of the Gram vectors and add. The mean-score deficits are
$$
 B_*-B=\frac{1}{nd}\sum_{s,\rm edge}w_jw_k(1-\mathrm{Re}\,G_{jk}),\qquad
 A_*-A=\frac{2}{d^2}\sum_{s,\rm all}w_jw_k(1-\mathrm{Re}\,G_{jk}).
$$
Thus $A\ge A_*-(2nR/d)(B_*-B)$. For four bits and a balanced two-level token, the weights are constant. The two-layer graphs are stars on five vertices or the ten-vertex incidence graph between four points and their six pairs, up to complementation. The smallest positive ordinary Laplacian eigenvalue is one in both cases. For the incidence matrix M, $MM^\top=2I+\mathbf1\mathbf1^\top$. The block Laplacian with diagonal blocks $3I,2I$ and off-diagonal $-M,-M^\top$ gives eigenvalues 0 and 5, 1 and 4 each three times, and 2 twice. The complete graph has nonzero eigenvalue equal to the vertex count, so $R=10$. The independently computed slope is five. Consequently **every** such measurement obeys
$$
 A-5B\ \ge\ .4921875-5(.75)=-3.2578125.
$$
A reader whose mistakes were independent with accuracy .75 would give $-3.43359375$ and violate this bound. Four independent references can achieve that alternative. The two cases have different resources.

## Proposed record and controls

On 20,000 independent blocks commit guesses before disclosing the routes. Score the all-correct indicator minus five times the fraction correct. Reject the specified single-token model below mean $-3.345703125$. The score lies in $[-4,0]$. With independently calibrated absolute bias at most .005 for each of A and B, the total allowance is .030. Hoeffding's one-sided bound at remaining margin .057890625 is .000230 for either false rejection or missing the specified independent competitor. Check shared preparation, sector leakage, hidden phase references, missing records and biased input words separately. A low-accuracy reader can pass easily, as shown by the deliberately flipped token. Passing does not identify the source.

The program builds sector amplitudes, tests complex Gram matrices, and computes the graph comparison by pinning one vertex before diagonalization. At four bits and two levels, five angular samples still alias the distribution by .0234375, six recover it within roundoff. The data include optimized whole success and mean-optimal tokens through 256 bits, with singular one-level cases separated. Seed 69008, tolerance $10^{-9}$, 25,000 simulated batches per case, five standard errors on means. The energy spacing and coherent measurement remain supplied premises.

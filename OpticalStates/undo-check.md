# 39X · Independent calculations and a finite discrimination test

[Reader](undo.md) · [Proof](undo-proof.md) · [Fixed comparison](undo-protocol.md) · [Replay](README.md#replay)

## Keeping the last transition

The [solver](undo.py) computes $L_n$ by the recurrence
$$
\sqrt{j+1}\,L_n|j+1\rangle=|j\rangle/\sqrt r-\sqrt j\,L_n|j-1\rangle,\qquad 0\le j<n.
$$
First set the unknown column $L_n|0\rangle$ to zero. Every solution then differs by a rank-one array with row proportional to $z$, where $z_0=1,z_1=0$ and $z_{j+1}=-\sqrt{j/(j+1)}z_{j-1}$. Projecting the rows off $z$ gives the inverse zero on the orthogonal complement of the image of $X\Pi_n$. The least singular value comes separately from the tridiagonal matrix for the even part of $X^2$. The exact tail identity avoids subtracting two nearly equal probabilities.

As a second calculation integrate position times pairs of orthonormal Hermite polynomials on a Gaussian grid with $n+3$ nodes, enough for exact polynomial integration before rounding. Form the rectangular matrix and take a direct singular value decomposition. Compare also the smallest Laguerre node. Send all $n+2$ relevant photon columns through the resulting filter. In computing tiny errors use the proved identity on the resolved columns, whose numerical residual is monitored separately. This is a check of tail coefficients. Floating point arithmetic cannot certify the suppression of arbitrary perturbations at that scale.

Across [27 cases](undo-grid.csv), including the held-out odd dimensions and overlap 0.98, the largest absolute difference of ordinary probabilities or squared singular values was below $6.6\,10^{-15}$, the relative difference on the residual probabilities below $3.6\,10^{-14}$ and the resolved-column discrepancy below $2.9\,10^{-15}$. Dropping the last transition falsely makes every odd cutoff singular. The [commuting calculation](undo-commute.csv) uses two evaluations of clipped Gaussian moments. At threshold $10^{-6}$ the ratio $p/\epsilon^2$ is 14.13716. The [rate table](undo-curve.csv) uses natural logarithms in the rate and base 10 for the explicit log-error column. Errors with log below $-700$ in natural units are supplied only as logs. At $n=1024$ the cubic lower and upper scaled rates are 5.943 and 5.985. The upper search is over integer dimensions in the singular-vector bound. A zero witness denotes only the universal cap one. These calculations are deterministic, with no time step, trial noise or random seeds.

## A modest test of the first filters

For $n=1$ the entire yes operator is $|0\rangle\langle1|$ in the **accessible oscillator**. For $n=2$ add $|1\rangle(\langle0|+\sqrt2\langle2|)/3$. Both formulas follow from the two orthogonal columns of the rectangular matrix. A coherent comparison requires the partner in its original correlations. One could use a two-mode Gaussian simulator with the stated Schmidt ratio, prepare the normalized photon excitation and verify the finite Kraus map on the first three levels. Include leakage and the response to higher levels in the calibration. Undo the preparation of the two-mode Gaussian reference downstream, so vacuum of both physical modes is the target. This is an engineered test of the map. The 39W couplings alone give no implementation of this abstract filter.

Each yes operator reverses number parity on the accessible side, because position reverses parity and its finite left inverse does too. The Gaussian canonical change is linear with zero displacement and preserves joint parity. The incoming photon is odd. Thus any nonempty field on a yes has at least two photons. Monitor both physical modes together with uniform independent efficiency $\eta=0.8$ per photon, total independent dark probability $b=0.001$ per window, and no saturation before a first count. The unconditional probability of a signal **and** a downstream click lies in
$$
p[b+(1-b)(1-F)(1-(1-\eta)^2)]\ \le\ p_{\rm both}\ \le\
p[b+(1-b)(1-F)] .
$$
Missed events stay in the denominator. Count separate records for blanks, single inputs, signal-only, monitor-only, neither and both. On the photon input the [intervals](undo-test.csv) are 5.795–6.033% and 1.097–1.139% to displayed precision. The more accurate decimals for decisions are in the table. For one blinded comparison on 1,000 independent photon launches classify at most 34 joint events as the second filter and more as the first. Allow absolute bias 0.001 per joint rate. Binomial errors are below 0.00054 and $8.6\,10^{-8}$ respectively. For one known primary setting use the union of equal-tail 99% binomial acceptance intervals over its full expanded band. These are prospective designs, without laboratory data.

Calibrate efficiency, joint dark rate and timing with blocked runs, number references and independent gates separated beyond recovery. Calibrate the Gaussian change of basis, loss, photon preparation, multiphoton contamination, relative phases and filter errors by independent tomography. A total preparation trace distance of 0.001 could already consume the entire rate bias allowance. Recalculate the interval before testing if this cannot be met. The settings compare different engineered operations. No data here suggest a failure of quantum theory. The law concerns an asymptotic bound. Resolving a tiny error $e$ directly even with a perfect monitor and zero residual counts needs at least $\lceil\log(0.05)/\log(1-e)\rceil$ successful trials for a one-sided 95% exclusion of $e$. The extreme tail is a mathematical check only.

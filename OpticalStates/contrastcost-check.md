# 44N · Independent tests and finite errors

[Reader version](contrastcost.md) · [Proof](contrastcost-proof.md) · [Protocol](contrastcost-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/contrastcost.py
python3 -B OpticalStates/contrastcost_plot.py
~~~

[Environment](README.md#replay) · [Program](contrastcost.py) · [Plot](contrastcost_plot.py). Random seed 4414.

* [Costs](contrastcost-data.csv) use the complete elliptic integral on the circle or the elementary integral of a square root on the sphere to solve for normalization. Compare direct entropy to the independent score integral and log normalization. At .999 sphere visibility [384 nodes](contrastcost-grid.csv) failed the $10^{-8}$ tolerance with a discrepancy of about $1.86\times10^{-6}$ bits. With 1,024 nodes the error was $9.7\times10^{-11}$ or less. The sharp endpoint peak needs extra quadrature. Separately, [kernel truncation](contrastcost-orders.csv) still leaves a .00000234-bit lower-bound gap at .99 on the sphere after 1,024 terms. The closed expression avoids this truncation.
* [Direct rates](contrastcost-rates.csv) integrate the density over the accepted angular region, including the varying azimuthal width on the sphere. They agree within $10^{-8}$. [Rejection sampling](contrastcost-sampling.csv) of latent directions independently gives .690495 with standard error .001034 at .95 visibility and cosine .4 on the sphere. Rejection is solely a way to draw the simulated latent direction. Every drawn direction gets a binary answer.
* [Planar comparison](contrastcost-planar.csv) uses even numbers of axes in the prior discrete formula, with a separate normalization. Finite settings can give a lower value. [One-bit crossings](contrastcost-threshold.csv) are numerical solutions of the integral equation. They do not assert an exact decimal threshold.

## Prospective one-bit comparison

Use fresh uniform qubit directions and independent uniform projective analyzers. Prepare a calibrated isotropic .95-visibility channel, with the same no-answer convention, separation and side-channel controls as in [44L](bias-check.md). All trials count. A classical record hypothesis assumes the downstream analyzer sees no other information about the preparation. Independently bound residual errors in conditional probability by .002, including source, directions, visibility, lost responses, contamination, windows and drift. Direction generation must realize the same ideal independent draws or be covered by the uniform error budget conditional on those draws.

For this one test round the spherical kernel parameter down to $r=.992$. Score $W=K_r(X\cdot Y)(B-.5)$. With $t=\operatorname{artanh}r$ and $h=\sqrt{1-r^2}$, direct integration gives
$$
 Z=(1/h+ht/r)/2,\qquad
 S=.95[t+(t-r)/r^2]/2 .
$$
The ideal one-bit upper bound is $\ln(2Z)=2.11295095\ldots$, compared with $S=2.16318010\ldots$. Bias in either score is below $.002(2t)<.01104$. The kernel has absolute maximum below 131 and mean absolute value below 5.52. The score has range below 131 and second moment at most $131(5.52)/4$ because the binary answer has squared centered value 1/4.

Reject the one-bit hypothesis above the midpoint 2.13806553 in 8,440,000 independent trials. The [computed sufficient count](contrastcost-test.csv) before rounding up is 8,433,916 by the one-sided Bernstein bound $\exp[-N g^2/(2(131\cdot5.52/4+131g/3))]$, where $g$ is the worst remaining separation from the threshold. Both error probabilities are below .01 with the rounded count. This is a precision illustration, not a minimal trial design. No other visibility enters a decision. A violation challenges the classical record budget under these conditions. The geometric and quantum models for the target agree.

# Three independent checks and a preparation conflict

[Reader](fourpaths.md) · [Proof](fourpaths-proof.md) · [Literature and protocol](fourpaths-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fourpaths.py
OPENBLAS_NUM_THREADS=1 python3 -B fourpaths_plot.py
~~~

[Three-path weights](fourpaths-weights.csv) enumerate 119 allowed irreducible types through $p,q=18$ by exact integer interlacing, cross-check dimensions and multiplicity caps, and compare rational costs at three shifts. The infinite argument is in the proof. [Energy curves](fourpaths-data.csv) use the double and split costs. For uniform symmetric-pair orientation their weights are $2/(m+1)$ and $(m-1)/(m+1)$ respectively.

[Direct passive simulation](fourpaths-checks.csv) uses seed 5224, with 18,000 random orthonormal column pairs per dimension from complex Gaussian QR. The ordinary wave is two copies of column one. A separate signed example adds one forward and one conjugate copy of column two, preserving every input difference. The simulation sums local absolute charges over the resulting independent tensor-factor probabilities. The ordinary double-and-split formula agrees within $10^{-9}$ on each sampled matrix. The largest Haar-average discrepancy was 1.91 standard errors or less, including held-out seven and eleven paths. The shifted cost at $f=-1$ for four paths came to 2.80195 against 2.8. Settings across shifts reuse the same matrices. The no-mixing and balanced controls are recorded separately.

[Observable distinction](fourpaths-read.csv). For a pure shifted pair use a controlled common phase $\pi/m$ and subtract $2\pi/m$ in the reference branch convention. Bright probability is $\cos^2(\pi f/2)$. This gives one at zero and zero at $-1$. For the single preselected comparison at four paths, reject the ordinary example with **at most 10 bright in 20** at an independently justified total bit error of .01. Conditional size is below $1.7\times10^{-15}$. Assign missing records to bright against that rejection. Check the control with known reference phases, including a no-operation fault. This test distinguishes the two specified absolute preparations given calibration. It cannot prove energy minimization, and the extra paths must be physical controls.

The two-path and four-path optima disagree on the very first input. If the same source must fit both after adjoining paths with its old observables unchanged, the family of independently minimized models is inconsistent. This is a theoretical failure even if each individual device can be simulated.

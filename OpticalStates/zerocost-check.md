# Checking the signed minimum and the reference signal

[Reader](zerocost.md) · [Proof](zerocost-proof.md) · [Literature and protocol](zerocost-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B zerocost.py
OPENBLAS_NUM_THREADS=1 python3 -B zerocost_plot.py
~~~

[Propagation and radial integrals](zerocost-checks.csv) exponentiate rotations at 40 Gauss–Legendre transmission nodes and integrate the radial density in the half-cylinder coordinate by adaptive quadrature. The maximum absolute difference from the uniform closed formula was below $3.1\times10^{-12}$ through spin 12 and held-out 31, against $10^{-9}$. The [curves](zerocost-data.csv) show exact block costs. For spin one and total zero, biasing the transmission density to $7t^6$ raises cost to about 1.611, while $6t(1-t)$ lowers it to 1.2. The ordinary cost remains 2. Quadrature nodes are not trials.

[Common phase](zerocost-read.csv) at $s$ radians gives $P_+=\cos^2(hs)$. Opposite turns give a phase independent of $h$ on the specified input. The common quarter turn makes the two pure examples orthogonal on the control qubit, even if the common command direction is reversed. A switched-off command also looks like zero total. Verify the applied turns against a known reference separately, together with switch visibility and bit assignment.

In the proposed pure-state comparison reject the ordinary preparation at **10 or more bright in 20** independent launches at $s=\pi/2$, counting misses as failures. If the total rate error is bounded by .01, the ordinary rate is at most .01 and the zero-total rate at least .99. The binomial upper tail at .01 is below $1.7\times10^{-15}$ and the miss probability at .99 below $1.6\times10^{-17}$. Reserve .025 for joint calibration error. This distinguishes two sharply specified generator choices, not every mixture or the mechanism producing the state. Ordinary quantum theory predicts the outcome in either representation.

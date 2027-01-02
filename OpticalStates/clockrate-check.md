# Checking the limiting argument without fitting an exponent

[Reader](clockrate.md) · [Proof](clockrate-proof.md) · [Literature and protocol](clockrate-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clockrate.py
OPENBLAS_NUM_THREADS=1 python3 -B clockrate_plot.py
~~~

[Construction and converse](clockrate-data.csv) · [Refinement](clockrate-mesh.csv) · [Broken symmetry and early answers](clockrate-mask.csv)

Compute the interior double integral by Gauss–Legendre rules with analytic diagonal and integrate the exterior weight exactly. Separate contributions linear in $\log p$ inside the arc. Independently build the outer wave from its log samples and sum the harmonic weights. At 512 interior nodes and 32768 circular samples, the discrepancy for the moderate backgrounds is below $2\times10^{-13}$, against the declared $10^{-5}$ limit. Values at extreme backgrounds illustrate the analytic limit, with no claim of such accuracy there. No pseudorandom draws.

For $m=2$, at background $\exp(-500)$, the normalized cost per nat is 0.17483 for power 12, while the limiting value for this power is 0.16592. Power 192 has a better limit 0.15957 yet costs 0.29390 per nat here. Narrowing the peak first can be highly inefficient. The optimal asymptotic value is $1/(2\pi)$.

In the independent mask check, choose the last instead of the first candidate on alternating unequal pieces of the disclosed offset interval. The integrated capped wrong-side weight rises in all four cases. For seven candidates the contiguous value is 2.78921 and the disconnected one 3.78163. The early rotating Fourier measurement is checked by its Gram matrix. No search over grids is substituted for the proof over all decision sets.

At the early perfect budget $(m-1)/2$ the finite converse alone puts a lower bound of 2.2234% on the late binary error and 1.1652% for seven candidates. A practical test should first use a sharper finite-energy comparison and bound phase leakage from the apparatus.

# Replaying the endpoint test

[Reader](realends.md) · [Proof](realends-proof.md) · [Protocol](realends-protocol.md)

Run in OpticalStates with the [pinned environment](README.md#replay). The first command regenerates the certificate using the SciPy HiGHS interface and seed 4920. The other two run with the committed certificate alone.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B realends_search.py
OPENBLAS_NUM_THREADS=1 python3 -B realends.py
OPENBLAS_NUM_THREADS=1 python3 -B realends_plot.py
~~~

The [budget](realends-budget.csv) is checked with integers and interval arithmetic. A separate floating reconstruction recovers the target moments within $9.2\cdot10^{-16}$. [491 comparisons](realends-data.csv) with seed 4918 include 240 random triples of angles, 27 combinations of integer radian settings, 216 combinations inside and across the arc boundaries and eight choices of antipodal reversal. The largest probability errors were $3.34\cdot10^{-16}$ or less before, and $2.23\cdot10^{-16}$ or less after the same independent erasures as in [49L](darkpatch.py). The tolerance was $10^{-9}$. [Corner rates](realends-corners.csv) test a necessary lower bound only. All five files replayed byte for byte in a fresh directory. The shared search and verification changes also reproduced all six 49Q files.

An intentionally uncorrected interpolation missed by up to .000856. Using the physical three-minus formula in the reconstruction checks interpolation, **not** independent generation of the correction. These are deterministic comparisons. A significance test between two identical tables has no power beyond its size.

## Search record

The symmetric search produced the six-degree certificate after averaging the reserve together with its reflection. Checking against the unreflected reserve gave a spurious discrepancy. A separate reconstruction error fixed the third index instead of varying it, and offset reduction needed to remove the antipodal half-turn. Both were corrected before replay.

Attempts at .00165, .00185, .002 and .0025 per row failed to obtain a certificate. Five and 5.75 degree variants also stalled. With extra exterior vertices, radius 3 and contact 12 failed at .0008 and .00048, and radius 4 with contact 17 failed at .00085. A reserve following single switches outside each special group stalled at .002 and .003. With duplicated endpoints a projected zero-reserve trial reached the target, but a .00055 trial had not after 55 steps. These are heuristic searches with incomplete pricing. No infeasibility is inferred.

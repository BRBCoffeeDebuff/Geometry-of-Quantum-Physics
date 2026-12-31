# Comparing raw speed, ray speed and measured probabilities

[Reader](raydial.md) · [Proof](raydial-proof.md) · [Literature and protocol](raydial-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B raydial.py
OPENBLAS_NUM_THREADS=1 python3 -B raydial_plot.py
~~~

[Mesh tests](raydial-data.csv) · [Lamp probabilities](raydial-ports.csv) · [Smooth controls](raydial-smooth.csv)

The code differentiates programmed states, projects off the phase direction and separately computes shortest projective increments by aligning neighboring complex phases. The exact late error is evaluated on each grid by summing the lesser probabilities of opposite inputs with weight one half. The early check uses state overlaps.

At four ports the speed squared is one away from the corners. Twisting the lift by $e^{2.375it}$ changes mean squared raw speed to 6.640625, leaving the ray speed one and late error zero. The common phase need not close on the chosen interval. Three normalized arches give about 1.141690, an example rather than an optimality claim for three records. The early qubit gives .25 and the expected nonzero late error.

Angular meshes run from 96 to 98,304 points. The 24,576-point mesh was insufficient for the narrow .01 smoothing test. At the final refinement the derivative and chord averages agree to $10^{-7}$ on all smooth controls. For the cornered four-arch path the final chord estimate still misses by about $1.76\times10^{-5}$ because chords skip corners. Independent adaptive quadrature split at all corners recovers the analytic value to $10^{-9}$. All values describe programmed families, not experimental shots.

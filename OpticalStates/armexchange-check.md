# Two-site phase and timing scan

[Reader](armexchange.md) · [Proof](armexchange-proof.md) · [Literature and protocol](armexchange-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B armexchange.py
OPENBLAS_NUM_THREADS=1 python3 -B armexchange_plot.py
~~~

[7,128 rows](armexchange-data.csv) cover three incident weights, four reserve widths, six circuits, three external registers and 33 angles. The script builds local energy blocks and their complementary conjugates. Paired amplitudes are proportional to $(p/q)^{j/2}$ to make the two incident terms equal in each mixed block. It evolves coefficient matrices and contracts the final reserve before comparing with calibrations. The asymmetric control rotates only the left side and fails perfect baseline return. All nonbroken predictions, the balanced ambiguity and the one-tick exchange identity hold within $10^{-9}$. The timing controls have phases $\theta(1+\omega_a)$ in chosen units with two equal or three unequal weights. No statistical or time-step interpretation of the grid.

One prospective contrast uses the one-tick exchange, $p=0.7$ and phase $\pi$. Direct delivery predicts unit return and exchange predicts 0.16. With 128 independent launches, a threshold of 0.58 separates these simple predictions with either tail bounded by $\exp[-2\cdot128(0.42-0.05)^2]$ if combined bias is independently bounded by 0.05. Calibrate the arm populations, source and reserve purity, phase reference, loss, inverse preparation and all terminal energies. Record 00, 11 and unknowns, including missed readouts, and enlarge uncertainty for unresolved trials. The threshold compares two specified devices. It cannot certify exact baseline return. A fixed classical stochastic table for the arm mixture misses phase dependence, while conventional coherent quantum mechanics gives precisely the displayed results. The tests use a full joint reserve projection and are not photodetection evidence.

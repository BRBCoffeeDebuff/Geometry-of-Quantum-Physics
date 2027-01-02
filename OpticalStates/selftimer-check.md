# 59Q · Two levels and a pair of exponential clocks

[Reader](selftimer.md) · [Proof](selftimer-proof.md) · [Literature and protocol](selftimer-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B selftimer.py
OPENBLAS_NUM_THREADS=1 python3 -B selftimer_plot.py
~~~

[315 meter evaluations](selftimer-data.csv) · [15 initial-rate checks](selftimer-early.csv) · [Code](selftimer.py) · [Figure](selftimer_plot.py)

Use eigensystem evolution, compare selected times to matrix exponentials and all times to the triangular solution where applicable. Check positive rate and Hamiltonian, recombine the two meter vectors before tracing over the silent meter, and integrate the squared jump amplitudes. In the table launch is the arm-averaged $M$. The two limit columns describe the predicted **directed** controls and serve only as reference values when the coherent coupling is missing or reversed. No random draws. Decay rates 0.6 and 1.8 check the unit-rate result. At zero coupling the score vanishes. The high preparation control fixes the upper-level amplitude at 0.5.

The worst state disagreement was below $1.13\times10^{-13}$. At 32, 128 and 512 points per cycle the maximum integrated probability error was below 0.000044, 0.00000271 and 0.000000169. Successive discrepancy changes were at most 0.000506 and 0.000029. At 256 cycles and unit rate the directed and uncompensated examples have virtually the same timing discrepancy 0.01883 but the latter has about 64 times the interruption error. For the scalar fast clocks integrate in units of the slow lifetime to 40 and keep the finite-horizon tail allowance separate. The exact finite-horizon discrepancy is the TV column. The grid uses forty lifetimes.

### One possible measurement

Use two internal levels with independently characterized Hamiltonian, coherent coupling phase and loss matrix. Prepare the same internal state on both arms. Verify the initial energy spectroscopically and the initial rate with short separate exposures or a calibrated rate operator. Record first time and path or silence on every launch. Interrupt separate trials at a random time and recombine paths without observing the meter. Distinguish projection misses from prior events. Poor timing response, inefficiency and additional silent channels can all change the comparison.

For a fixed sixteen-cycle cosine times arm sign, zero for silence, unit rate and $\nu=0.75$, the predicted mean is 0.11476. Compare to the balanced independent-label value zero. For 2,000 independent launches and a separately known absolute bias at most 0.01, use the two-sided 95% threshold 0.071 by Hoeffding. This tests a single correlation. Testing the power bound itself requires a simultaneous lower limit on $V$ and upper limits on $M,\eta$. The prefactor makes this example unsuitable for such a rejection. Conventional quantum jumps predict the entire calculation. An ordinary random path with survival $\|y_i\|^2$ also reproduces all the event times but needs a separate interference model.

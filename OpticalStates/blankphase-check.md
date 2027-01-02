# Testing the cost with and without all ports

[Reader](blankphase.md) · [Proof](blankphase-proof.md) · [Literature and protocol](blankphase-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B blankphase.py
OPENBLAS_NUM_THREADS=1 python3 -B blankphase_plot.py
~~~

[Code](blankphase.py) · [Figure](blankphase_plot.py) · [377 rows](blankphase-data.csv)

Use seed 55603. Each row gives mode count, observed count, profile overlap, measured gains, mean gain, blank expectation and the two lower bounds. The last two columns for missed modes are the **invalid** values one would infer by pretending the restricted observation were complete. A negative value there signals even the area feasibility condition can fail.

* Draw 80 independent real symmetric quadratic Hamiltonians across two, three, five and eight modes. Exponentiate Hamilton's equations without using the asserted bounds. Use the passive projection of each Hamiltonian as a control. A separate implicit midpoint integration checks second-order convergence by doubling from 32 to 128 steps on the first draw of each size. At 32,768 steps it agrees with the matrix exponential within $10^{-8}$. These are deterministic integration checks on stress cases.
* For each linear map compute output second moments both with and without a unit coherent signal. Independently recover the creation block $V$ of the complex transformation and check each blank mean against $\sum_j|V_{ij}|^2$. Test canonical products, totals and sharpness with $10^{-8}$ absolute tolerance.
* The two-column construction is deliberately separate from the random evolution. It attains the profile-only optimum and the stronger bound on 48 multiport profile pairs with two gain choices, and the minimum along 101 two-port tilts. A squeeze changes the gain with identical profiles. Three additional runs with a missed port invalidate the naive lower bound. The plot clips high blank costs to show the boundary. No experimental trials are claimed.

## One prospective measurement

Use a pair of equal-frequency optical modes, a pump with a fixed phase reference, an undepleted linear device and independently calibrated number-resolving power measurements. Randomize coherent probes of equal strength at phases zero and $\pi/2$ relative to the pump, along with vacuum inputs. Measure unconditional mean output counts per use over both exits. Subtract the vacuum output from each stimulated mean, divide by the incident coherent mean and retain the absolute as well as normalized results. No threshold or conditioning on detection. Calibrate loss, dark events, dynamic range, detector dead time and phase drift independently. Include every coupled ancillary exit or give a validated bound on missed action. A signal-dependent pump and changing mode content can invalidate the comparison.

For a preselected swap, suppose simultaneous 99% intervals localize the first-port fractions to $0.75\pm0.01$ and $0.25\pm0.01$. The largest compatible overlap is $2\sqrt{0.74(0.26)}$, since the two unit square-root vectors get closest at the nearest endpoints. The classical mean gain must then exceed 1.139 and the quantum blank must exceed 0.139 photons per use. Target 0.02 absolute half-width on the total blank. Use the exact endpoint expression for decisions. Allocate the joint coverage across calibration and all means. Select the blank as the one primary comparison and reject the specified Gaussian model if the simultaneous upper bound lies below $1/H_{\max}-1$. Treat the signal gain as a diagnostic. Other numerical profiles are exploratory.

This is a consistency test of ordinary Gaussian optics. The classical area argument carries no quantum noise or discreteness postulate. Agreement on the blank checks a model that already uses those inputs.

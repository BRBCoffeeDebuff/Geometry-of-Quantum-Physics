# 44M · Stability checks and interpretation

[Reader guide](lean.md) · [Proof](lean-proof.md) · [Protocol](lean-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/lean.py
python3 -B OpticalStates/lean_plot.py
~~~

[Versions](README.md#replay) · [Program](lean.py) · [Figure](lean_plot.py). Seed 4413 for the shuffled and randomized controls.

* [Flag data](lean-data.csv) compare exact binary entropy with direct integration over the two semicircle halves. Weak clues have quadratic cost near zero. At strength .1 the excess is .00500837 nats and posterior distance .05. Independently adding an unused fair bit corresponds to zero strength. A perfectly informative side clue included on 10% of records instead costs $.1\ln 2$ nats with the same average distance and ten times the worst distance.
* [Grids](lean-grid.csv) compute the response by summing both flag values explicitly. No answer rates change to within $10^{-12}$. Midpoint discretization of the step decision can leave a separate error of about .000012 at 32,768 points and 70/30. The integrated flag comparison meets $10^{-8}$ independently of this grid.
* [Rearrangement checks](lean-audit.csv) include a spike, a displaced answer, nonlinear density and a random permutation. These controls need not reproduce the qubit table. They test the intermediate clipping inequality on arbitrary data using a finite sort along the actual recovered axis. Sorting along a nominal pole instead incurs the separately recorded grid discrepancy.
* [Harmonics](lean-harmonics.csv) compare the first 35 circle and sphere eigenvalues to independent quadrature, within $10^{-10}$. The infinite statement uses the harmonic formulas in the proof.

The underlying response law is fixed here. None of the extra information in the simulated unused flags is identified by the response frequencies. An experimental claim about optimality would require access to the record or an independent information budget. No new physical measurement or statistical rejection is asserted.

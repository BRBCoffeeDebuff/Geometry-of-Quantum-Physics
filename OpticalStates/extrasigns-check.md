# Reproducing the larger class of local responses

[Reader](extrasigns.md) · [Protocol](extrasigns-protocol.md) · [Proof](extrasigns-proof.md)

From OpticalStates use Python 3.12.14, SciPy 1.17.0, NumPy 2.3.5 and mpmath 1.3.0 as in [Replay](README.md#replay). The following commands reproduce five tables and a plot byte for byte in a clean copy in this environment.

~~~sh
python3 -B sign_search.py
python3 -B extrasigns.py
python3 -B extrasigns_plot.py
~~~

* [Search](sign_search.py) starts with permitted single-switch strategies, then maximizes the current linear score one party at a time, avoiding any forbidden triple. It adds promising columns to a primal simplex basis using SciPy's internal HiGHS interface. Seed 4920. The ray begins at a known feasible mixture. Intersecting it beyond the target gives the desired solution by mixing back. An earlier attempt adding just three adjacent sign changes at one site was infeasible. The search is heuristic and depends on the solver version. It proves no negative result.
* For the independent part run only [extrasigns.py](extrasigns.py) with the [stored cards](extrasigns-cards.csv). It has no dependency on an optimizer result beyond that table. It verifies [3,642 cards and the residual budget](extrasigns-budget.csv) and directly compares reconstructed events with the [auxiliary target](extrasigns-data.csv) to absolute tolerance $10^{-10}$. [Switch counts](extrasigns-changes.csv) describe only the original charged cards. The small residual contributions are separate.
* [Endpoint copies](extrasigns-copies.csv) pass numerical positivity on four meshes. Solver tests on that larger problem with a reserved .001 or .002 per replacement row reached their time limits and were stopped without inference. Neither numerical positivity nor a timeout answers the question about the enlarged table. The finite certificate above covers the original eighteen labels only.

These are artificial measurement coordinates. Their raw statistics are not observable in an experiment. Matching them does not entail a new test of quantum mechanics.

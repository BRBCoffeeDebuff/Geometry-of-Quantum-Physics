# Checking the failed one-switch extension

[Reader](tangentbox.md) · [Protocol](tangentbox-protocol.md) · [Proof](tangentbox-proof.md)

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, seed 4916. Run [tangentbox.py](tangentbox.py) and [tangentbox_plot.py](tangentbox_plot.py) per [Replay](README.md#replay). Three tables and the plot reproduced byte for byte. For the integer and interval check only, run from OpticalStates

~~~sh
python3 -B -c 'from tangentbox import certify; certify()'
~~~

The [mesh table](tangentbox-data.csv) compares the reduced auxiliary sets before adding duplicate endpoints. The unmodified minimum is strictly negative. All enumerated probabilities after the edit are nonnegative within $10^{-10}$ in floating point. The optimization uses feasibility tolerances of $10^{-9}$. The first row's impossibility has a separate proof using [integer coefficients](tangentbox-dual.csv), checked at 24 decimal digits of interval precision. The other three solver results are exploratory.

The [held-out physical comparison](tangentbox-test.csv) uses 72 independent uniform triples and 12 extra triples in the corrected regions per mesh. Complex quantum propagation checks each event. Every tested configuration outside the selected boxes agrees within $10^{-9}$. The residual inside is expected since that rate has been deliberately held at zero. The first implementation let the gaps use identical endpoint labels to the inner arcs. That leaked the modification outside the intended region, by up to $5.75\times10^{-5}$ on the tested cases. The alias column preserves the magnitude of the failed variant. Using separate endpoint labels fixes this without changing the obstruction on a subset of the labels.

No sample size at physical settings tests the stated off-circle inequality. [49I](dialrate-check.md) remains a distinct comparison with an actual analyzer and a restricted response rule.

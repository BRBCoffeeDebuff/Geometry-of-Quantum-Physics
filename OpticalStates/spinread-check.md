# Quadrature, draws and the calibration price

[Reader](spinread.md) · [Proof](spinread-proof.md) · [Literature and protocol](spinread-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B spinread.py
OPENBLAS_NUM_THREADS=1 python3 -B spinread_plot.py
~~~

[Operator checks](spinread-data.csv) exponentiate the full skew generator before independently averaging left and right phase grids and applying Gauss–Legendre quadrature. The maximum operator norm error was below $1.9\times10^{-15}$ at 41 angles per side and 22 radial nodes for twice-spins 0–12, 23 and 34. This covers coherent inputs. Reversing the reference selects the opposite magnetic state. An unweighted splitter leaves spin two a nonzero response of $-1/6$ on magnetic weight one. [Refinement](spinread-grid.csv) shows that either too few phase settings or too few radial nodes can give order-one errors. No finite grid certifies arbitrary spins.

[Separate random draws](spinread-sample.csv) with seed 5218 use Jacobi amplitudes at 60,000 independent settings and binary trials per selected spin. The largest absolute deviation across four illustrative rows was 1.12 binomial standard errors or less. This simulation checks the sampler. Only the proof covers all spins.

An implementation would set the phases and transmission independently of the preparation, align the reference using a sampled phase log and retain every missing or dark result as a failure. Relative rotations must have zero lifted determinant phase. For a [prospective single test](spinread-power.csv) bound the aggregate probability bias by .003 using a separately justified distribution of applied rotations, a reference fringe and independently tested control efficiency. A sufficient budget would allow .001 total variation in the rotation law, .002 radians of absolute reference phase error at the actual rotation and .001 further probability error. Total variation contributes at most its value to a probability, and a phase error contributes at most half its magnitude. Tiny unaccounted common turns can matter for unbounded total order. Ordinary calibration on a few inputs cannot prove this stronger model.

Under $w=\mathrm{tr}(\rho\Pi)\le.9$ the rate is at most .803. Reject at **4,879 bright in 6,000** independent launches. Conditional size is .02423 or less, with .025 reserved for joint calibration failure. At pure target and rate at least .83033 the power exceeds .9997. A null constrains the calibrated relative-sector model alone. The comparison has no sensitivity to the common energy offset.

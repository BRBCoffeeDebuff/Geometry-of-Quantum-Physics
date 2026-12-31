# The finite-tap experiment

[Guide](oneabsent.md) · [Proof](oneabsent-proof.md) · [Sources](oneabsent-protocol.md) · [Numerics](oneabsent.py) · [Plot](oneabsent_plot.py)

Run from repository root in the [optical environment](README.md#replay). The independent number propagation uses [the two-port polynomial expansion](emptyrow.py).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/oneabsent.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/oneabsent_plot.py
~~~

* [Two calculations](oneabsent-data.csv) use a blank, two real superpositions, one complex superposition, an equal incoherent zero/one mixture and the [46B false table](emptyrow-proof.md). First evaluate the displaced product integral in polar coordinates by Gaussian radial quadrature and uniform angles. Then propagate the full number table through a balanced splitter, project the sum on a coherent state, and evaluate the difference number polynomial. No cutoff is needed because the chosen input tables have finite support. The fake table at setting .6 requires a negative joint probability of about $-.0264$ at tap power .5, while its slope at reference zero is zero. Testing only the origin misses the problem.
* [Independent mesh changes](oneabsent-grid.csv). Two radial nodes with 24 angles miss by up to .00344. Twelve radial nodes at four angles miss by .02778. The 12 by 24 and 32 by 64 evaluations have absolute errors below $10^{-9}$. The slope column uses $D_r/r$ and need not equal the limiting coefficient at finite power.
* [Input controls](oneabsent-output.csv). Independent equal mixtures of zero and one give $p_1=1/4,p_2=1/8$ in the difference arm. The pure plus superposition gives $p_1=0,p_2=1/8$. With a relative phase $\phi$ between the two pure inputs the first coefficient becomes $(1-\cos\phi)/4$, including $1/8$ at $\pi/3$. A shared random choice of plus or minus leaves the pure pair statistics even though each marginal is the mixture. This control violates independence.
* [Large separations](oneabsent-weak.csv) use the exact coherent sign mixture and [fractional radial powers](oneabsent-radial.csv) use the gamma integral $D_r(0)=(r/2)^{2\gamma}\Gamma(2\gamma+1)/\Gamma(\gamma+1)^2$. These illustrate limitations of a finite or local test.

## One prospective physical decision

Use independently prepared single-mode inputs with either $(|0\rangle+|1\rangle)/\sqrt2$ or an independent equal mixture of those occupations on each side. Require matched temporal modes, calibrated relative phase, separate source randomness and no shared herald selection. Send through the balanced splitter and tap the difference at power $r\in[.39,.41]$. Use common threshold efficiency $\eta\in[.94,.96]$ and independent dark chance $d\le.0005$ per counter. Measure on all initial pairs. Keep both clicks, neither, tap only and main only, and all preparation failures. The primary score is the fraction of tap-only pairs. Use a common trigger, separate gates beyond recovery and independent calibration runs.

Given $n$ in the difference beam, the probabilities of silence on main, tap and both are respectively
$$
 B=(1-d)[1-\eta(1-r)]^n,\quad C=(1-d)(1-\eta r)^n,\quad
 D=(1-d)^2(1-\eta)^n .
$$
The four records have weights $1-B-C+D,D,B-D,C-D$ in the order above. Average over the indicated populations. Ideal tap-only chances are .02 and .12 at $r=.4$. [Detection controls](oneabsent-loss.csv) show how loss creates a spurious linear contribution even in a pure preparation. A detector miss can leave main apparently quiet. The exact derivative theorem therefore needs an ideal response model, or a separate rigorous reconstruction of that limit.

Allow .004 additional absolute probability error for mode mismatch, imperfect number populations, phase offsets, unequal losses, recovery and residual backgrounds combined. The [reference bounds](oneabsent-test.csv) are obtained as follows. For the pure preparation only $p_2$ and dark events contribute, giving at most $.125(.06+.96\cdot .41)^2+.0005+.004=.03021912$. For the independent mixture retain the positive $r$ and $r^2$ terms for one and two excitations, giving at least $.9995[.25(.94\cdot.39)+.125(.94\cdot.39)^2]-.004>.10439$.

Use **1,800 independent pairs**. Reject the specified independent mixture for a tap-only fraction below .067. The one-sided Hoeffding bounds $\exp(-2ng^2)$ at distance $g$ from this cut give size below .00652 and miss below .00768. At 1,700 pairs the miss guarantee exceeds .01. Other settings illustrate systematics only. This is one discrimination between known models, not a test of exact purity against arbitrary sources. No physical run has been made.

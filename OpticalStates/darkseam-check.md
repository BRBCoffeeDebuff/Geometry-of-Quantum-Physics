# Finite settings, sensitivity and numerical checks

[Reader](darkseam.md) · [Proof](darkseam-proof.md) · [Literature and protocol](darkseam-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B darkseam.py
OPENBLAS_NUM_THREADS=1 python3 -B darkseam_plot.py
~~~

[Cut calculation](darkseam-cut.csv) uses independent matrix powers at the center and terminal boundary with end weights $(.2,1)$. A diagonal reweighting tests the asymmetry. [Minimax search](darkseam-data.csv) uses all six coefficients of two real quadratic forms. Bisection checks linear feasibility with nonnegative entries at each error level. It fixes only the average endpoint scale and relaxes the contrast cap to a constraint on the balanced total. The analytic optimum attains that relaxation. At unrestricted total the finite search gives .103553390596 versus .103553390593 analytically. A grid of 17 angles understates it at .101008. All refined errors meet the frozen tolerances, including contrasts 1.5, 3 and 10. A [dense angle scan](darkseam-angle.csv) evaluates the proposed optimum and the signed control. Computing a direct rotated wave agrees with the signed projector within $3\times10^{-16}$.

### Five settings with preparation errors

The [test table](darkseam-test.csv) gives the two endpoint preparations, $45^\circ$ and approximately $8.5156^\circ,81.4844^\circ$. In this experiment the **boundary-coordinate identification** is a hypothesis. Prepare real, in-phase wave components at angles known within .002 radians independently of the analyzer. A separate reference monitors phase and the amplitude ratio. Mere agreement of one basis count with a nominal probability cannot certify hidden coordinates. The following check assumes each conditional model response uses the same matrices, allowing random angle error within the interval.

Use $D$ scaled to one at the nominal balance before symmetrization. Its matrix entries sum to 2. For any nominal target $f$ and tolerance $e$, the derivative of $N-(f\pm e)D$ in angle has absolute value at most $2(1+e)$ since the derivatives of all coordinate products are at most one. Thus a fit within $e$ at perturbed preparations gives the nominal unnormalized inequalities with additive slack $c=.004(1+e)$. A mean over a narrow distribution also lies in the continuous response range at that setting. Average reflected inequalities. Write $t$ for the symmetrized endpoint total, so $D(u)=(1-u)t+u$. At the intermediate probe $u=1/(2+\sqrt2)$ and $f=(1-u)/2$, the two numerator bounds of the proof imply
$$
\frac{(f-2e)u-2c}{(1-u)(1/2+2e-f)}\le t\le
\frac{(e+2c)/(f-e)-u}{1-u}.
$$
At $e=.09$ the left side exceeds .182 while the right is below .116. Hence some mean must miss the nominal target by more than .09 even allowing this angle uncertainty. The argument does not assume a bounded derivative of a normalized ratio near a dim preparation.

### A prospective test

Use a single fixed balanced combiner. In the photon version, one independently prepared excitation per trigger and both outputs monitored give a one for a difference-port detection and zero otherwise. Keep all triggers. Record missed and double reports separately with a predetermined zero score. Independently bound the combined bias from phase drift, stray modes, splitter imbalance, missed counts, multiphoton contamination, dead time, dark events and other readout errors at .01 in each setting. The conventional ideal prediction moves by at most .002 from the nominal target under the stated angle error. In a wave implementation use bounded normalized power with a separately verified incident calibration.

Predeclare the maximum absolute deviation from the five nominal values with threshold .046. With 3,000 independent trials per angle the chance of any sampling error above .034 is at most $10\exp[-2(3000)(.034)^2]<.01$. This covers the five settings together. A smaller maximum rejects the positive insertion under the stated coordinate and calibration premises. A larger one challenges ordinary interference **as calibrated here**. It would call first for a check of the preparation and loss budgets. The unrestricted internal sum is not an instruction to discard real trials. No new hardware measurement was performed.

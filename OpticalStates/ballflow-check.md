# 43V · Tests of relaxation across preparations

[Picture](ballflow.md) · [Prediction](ballflow-proof.md) · [Protocol](ballflow-protocol.md)

Run from the root with the [pinned setup](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/ballflow.py
python3 -B OpticalStates/ballflow_plot.py
~~~

Deterministic, no sampling seed. The [plot](ballflow.png) uses the exact trajectory with a separate phase calculation. The [solver](ballflow.py) also evolves values of six complex amplitudes at each node, without inserting the trajectory into the derivative.

* [Time refinement](ballflow-time.csv) uses classical fourth order Runge–Kutta at 3 Gauss share nodes and 8 nodes on each angle. DOP853 at relative and absolute tolerances $10^{-12},10^{-13}$ checks it. From equal power at time two, 4 steps miss the cubic mass by 0.000183. At 256 steps the error is $1.56\,10^{-11}$ and the largest squared-length error is $8.06\,10^{-10}$ or less. The resolved checks at 192 steps include held-out 0.37 and 0.98, reversed and freely decaying cases. The threshold was $10^{-7}$. Both solvers share a spatial operator.
* [Space refinement](ballflow-sphere.csv) holds the time step fixed. With normalized measure, the degree $\ell$ projector on $S^3$ has addition kernel $(\ell+1)U_\ell(\operatorname{Re}g^\dagger g')$, where $U_\ell$ is a Chebyshev polynomial of the second kind. Use $5I-4P_1-2P_3$ for $\Lambda$, exact on the invariant family only requiring degrees one and three. A single share node gives 0.091 mass error at time 0.6. Four angular nodes even give a spurious negative normal energy. Three share nodes and eight angles per axis give error below $6\,10^{-12}$. This truncation cannot test arbitrary high frequencies.
* [Spectrum](ballflow-spectrum.csv) enumerates weights. [Linearized rates](ballflow-linear.csv) give zero for a rotation and 1/3 for a traceless stretch. [Phase refinement](ballflow-phase.csv) uses a two-angle Fourier transform at three mixers. [Time series](ballflow-data.csv) tests both meter statistics to combined tolerance $10^{-10}$. Quadrature nodes are settings, never experimental sample sizes.

## One prospective comparison

Program the equal mixture in orthogonal slots. Build its coupling by sampling other input settings and applying the calibrated normal derivative with active normalization. An independent degree-one and degree-three calibration of the unprojected response fixes the sign and time units. Measure total output too. Uncontrolled decay followed by normalization can mimic the mixture. Randomize the mixer and normalized input, coherently encode its phase rotations, and measure the frequency register as in [43R](oneport-check.md). Count all records outside the two single positive shifts, with a preset rule for missing or unresolved records included in the bias budget. Repeat on independently initialized devices or after verified resets. Record the response before and after adaptation. The primary statistic uses the final reading only.

At duration two the proposal gives 0.0089931 against 0.25 for a fixed program. Conventional coherent preparation with those same final coefficients agrees with each. With total absolute probability error at most 0.02410068 under each, including drift, failed resets, mixer, timing, unobserved tails and losses, reject the flow toward the unchanged alternative for **at least 6 exterior results in 54 independent trials**. [Binomial tails](ballflow-sampling.csv) give size 0.00872 or less and miss 0.00964 or less. These are conditional on calibration, independence and the Bernoulli readout. A continuous intensity must use its own error model. Other initial values and signs are controls. This comparison can reject an adaptation law for a particular engineered device. No experiment was run and it does not test a departure from quantum mechanics.

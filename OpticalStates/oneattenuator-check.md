# Testing an attenuated pulse with an on/off reader

[Reader](oneattenuator.md) · [Proof](oneattenuator-proof.md) · [Literature and protocol](oneattenuator-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B oneattenuator.py
OPENBLAS_NUM_THREADS=1 python3 -B oneattenuator_plot.py
~~~

[265 rows](oneattenuator-data.csv) · [Solver](oneattenuator.py) · [Figure](oneattenuator_plot.py)

## Numerical record

Seed 55703. Column orbit is 1 for a sign or 2 for a full phase. Energy is an upper bound on mean squared length in whitened coordinates. For curve, modes and allowance rows, value is the finite coefficient bound. Reference is an exploratory numerical estimate from maximizing the actual conditional excess divided by power on $10^{-6}\le u\le25$. Extra, se and trials store the maximizing **integer** index, changed level and finite coefficient, respectively. Only the proved coefficient bound enters the decision. For uniform phase the numerical continuous slope suggests a tighter ceiling of 10.03% at the nominal setting.

Series rows compare direct noncentral survival to the Poisson series through 250. The omitted mass is below $10^{-12}$ on the test grid including $u=50$. Maximal allowed difference is $10^{-7}$. The sign case also uses the direct two-tail normal formula. For an independent check simulate in two axes with fixed input power or sporadic pulses of probabilities 0.12 and 0.001 at the same average power. Use a fixed radial or axial event calibrated on the full blank. Pulse and blank rows give observed and predicted event probabilities, occurrence parameter, sampling standard error and sample count. The checks allow six standard errors plus five observations at 12,000 and 180,000 trials. Coherent rows use an independent Poisson input with mean two, binomial transmission and loss, and independent 1% dark probability.

The leak control gives the phase to the reader. Restore rows change the number of modes and incident power at fixed coherent output. With ten complex pairs and transmission one eighth the coarse bound is inconclusive. At transmission 0.025 and incident second moment 60 the circle bound is 12.29%. These rows assume the same dark rate and verified mode coverage. Adding unresolved modes in an experiment can change both background and losses.

## One primary future comparison

Use a single-mode source, fixed temporal gate and independently randomized full phase. Verify that randomization acts after source preparation, that leaked references cannot reach the reader, and that the unused port receives an independent blank. Use exactly the same mixer and gate on randomized all-blank launches. Control spectral and spatial leakage, attenuation uncertainty, modulation loss, multiphoton input, trigger loss, afterpulses and recovery. Count every gate once, including multiple arrivals as a single on event. A later threshold is allowed if it depends only on the retained recording and private noise.

At 50,000 independent gates per arm, use one-sided exact binomial bounds of error 0.002 each, add 0.0004 to the blank upper bound and subtract 0.003 from the pulse lower bound. Require the corrected blank bound at most 0.012. Allocate 0.006 joint error to the bias budgets, $t\le0.13$, $P\le11$ and other calibrations. Establish power with separate quadrature trials and a tail bound or certified dynamic range. Unverified coverage, inaccessible coordinates or a blank model inconsistent with calibration limit the interpretation. Rejection requires the corrected pulse lower bound to exceed 0.133058. The union bound is 1%. Other variants are exploratory.

At hypothetical counts 500 and 9,473, design rows give corrected blank 0.01175 and pulse 0.18144, above the ceiling on pulse by 0.04838. Standard coherent transmission followed by 80% efficiency predicts $1-0.99e^{-0.2}$. A classical Poisson detector given the signal intensity directly agrees. The comparison isolates the proposed positive reader of a noisy wave. There are no lab data here.

# Testing two optical echoes

[Explanation](twoecho.md) · [Test plan](twoecho-protocol.md) · [Proof](twoecho-proof.md)

## Measurement

Prepare path A, or an equal coherent superposition of A and B, with the same sharp total input energy. Capture into a reversible memory. Apply an independently calibrated relative half-cycle on the meter. Undo the capture, including unused modes, and project onto the original input and ready state. When the full ready projection can be inferred from the optical result by the conditions of the proof, a mode analyzer suffices. Every launch is included. A missing or ambiguous record is counted adversely in its setting. The dark test must be protected against missed returns.

Calibrate incident state fidelity, bandwidth, energy cap, phase versus the actual meter Hamiltonian, reversal and optical visibility by separate measurements. Include timing errors, background, missed pulses, source variation and any retained record in a combined .0004 absolute probability budget per setting. This is demanding. Failure of the energy cap requires a contaminating fraction bound or a different test. Independent checks of reversal are essential because one fixed sign error produces a perfect false positive. A relative gate can require control work. Evaluate stored energy just before the gate and verify the operation acts as a phase there. No ongoing readout of which body was occupied is compatible with the assumed inverse unless the records are also reversed.

## One simultaneous decision

The [predeclared region](twoecho-test.csv) allows at most two failures to return on A and two returns on the balanced input, each in 10,000 independent trials. Use exact one-sided .005 binomial upper bounds per setting. At the boundary the upper bound is the .995 quantile of a Beta(3,9998) variable, .000927042 rounded up. Adding bias gives $e,d\le.001327042$. With simultaneous confidence at least .99 under the model the law is within **.11026 in mean transport distance** of the predicted two endpoints for every input with one common orientation, and the chance of a middle-half deposit is at most **.20608**. These are worst-case upper limits. They are much less precise than the return rates themselves.

With true observed bad rates .00005 on both settings, independent binomial sampling gives .9714 probability of passing both. At .0004 this falls to .0567. Failure to pass need not disprove routing. Passing excludes a violation of the stated coarse bounds under the premises. It cannot resolve an endpoint sign, prove exact atoms, or certify irreversible detectors. No trials have been performed.

## Numerical checks

Run with [the replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/twoecho.py
python3 -B OpticalStates/twoecho_plot.py
~~~

The [calculation](twoecho.py) uses seed 4611. For each dimension 2, 3, 5 and 17 it exponentiates a skew-Hermitian mixing generator for capture. It then exponentiates the pulled-back local energy operator on the full space. [Independent sums](twoecho-grid.csv) use the spectral populations before reversal. The largest absolute return error was below $2.1\,10^{-15}$. Tests vary dimension, perturbation and both endpoint conventions separately from angular grids with 4, 10 and 20 population subdivisions and twice as many phases. Distances use the independently implemented SciPy transport routine. The grid extrema need not be true suprema. No sample exceeded either inequality at $10^{-9}$ tolerance.

[Counterexamples](twoecho-control.csv) include an unbounded account, a wrong inverse and loss of either preparation. [Figure data](twoecho-data.csv) check the two analytic lower examples against worst mean error from a matrix norm. The [figure](twoecho_plot.py) plots a common upper limit when both return errors are bounded by the horizontal coordinate. At the scale of the plot the square-root slopes coincide while the constants differ.

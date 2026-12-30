# Reading a switch instead of the returned light

[Explanation](phasewitness.md) · [Protocol](phasewitness-protocol.md) · [Proof](phasewitness-proof.md)

## Apparatus and comparator

Use a stable tagged optical path source with one prepared excitation at angular frequency $\omega$ and target energy $E=b\omega$. Select a basis path uniformly and independently sample a row. During the fixed physical hold $L_{\rm lab}$ the additional calibrated Hamiltonian on arm 1 is
$$
 -\frac{bq}{E L_{\rm lab}}\sum_k c_{rk} H_k ,\qquad q=\pi/2 ,
$$
with the same unperturbed motion on both arms. Use a fresh clock per trial. Remove the known phase $q c_{rj}$ with the phase reference, mix the two clock arms and read out a binary result. Include loss of the clock and ambiguous or missing readouts as failures. Do not postselect on recovered light. Optical loss during storage must be represented by accounted sectors including spill, or covered by independently bounded apparatus errors. The prediction is for a coherent probe of a memory. No photon counter coincidence prediction follows from this dark port.

Check independent source energy, ground offsets, mean by calorimetry on identically prepared samples, conservation during both arms, switch phase and leakage on known levels, and reference visibility with a blank. A known mean alone cannot certify conservation. Treat the caps in the registered tests as external worst-case guarantees. If they are estimated, allocate additional coverage for the calibration and use the resulting upper limits. An exact unit cap in the location example is an idealization. The switch is a physical addition whose control work and coherence must be verified. There are two fixed patterns with $d$ local coefficients and label-dependent reference phases, and $2d$ possible label and pattern pairs. Neither one black-box unitary nor a generic single receiver supplies this.

The conventional quantum answer is the norm square of the difference of the two arms divided by four. Classical coherent wave vectors give the identical normalized difference intensity. Interpreting that intensity as a trial probability needs a readout model. The geometric inequality constrains the same quantum hardware. It does not predict a departure from the usual dynamics.

## Three separately registered alternatives

Against ideal zero failure, allow at most .0002 absolute probability error in each model including preparation, unaccounted loss, dark events, drift, false marks and clock readout. The following use independent starts, one pooled uniform row and input draw per start. Reject ideal operation at or above the listed count and the specified alternative below it. Each of six one-sided errors is below $.01/3$, hence the family budget is .01 per direction. [Exact binomial tails](phasewitness-test.csv) use .0002 under ideality and the lower alternative probability less .0002. No measurements were made.

| Alternative | Predicted dark probability or floor | Starts | Reject ideal at |
|---|---:|---:|---:|
| [49-path device](shortmask-proof.md) matched at $q$ | .00411160 | 2,939 | 4 |
| $D\ge .20$ with mean at most 1.01 | .00277838 | 5,714 | 6 |
| Two axes with $M\ge .20$ and mean at most one | .00220056 | 8,133 | 7 |

The first prediction is $(1-\Re g)/2$ from the common hidden overlap. The other two are lower bounds. Each exclusion is limited to the stated alternative, the mean and conservation assumptions and the declared errors. An ideal-device rejection can also indicate an incorrect control model.

A perfect arm mark destroys interference and gives .5. Under random marking with probability $m$ and fixed phase drift $\xi$, a correct device gives $[1-(1-m)\cos\xi]/2$. Thus .0004 marking consumes the whole bias even without drift. Worse, a coherent phase error can partly cancel a real fault. The probability calibration must cover alternatives too. [Control table](phasewitness-control.csv).

## Reproduction

[Solver](phasewitness.py) · [Plot](phasewitness_plot.py) · [Environment](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 4626.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/phasewitness.py
python3 -B OpticalStates/phasewitness_plot.py
~~~

* [324 ordered examples](phasewitness-moving.csv) propagate the joint clock and system with full matrix exponentials. An independent spectral product computes the overlap. Maximum probability discrepancy below $4.1\,10^{-14}$. The length and probability inequalities hold within $10^{-9}$. Reversing segments changes a probability by up to .363 at fixed integrated fractions. Tests cover zero, perfect, high, moving, partial and held-out seven-level examples. The segments define the models exactly. No time-step approximation or inference from a grid to physical trials.
* [Fixed substitution](phasewitness-fault.csv) compares the clock with the external return and an arm mark. [Symmetric neighbor model](phasewitness-data.csv) compares the actual misses with the guaranteed lower bound at fixed 20% misplaced. The exact asymptotic order follows from the proof. These deterministic calculations do not estimate experimental noise.

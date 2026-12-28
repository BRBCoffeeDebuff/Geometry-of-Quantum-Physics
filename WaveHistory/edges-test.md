# 27X · How to test the fixed-label comparison

[Overview](edges.md) · [Proof](edges-proof.md) · [Comparison fixed in advance](edges-protocol.md) · [Program](edges.py) · [Plot source](edges_plot.py)

## Controlled example

Use three four-level registers and an optional independent reference, two qubits per register. A time-bin interface would also have to preserve the phase of its conversion into these orthogonal levels. A circuit can emulate the four labels without that interface. All predictions concern this encoding. No physical distance per edge is assumed.

Prepare the logical $s$ in one register, an ancilla $\sum_f\sqrt{r_f}|f\rangle$ in the next and a blank third register. Reversibly compute $j=f\oplus M^2s$, then the three symbols in the [proof](edges-proof.md). The linear injection from $(s,f)$ to $(a,b,c)$ extends to an invertible binary operation by choosing two extra independent columns for initially blank bits. For the nominal test all encoding phases are zero. The diagnostic uses the known phase $0.37(s+j+1)(s+2j+3)$ radians, interpreting symbols as ordinary integers here. Discard exactly C. On A and B compute $(s,z)=(a\oplus b,a\oplus M(a\oplus b))$ coherently, undo any known row phase before discarding $z$, and measure the relative sign on labels 0 and 1. Never measure the individual surviving symbols before a phase test. That would erase the interference.

The primary preparation is the plus superposition of timing labels 0 and 1. Compare uniform weights with $(3/4,1/12,1/12,1/12)$. In the second encoding the missing output favors one symbol on each input. For any two different labels the square-root overlap is $2\sqrt{(3/4)(1/12)}+2/12=2/3$. This gives ideal plus probability $5/6$. Whole-state entanglement fidelity is $3/4$. Both encodings have perfect *ideal* classical label readout. A classical mixture predicts a half in the plus basis. Quantum mechanics predicts the population and phase data directly by a partial trace. The graph and its cuts are identical in the primary comparison. The balanced pair spectra differ here. The stricter identical-spectra comparison in the [figure](edges.png) is a separate diagnostic.

## Measurement and proposed rejection rule

Use one reported value per commanded run. Score plus as 1, minus as −1 and any failed run as 0. Failure includes invalid register codes for the selected pair and initialization or measurement faults detected independently. Include every launch. These are register outcomes. There is no photon counter conversion. For the design calculation suppose 90% are registered, independent of state, and either sign is interchanged with probability 0.02 among those registered.

| Encoder | Plus | Minus | Failed | Mean score |
|---|---:|---:|---:|---:|
| Uniform | 0.882 | 0.018 | 0.100 | 0.864 |
| Tilted | 0.738 | 0.162 | 0.100 | 0.576 |

[Predicted table](edges-readout.csv). The main systematic risk is differential dephasing in the preparation or decoder. On independent runs, bypass the erasure and invert the whole circuit to verify interference, prepare known signs to estimate confusion and missing rates, test the label permutation, measure the marginal on C given each input and verify the ancilla phases and weights. Randomize run order, reset between runs and test for drift and correlations, including all lost runs. A failure of these calibrations invalidates the stated power calculation.

Give each mean an independently established absolute uncertainty at most 0.01 from all systematic biases. For $n$ independent runs per arm, the difference of two means of scores in $[-1,1]$ has a one-sided Hoeffding tail at most $\exp(-nu^2/4)$ at excess $u$. Under equality with the allowed biases, reject if the uniform minus tilted difference is above $0.02+2\sqrt{\log(100)/n}$. For at least 95% power at nominal difference 0.288 allowing the same biases against the prediction, use

$$
 n=\left\lceil\frac{4(\sqrt{\log 100}+\sqrt{\log 20})^2}{(0.288-0.04)^2}\right\rceil=978
$$

per arm, giving threshold 0.15724. This is one primary one-sided 1% comparison conditional on the specified calibration bounds. The other variants are checks, with no additional discovery claims. A near-zero contrast with small uncertainty would challenge the specified weighted circuit and readout. A positive result is fully expected under standard quantum mechanics. It would exclude an inference from graph and single-edge checks alone to equal interference. It would give no direct evidence for gravitational duality.

## Numerical checks

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B WaveHistory/edges.py
python3 -B WaveHistory/edges_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No seeds, fitted coefficients, sampled events or time integration. Absolute numerical tolerance $10^{-10}$. The nonzero spectra in the CSV are rounded to 12 significant digits. Zero multiplicities follow from subsystem dimension and recorded rank.

* [Rank](edges-rank.csv). The array pair checks use integers. The floating point ranks 9 and 13 reproduce the exact dimension argument. Integer contrasts of the unused column lie in the second nullspace.
* [Reduced spectra](edges-spectra.csv). Direct contraction of full pure tensors on every proper nonempty subset gives 280 spectra across both preparations and all variants. The two diagnostic devices agree on every corresponding spectrum of the entangled reference experiment. Balanced pure logical inputs are also checked. A specific two-label probe need not have the same single-edge law across encoders.
* [Logical recovery](edges-recovery.csv). Applying the decoder as a matrix on each surviving pair, after the partial trace, gives the recovered reference state. For 42 settings its largest Frobenius difference from the entrywise overlap formula is below $2.0\times10^{-16}$. Basis-state and conditional single-edge errors are below $4.5\times10^{-16}$. Omitting the known phase correction at uniform four-level weights with C lost drops fidelity from 1 to about 0.1165. This is a decoding failure, distinct from irreversible loss to an inaccessible output.
* [Fringes](edges-fringes.csv). Every pair and each erasure, with and without known row phases at three relative phases, gave 702 probabilities, maximum discrepancy below $5.6\times10^{-16}$. Cases cover the two dimensions, zero weights as a limiting check, asymmetric weights, the primary comparison and the two equal-spectrum diagnostic devices. These are finite algebra checks. They cannot verify the instrument model.

**Simplicity.** Three independent weights describe the four-level family once the array is specified. There are up to 16 known row phases, of which one global phase is irrelevant, all fixed to zero in the primary test. The ordinary calculation uses an isometry, the partial trace and a calibrated two-outcome projector. The square-root picture predicts the contrast from two measured probability rows without constructing a 64-dimensional output vector. This shortcut is useful for these arrays and their known decoder. Its proof uses the usual quantum framework. It cannot assign the phase response of an unknown apparatus solely from its intensity table.

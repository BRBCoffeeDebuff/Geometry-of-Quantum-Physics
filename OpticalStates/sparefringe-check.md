# Interfere the spare, with and without the original records

[Reader](sparefringe.md) · [Proof](sparefringe-proof.md) · [Literature and protocol](sparefringe-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sparefringe.py
OPENBLAS_NUM_THREADS=1 python3 -B sparefringe_plot.py
~~~

[86 cases](sparefringe-data.csv) · [Simulation](sparefringe.py) · [Figure](sparefringe_plot.py)

For all 24 assignments of four qubits, rotate the first three in their chosen settings. For the spare and each of three input pairs compute the four bright probabilities at $0,\pi/2,\pi,3\pi/2$ jointly with all eight original patterns. Opposite differences give the real part and, with reversed subtraction, the imaginary part. Sum the complex fringes and compare to an independent reduced-state trace. This checks that retaining every outcome removes any apparent dependence of the spare on distant settings. The calculation uses no count bound to generate the pattern probabilities.

* 20 memory examples use three different inputs, for instance $(0.6,0.3,0.1)$, and classical sectors. Each sector uses two independently specified phase choices in an equal mixture. Check both probability weights and target complex numbers. A change to $(0.70,0.25,0.05)$ with the controls relabeled preserves the calculation.
* 16 entangled examples use a complex shared state, unequal axes and local phases. NumPy seed 55007 for the memory and entanglement series.
* 49 rotations have angles $\pi x/2$ at fractions $(1-v,0.6v,0.4v)$ including the repeated zero endpoint. The tag control sends a separate label of the first input on active trials and leaves all calibration responses identical. It deliberately gives three units of total contrast with perfect counts and must violate both bounds.

Finite equalities, normalization and inequalities use $10^{-9}$ absolute tolerance. Table indices are zero-based. A slot column is the unique report probability for that input. Its matching complex columns refer to the other two inputs. The cross column is $H$ after averaging assignments at fixed flag pattern. There are no empirical trials in the table.

## Smallest signed comparison

Prespecify a triple and phase origins from separate alignment runs. Use the zero-phase signed sum $W=\sum\operatorname{Re} C_{jk}$, which is at most the contrast sum. On 12,000 independent count trials with zero failures the one-sided 99.5% upper error limit is $1-.005^{1/12000}=0.00044143$. The resulting limit on $W$ is 1.09001 rounded up. On another 12,000 independent trials select a uniform pair and a uniform spare, interfere the two actual controls and score $+3$ on bright, $-3$ on dark. Its mean is $W$. The one-sided 99.5% Hoeffding allowance is 0.08915. With the stated zero failures, a mean above 1.17916 plus systematic allowances rejects the joint model at family error at most 1%. For example 80% bright gives 1.8. The hidden tag would give 3. The full three complex fringes need extra settings and a separate budget if used for further rejections.

Record all launches. For an undefined reference outcome assign the least favorable value in the lower bound. Count unresolved active events as errors. Randomize the type of run, test for branch leakage and independently bound transfer errors between the two uses of each meter, gain imbalance, clock drift and phase bias. If coherent access to the same input response is impossible, this protocol cannot be used. A violation tests interchangeability and calibration under the specified local dynamics. Ordinary quantum theory produced both the bound and the broken control with its extra label.

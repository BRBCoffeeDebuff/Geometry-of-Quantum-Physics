# Octahedral quadrature, draws and a prospective decision

[Reader](fourcorners.md) · [Proof](fourcorners-proof.md) · [Literature and protocol](fourcorners-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fourcorners.py
OPENBLAS_NUM_THREADS=1 python3 -B fourcorners_plot.py
~~~

[373 rows](fourcorners-data.csv) · [Simulation](fourcorners.py) · [Plot](fourcorners_plot.py) · [Protocol](fourcorners-protocol.md)

Integrate the best of four response scores directly on the sphere using 48 signed sectors and a tensor product rule. At three nodes per axis the largest rate discrepancy is about $8\times10^{-6}$. At 16 and 28 it is below $10^{-7}$ as required. A separate spinor isometry gives the ideal probabilities. Project disk samples onto the illuminated sphere, rank corners and sample the best pair, compare with independent random binary edge tests and with nearest-vertex reporting. Seed 55711, 150,000 samples per input. The first two agree with the corresponding visibilities within six standard errors plus five counts at edge inputs, vertices, antipodes and two axes. The nearest control fails at an antipode.

**Instrument.** Randomize a single excitation over twelve pure two-mode inputs using calibrated phase and amplitude controls. Use two additional empty inputs and the four-output isometry. Interleave calibration of the source, its mode isolation, all transfer matrix columns, extinction, time windows, dead time, path losses, multiphoton contamination and dark gates. Keep the input label inaccessible to the detector. One valid lamp is scored by its label, and every missing, multiple or invalid response scores −2. Do not infer statistics of single photons from analog intensities alone.

For one million independent launches require a calibrated upper allowance of .002 in mean score at joint failure probability .001. For scores in $[-2,1]$, total variation at most $.002/3$ between the actual and admissible joint laws suffices. This is a demanding premise, especially for unobserved side information. Otherwise no such exclusion is available. With one-sided Hoeffding probability .004 the rejection line is

$$
S>0.3918265520\ldots+.002+3\sqrt{\log(1/.004)/(2\cdot10^6)}
\simeq0.39881119.
$$

Use the exact formula from the proof for the first term. The .005 combined error applies to this single proposed test. A null constrains only the stated sensitivity. In the ideal quantum model with independent valid fraction $r$, the expected score $r/\sqrt6-2(1-r)$ clears the line for $r>0.99608$ approximately. At 99% it is .38417. At 99.9% it is .40584 with standard error .00072. Out of 10,000 simulated repetitions per design, none cleared it at 99% and all did at 99.9% and perfect reporting. The unseen tail in each case has a one-sided 95% upper bound $1-.05^{1/10000}$. No data have been collected. The trine remains a more tolerant way to test the cosine record.

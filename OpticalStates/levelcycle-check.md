# Stationary probability check and repeated coherent tests

[Reader](levelcycle.md) · [Proof](levelcycle-proof.md) · [Literature and protocol](levelcycle-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B levelcycle.py
OPENBLAS_NUM_THREADS=1 python3 -B levelcycle_plot.py
~~~

[Phase response](levelcycle-data.csv) · [Energy flows](levelcycle-flows.csv) · [38 nonzero amplitudes](levelcycle-entries.csv) · [Necessary rank tests](levelcycle-scan.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic. The table uses mode 0 for vacuum and numbers the photon modes from 1.

A linear system recovers the stationary weights from a transition matrix made from squared amplitudes. Independently, contract full coherent arrays through four successive uses retaining both the earlier output qubits and their test partners. All normalized isometry, energy, reference, and return checks pass to $10^{-9}$. The sign control preserves absolute entries and fails the marginal check by 0.05556. On an intact wave, phasing all photon modes by $\phi$ gives joint target probability $|1+2e^{i\phi}|^2/9$ including a failure flag outside the inverse range. The 17-point scan agrees to $10^{-9}$. A full uniform phase average gives $5/9$.

In a separate linear relaxation scan, use contiguous levels $0,\ldots,K$ with one label at each end, interior ranks one or two and uniform weights within a level. Require positive mass on every level. For $K=2,\ldots,8$ try every rank pattern. For $9,\ldots,12$ use double interiors only. Maximize minimum level mass with the sum of vacuum fluxes normalized to one, considering a result positive above $10^{-8}$. None through $K=5$ passed. At $K=6$ five did. The best rank sum in this relaxation is nine. These are necessary scalar constraints only. A code with nine labels has not been demonstrated.

### Readout

Use the [54O design comparison](thirds-check.md) with six shared ticks and three optical modes. Retain the independent controls for phase, number, leakage and herald accounting. Instead of a random sign, preregister the contrast from zero phase to a common half-turn. Predict joint target probability one versus $1/9$. Same source, preparation and readout with direct one-photon coding give zero contrast. Require a verified phase shifter that acts equally on all three occupied modes. Test both the Bell pair and the returned reserve after the one-way process. Include the receipt and count all unused-output flags, missed events and losses as failures.

At 1,024 independent launches per arm and at most 0.02 bias per rate supported by calibration, reject the stated implementation if the contrast differs from $8/9$ by more than $2(0.02+\sqrt{\log(400)/(2\cdot1024)})<0.149$. Conditional false rejection is at most 1%. This is an alternative single comparison. The numerical phase grid and design variants supply no additional trials. It probes coherence in a constructed device and cannot separate this model from ordinary quantum theory.

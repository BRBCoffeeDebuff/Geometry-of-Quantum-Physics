# Checking both ends without selecting successful trials

[Reader](commonstore.md) · [Proof](commonstore-proof.md) · [Literature and protocol](commonstore-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B commonstore.py
OPENBLAS_NUM_THREADS=1 python3 -B commonstore_plot.py
~~~

[Transfer figures](commonstore-data.csv) · [Energy blocks](commonstore-levels.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic linear algebra.

For $d=2,3,4$ and $L=1,2,3,5,8,13,32$ construct either a numerical orthonormal basis for the common kernel or the stated transfer table. Check both full test-pair marginals including off-diagonal entries. Rebuild the source isometry from one marginal, propagate a test pair, and invert the other side. All occupied columns conserve energy. Bell overlap is one and energy balance, marginals and level bounds pass at $10^{-9}$. The code reports the highest mode label, including any unused indices. Independent energy dephasing of one share keeps every number probability unchanged and lowers overlap for the fixed decoder. A component outside its prescribed range is counted as failure. At $d=2,L=1$ the overlap falls to 0.7. At $d=2,L=8$ it falls to 0.5625.

**Failed mode choices.** In the longer ladder construction a special top output and a regular one initially used the same mode for the same receiver label. Renumbering the special set by one still left an overlap at its edge. The $RA$ off-diagonal check caught both. The script retains two explicit collision tests at $d=L=2$. The corrected ranges at the top are $1,\ldots,d-1$ and $d,\ldots,2d-1$. Checking energy probabilities alone would miss the error.

### Prospective comparison

For the one-step qubit example prepare a source and receiver sharing the specified three Schmidt weights $(0.2,0.4,0.4)$. Independently verify energy blocks, degeneracies and coherences by joint tomography on calibration trials. Send half of a trusted entangled pair and alternate between coherent preparation and randomized relative phase across the two local energies. The same local decoder and Bell projection must be used. Independently confirm vacuum 0.4 and one photon 0.6 in place of decoding, with four modes collected. Only the Bell difference is a primary test. Count every herald, including failed preparation after the herald, missed gates and failed projections. Account for path loss, source imperfections, analyzer efficiency, uncontrolled extra modes and residual phase correlations.

For 4,096 independent trials per arm and absolute bias below 0.02 per arm verified independently, reject the specified model if the observed difference differs from 0.30 by more than $2(0.02+\sqrt{\log(400)/(2\cdot4096)})<0.095$. Conditional family error is at most 1% by Hoeffding and a union bound. A conventional single-photon transmission independent of those phase controls has zero change. The same entangled quantum preparation gives the same predictions as this calculation. A null can reflect failed coherence or apparatus mismatch. No fundamental departure is tested.

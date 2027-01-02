# A second message and an independently checked energy balance

[Reader](smallerstep.md) · [Proof](smallerstep-proof.md) · [Literature and protocol](smallerstep-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B smallerstep.py
OPENBLAS_NUM_THREADS=1 python3 -B smallerstep_plot.py
~~~

[Results](smallerstep-data.csv) · [Transitions](smallerstep-levels.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic. The script imports only the one-step state construction from [54L](commonstore.py), then constructs and checks the two local maps separately.

For dimensions 2, 3, 4, test the proposed smallest construction and two wider cycles in each dimension. Both the column and row isometry checks pass, and a separate conservation check passes on every nonzero amplitude. Contract the maps with the initial shared amplitudes for every logical basis column. Verify every output coefficient and the second use starting from those results, retaining all relative phases across residues. Combined Bell and shared-state overlaps equal one within $10^{-9}$. The independently counted vacuum rates agree with the receipt by mean energy balance. For the qubit at $s=4$ there are 14 Schmidt labels, 16 one-photon modes and a total shared energy $7\Delta/4$. At $s=5,8$ the respective receipts are $0.8\Delta,0.875\Delta$.

Reducing $s$ by one below each construction threshold makes a required probability negative. It rejects the particular assignment of amplitudes. For qubits a half-step receipt is independently impossible by the strict mean bound. The two-thirds case is not decided by these checks. A first sign check used the negative of the target amplitude after a photon sign reversal. The vacuum is unchanged and the one-photon term is reversed, giving $2P_0-1$. The squared overlap is insensitive to this sign. The script checks the signed amplitude too.

### Possible comparison

For $d=2,s=4$ lock a field of frequency $\omega$ to local quarter-frequency spacings with a calibrated energy reference. Require a prepared joint state with the above amplitudes, not just the populations. Use separate runs for complete mode collection and calorimetry in place of reception. Predict 25% vacuum, 75% one photon. In the intact protocol verify the $3\Delta/4$ deposit and test the recovered Bell pair together with the full returned state. A detector reading only whether a field pulse arrived cannot do this. Check stray subharmonic channels, frequency conversion, auxiliary excitation, mode leakage, loss and phase drift independently. The one-way restriction ends before the joint verification, which may destroy the resource.

Predeclare as primary the change in success of the joint target and receipt check after a random sign on the one-photon amplitude. Any component outside the decoder's prescribed support is flagged as failure, using an auxiliary initially pure flag. Keep every timed launch. The predicted overlap falls from 1 to $(1+(2P_0-1)^2)/2=0.625$. A direct encoding in a fixed one-photon sector shows no change. At 2,048 independent launches per setting with absolute bias below 0.02 per arm, reject the specified pair if the observed change differs from 0.375 by more than $2(0.02+\sqrt{\log(400)/(2\cdot2048)})<0.117$. Conditional false rejection at most 1% by a union bound. Calibration is demanding. A null constrains this engineered model. Quantum mechanics supplies the construction itself. No physical device was tested.

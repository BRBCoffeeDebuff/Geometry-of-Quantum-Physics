# Six preparations, two settings and no discarded trials

[Reader](sixclock.md) · [Proof](sixclock-proof.md) · [Literature and protocol](sixclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sixclock.py
OPENBLAS_NUM_THREADS=1 python3 -B sixclock_plot.py
~~~

[All twelve cases](sixclock-data.csv) · [Independent matrix certificate](sixclock-dual.csv) · [Loss and sample size](sixclock-loss.csv)

The script imports the threshold detector functions from [triplet.py](triplet.py). It constructs two different three-row Fourier mixers and one fixed six-row receiver directly. Average over all twelve equally likely input and setting combinations. The separate and common errors are respectively 0.09175171 and 0.14644661. At input zero and setting A the separate device errs 13.34% of the time. For the opposite input it errs 5.01%. A common detector can do better on one subset of inputs and still lose on the full ensemble. Uniform symbols give 50% and an externally provided phase label gives zero. The smallest eigenvalues of all nine dual differences are nonnegative within $10^{-12}$. No random draws are used.

### Proposed apparatus

Use the [three-mode source and response assumptions](triplet-check.md), with a uniformly chosen multiple of 60 degrees and independent setting. Physically the second setting can flip the phase of the middle component before the three-port Fourier mixer. Give the detector the setting while the field is still available. The common-record alternative must generate both settings from one setting-independent measurement of the incoming state. Report the symbol before revealing the diameter. Keep all triggers. If none or more than one detector fires in a gate, select a fresh uniform symbol before disclosure. Keep raw masks for independent audit only.

For the planning alternative the specified source mixture is 0.004 vacuum, 0.994 single photon and 0.002 double. Both photons of a double occupy the same wave mode. With 0.005 common phase randomization, independent dark probability $10^{-5}$ per detector and total efficiency 0.95, predicted fractions of gates with zero, one, two and three firing detectors are 0.05370339, 0.94556792, 0.00072868 and about $7.2\times10^{-9}$. Subset inversion and explicit mask enumeration agree to $10^{-10}$. The six-phase average also implements the uniform scramble for this model because the mask probabilities contain no harmonic above four. The resulting error is 0.11576874.

### One statistical comparison

Use at least 98% setting-independent weight of the trusted three-order model under the null. Treat the rest as unrestricted, including any higher-order multiphoton contributions. Require at most 0.003 total further reduction in risk from remaining imperfections. Then $0.98(2-\sqrt2)/4-0.003>0.14$. Calibrate the joint guarantees separately with failure probability at most 0.025. The contamination allowance must hold as a mixture of the complete experiment with the correct input and setting priors. A fraction computed after selecting registered clicks does not suffice.

Use a single predeclared total over 3000 independent identically distributed launches. Reject for **382 or fewer mistakes**. Exact integer computation gives lower-tail probability 0.02317 at the 0.14 bound, so even adding the calibration allowance keeps the total below 0.05. The specified 95% efficiency model gives power 97.66%. At 85% the power is below 0.001%, at 98% above 99.99%. The extra efficiencies are sensitivities. This is a stand-alone proposal. Multiple confirmatory tests would require a joint error plan.

The central risks are leakage of the true phase or diameter, preparation changes with the switch, and uncontrolled degrees of freedom carrying the answer. Independently check the spectral support, phase orders, amplitudes, switching order, absence of source feedback, efficiency, dark rate, timing jitter, gate width and recovery time. Block unused ports and vary the delays in controls. These are requirements to justify the model, with no claim that current hardware meets them. This local test concerns measurement compatibility. It neither tests Bell locality nor identifies a mechanism for a fixed action deposit.

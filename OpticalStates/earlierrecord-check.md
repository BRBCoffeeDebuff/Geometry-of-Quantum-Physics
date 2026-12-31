# Early gate, late switch and a variance test

[Reader](earlierrecord.md) · [Proof](earlierrecord-proof.md) · [Literature and protocol](earlierrecord-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B earlierrecord.py
OPENBLAS_NUM_THREADS=1 python3 -B earlierrecord_plot.py
~~~

[357 controls](earlierrecord-data.csv) · [Joint frequencies](earlierrecord-joint.csv) · [Program](earlierrecord.py) · [Figure script](earlierrecord_plot.py)

Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. Seed 5813 sets independent phase challenges. Apply amplitude gains to complex fields and normalize directly. Compare the branch variance to the closed expression. Separately apply the early measurement, late rotation and late probe in time order in the one-excitation sector. Compare every entry with classical enumeration and conditioning on the late label. Seven early fractions including both endpoints and 51 routing settings give maximum discrepancy $5.56\times10^{-16}$ rounded up against $10^{-10}$. These grid points have no experimental sampling error bars.

For the imperfect early reader use probabilities (absent, prompt, delayed) of $(0.96,0.03,0.01)$ on empty and $(0.12,0.22,0.66)$ on full. At half input and full routing the three joint entries with a stretch are $(0.396,0.034,0.070)$ and with a shrink $(0.144,0.091,0.265)$. Their sums across labels are $(0.54,0.125,0.335)$, also obtained on bypass. A prompt-only comparison after sorting by label would measure another quantity. The diagonal probe is an ideal nondemolition comparator. No photon coincidence experiment is proposed.

**Primary instrument check.** A repeatable classical source sends half of a calibrated total to an early linear recorder. Commit all samples, pre-switch timestamps and missing flags to isolated storage. Draw an independent random switch setting only after that commitment. Read $Z$ in units of that fixed total. Use $(Z-0.5)^2$ on valid calibrated $[0,1]$ records. Keep out-of-range or invalid cases as intervals spanning $[0,0.25]$ in the score. Compare full routing minus bypass on 1,000 independent trials per arm. Ensure the randomization is unpredictable until the early record closes, and independently check pulse separation, drift, reference stability, switch leakage, gain probabilities, clipping and timestamp offsets. Require at most 0.012 absolute contrast error including these calibrations with total failure risk 0.005.

A two-sided simultaneous Hoeffding allowance is $0.5\sqrt{\log(800)/2000}<0.029$ at sampling risk 0.005. A contrast under 0.045 even at the largest completion rejects literal rescaling. Above 0.045 even at the smallest completion challenges the isolation and stability model first. This simple causal check does not require a new fundamental experiment. A numerical controller that edits an earlier buffer has broken the sealing premise.

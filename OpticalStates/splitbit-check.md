# Independent optical network calculation

[Reader](splitbit.md) · [Proof](splitbit-proof.md) · [Literature and protocol](splitbit-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B splitbit.py
OPENBLAS_NUM_THREADS=1 python3 -B splitbit_plot.py
~~~

[Simulation](splitbit.py) · [Plot](splitbit_plot.py) · [282 rows](splitbit-data.csv)

For each total occupation exponentiate the real rotation generator of the two-mode mixer, including the output sign convention. Propagate arbitrary hidden vectors, find probabilities at every pair of output occupations and apply the detector law to those probabilities. The analytic first-harmonic weights enter only in the comparison. Check power normalization, orthogonality, the number-sign formula, the two click rates and the fidelity bound to $10^{-8}$. Seed 55607. Occupations up to 57 in selected sectors, with no omitted higher tails in those input examples. The general argument is analytic.

The table includes 18 occupation pairs at seven efficiencies, 24 random channels at three efficiencies, 21 mixtures, fake unit scores, dark events, a coherent comparator and three product-reference averages. The final replacement row is a control stipulated by bypass access. In the comparison column the click score is predicted analytically, including any specified background. The number sign is computed before detector loss. This is not a statistical survey of devices.

## Standard comparisons and one decision rule

For the ideal quantum channel with a split photon the probabilities in order neither, bright only, dark only, both are $(1-\eta,\eta,0,0)$. A coherent state of mean one in place of the photon with the same ideal optics gives $(e^{-\eta},1-e^{-\eta},0,0)$ under standard quantum or classical Poisson photodetection. This comparison changes the source. The classical wave alone gives the bright and dark intensities. Background clicks can be included by independently flipping each quiet detector on with the calibrated probability. The unusual high-output cases cost pump energy.

For a prospective single comparison take equal efficiencies independently bounded within $[0.799,0.801]$, fixed target mode and timing, one independent trigger per channel use. Randomly exchange detector labels with the corresponding optical adjustment to test imbalance. Check input contamination, phase lock, reference loss, mode overlap, extra modes at the detectors, recovery and backgrounds with independent calibration runs. Count missing releases, coincidences and accidental clicks on the same gate without conditioning. Require a justified absolute bias allowance on the difference of at most 0.002 after correction.

For one million independent uses the one-sided Hoeffding allowance for a variable in $[-1,1]$ at error probability 0.005 is below 0.003256. Reserve 0.005 for the joint calibration limits. For an observed score of 0.80, use $g_L=(0.80-0.002-0.003256)/0.801$ and $r_U=\sqrt2(1-0.799/2)$. These give a fidelity floor above 0.94. Reject the hypothesis of at most 90% fidelity if the lower bound exceeds 0.90. An incompatible score beyond the physical ceiling should trigger model checks, never a fidelity above one. All other examples are exploratory.

The finite bypass replaces an ideal oscillator measurement with an entangled probe and two ordinary threshold meters. They still obey quantum optics by assumption. The result concerns the channel at release.

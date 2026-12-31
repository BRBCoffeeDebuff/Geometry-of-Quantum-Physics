# A finite experiment with randomized reversals

[Reader](dialrate.md) · [Proof](dialrate-proof.md) · [Frozen comparison](dialrate-protocol.md)

## Simulation checks

Run [dialrate.py](dialrate.py) and [dialrate_plot.py](dialrate_plot.py) per [Replay](README.md#replay), Python 3.12.14, seed 4909. Five tables and the figure reproduced byte for byte. The [analytic boundary](dialrate-data.csv) is attained at 151 speed limits, including one and two. The [controls](dialrate-controls.csv) include a constant response removed by the reversals, a non-odd curve, a cosine and a threshold outside the unit disk.

The [random checks](dialrate-random.csv) test up to 100,000 independent triples of unstructured response tables. The code also constructs the corrected sign distributions by summing over all eight reversals to check the product calculation. [Complex propagation](dialrate-reverse.csv) checks both common dials plus ten other direction triples and every reversal pattern against unreversed analytic moments, with maximum absolute tolerance $10^{-9}$. The random checks cannot establish the universal bound. No samples of physical launches were collected.

## Instrument and decision

Use the [49E channel and common score table](twodials-check.md). The primary comparison uses the previously specified fixed source at phase zero, a unit cap on the four distances, the two nominal common angles with probabilities $8/11$ and $3/11$ and three independently generated fair flips per launch. This gives **16 physical configurations**. Implement only the final phase at each balanced mixer, keeping the flip bit from the devices. Reverse labels offline, save the raw data too and count every launch. Verify both paths and their phases independently. Check that the four physical positions are reproducible without a distinguishable extra pulse or reference setting. Keep local timing and registration records, including invalid counts. Check local distributions at a fixed angle across remote reversals without selecting events by remote outcomes.

At a specified common cap $L\ge1$, score a missed or invalid launch at $b_L=13/22+s(L)/(22/9)$. This makes the null valid even if the chance of a complete launch varies with the hidden variable, provided it is independent of settings, reversals and signs given that variable. In the reference model, independent registration at .90 per site gives mean $b_L+.9^3(5/48-s(L))/(22/9)$. Multiple occupancy, background, recovery time, invalid-record selection, flip bias, phase drift and any dependence of validity on signs or settings must together fit a separately verified .005 mean allowance per forecast. If those calibrations fail the decision is inconclusive.

For [the primary test](dialrate-test.csv), compare .59090909 with .62197443. Above .60644176136 reject the unit cap with the stated factorization and controls. At or below it reject that calibrated optical forecast. The score is in $[-1,1]$. With 95,520 independent launches the one-sided Hoeffding risk on either specified side is at most .005 after the bias allowances. Models outside both bands are possible. A cap of 1.03 would require 860,867 launches with its own incomplete score. That sensitivity check and the other plotted caps are design calculations only, with no further hypothesis tests. Do not pool those choices or count the unreversed 49E design as an independent replication.

This compares a property of a hidden response model with a calibrated apparatus. Measured singles cannot certify the cap on the individual instructions. Ordinary wave projection with normalized local responses also satisfies the cap. There is no separation from the quantum prediction by the [49H switch rule](neardark.md) for its specified diluted state.

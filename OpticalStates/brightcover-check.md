# Checking the 14-path proposal

[Explanation](brightcover.md) · [Protocol](brightcover-protocol.md) · [Proof](brightcover-proof.md) · [Code](brightcover.py) · [Plot](brightcover_plot.py)

All numbers here are mathematical or synthetic. No experiment was performed. Run from the root with the [optical environment](README.md#replay).

~~~sh
python3 -B OpticalStates/brightcover.py
python3 -B OpticalStates/brightcover_plot.py
python3 -B OpticalStates/verify_clicks.py
~~~

## Independent checks and failures

* [Search](brightcover-search.csv) minimizes the second eigenvalue numerically over the reversed path's right field. For 13 illuminated paths at balance its best value is 1.125. This would need gain. With 14 paths the value reaches one. The numerical search checks a family. The analytic proof decides feasibility within it.
* [Matrix](brightcover-matrix.csv) gives the powers and first two rows, then the contributions. The script completes the rows using a numerical null space. It propagates all $2^{14}=16,384$ masks, plus the 10- and 7-path cases, and compares against field sums to $10^{-8}$. [Data](brightcover-data.csv) groups the masks by counts, with multiplicity. The dark flag identifies the selected certificate. More masks can be dark. Rows are deterministic settings, with no sampling error.
* [Linear program](brightcover-lp.csv) maximizes the target over quadratic tables, constraining probabilities on **every** mask. Symmetry averaging is lossless for these constraints. At $\delta=10^{-4}$ the first bound is .0561 and the maximum .0481. The sharper identity and extremizer were developed **after** inspecting the numerical optimum, then verified algebraically. Adding every other dark mask does not improve it. Dropping the UU class alone permits .8333 at zero error on the remaining selected settings. Dropping UW instead permits .8182. Dropping the four-path masks permits 1.
* [Checks](brightcover-check.csv) include a fixed-seed asymmetric quadratic control (4509, checked in memory), a single quantum, independent marginal draws, two photons and two noisy sources. A phase error on one W arm changes the intended cancellations. At .01 rad the two-photon target is .499996 and the largest selected dark coincidence is about $1.8\,10^{-7}$. Using the actual dark rates in the sharper inequality allows only .00001844 under the quadratic hypothesis. That failure persists even though the interferometer is coherent. The exact reconstruction can turn negative on such data, indicating a failed hypothesis. It is never used to simulate the data.

## What to measure

Prepare a repeatable pulse in one input, distribute the [listed powers](brightcover-matrix.csv) and recombine through a fixed linear network. Use matched shutters with independently checked return loss, field amplitudes, phase and pulse overlap. Monitor rejected modes and drift with separate bright calibration pulses. For each externally clocked launch retain the mask, timestamps and both threshold bits, including neither and both. Fix the coincidence gate before collecting data, use a period longer than recovery, and calibrate efficiency and independent noise in that gate. Include mistiming, afterpulses, accidentals, shutter-dependent backgrounds and imperfect preparation in a measured bias budget. If the budget fails or successive shots remain correlated, the example binomial decision does not apply.

**One preselected source comparison.** At full transmission compare a known single photon with a 90/10 mixture of one and two photons in the same mode. With power $x$ in a set of monitored ports and pair fraction $f$, the probability all those ports are silent is
$$
 (1-d)^j\big[(1-f)(1-\eta x)+f(1-\eta x)^2\big]
$$
for $j$ ports, $\eta=.8,d=.002$ per detector per gate. Use inclusion-exclusion for the [complete record](brightcover-record.csv).

|Pair fraction|Blank|Left only|Right only|Both|
|---:|---:|---:|---:|---:|
|0|.1992008|.3995992|.3995992|.0016008|
|.1|.183264736|.391583264|.391583264|.033568736|

With independently bounded total error .001 in either double probability, [18 or more doubles in 1,000 independent launches](brightcover-test.csv) rejects the first model at worst-case false alarm $3.6\,10^{-10}$ and miss probability .00183 against the specified mixture. A 500-launch version missed the .01 power requirement. These are design calculations for one fixed test, no selection among observed data. The mixture is a conventional quantum alternative. Under a classical field with independent Poisson counters and mean input number $a$, replace the bracket by $\exp(-a\eta x)$ and calibrate $a$ separately.

**Structural comparison.** For a separate run, use one-sided simultaneous bounds on the 72 dark probabilities plus a lower bound on the target, with family error .01 split equally between the two sides and uniformly within the dark side. Add systematic upper margins on each dark setting, subtract the target margin and reject the degree premise if that lower limit exceeds the positive weighted sum in the [proof](brightcover-proof.md), plus $962\epsilon$ if admitting uniform model error. Use exact binomial intervals on independent fixed-size samples. This is one inequality. [Cost](brightcover-cost.csv) instead illustrates *only* the dark side at family error .01 if every count there is zero. Reaching $10^{-4}$ then takes 88,814 launches per mask. For the joint decision replace .01 by .005 in that calculation.

With the noisy mixed source even the exact positive sum .0440 exceeds the true .03357 all-open rate. No amount of sampling will reverse that comparison. The signed identity using extra masks is a different test that would require its own error allocation. The simpler source comparison is much more sensitive here. Passing either comparison does not establish the physical origin of the path law.

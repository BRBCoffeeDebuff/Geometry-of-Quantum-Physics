# A local trial and numerical challenges

[Reader](sixtrine.md) · [Proof](sixtrine-proof.md) · [Literature and protocol](sixtrine-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sixtrine.py
OPENBLAS_NUM_THREADS=1 python3 -B sixtrine_plot.py
~~~

[536 rows](sixtrine-data.csv) · [Code](sixtrine.py) · [Plot](sixtrine_plot.py) · [Screen](sixtrine-protocol.md)

**Numerical checks.** Direct angular maximization integrates to 0.25. A linear program assigns three nonnegative probabilities summing to one in each angular cell. One run maximizes the score, another fits all 18 probabilities and maximizes visibility. For 12 to 768 cells both give the sharp values to $10^{-8}$. The polar angle can be averaged out since its conditional law given azimuth is independent of the preparation. All support boundaries line up with this grid. A uniform bound on possible loss from restricting the score to one response per cell is $2\pi^2/(3n)$, from Lipschitz constant $2/6$ for each weighted score density, integrating the change to and from the cell midpoint. The exact ordering proof makes this conservative bound unnecessary. The grids are deterministic.

Seed 55709. Project uniform disk samples onto the hemisphere, rotate them and compare two random labels, 180,000 launches per input. The simulated rates agree with the three-mode calculation at the threshold to six standard errors plus five counts. Choosing the nearest label attains the score bound but misses individual rates by about 0.167. Passing the tag around the sphere reproduces the full ideal law. The separate spinor calculation propagates amplitudes through an isometry and checks normalization.

**Prospective test.** Use a phase-stable source of one excitation in two paths with equatorial states $(1,e^{i\theta})/\sqrt2$ at the six prescribed angles. Lock the analyzer to the preparation reference and verify its transfer matrix independently. Randomize the input uniformly on every launch. Isolate the input tag. Keep raw counts, time gates, missing triggers and invalid records. One valid detection is scored by its label. Any missed, multiple or ambiguous report scores −1. Under the hypothesis, even a selective invalid flag cannot raise the score. Verify recovery, gating, dark events, source purity, loss, polarization, timing and spectral leakage. The test applies only if preparation information outside the stipulated record is excluded or bounded.

Fix 100,000 independent launches. Require independent calibration supporting at most .005 upward change in null mean, with joint calibration failure probability .001. For example, a bound .0025 on average total variation of the actual input-record and label laws relative to admissible ones suffices since scores range from −1 to 1. For exact cosine laws the pure-direction contribution to that distance is the sine of half the Bloch alignment error by [57H](spherepair-proof.md). Calibration cannot verify the hidden-law premise itself. If systematic errors cannot be bounded, withhold the exclusion.

Reject the model only for a mean above $0.25+.005+\sqrt{2\log(1/.004)/100000}=0.265509$ to the shown precision. Hoeffding plus the calibration allowance gives at most .005 false rejection for this single primary score. This is a design, with no new measurements. A null challenges only parameter settings that would clear the sensitivity threshold.

**Power.** With independent valid fraction $r$ the mean is $r v\sqrt3/6-(1-r)$. For $v=.99$ the expected score clears the line for $r>0.98423$ approximately. At $r=.99$ the sampling standard error is .00177. In 10,000 simulated repetitions per design, all crossed at .99 and none at .95 valid fraction. The respective unobserved tail has one-sided 95% upper limit $1-.05^{1/10000}$ conditional on the model. At $v=.95,r=.99$ just 138 crossed. These scans are diagnostic. They provide no basis to select a favorable regime after measuring. The power rows store $r$, standard error of one experiment, fraction rejected and number of experiments in extra, se, x and label respectively.

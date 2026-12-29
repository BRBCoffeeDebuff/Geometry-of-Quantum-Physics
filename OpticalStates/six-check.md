# 41M · What to measure

[Reader introduction](six.md) · [Proof](six-proof.md) · [Frozen comparison](six-protocol.md)

Randomize one of four frames independently after a heralded source trigger. In a proposed fermion simulator, address the calibrated three lower and three upper modes, apply the two equal rotations and read out six occupation bits. For each launch store the setting, raw bits, missing flags, one-promotion indicator and match indicator. Include all failures, even absent readouts, as zero matches. Estimate $S_4$ and $L$ per trigger. Loss can turn incorrect patterns into matches. Apply the ideal formula $(4S_4-L)/3$ only with verified readout or propagate both absolute rate biases as $(4b_S+b_L)/3$. Electromagnetic intensity cameras and thresholded photon clicks do not measure this record.

## Primary comparison

* Free fermion source with arbitrary spectator mixing, $S_4\le.50$. Fully coherent local $W$, $S_4=1$. A mixture of 95% target and 5% reference gives .95. A classical random choice of matching promotion followed by independent transition probabilities for particle and vacancy gives .50. A device allowed to generate coordinated answers after learning the setting could always match. This is a trusted measurement. Conventional quantum mechanics gives the same rates.
* Bound absolute match bias by .02 in each hypothesis. For example reserve .01 for a calibrated operator-norm bound on the difference of actual and ideal average match effects and .01 for readout. Calibrate splitter amplitudes and relative phases with known orbitals and superpositions independently of the source. Include leakage out of the six modes. Verify the occupation response on all 64 input patterns and bound coherent readout errors by independent superposition probes or a verified diagonal detector model. A per-bit error bound $e$ uniform over patterns contributes at most $6e$ by the union bound. Check dropped triggers, drift, reset and correlations separately. An unbounded missed fraction invalidates the comparison.
* [Design](six-test.csv). For 55 independent trials reject the free ceiling at 40 or more matches. At 39 or fewer reject the promise $S_4\ge.95$. The midpoint .725 has margin .205 after bias. Each one-sided Hoeffding risk is bounded by $\exp(-2\cdot55\cdot.205^2)<.00983$ conditional on calibration. A result in an intermediate population is possible. These are two separated promises. No confidence guarantee is assigned to the calibration itself. Other frame counts and controls are exploratory. A rejection challenges the source class or apparatus calibration. It does not establish a global single wave, identify a unique interaction or challenge quantum theory.

## Independent tests

[Code](six.py) compares exterior minors after tracing the hidden occupations with local counting from the reduced covariance. In a detector frame a pattern $s$ of three occupied and three empty orbitals has probability $(-1)^3\det[C-\mathrm{diag}(1-s)]$ by inclusion-exclusion of principal minors. The minus sign counts three empty orbitals. On [500 complex determinants](six-data.csv) with 6 to 10 modes and 3 to 6 particles, seed 4113, the largest discrepancy or positive bound excess was below $1.5\,10^{-15}$ against $10^{-9}$. These finite-dimensional checks have no time or frequency discretization.

* [Sources](six-sources.csv) include an unchanged marginal with an extra excitation, random unmatched pairs and the sharp single swap. [Rotations](six-curve.csv) check 101 probabilities against $3x(1-x)^2$. Conditional entries with zero denominator are blank.
* [Faults](six-errors.csv). Conjugating the lower rotation a second time cuts the target score to .50. Replacing every setting by the identity leaves the target perfect and makes a free swap pass always. A common .05 radian phase error on one orbital in one frame preserves the target but changes the average effect by .01020 in operator norm. A target calibration alone cannot validate the free ceiling.
* [Sampling](six-sampling.csv). Seed 4114, nested prefixes of 100 to 100,000 simulated independent draws. The rotation score at 100,000 is .43954 against $4/9$ with nominal standard error .00157, a deviation of about 3.12 standard errors. The conditional fraction stays one. This fluctuation is retained separately from deterministic errors.

Run from the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/six.py
python3 -B OpticalStates/six_plot.py
~~~

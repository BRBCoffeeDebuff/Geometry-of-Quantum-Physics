# Checking frequencies from mixtures

[Reader](oneanglelaw.md) · [Proof](oneanglelaw-proof.md) · [Literature and protocol](oneanglelaw-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B oneanglelaw.py
OPENBLAS_NUM_THREADS=1 python3 -B oneanglelaw_plot.py
~~~

[Code](oneanglelaw.py) · [Figure](oneanglelaw_plot.py) · [368 rows](oneanglelaw-data.csv)

The first 17 rows are exact coefficient certificates. The next 343 compare normalized Gegenbauer values with a beta-binomial cosine sum for degrees 0 through 48 at seven dimensions from 3 to 200. The finite polynomials are checked independently against the special functions. Absolute tolerance $10^{-8}$. The two-dimensional failure is checked at 257 angles. These deterministic evaluations carry no sampling error.

The last eight rows give the two recipe rates for $x=e_1,y=(e_2+e_3)/\sqrt2$ and the estimated mean square $D$ over 65,536 independent pairs in three dimensions. Seed 55601, Gaussian orthogonalization, one shared sample for all rules. The last column on sampled rows is the standard error of the mean. The sign-sensitive law $(1+x_1)/2$ has exact $D=(1-c)/12$ and returned $0.02440\pm0.00009$ (six standard errors allowed for the regression). Fourth powers gave $0.00535\pm0.00004$. The narrow cap with $K=200$ gave $0.00173\pm0.00006$ but a discrepancy of one half on the chosen pair. These are probabilities evaluated in software.

## One prospective contrast

Use a locally calibrated three-mode one-excitation source with real input directions as above. Independently randomize the recipe and the fair choice within it. Keep empty and multiple records, with the registered event defined as first-port activation including coincidences. Compare 2,000 independent launches per recipe in randomized order. Under ideal preparation and measurement the nominated fourth-power alternative shifts the rate by $1/6$. Bound both mean errors simultaneously at 99% by Hoeffding and a union bound, $\epsilon=\sqrt{\log(400)/4000}\approx0.0387$ each. Reject equality for this one contrast if the absolute difference exceeds $2\epsilon$ plus an independently established bound on differential preparation, background and detector bias. Uncertain calibration needs a separate error allocation. Exploratory contrasts are outside this decision. For an average over pairs, products of contrasts on independent repeats of each pair avoid the shot-noise bias of squaring one noisy difference.

Ordinary quantum effects give identical rates because the averaged input density operators agree. A linear classical power monitor gives the same mean intensities. A nonlinear classical click sensor or unequal multiphoton contamination can distinguish recipes with equal second moments. A rejection first challenges equivalence of the preparations at the actual reader. Neither outcome establishes a rule for individual marks.

# Calibrating the size test

[Explanation](twosizes.md) · [Mathematics](twosizes-proof.md) · [Plan before calculation](twosizes-protocol.md) · [Replay](README.md#replay)

## Reference apparatus and predictions

One heralded excitation illuminates a passive splitter. Set complex contributions $z_i$ at the monitored output, including the real reference $b=1/3$ and at most two paths of total magnitude at most $2R=1/2$. The splitter input column and recombiner output row can each use coefficients $\sqrt{|z_i|}$. Complete their missing squared norms in **different** spare paths and place each phase between mixers. Their dot product gives precisely the desired sum. Redirect blocked paths to dumps. A coherent calibration can set these amplitudes. Comparing two weak arms to a different single preparation requires independent evidence that the same contrast applies despite any changed path tags, unobserved modes or gating.

Ordinary one-excitation counting gives $|\sum z_i|^2$. [The alternatives](twosizes-proof.md) use modified target contributions. Add dark probability .002 and .80 efficiency, so the event probability is $.002+.7984p$. No instrumental correction by conditioning on successful launches. Include detector recovery, multiphoton contamination, residual distinction between arms, source drift, beam calibration and phase errors in the systematic budget. Check dark gates and reference drift independently.

For the primary comparison align two contributions each $R/2$ with the reference. The ordinary amplitude is $1/3+1/4$. The fifth-harmonic table uses $1/3+2R T_5(1/4)=1/3+61/128$. The observed predictions are .273678 and .525696. With total bias at most .005 per prediction and 200 independent launches, [Hoeffding risk](twosizes-test.csv) is below .00286 each way at the midpoint .39968665, choosing the alternative above it. This distinguishes the named tables. Their phase and strength dependence differ at many settings. It cannot prove the universal merger premise, and the illustrative model was not fitted to all conventional calibration data.

## Independent checks

[Computation](twosizes.py) and [figure](twosizes_plot.py) use no random sampling. An [exact coefficient computation](twosizes-exact.csv) for 0 through 32 is compared to [direct angular quadrature](twosizes-grid.csv) up to 128 points with tolerance $10^{-8}$ when the grid count exceeds the degree. Coarse failures are kept. The analytic estimate covers the infinite tail.

[Forward propagation](twosizes-check.csv) forms unit input and output vectors, projects after phase shifts, compares the probability of a collected excitation with direct addition, and computes a blocked contrast at 8 to 256 samples per coordinate. The fifth-order control passes both angular checks but gives .15279 RMS doubling discrepancy. The third-order control passes doubling but misses the first merge by .18818. A 2% excess amplitude in one tilted arm gives a .00188 discrepancy even in the ordinary model. Scaling both targets to 80% of their nominal amplitudes preserves the functional form and passes. [Aligned readouts](twosizes-data.csv) separate the size tests. None of the deterministic grids represents independent counts.

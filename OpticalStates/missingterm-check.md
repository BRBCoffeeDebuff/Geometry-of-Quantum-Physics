# Full-clock completion and its cost

[Reader](missingterm.md) · [Proof](missingterm-proof.md) · [Screen](missingterm-protocol.md)

Run [missingterm.py](missingterm.py) and [missingterm_plot.py](missingterm_plot.py) as in [Replay](README.md#replay), Python 3.12.14. Six tables and one plot reproduced byte for byte.

* [Measurement ranks](missingterm-data.csv). Enumerate every number pattern of two orthogonal polarizations, identifying a global swap. Use the integer timestamp law of [48R](fullclock.py) and separately sum permutations at the chosen output mode. For 110 patterns the clock rank is 57. The five number weights add one independent row. Adding the full smooth-mode histogram instead raises rank to 60 but still misses one number direction. One appropriate four-count probability raises rank to 58 and captures the whole law. Numerical rank threshold $10^{-9}$. With one internal state or a cap of three the clock already covers every number weight here. The padded center mode fails for four times.
* [Reconstruction](missingterm-fit.csv). Compute a minimum Euclidean norm linear inverse for number weights using singular cutoff $10^{-11}$ relative to the largest. Test all columns and 20 independent held-out Dirichlet mixtures, seed 4821. Errors below $10^{-8}$. At unit efficiency the reconstructed single probability multiplies the added four-count rate by $-1024$ for the center and about $-389$ at the [best response](missingterm-opt.csv). The clock entries have their own large weights. This is a conditioning warning.
* [Counterexample](missingterm-control.csv) and [events](missingterm-break.csv). Columns A and B in these two files are the **new** mixtures C and D in the figure. Single weights 0 and .059406. All raw clock probabilities and every smooth-mode count match to $10^{-8}$. The filtered-four row contains one event only. It distinguishes the new mixtures. Quantum permutation sums produce these results. Poisson counts from random coherent pulses cannot reproduce a nonvacuum law with an exact four-photon cap.

## Instrument

For the original 48R pair and .90 independent detection efficiency, [exactly four in the optimized projection](missingterm-test.csv) occur on .00052743 and .00030232 of launches. Both this and the center projection fail at .001 absolute bias per rate. No laboratory decision is recommended there. With zero bias and independent launches, at least 109 hits in 262,144 starts favor A for the optimized projection. Both nominal risks are below .005. Other rows are design comparisons.

Register all starts, including vacuum. Validate the number cap, relative phases, edge rejection, loss, timing aperture, polarization independence, pulse-to-pulse stability and resolution of four simultaneous arrivals. Establish each term with separate calibration and bound the total bias before making a decision. Treat unobserved photons above the cap as model failure for the exact inverse. No data taken.

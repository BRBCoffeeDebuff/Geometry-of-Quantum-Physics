# 41W · Resonator comparison and practical limits

[Overview](polescan.md) · [Math](polescan-proof.md) · [Protocol](polescan-protocol.md)

## Fixed case

Use [41V's plus or minus pulse](blind-proof.md) on each independent launch. Calibrate the unloaded reference path, width $\tau$, and detector response separately. The ideal receiver has pitch $2/(2\tau)$ and amplitude decay $1/(2\tau)$ per second. Read occupation at the reference time, for example by an ideal rapid transfer to a separate mode followed by a number measurement. The budget assumes an empty initial chamber, calibrated transfer, one excitation and a stable clock. A classical programmable filter measures the corresponding integrated squared signal. Ordinary quantum mechanics uses the same one-excitation propagation and the Born probability for the stored mode.

At [the primary setting](polescan-data.csv) the predicted fractions are .038127 and .371768. In 94 independent launches under the binary promise choose minus for **20 or more** stored registrations. With at most .01 additive bias the one-direction Hoeffding upper bound for either wrong decision is .00982. The [simulation](polescan-test.csv), seed 4131, includes both adverse bias limits. Zero mistakes in a simulation do not imply zero risk. Other settings and delays are diagnostics. A failure tests the chosen source and receiver model only.

Include every launch in the denominator, with multiple signals, dark events and missed or late arrivals retained. Independently bound timing error, parasitic loss, source impurities, transfer and detection inefficiency, dead time and backgrounds together. The [delay table](polescan-delay.csv) gives a warning. A delay of $.25$ in $2\tau$ units cuts the gap to .0285 and at $.5$ reverses its sign. A difference of input and output cumulative fluxes can check balance on independent runs, but its sampling uncertainty differs from that of the proposed direct occupation test.

## Independent checks

[Driven propagation](polescan-time.csv) integrates the input, stored amplitude and both fluxes with DOP853, without using a spectral transfer formula. At start time −160 and relative tolerance $10^{-11}$, absolute tolerance $10^{-13}$, stored fractions agree with direct frequency integration to $2.7\times10^{-13}$ and the cumulative balance to $2.3\times10^{-12}$. The incident fraction .49999268 misses the very early tail. Starting at −2 leaves .0143 storage error in the primary case even though the truncated balance holds. Setting the coupling and decay to zero gives zero storage. [Band and quadrature tests](polescan-grid.csv) compare adaptive integration against fixed Legendre panels split at resonance and $x=y^2$. At cutoff 96 and order 160 the discrepancy in the vector norm is below $8\times10^{-14}$, against tolerance $10^{-7}$.

The [fixed grid](polescan-rank.csv) supplies 25 rank-one effects. Their map on all Hermitian coefficients has numerical rank 9 for three modes at tolerance $10^{-10}$ but condition number 513. For five modes it reaches 25 with condition number over nine million. For six it misses at least eleven directions before imposing normalization. A rank calculation is a noiseless diagnostic. The three-mode [reference method](blind-check.md) is much better conditioned in its own raw bin coordinates. Neither comparison includes whitening by the experimental covariance.

All records are simulated. Run [polescan.py](polescan.py) and [polescan_plot.py](polescan_plot.py) in OpticalStates with the [pinned stack](README.md#replay). Six tables and one figure reproduced exactly in a disposable directory.

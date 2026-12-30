# What the first harmonic misses

[Reader](weakline.md) · [Proof](weakline-proof.md) · [Literature and protocol](weakline-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B weakline.py
OPENBLAS_NUM_THREADS=1 python3 -B weakline_plot.py
~~~

[Curves](weakline-data.csv) · [Independent calculations](weakline-checks.csv) · [Interior values](weakline-interior.csv) · [Program](weakline.py)

For $n=2$ rescale the Fourier integral by $\max(1,\sqrt{x})$ and use adaptive quadrature with absolute and relative targets $10^{-12}$. Above scaled argument 16 the Gaussian bound on the omitted tail is below $10^{-43}$. The calculation agrees with an independent difference of binomials through $k=4096$ to within $2\times10^{-16}$. The rotating-path curves include $k=4^{10}=1,048,576$. Their grid maxima for 1, 3, 6 and 11 scales are about 10.55%, 14.40%, 10.82% and 6.50%. Adding a few scales can initially increase the maximum. Grid points do not prove the uniform bound. Repeating the same low power leaves its line undiluted.

The interior table uses the first twenty terms when necessary. At radii at most 0.96 the neglected terms individually are at most $0.96^{2\cdot4^{20}}$, also a bound on the omitted contribution to the mean. At radius 0.83 and 512 scales the overlap is about 0.00123, while the line is uniformly below 0.00477. The extreme bandwidth cost is real in the construction. No simulation of the exponentially large Hilbert space is needed.

**Instrument.** Program two controlled passive histories with known real overlap 0.83, recombine their control in a balanced mixer and count the nominal dark output. For the standard model its probability is $(1-0.83^2)/2$. For these alternatives it is at least $(1-0.83^4)/2$. With independent calibration holding each measured rate within 0.005 and calibration failure at most 0.025, use 1,200 independent launches and reject the standard orbit for a dark fraction above 0.209. The null’s largest rate is 0.16055. The alternative’s smallest is above 0.2577. Hoeffding bounds either adverse sampling tail by 0.004. Include all misses in the calibrated rule, and bound control leakage, relative phase and visibility with matched and opposite wave tests. The comparison tests this family under a phase-sensitive bypass assumption. A single protected overlap need not identify all competitors.

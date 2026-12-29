# 41U · Can a calibrated timing record identify the cost?

[Explanation](twogates.md) · [Proof](twogates-proof.md) · [Protocol](twogates-protocol.md)

## Proposed instrument

Program a lossless single-excitation mode emulator for either of the two [41T](twinpower.md) pulse shapes. Use independent preparations for the spectrum and the timing record. Match the emitter clock to a reference path in advance and provide enough fixed delay for a pretrigger window. The ideal receiver counts a launch as early if it registers in that window before the predetermined mark. Keep every launch, including all misses, late events and background counts. Record multiple arrivals separately and include response errors in the bias budget. A classical coherent receiver integrating squared wave amplitude gives the same ideal fractions. The control cost applies to the specified fermionic preparation, so a pulse emulator alone only tests the readout. An ordinary quantum wave calculation gives exactly the same time law by the Born rule.

## Single specified decision

In 663 independent launches from **one** of the two promised inputs, choose B for at least 286 early arrivals and A otherwise. With each actual probability within .01 of its prediction, the [one-sided Hoeffding bound](twogates-test.csv) in either direction is .009948. The exponent is $-2n(2/29-.01)^2$. This is a conditional classification guarantee for a binary promise. Under an A null the high count rejects A. Without the promise, a low count alone cannot certify A. All other windows and controls are diagnostic. Failure here concerns the preparation, registration and receiver assumptions only.

Independent calibration must bound pulse distortion, dark and multiple counts, dead time, path drift, jitter, time truncation, spectral bandwidth and detection loss **together**. Without such a bound the cut does not apply. At an [offset](twogates-drift.csv) of .005 in $2\tau$ units, the B probability already moves by .0110. At −.0641044 B reproduces A's ideal primary rate. Even where [common timing noise](twogates-jitter.csv) lifts a node exactly, the resulting gap can be only .00191 for the later node at .5 with equal shifts of ±.1. It would be unresolved here.

## Independent calculations

* [Direct integration](twogates-data.csv) of the time density agrees with its finite Fourier sum after $s=\tan(\phi)/2$. Powers of cosine have finite expansions and all remaining harmonics are odd. The [250 held-out pairs](twogates-holdout.csv), seed 4127, agree with the one-factor prediction within $7\times10^{-15}$ against tolerance $10^{-9}$.
* A second [quadrature](twogates-grid.csv) integrates in frequency. For $h(x)=f(x)e^{-isx}$, integrate the time kernel backwards with damping $e^{-\epsilon r}$ over $r>0$. The limit of $1/(\epsilon-i(x-y))$ gives half the norm squared minus $\iint\mathrm{Im}[h(x)\overline{h(y)}]/(x-y)\,dx\,dy/(2\pi)$. The diagonal is a derivative. Substitute $x=u^2$ near the spectral edge. At fixed order 96 the primary A error falls from .00958 to .0000817 between cutoffs 12 and 24. At cutoff 64, refining 16 to 128 points per axis gives agreement across cases within $1.4\times10^{-12}$ at the final order, below $10^{-7}$.
* [Pauli partners](twogates-pauli.csv) include the phase difference. The 801 times are grid coordinates. The [simulated records](twogates-sampling.csv) use a separate seed 4128 and nested samples of a three-bin multinomial law. The primary fractions at 663 draws are .365 and .490. Neither table contains observations.

From OpticalStates run [twogates.py](twogates.py) and [twogates_plot.py](twogates_plot.py) with the [pinned stack](README.md#replay). Eight tables and one figure were reproduced exactly in a disposable directory.

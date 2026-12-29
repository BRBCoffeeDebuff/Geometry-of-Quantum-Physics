# 36X · A test for access to the input instruction

[Read first](mixing.md) · [Derivation and limitations](mixing-proof.md) · [Frozen test](mixing-protocol.md)

## Two wave inputs and one event

Use real coherent amplitudes $\pm\alpha$ with $\alpha=.25$ in the pre-loss coordinates and common effective transmission $a=.5$. Thus the input wave scale in measured coordinates is $\sqrt a\,\alpha$. Set nominal gain $g=3$. On either route probe the output against the negative expected wave, with reference displacement coordinate $-\sqrt a\,g\alpha$. In each fixed gate count a quiet response, using one predetermined scoring rule on flags and a zero score for a missing gate. Record every failure. Require independent randomized signs with equal fixed sample sizes, no other label path to the apparatus and no adjustment of the readout by sign.

The difference in quiet fractions, negative input minus positive, is bounded for any instrument of the [proved class](mixing-proof.md) by the input trace distance
$$
D=\sqrt{1-e^{-4\alpha^2}}=.4703182.
$$
This follows by diagonalizing the difference of two unit projectors on their span. Any binary output event gives at most half the trace norm of the flagged difference since its trace is zero. Final loss and reading are included in the output probability. A source explicitly told which coherent output to emit gives instead $1-e^{-4ag^2\alpha^2}=.6753475$ with ordinary Poisson silence. A physical ideal stretch of unknown inputs gives
$$
\frac{2}{\sqrt{AB}}[1-e^{-8ag^2\alpha^2/A}]=.2047172,\quad
A=2+a(g^2-1),\quad B=2+a(g^{-2}-1).
$$
This is the usual squeezed covariance after loss. The label source and physical device have different information. An ideal coherent emitter cannot noiselessly amplify an arbitrary unknown coherent input this way.

The [primary decision](mixing-test.csv) favors the given-label model above .57283287 and the contractive family otherwise. With absolute adverse bias .002 per arm and one-sided risk .01, Hoeffding gives $\exp[-n(.57283287-D-.004)^2]$, requiring **475 per arm**, 950 total. A high difference challenges the blind-device model with its specific assumptions. A low difference challenges this programmed emitter. Neither identifies the unique dynamics. Recheck input mode overlap, actual amplitudes, reference leakage, electronic knowledge of the sign, saturation, timing, losses and gate recovery before interpretation. Use independent calibrations and remove the nominal guarantee if the error budget fails. The weak signals' separation in the pre-loss plane depends on the transmission calibration.

## Reproduction

Run [mixing.py](mixing.py) and [mixing_plot.py](mixing_plot.py) as in [Replay](README.md#replay). NumPy default_rng seed 360624. Target $10^{-8}$ absolute for numerical identities.

* [Probe table](mixing-probes.csv) varies amplitude, readout transmission and gain separately. [Matrix check](mixing-cut.csv) truncates the two coherent projectors and compares their distance via singular values with the closed value. Absolute error below $10^{-13}$ at the final cutoff.
* [Weighted expansions](mixing-data.csv) compare two random complex pure states in dimensions 5, 13 and 21, including the largest as a held-out case. Compute the initial distance from both overlap and singular values. At each correction diagonalize the weighted residual. Replace each normalized spectral part by its mixture with a small fraction $\eta$ of the maximally mixed state and pull it back. The error contraction factor here is bounded by $2\eta$, with consequent geometric mass and energy estimates. The solver checks the two expanded trace weights against the signed residual trace. These finite matrices are a numerical stress test of the series argument, not a physical price model.
* [Tail example](mixing-tail.csv) computes total variation on the diagonal by a finite sum plus omitted mass. It checks $2^{-M}$ and the conditional mean charge $2^{M-1}$ for the toy lottery through $M=40$. [Transpose control](mixing-transpose.csv) swaps a pair of indices of an entangled density matrix with several phases. The lowest eigenvalue is $-\cos\theta\sin\theta$ for the positive angles tested. At maximal entanglement the trace is one and the trace norm is two.

These trials test one consequence. The countable mixing assumption remains unverified. Conventional quantum mechanics derives the same ceiling immediately by data processing. The extra argument concerns its operational assumptions.

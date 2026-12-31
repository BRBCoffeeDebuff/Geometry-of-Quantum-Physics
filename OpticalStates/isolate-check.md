# 36Y · Reading the clock sequence

[Picture](isolate.md) · [Proof](isolate-proof.md) · [Frozen choices](isolate-protocol.md) · [Solver](isolate.py) · [Plot](isolate_plot.py)

## What an instrument would see

Repeat a known cosine in a periodic programmable waveform processor. Calibrate the signed wave against an independent phase and amplitude reference, integrate over each period, remove the mean of the primitive and normalize to one unit fundamental cosine. Apply the clock and the two opposite phase filters in the specified order. Record the **signed** first cosine coefficient of every returned primitive against the same reference, together with the third harmonic, the sine coefficients, and the supplied power. Retain clipped, missing and out-of-band events as flags. A broken calibration invalidates the quoted test. Suppressing the record of a failed trial is not a repair. A synthesized classical output made from a known input can test this control without preparing an unknown quantum input. A phase-sensitive measurement of the mean in an ideal symplectic optical implementation gives the same answer. A single photon counter cannot report that signed coefficient.

## One comparison, no fit

The binary alternatives are a common turn and a literal quarter-period delay, both using the eight-cycle controller at $r=\log 2$. The independent reference, period, timing law, spectral phases, action unit and amplifier range are calibrated separately. Even a small error in relative phases at the third harmonic can be hidden by a perfect fundamental phase setting. Inject independent sine and cosine tones and validate the chain over the occupied bandwidth, including detector drift and leakage. Bound the combined bias of the primary coefficient by .005 and verify independent centered sub-Gaussian errors with standard-deviation proxy at most 3 in those units. These are experimental requirements, with no claim they have been met.

[Predictions](isolate-test.csv) are $1.99935047$ and $1.26659735$. For one unknown controller choose common above midpoint $1.63297391$, delay below, and report a tie as inconclusive. The chance of choosing the wrong one under either specified hypothesis is bounded by .01 with

$$
n=\left\lceil\frac{2(3)^2\log 100}{(|\mu_J-\mu_D|/2-.005)^2}\right\rceil=635
$$

independent returns, using the one-sided concentration bound on the mean. Use 635 per controller if running both separately, with .01 per decision. This only separates two particular mean laws. Intermediate or anomalous outputs merit a goodness-of-fit test with new data. There is one predeclared contrast, with all other numbers below as diagnostics. No alternative to standard quantum predictions is tested.

## Numerical audit

Run as in [Replay](README.md#replay) with isolate.py and isolate_plot.py. No random sampling or fitting. Errors below are deterministic diagnostics.

* [Matrix method](isolate-data.csv) exponentiates the projected skew ladder plus the signed half on the first diagonal, in 16, 48 and 96 modes per quadrature. The two blocks of the target are used only for scoring. Trace errors sum both blocks. For 96 modes at gain two, 32 to 64 cycles reduce symmetric error from .000164052 to .0000410163, a factor 3.99967. The unsymmetrized ratio is 1.99985. Both ratio checks pass including gain 1.4. A first-step ratio of zero means no previous row.
* [Independent waveform method](isolate-cut.csv) evaluates sines and cosines at the changed time, then projects onto the original grid harmonics with the action normalization. Orthogonality of opposite parities under reflection decouples sine from cosine. No generator enters this method. At gain two and one cycle, the first cosine column differs between solvers by .00139 at 16 modes, $1.78\times10^{-9}$ at 64. Check the grid at 128 modes with 256, 512 and 2048 samples. The coarsest grid puts the last harmonic exactly at Nyquist, where the discrete sine vanishes and cosine normalization doubles. Repetition can amplify this artifact. At gain 1.4 and 64 cycles the first sine column error exceeds 3 on 256 samples and falls below $2\times10^{-11}$ on 512. Across both gains and 1, 8 and 64 cycles, all six low inputs agree within $3\times10^{-11}$ at 256 modes and 4096 samples. The target was $10^{-8}$.
* **Negative control on truncation.** The highest retained input can disagree by about one even at 256 modes. Cropping after every clock loses out-of-band components. Exponentiating a truncated generator keeps them from leaving. Moving the test input with the cutoff makes these distinct boundary treatments visible. Neither finite matrix certifies operator norm convergence of a physical band-limited filter. The theorem compares exact, infinite-band clock sequences to the ideal stretch.
* [Delay control](isolate-controls.csv) implements frequency-dependent sine/cosine rotations. At 512 modes it agrees with one double-strength clock to $1.5\times10^{-12}$ on both low probes. The omitted-turn row evaluates the analytically collapsed zero-strength clock. Spill is the action norm above the fundamental. The target comparison, the ratio tests and independent-solver checks are distinct. No observed frequency of events was inferred from sampled grid points.

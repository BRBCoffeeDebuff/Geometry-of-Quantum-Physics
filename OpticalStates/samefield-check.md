# 42X · Look for the echo after an isolated pulse

[Explanation](samefield.md) · [Proof](samefield-proof.md) · [Protocol and Allan variance precedent](samefield-protocol.md) · [Implementation](samefield.py) · [Figure](samefield_plot.py)

## A conditional receiver test

Prepare a fresh Gaussian ground state on each launch. Compare a smooth one-way channel with a programmed oscillator bath with positive-frequency spectral weight multiplied by $1+.8\cos(2\pi\log(\lambda r)/\log 2)$. Fix the reference scale $r$ throughout. A calibrated linear force couples to the current in the first gate with dimensionless integrated generator $S j(g)$, $S=\pm1$ equally likely and independent. The drive convention gives $e^{iS j(g)}$ up to phase. Time ordering changes only a scalar phase because the free commutator is central. Use the triangular $g$ of [§6](samefield-proof.md), half-width $r$ and unit smooth variance. Center a second, otherwise identical gate at delay $3r$. The drive has ended a full half-width before listening begins. Use a phase-sensitive receiver calibrated in the same units. Approximate the non-bandlimited observables by the characterized physical response. Verify the commutator sign with a known overlapping drive on separate runs.

For example with $r=1$ ns, the delay is 3 ns and the reference angular rate is $10^9$ rad/s. Record $S\sin X$ on every trial where $X$ is the second reading. This suppresses a common background uncorrelated with the sign. The smooth reference gives zero. The modulated model gives −.07691991. At the [single declared setting](samefield-score.csv) use **8,227 independent trials**. Below −.03845995 reject the smooth reference. Above this reject the specified modulation, assuming total bias at most .005 for each mean. The worst margin .03345995 gives directional error at most .01 by Hoeffding with score range two. The comparison is between two fixed models. Intermediate means can require further calibration or disfavor both. No discovery claims use the other delays. In particular the larger signal at four does not replace the declared three.

Ordinary oscillators with the same positive spectrum and linear coupling predict exactly these scores. A classical Gaussian source with a calibrated linear response can reproduce this single readout too. The test concerns the physical validity of the local current interpretation. It does not directly test a shorter path or the quantization of a detector. There are no photon-counter events here.

## Calibration could defeat this design

* Independently measure force amplitude, polarity, delay, spectral response, loss, temperature and ringing of the input and readout paths. Bound electrical cross-talk and the drive-sign-dependent offset with a disconnected or matched dummy port. Keep all launches and check recovery and independence. The blank variance at one tent or even every tent cannot verify the required response.
* [Bandwidth scan](samefield-data.csv). At cutoff $\lambda r=4$ even a smooth reference acquires a spurious score −.00925 at delay three, exceeding the bias budget. At 64 the two shifts induce score errors below .00002 at this delay for the specified hard cut. A real roll-off needs a fresh calculation. For an example budget allow .0001 for bandwidth, .002 for a mean absolute reading error, .001 for residual signed leakage and .001 for .0005 arbitrary missing or corrupted fraction. The remaining .0009 must cover the source and other uncertainties. Add any failure probability of calibration certificates. None is certified on hardware.
* At zero drive the expectation vanishes. Reversing the drive alone reverses the raw mean. Reversing the signed reference as well restores it. A response in a disjoint future gate establishes memory or a path to that gate. A mismatch with the ideal current should first be checked against the full ordinary instrument.

## Checks

The [direct frequency integral](samefield-data.csv) uses 24 nodes per interval of length at most $\pi/2$, refined geometrically near zero. It agrees with both the Mellin expression and an independent 72-node-per-half time-domain double integral. The latter two agree within $10^{-10}$. Across all delays the maximum direct mean error falls from .00253 at cutoff 16 to $5.2\times10^{-11}$ or less at 4096. The final variance error is below $6.7\times10^{-8}$. The held-out scores are .22820 at delay four and −.05552 at delay six. In the [atomic orbit check](samefield-tent.csv) all six widths and three offsets agree with the variance identity within $10^{-12}$ by 40 steps each way.

[Energy check](samefield-energy.csv). Use $a=4$ and positive-frequency drive $|\widehat g|^2=\pi/(4\lambda^3\log2)$ on $[1,2)$ with conjugate negative frequencies. This finite band test is obtained by norm approximation. For density $\lambda w/\pi$ compare the direct generator integral with the time integral of a real inverse Fourier series for the mean signal. The respective limiting values are the logarithmic means of $w$ and $w^2$.

| Weight | Positive excitation energy | Mean wave energy |
|---|---:|---:|
| Smooth unit | 1 | 1 |
| 80% modulation | 1 | 1.32 |
| Lower half of log octave only | .5 | .5 |
| Wrong gain, constant two | 2 | 4 |

All four time integrals using 4096 frequency steps per unit agree with their limits to within .00036. Treating the squared mean as power in a dispersive bath would incorrectly conclude that energy appeared in the modulated case. The oscillator energy calculation is well defined. The power normalization was the hypothesis under test.

Run `python3 -B OpticalStates/samefield.py` and `python3 -B OpticalStates/samefield_plot.py` from the root under [Replay](README.md#replay). All calculations are deterministic.

# 64G · A delay test with arbitrary input fluctuations

[Index](README.md) · [Prior work and test design](doublepass-protocol.md) · [Program](doublepass.py) · [Data](doublepass-data.csv) · [Mesh](doublepass-steps.csv) · [Broken control](doublepass-control.csv) · [Rates](doublepass-series.csv) · [Replay](README.md#replay)

Put a delay in one arm of an interferometer. At random choose one traversal of the delay or two in series. On short runs ask if **both** outputs exceed a low energy threshold. On long runs ask if the minus output alone exceeds a higher one.

If an arbitrary random wave enters one port and the meters faithfully report integrated wave energies, the second event cannot be more common than the first at the thresholds below. The predicted difference for ordinary weak coherent light read by photon counters is about **47 percentage points** in the opposite direction.

![Ordinary counting predicts the long minus event much more often than a short coincidence. This can also occur in a stochastic classical readout](doublepass.png)

The size of this gap is easy to misinterpret. The same counting prediction follows by putting independent Poisson detectors on the classical output intensities. The comparison tests the identification of a continuous wave's energy with every individual reading. It cannot distinguish quantum mechanics from ordinary semiclassical photodetection of coherent light.

## A deterministic inequality followed by randomization

Let $f$ be any finite-energy input, the other port empty. Let the arm be a linear contraction $U$ in the energy norm. Assume matched balanced mixing, and exactly $U^2$ on the repeated route. Define
$$
 f_\pm=(I\pm U)f/2,\qquad g_-=(I-U^2)f/2 .
$$
The reference arm in these coordinates is the identity. Direct multiplication gives
$$
 g_-=(I+U) f_-=(I-U) f_+,\qquad
 \|g_-\|^2\le4\min(\|f_+\|^2,\|f_-\|^2).
$$
The factor four is sharp by a monochromatic phase approaching zero on one arm. For a true delay it is the double-angle formula. Dispersion, mode mixing and even loss in the repeated map are permitted. Independent injections, arbitrary path mismatch or another field at the empty port require a separate bound.

Allow a measured energy to be between $e^{-\gamma}$ and $e^\gamma$ times the corresponding integrated energy. If $H\ge4e^{2\gamma}L$, then a long minus reading above $H$ implies both short readings would exceed $L$ for the same input. This implication holds even for worst-case bounded errors. The incident field may fluctuate arbitrarily in energy, phase or spectrum. Provided its law is independent of the setting, integration gives
$$
 D=\Pr_{\rm long}(Y_->H)-\Pr_{\rm short}(Y_+>L,\ Y_->L)\le0 . \tag{1}
$$
No launch has to be used twice. The proof uses the same underlying ensemble in the two random subsamples. No independence of the outputs is assumed. Take $\gamma=0.02$, $H=0.85$, $L=0.18$. These values leave slack since $4e^{0.04}L<0.75$.

## Identical optics with different energy records

Use unit action per mark and a pulse uniform in its action density on $[1,1.2]$ in fixed angular frequency units. At delay $t$ the minus probability per excitation is
$$
 p(t)=[1-\cos(1.1t)\operatorname{sinc}(0.1t)]/2,\qquad \operatorname{sinc} x=\sin x/x.
$$
For $\tau=\pi/2.2$ and $2\tau$ these are $1/2$ and $0.99323042$. Each registered excitation exceeds either energy threshold even with the stated gain error. This is a separate prepared example, not an assumption about the random waves in (1).

Let the incident number generating function be $G$, with identical incident mode for all excitations. Take equal independent efficiency $\eta$, dark or false-threshold probability $b$ per port and launch gate, and independent ports for false readings. Denote the probabilities that plus, minus or both ports are quiet by
$$
 A=(1-b)G(1-\eta(1-p)),\quad B=(1-b)G(1-\eta p),\quad Z=(1-b)^2G(1-\eta).
$$
The four probabilities are $Z,B-Z,A-Z,1-A-B+Z$ for none, plus only, minus only and both. Equation (1) uses $1-B$ in the long setting and $1-A-B+Z$ in the short. This is the ordinary quantum result by expanding one occupied mode through the two-port unitary with loss. For coherent light $G(x)=\exp[\mu(x-1)]$. A second implementation uses a classical intensity and independent Poisson detector triggers with the corresponding rates. The same formulas follow exactly for this input. A pulse with number law $G(x)=0.02+0.95x+0.03x^2$ is a separate, imperfect one-excitation source.

| Source | Efficiency and false probability | Long minus | Short both | Difference |
|---|---|---:|---:|---:|
| Coherent, $\mu=1$ | 1, 0 | 0.62962 | 0.15482 | 0.47480 |
| Coherent, $\mu=1$ | 0.85, 0.001 | 0.57055 | 0.12033 | 0.45022 |
| Imperfect single | 1, 0 | 0.97357 | 0.01500 | 0.95857 |
| Imperfect single | 0.85, 0.001 | 0.83147 | 0.01166 | 0.81981 |

These results do not directly follow from a law of the **sum** alone. They additionally use the specified joint port readout. In particular the stochastic detector can report zero even on a positive wave. An avalanche powered by its own supply can give a large response to a tiny incident energy. A classical field with that detector need not obey (1).

## How to challenge the interpretation

Use a single apparatus with random settings, matched reference latency and an independently measured transfer on both traversals. Gate all the pulse including the latest echo. Define coincidences by the same tagged launch, with a common gate long enough for both paths and launch spacing longer than the calibrated recovery time. Record both timestamps, invalids, loss and uneven gates. Allow unclassified events to count against a claimed positive violation. Check arm-dependent losses, switching transients, false hits, multiphoton contamination and settings correlated with the source. An input confined to the intended mode must be verified. Independent gain calibration on bright waves cannot itself establish faithful energy readout on faint ones.

For 20,000 independent launches per setting, a difference above 0.05 with combined bias at most 0.015 has one-sided false rejection bound $\exp[-20000(0.035)^2]$ under (1). Multiplying by ten covers eight scheduled coherent cases and two imperfect-source cases if all used as primary checks. A positive result would challenge the **joint premises** of (1). An ordinary click test would mainly expose the readout difference. The [existing anticorrelation experiments](doublepass-protocol.md) used different observables. None is claimed to have measured this statistic.

Run **python3 -B doublepass.py**. [Band quadrature](doublepass-steps.csv) and direct complex amplitudes agree to $10^{-8}$. The [count tables](doublepass-data.csv) include all four outcomes, mean counts 0.25, 1, 2 and 6, seed 64007 and an independent Poisson implementation. [Random multimode controls](doublepass-control.csv) tested 20,000 waves each through dispersive and lossy repeated maps. Neither had a forbidden event. Replacing the long map by $-I$ with short map $I$ gave a forbidden fraction 0.677. The [curves](doublepass-series.csv) are calculated probabilities. This comparison leaves arbitrary discarded energy in the two meters as a major loophole.

# 37C · What a compensated reference would measure

[Picture](calibrate.md) · [Proof](calibrate-proof.md) · [Protocol](calibrate-protocol.md) · [Solver](calibrate.py) · [Plot](calibrate_plot.py)

## Primary comparison

Prepare a single excitation before the modeled readout loss. Apply a reference $u$ drawn independently on each trial from the circular Gaussian $e^{-|u|^2}d^2u/\pi$ in measured units. The physical drive acts on the incident wave with $M=\operatorname{diag}(2,1/2)$. Use a final receiver of power transmission $a=.5$. In this convention a reference of measured amplitude $u$ is $u/\sqrt a$ before loss. Compare subtracting the mapped amplitude $Mu$ at the output with leaving it in place. Record one binary outcome per prepared trial. Include every offset, including large ones. Record any herald, missing gate, clipping or recovery failure and bound the effect on the count.

For the quantum comparator let $\beta$ be the *residual* fraction of $Mu$ after compensation. Write $C=MM^T$ and $A=(2-a)I+(a+2\beta^2)C$. In scan Fourier coordinates the single excitation supplies a factor $1-a k^TCk/4$ multiplying $e^{-k^TAk/8}$. This follows by Fourier transformation of $|z|^2G(z)$, applying the displacement and stretch rule to the attenuated input, and averaging the residual reference. At zero the probability is

$$
p_\beta=\frac{2}{\sqrt{\det A}}\left(1-a\,\operatorname{tr}(CA^{-1})\right).
$$

* **Compensated**, $\beta=0$, gives .29490211. **Uncompensated**, $\beta=1$, gives .31041743. The effect is 1.55 percentage points. At $\beta=.5$ the probability is .36419012. The dependence is nonmonotone. This comparison cannot estimate an unknown compensation error uniquely.
* [Predeclared decision](calibrate-test.csv). For one unknown configuration, below .30265977 select compensated and above it select uncompensated, with a tie inconclusive. For independent launches, absolute bias at most .003 per candidate and gap $d=.01551533$ the one-sided Hoeffding count is $\lceil\log(100)/(2(d/2-.003)^2)\rceil=101{,}726$ using the unrounded values. Risk at most .01 per direction. All other variants are diagnostics. Calibration trials and failed source preparations are additional costs.
* Verify the input occupation distribution, loss, gain, pulse mode, reference offset statistics, relative phase and driver range separately. At $\beta=.1$ the predicted change from perfect compensation is already .00701, outside the allowance. Include imperfect source preparation, dark events and censoring in the bias. An uncalibrated drift or failure of independence invalidates the design. A result favoring one controller disfavours the other under the stated model. Neither direction establishes a difference from ordinary quantum mechanics.

## Independent calculations

Run calibrate.py and calibrate_plot.py as in [Replay](README.md#replay). No stochastic sampling. All tolerances below are absolute.

1. [Direct number calculation](calibrate-cut.csv) exponentiates the truncated ordinary squeeze generator on occupation one and weights output $n$ by $(1-a)^n$ when no residual displacement remains. Gain 3 and half transmission give .142293 at cutoff eight, versus .140283 after convergence. Check the probability in the last four basis entries separately. At cutoff 32 the quiet error is already below $2\times10^{-10}$ while the last four still hold .00394. A small error in this readout is a poor certificate for the whole state.
2. [Two integrations](calibrate-data.csv) independently average the recovered displaced scan over reference coordinates and propagate the signed Wigner density $(x^2+p^2-1)e^{-(x^2+p^2)/2}/(2\pi)$ through the drive with Gaussian bath and jitter. The latter integrates the vacuum overlap after averaging the bath. Gauss–Hermite grids up to 256 nodes per input coordinate and 1024 per reference coordinate agree with the formula within $10^{-8}$ including gains 1.3 and 3. Grid and occupation refinements are separate. The signed integrand is a numerical tool, not a sampling probability.
3. [Exceptional setting](calibrate-null.csv). For the artificial device in the proof, choose a uniform midpoint grid on $[-.5,.5]^2$. Odd grids of side $n$ hit zero once and give corrected silence $4e^{-4}/n^2$. Even grids miss it. A continuous distribution gives zero, whereas a 1% atom at zero gives $.04e^{-4}$. This test does not model a physical oscillator.
4. [Instability](calibrate-blur.csv). Compare the bounded probabilities $.5\pm.2\cos(\omega x)$ after smoothing. The contrast at zero is $.4 e^{-\omega^2/4}$. At $\omega=10$ this is $5.56\times10^{-12}$ although the raw contrast is .4. The high-frequency rows retain numerical noise near machine precision and have no relative-accuracy guarantee. This is a test of arbitrary bounded responses. Stronger channel assumptions can exclude them.

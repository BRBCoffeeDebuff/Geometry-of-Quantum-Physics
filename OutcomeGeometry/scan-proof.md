# 35D · Integrate the mean energy difference over the delay

[Physical example](scan.md) · [Earlier results and design](scan-protocol.md)

## Two measurements with different readouts

Use a finite action measure $d\mu(\omega)$ on positive angular frequencies in units of $\hbar$, with $\int\omega\,d\mu<\infty$. Adopt the positive exponential for the comparison. A positive physical delay with the opposite convention reverses the signed phase. Swap the analyzer sign accordingly. Remove the path-independent vacuum energy.

In a *calibration*, split the input equally with vacuum. Advance the phase of one arm by $\omega s$ at frequency $\omega$ and recombine with the same real balanced splitter. Output amplitudes are multiplied by $(1\pm e^{i\omega s})/2$. For any state of the input mode family the mean occupation measure transforms by their absolute squares. Thus the mean above-vacuum energies obey

$$
 E_\pm(s)=\frac{\hbar}{2}\int\omega(1\pm\cos\omega s)d\mu,\qquad
 E_+(s)+E_-(s)=E .
$$

Here $\mu$ denotes mean occupation, not necessarily a coherent label. Orthogonal spectral modes add under total energy measurement. Cross terms with the independent empty input vanish. Using two whole input copies instead would require a different normalization and a calibrated relative phase. Define

$$
 S(t)=\frac1\hbar\int_0^t[E_+(s)-E_-(s)]\,ds
      =\int\sin(\omega t)d\mu .
$$

Interchange of integration follows from finite energy. In the same geometry $D^2(t)=2\int(1-\cos\omega t)d\mu$ is four times the mean number at the minus output. This interpretation needs a count or action calibration as well as the energy difference. In a broadband pulse the two have different frequency weights. On a coherent wave $D^2$ is also the minimum sheet cost of the difference. Thus on this family a distance at the endpoint and a signed integral of energy readings **inside** the interval suffice.

In a *separate test* the input state $\rho$ undergoes the unitary $U=e^{iHt/\hbar}$ conditioned on the second branch of a balanced control. The quarter-turn plus outcome has probability

$$
 P_+=\tfrac12(1+\operatorname{Im}G),\qquad G=\operatorname{Tr}(\rho U).
$$

This follows by expanding the effect of $(I-iU)/2$. The same overlap is obtained when a pure coherent pointer is attached in its initial or advanced state, with the corresponding controlled phases. For a coherent state or any state with the same total energy histogram,

$$
 G=\exp\left(\int(e^{i\omega t}-1)d\mu\right)
   =\exp[-D^2(t)/2+iS(t)]
$$

provided $\mu$ is the spectrum giving that histogram as well as the measured occupation spectrum. Independent Poisson mode numbers give this identity by their generating function. More generally the necessary and sufficient statement for equality at **all** times is precisely the compound Poisson energy distribution with that measure, by uniqueness of characteristic functions. This does not require independent microscopic emission events. Nor does a match certify a pure state. Standard photon statistics or [the saturation argument of 33V](../ActionScale/spectrum-proof.md) must supply this extra premise.

This calculation specializes [Yang et al., Eqs. 3–4](scan-protocol.md). At depth $u\ge0$ replace $e^{i\omega t}$ by $e^{i\omega t-\omega u}$ in the exponent. The negative inward derivative of the log modulus at the edge is exactly the energy difference divided by $\hbar$. Here the coherent exponential has no zeros. No imaginary-time experiment or exponential high-frequency moment is needed. The orientation follows from the positive exponential. This also gives a boundary reading of the area rule in [35B](delays-proof.md).

## What fails with the same mean

One tone with mean one always gives $(E_+-E_-)/(\hbar\Omega)=\cos(\Omega s)$. At $\Omega t=\pi/2$, $G=\mathbb E i^N$. A Poisson law of mean one gives $e^{-1+i}$, definite one gives $i$, and a balanced mixture of zero and two gives zero. The shared inferred $D^2=2$ and $S=1$ therefore have different operational meaning on these preparations. A phase-averaged Poisson source is indistinguishable by this test from its coherent counterpart. A genuine classical wave determines the calibration trace but supplies no quantum control-qubit readout law by itself. Conversely a fully calibrated energy histogram already predicts $G$ directly without the scan. The scan offers simplicity when the coherent law is justified.

## Delays and uncertainty

Let $g(s)=(E_+(s)-E_-(s))/\hbar$ and $t>0$.

* If $\omega\le W$, then $|g'(s)|\le WE/\hbar$. A uniform midpoint sum with $n$ panels has worst-case error at most $WEt^2/(4n\hbar)$ by integrating the Lipschitz bound on each panel. For the full measured trace an absolute error at most $\delta$ in the energy difference gives at most $t\delta/\hbar$ radians error. These are finite-precision, local estimates.
* Without bandwidth control put all the energy at $\omega=2\pi n/t$. The true integral vanishes. The $n$ left endpoints return $Et/\hbar$, the midpoints its negative. Different spectra are used against different grid sizes. This does not contradict convergence for a fixed integrable input.
* Let $U$ be uniform on $[0,t]$. The single-shot statistic $Z=t(\mathcal E_+-\mathcal E_-)/\hbar$ at this random delay has expectation $S(t)$. Here the calligraphic quantities are measured energies. For ideal coherent photon resolution conditional variance is $t^2\int\omega^2d\mu$ by independent Poisson counts and lossless splitting. Add $t^2\operatorname{Var}[g(U)]$ for the delay variation. Average independent shots. The variance of that mean decreases by the number of shots. Finite energy alone does not give finite shot variance. If frequencies above $W$ can be excluded, omitted phase is at most $E/(\hbar W)$, and single-shot variance is at most $t^2[WE/\hbar+(E/\hbar)^2]$. This assumes independently characterized rejection and delay-independent responses. The area uses integrated calibrated energies above the vacuum, not a threshold click.
* The separate control test has bounded binary scores. With gap $\Delta$ and total difference bias .01, the [one primary design](scan-test.csv) uses $\lceil\log(100)/(\Delta/2-.01)^2\rceil$ launches per source by Hoeffding. This number excludes the additional cost of certifying the inputs and controls.

## Verification

[Solver](scan.py) · [Number states](scan-data.csv) · [Plot script](scan_plot.py) · [Analyzer sweep](scan-curve.csv) · [Power traces](scan-power.csv) · [Discrete spectra](scan-grid.csv) · [Continuous spectra](scan-band.csv) · [Alias](scan-alias.csv) · [Sampling](scan-sampled.csv)

The code multiplies the two splitter matrices and a diagonal translation at each quadrature point. A separate 32-level calculation propagates the controlled number phases. The Poisson tail at mean one above the cutoff is less than $2\times10^{-36}$ by the ratio of successive terms. The delay and spectral quadratures are refined separately. For both 35C spectra a cutoff of 384 and 128 delay nodes suffice to match the independent time-domain phase within $10^{-7}$. The angular units correspond to inverse window lengths. At zero delay and in vacuum the plus probability is one half. Seed 350041 tests independently randomized delays and counts. At 100,000 simulated launches the expected standard errors of the two clock phases are .01137 and .01121 radians. These are sampling uncertainties for the synthetic model and are much larger than the deterministic grid discrepancies.

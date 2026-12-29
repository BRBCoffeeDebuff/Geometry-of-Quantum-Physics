# 40S · A check on an empty converter

[Reader](earlyshare.md) · [Prior work and design](earlyshare-protocol.md) · [Theorem](earlyshare-proof.md)

## Worked example

Use the previous [energy-preserving column](chirplimit-check.md), no extra delay. Write $g_j(\omega)=\omega^{j/2}e^{-\omega/2}/\sqrt{j!}$ on $\omega>0$, $j=0,1,2$. The source is $g_1$. The joint pair is exactly $g_0(x)g_0(y)$ since the factor $\sqrt{x+y}$ cancels the share Jacobian. Each output has mean frequency one. The input has mean two. The arrival densities are squared Fourier amplitudes. For energy, multiply by the square root of frequency before transforming and divide the integrated energy by the incident mean two. Thus arrival changes from $g_1$ to $g_0$, whereas combined normalized energy changes from $g_2$ to $g_1$.

By the gamma integral, the density of $g_j$ is $\Gamma(1+j/2)^2/[2\pi j!(t^2+1/4)^{1+j/2}]$. Its primitive from the remote past is
$$
F_0(t)=1/2+\arctan(2t)/\pi,\quad
F_1(t)=1/2+t/(2\sqrt{t^2+1/4}),\quad
F_2(t)=F_0(t)+2t/(\pi(1+4t^2)).
$$
All run from zero to one with midpoint one half. At $-0.5$ the timing excess is 0.103553 and the mean energy excess 0.055602 of the total. In physical units this would require a deficit of at least $0.11120\,\hbar\Omega$ for that packet in a ledger using the stated quantum action. A single output carries half the outgoing energy. Discarding the frequency weight in the flux calculation would give the timing excess instead.

A fixed delay $D$ replaces outgoing $F_j(t)$ by $F_j(t-D)$. For $D=1$ the arrival difference at $-0.5$ falls to $-0.04403$, but at the held-out cutoff $-3$ it is $+0.03278$. Indeed $F_0(-s-D)/F_1(-s)\sim4s/\pi$ for fixed $D$ and large $s$, even as both probabilities vanish. The ratio in the general proof need not correspond to an easy experiment.

## Proposed single test

Use a programmable wave implementation to check the predicted amplitude distributions. A photon test additionally requires a source with the stated spectrum, an actual energy-conserving conversion and calibrated canonical arrival instruments. Compare independently randomized equal groups, with either a matched bypass or the device. Set zero by an external time reference. Match the free paths, clock units and response. Count a valid early first-arm arrival during $[-10,-0.5]$ once per launch. Do not require a second-arm click. Record that arm, all misses, dark, late and ambiguous or extra events separately. The target preparations have at most one excitation per arm. Invalid first-arm records score zero. Establish the efficiency, response dispersion, cutoff errors, multiphoton contamination, dead time, jitter, spectrum of the reference and tails on calibration data. Include uncertainty from distinguishing valid records in the 0.01 absolute budget on the **difference**. Ideal arrival detection is a premise here. Ordinary photodetection with a frequency-dependent response need not implement this clock.

The predicted first-arm pass probability is 0.23409775 against reference 0.14582278. The reference before $-10$ has probability 0.000623831. Certify an upper bound of 0.000624 or recompute the design. The stronger unit-gain rule up to $-0.5$ forces the window difference to be at most this upper bound, even if the entire earlier output is unknown. Use the conservative alternative 0.088274 rounded down. With 4,026 independent launches in **each** group, reject that rule if the converted group has at least **179 more early records**. The midpoint is 0.044449, leaving slack 0.033825 after bias. Hoeffding on two independent sample means gives $\exp(-4026\cdot0.033825^2)<0.01$ per one-sided error, conditional on calibration. Power assumes the specified converted waveform and adequate collection. A low result can exclude that waveform under those conditions. No secondary cutoffs enter the test.

Independent calibration is demanding. A common 90% efficiency already uses about 0.00883 of the bias budget at the alternative. A one-sided upper limit on the reference tail with a small guard margin can cost far more than the primary experiment. No experiment was run. This test addresses one finite inequality, not faster-than-light signaling or a universal law of passivity.

## Reproduction

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/earlyshare.py
python3 -B OpticalStates/earlyshare_plot.py
~~~

From the root, Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic. Six tables and one figure matched byte for byte in a disposable directory.

* [Analytic checks and controls](earlyshare-data.csv) use independent integration of each time density on the half-line. A whole transfer to the first arm matches the input without delay. Transfer entirely to the second leaves zero on the first. Both differ from a shared pair.
* [Propagation](earlyshare-grid.csv) constructs the pair from the incident spectrum on a two-dimensional frequency grid. It Fourier transforms one coordinate and integrates the spectator. Separate quadratures check the single-pulse formulas. Resolution is given per unit interval in square root frequency. A coarse grid can conserve norm to $10^{-12}$ yet miss a gate by more than 0.07. The finest tests meet $10^{-6}$ while varying frequency range, frequency order and time order. Quadrature points are not trials.
* [Apertures](earlyshare-window.csv), [fixed-delay tails](earlyshare-delay.csv), [curves](earlyshare-curve.csv) and [cut](earlyshare-test.csv) separate the window error from clock changes, propagation error and sampling.

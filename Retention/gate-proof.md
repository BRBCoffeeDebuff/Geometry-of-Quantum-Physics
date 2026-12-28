# 31B · Sharp deadlines for a delayed difference

[Explanation](gate.md) · [Prior work](gate-protocol.md) · [Code](gate.py)

## Assumptions and claim

Two lossless balanced splitters, a vacant spare, no dispersion or mode conversion, and a difference of travel times $d>0$. Take zero time at the earliest direct arrival. Let $x\in L^2(\mathbb R)$ have unit norm and support in $[0,W)$ with $0<W<\infty$. Units of x are the square root of normalized energy per time. The phase $\phi$ is constant in radians and includes the carrier delay. The registered complex amplitudes are

$$
y_\pm(t)=\tfrac12(x(t)\pm e^{i\phi}x(t-d)).
$$

These follow from the two splitter matrices. Their integrated energies sum to one by the parallelogram identity. The result is classical. It also applies to a normalized one-photon envelope for ideal time and port probabilities with this passive instrument and quantum measurement rule. No per-trial division of photon energy follows.

For a gate $[0,H)$ let $m(H)$ be the infimum over x of $\int_0^H |y_-(t)|^2dt$. Let $N=\lceil W/d\rceil$. Then

$$
m(H)=
\begin{cases}
0 & 0\le H<W,\\
\sin^2\!\big(\pi/(4N+2)\big)& W\le H<W+d,\\
\sin^2\!\big(\pi/(2N+2)\big)& H\ge W+d.
\end{cases}
$$

In every case a minimizing envelope exists. These formulas use the [known summation matrix spectrum and full autocorrelation bound](gate-protocol.md). The following proof handles the continuously varying gate, including noninteger ratios. No pointwise bandwidth constraint is used.

## Proof

For $H<W$, put all the input after H. Otherwise split times into $t=r+jd$ with $0\le r<d$ and integer j. At fixed r remove the phase by $u_j=e^{-ij\phi}x(r+jd)$. There are n consecutive allowed sites $j=0,\ldots,n-1$ with $n\le N$. Ignore empty chains. The norm is the integral over r of the sum of $|u_j|^2$. Four times the measured energy integrates

$$
\sum_{j=0}^{n-1}|u_j-u_{j-1}|^2+
{\bf1}_{r+nd<H}|u_{n-1}|^2,\qquad u_{-1}=0 .
$$

The last term is the trailing echo. The quadratic matrix has diagonal 2 and off-diagonals −1, with the final diagonal reduced to 1 if the echo is missing. The recurrence has eigenvectors $u_j=\sin((j+1)\theta)$ with eigenvalues $2-2\cos\theta$. The two right boundary conditions are $u_n=0$ with echo and $u_n=u_{n-1}$ without it. In the first case the n roots in $(0,\pi)$ are $k\pi/(n+1)$, and in the second $(2k-1)\pi/(2n+1)$ for $k=1,\ldots,n$. They exhaust both spectra, including n = 1. The smallest eigenvalue divided by four decreases with n in each case. Losing the echo lowers it.

The longest chains occur for $0\le r<R=W-(N-1)d$ with $0<R\le d$. If $H<W+d$, there is a positive-length subset $\max(0,H-Nd)\le r<R$ of these on which the echo is missing. If $H\ge W+d$ all echoes are included almost everywhere. This proves the lower bound after integration. Multiply the minimizing sine vector on the appropriate longest-chain subset by any normalized square-integrable function of r there, restore the phase and normalize. Equality follows. Zero-measure endpoints cannot add another site. In particular a fractional last delay does not count as merely a fractional component of a worst-case pulse.

With both exits measured the pointwise energy sum is $(|x(t)|^2+|x(t-d)|^2)/2$. The corresponding floors are 0, 1/2 and 1 in the same regimes. For both observations the first deadline guaranteeing any positive fraction is W. No inference about the path of an individual photon is required.

## Limits and controls

* For $0<W\le d$ the copies have disjoint support up to null sets. The one-port values reduce to 1/4 and 1/2. For large N the late floor decreases as $\pi^2/(4N^2)$. A small value is a noise-amplification problem when dividing a measured energy by the guarantee. At $d=0$ both waves coincide and the complete difference fraction is $\sin^2(\phi/2)$. Optimizing over unrestricted envelopes need not commute with the equal-delay limit.
* With two independent inputs, arrange a fast arm waveform f delayed by d relative to the slow arm's initial waveform. Match the phase so both arriving fields coincide. The inverse of the first splitter prepares this with a nonempty spare. The difference exit is then exactly dark, even with unequal paths. The [control table](gate-controls.csv) includes this case, port exchange, either arm blocked with the absorbed half accounted for, and zero delay.
* Hard support excludes exact positive-frequency optical fields in a continuum. This is an envelope model. The inequality remains a valid lower bound on any smaller class obeying that support, but the minimizers may be disallowed. Without a verified window, one cannot infer the same guarantee for a carrier with tails. With a fixed waveform the effect of closing the gate changes continuously. No jump for a physical fixed pulse is predicted. A clock shift can matter catastrophically for a guarantee over unknown shapes.
* Observation of the difference power only certifies a bound on energy in the assumed incident space. It cannot account for an orthogonal polarization or an unmonitored [chamber](pad.md). Measuring relative phase using a holographic reference in this output would still be blind to an identically zero field.

## Test and replay

For W = 3d, direct gate H = 3d, prepare three copies of a short, well-resolved shape with relative amplitudes given by the first column of the no-echo sine basis and zero relative phase after path correction. Use a linear wave apparatus with separately measured launch energies. Record time-resolved power at both outputs and every missed or clipped gate. Integrate the watched port in the first three slots relative to the initial energy. No normalization on successful returns. Bound the score in [0,1] and charge any clipping, bandwidth error, faults or lost trials to the independent .010 absolute budget on its mean. Calibrate phase, pulse overlap, arm attenuation, the response kernel, gate timing, power-meter linearity and adjacent-pulse memory. Check the two paths separately and interchange exit phases. Do not infer a small overlap error just from a large nominal delay.

For independent equiprobable routing and balanced exit without interference the near contribution alone is .25. For this particular input adding the delayed share gives .3642165. The coherent value is .0495156. The shortest-only route with a balanced exit would give .50. The [frozen comparison](gate-test.csv) rejects the first null for a sample mean below .15 in 512 independent launches. Hoeffding bounds with adverse .010 yield size at most .000250 and power above .99977 at the wave forecast. This tests the specified route models. It does not separate ordinary wave optics from quantum mechanics. The [simulations](gate-sample.csv) use ideal one-photon probabilities as an independent example of a bounded score, with no loss or background. The proposed experiment uses analog power, avoiding a count-conversion premise.

Run gate.py and gate_plot.py per the [replay guide](README.md#replay). [132 calculations](gate-data.csv) compare the analytic result with a directly assembled, gate-restricted impulse-response matrix at 8 and 24 cells per delay, including the two held-out widths and phase. The largest discrepancy is below $1.2\times10^{-15}$ for the smallest eigenvalues. Separate propagation sends a minimizing and random pulse through the splitters, seed 3102002, checking energy and the inequality to $10^{-9}$. [Slot values](gate-slots.csv) use the same optical propagation. Counts at 512 and 32,768 simulated trials, seed 3102001, meet all eight simultaneous 99% Hoeffding bands. Time refinement and sampling are unrelated.

**Failed grid.** At W = 3d, $H/d=4-1/128$, 8, 16 and 32 cells per delay return the **wrong** late floor .14645. No sampled midpoint sees the missing interval. At 64, 128 and 256 cells the smallest value is .04952 as predicted. At 64 the last midpoint is exactly at the excluded boundary. [Keep the full comparison](gate-edge.csv). Finer samples are evidence about that example. The residue argument establishes the result for arbitrarily narrow unsampled gaps.

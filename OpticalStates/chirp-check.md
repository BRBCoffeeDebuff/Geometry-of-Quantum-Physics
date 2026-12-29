# 39B · The cost in time

[Reader](chirp.md) · [Prior work and frozen comparison](chirp-protocol.md) · [Proof](chirp-proof.md)

## Calculated rates

Use $F=\log(2)/(2\pi)$, $W=1/2$ and $T=F/g^2$ in the units of [38Z](unwrapped-proof.md). Take one photon, start the receiver in the band and measure final photon number and kinetic momentum. Every launch counts. No offsets are used to program the control on individual runs.

| Inverse strength | Duration | Sweep across band | Fixed pitch | Sweep shifted up | Sweep widened | Matched left edge |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 7.06 | 39.77% | 41.84% | 35.45% | 37.33% | 18.52% |
| 16 | 28.24 | 43.34% | 20.46% | 38.27% | 41.42% | 19.07% |
| 32 | 112.97 | 46.47% | 8.75% | 36.69% | 44.14% | 14.08% |
| 64 | 451.86 | 48.31% | 5.40% | 37.44% | 45.19% | 14.31% |
| 128 | 1807.45 | 49.16% | 2.68% | 37.48% | 45.88% | 14.21% |
| Limit | Diverges | 50% | 0 | 37.5% | 50% | 14.64% |

Only the last column uses a specified offset. For the wider sweep the offset margin is $\sqrt{g/8}$ on each side. For the shifted sweep the displacement is $1/8$. The [full data](chirp-data.csv) separate no step and backward steps. At strength 1/128 a fixed pitch still gives 99.97% at the center, a poor guide to its average. The shortest fixed pitch beats the matched sweep on average. The proof gives no finite-duration ranking. A zero exchange gives zero success.

## Proposed test

In the [calibrated setup](band-check.md) compare the matched sweep with the fixed pitch at $g=1/32$, common duration $112.96543\,\hbar/E_0$ and independent uniform offsets. Score final zero photons with momentum in the shifted band as a hit. Log the actual waveform, offset, remaining light, receiver momentum, timestamp and missed or ambiguous readings. Use randomized order and fresh preparations. Preserve all trials. Two settings with expected hit rates $a=0.464746$ and $b=0.087524$ give a contrast of 37.72 percentage points. These are conventional quantum predictions for a specified exchange. An analog programmed to evolve the same linear equations reproduces their intensities. A classical click model would need an additional readout law.

With threshold $c=0.30$, total adverse error 0.02 in each probability and $d=\min(a-c,c-b)-0.02$, use [127 independent trials per setting](chirp-test.csv). Reject the pair of predictions if the sweep yields at most 38 possible hits or the fixed pulse at least 39 definite hits. The union of the two tails has probability at most $2e^{-2(127)d^2}<0.0098$ under the specified model and calibration allowance. Count all unresolved trials against rejection. No further significance tests are proposed for the other strengths or edges.

The leading threats are loss of coherence over the longer pulse and bias in the frequency origin. Measure lifetimes, line centers and the offset distribution independently. Check delivered phase, timing, amplitude and pulse area using reference probes, and test counting losses, multiphoton errors and momentum readout on known preparations. Propagate calibration ranges with the time-domain solver. If the total allowance cannot be supported, this risk estimate does not apply. A failed contrast would challenge the finite-time device model and calibration. It could not falsify a mathematical supremum over ideal pulses.

## Independent calculations

[Solver](chirp.py) and [figure](chirp_plot.py) use the [pinned versions](README.md#replay). No random sampling is used.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/chirp.py
python3 -B OpticalStates/chirp_plot.py
~~~

1. **Time.** In the rotating frame the Hamiltonian is linear on every interval. If $A$ and $B$ are the dimensionless constant and linear coefficients of $-i\,dt\,K$ in local time scaled to $[0,1]$, the Taylor terms satisfy $C_0=I$, $C_1=A$, $jC_j=AC_{j-1}+BC_{j-2}$. Work through order 26 with the scalar shift in the code. The field of starting offsets translates one sweep in time, so a single fundamental matrix $V$ suffices for a given speed. Use $V(\lambda_f)V(\lambda_i)^\dagger$ at each pair of endpoints. No crossing formula enters. At fixed pitch use tridiagonal diagonalization.
2. **Truncation.** [Refinements](chirp-time.csv) use five specified offsets at every strength plus 128 quadrature points for the primary strength. At order 12 all three primary sweeps fail the norm check. At order 26 halving the step cap and separately increasing the photon cutoff from 6 to 8 change hit probabilities by less than $7\times10^{-12}$ on the tested offsets. Maximum main norm error below $2.7\times10^{-12}$. This is numerical convergence evidence, separate from the uniform analytic argument.
3. **Independent equation.** [DOP853](chirp-rk.csv) uses the complex drive directly in the bare interaction picture at the same cutoff. Loose tolerance $10^{-7}$ gives probability errors up to $6.25\times10^{-9}$. At $10^{-12}$ they are below $9.4\times10^{-14}$ across the six cases.
4. **Offsets.** [Gauss–Legendre tests](chirp-grid.csv) show that even 512 nodes miss the longest matched pulse by $6.76\times10^{-9}$, outside the target. The 1024 and 2048 node results agree within $10^{-13}$ at that duration. The two finest grids for each of the shorter times agree within $2\times10^{-13}$. The [plot grid](chirp-scan.csv) is separate. Its extrema are sampled values, without a certified continuum error. The theorem gives uniform limiting control without reliance on that grid.

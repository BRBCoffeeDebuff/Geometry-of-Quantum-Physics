# 39A · A test of what the controller knows

[Reader](band.md) · [Proof](band-proof.md) · [Frozen design](band-protocol.md)

## Instrument

Use the [offset rotor and single-mode protocol](unwrapped-check.md), bare energy unit $E_0$, $q$ uniform on $[-1/4,1/4]$, $g=1/32$ and duration $16\pi\hbar/E_0$. Fix a uniformly random offset before every launch. Interleave two arms. In the common arm run the eight-frequency scan in the table below with the offset register disconnected from the pulse generator. In the informed arm program the phase rate $2q$ using that register. Log the actual waveform, offset, photon number, kinetic momentum change, timestamp and missing or ambiguous outcomes. Score every preparation. A hit requires final vacuum and one forward step. This is a proposed engineered comparison. No data were taken.

| Envelope in $v=a e^{-i\phi}$ | Mean hit | Mean backward motion event | Notes |
|---|---:|---:|---|
| Constant | 12.436% | 0.098% | 38Z reference |
| Change sign at half time | 18.226% | 0.281% | Keep $\phi=0$ |
| $\dot\phi=1/4$ | 12.178% | 0.076% | Move the peak |
| Eight-rate scan | 24.023% | 0.121% | Use twice the midpoints of eight equal offset bins in increasing order |
| Reverse scan | 24.037% | 0.107% | Held out |
| Scan in twice the time | 42.654% | 0.114% | Held out, doubles $F$, new ceiling 46.04% |
| Use the offset | 99.927% | 0.049% | Different envelope per offset |
| Drive off | 0 | 0 | Zero fluence |

Each scan uses equal durations and continuous phase. The sign flip uses a jump of the signed amplitude. [Full statistics](band-data.csv) include no-step records and the [offset profiles](band-scan.csv) resolve the peaks. The same uniform preparation and link law enter the conventional unitary calculation. Restricting to two states predicts identical forward and reverse rates by transposition and two-state unitarity. The full calculation resolves a difference of 0.0001413. The proposed coarse test cannot resolve that small effect.

## Predeclared decision

For the common arm the ceiling is $1-\exp(-\pi F/W)=0.2653971$ at $F=\pi/64$, $W=1/2$. For the informed arm the unitary model gives 0.9992682. With $b=0.02$ and midpoint-independent threshold $c=0.60$, set $d=\min(c-0.2653971,0.9992682-c)-b$. [27 independent launches per arm](band-test.csv) give $2e^{-2(27)d^2}<0.0096$. Challenge the specified experiment at 17 or more common hits or 16 or fewer informed hits. For ambiguous records use the least favorable counts (definite common hits and all possible informed hits). There is one family of two decisions. Diagnostic rows entail no extra inferential claims.

The principal risk is hidden offset dependence of the actual pulse, including feedback through the device. Audit the control path, independently probe the delivered wave at each offset, and bound deviations from one common envelope. A systematic offset error especially damages the informed control. Check the momentum scale by independent spectroscopy, number standards and ring readout by calibration launches, loss and drift by interleaved references. Include nonuniform sampling, pulse errors and all calibration uncertainty in the 0.02 allowance. For example, total variation of the offset law bounds the probability bias from that law and a fluence upper bound can be inserted directly in the ceiling. If no such total allowance is supported, do not apply the stated risk. Excess common hits can reject the specified isolated ladder or common control. A low informed rate tests its calibration and dynamics. Neither would by itself reject quantum mechanics.

## Reproduce and inspect failures

Use the [pinned versions](README.md#replay). All calculations are deterministic.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/band.py
python3 -B OpticalStates/band_plot.py
~~~

* [Main solver](band.py) multiplies exact segment propagators in a frame following the phase. Maximum two-column orthogonality residual below $9\times10^{-15}$. The analytic ceiling only checks the results. The separate [time integration](band-rk.csv) evolves the bare interaction picture under the complex pulse at common cutoff $n=5$. Coarse relative tolerance $10^{-7}$ misses the target with probability errors up to $1.82\times10^{-9}$. At $10^{-12}$ they are below $5.6\times10^{-15}$ and the state errors below $1.8\times10^{-14}$.
* [Refinements](band-grid.csv) compare to 256 Gauss–Legendre nodes and $n\le12$. At 8, 16, 32 and 64 nodes the largest mean hit discrepancies are 0.1285, 0.02722, $3.70\times10^{-7}$ and $6.12\times10^{-12}$ or less. At 128 nodes the maximum drops below $1.2\times10^{-15}$. Raising the cutoff to 16 changes means by less than $3.4\times10^{-16}$.
* The 128 and 256 node estimates of the **log** integral differ by up to 0.003701 despite agreement on mean hits. Narrow near-perfect transfers cause sharp log peaks. Keep the 256-node values with suffix **coarse**. [Adaptive integration](band-log.csv) with breaks at $-1/8,0,1/8$ gives 0.145939 for the flat hit log and 0.150154 for the return log, both over the band alone. The whole-line budget is 0.154213. Adaptive tolerances $10^{-6}$ and $10^{-10}$ agree here to within $10^{-11}$. The off-state residual is roundoff.
* [Continuation to imaginary offset](band-vertical.csv) independently exponentiates the dissipative matrices. At $y=1024$ the three estimates of $-2y\log|A(iy)|$ are within $1.5\times10^{-6}$ of $F$. This tests an asymptotic trend, with finite-$y$ correction. The whole-line bound is analytic. No finite scan or grid is a set of independent experimental trials.

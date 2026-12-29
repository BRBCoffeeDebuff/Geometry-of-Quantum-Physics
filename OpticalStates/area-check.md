# 36N · How to test for a missed optical mode

[Start here](area.md) · [Proof](area-proof.md) · [Design and sources](area-protocol.md) · [Replay](README.md#replay)

## A small diagnostic

Prepare one excitation shared between two orthogonal modes at the same frequency, with probability $1-h$ in the displaced mode. A wideband on/off detector accepts both modes with equal independent efficiency $\eta$ and dark-gate probability $d$. The reference power $t$ is in blank-calibrated units **at the detected plane**, with the coherent reference amplitude reduced by the same optical efficiency. Thus the exact standard model gives
$$
P_0(t)=(1-d)e^{-t}[(1-\eta)+\eta(1-h)t].
$$
A lost excitation permits a blank response. A surviving but unmatched one forbids it. Ordinary loss with $h=0$ changes the shape but leaves the area one after the dark correction. A hidden component changes that corrected area to $1-\eta h$. If efficiencies differ between the two modes, recalibrate or replace this model.

Choose $t=1$ to separate overlap from common loss. An input aligned with the reference gives probability .36784265 at $d=.0001$, independent of $\eta$ in this calibration. At the [predeclared setting](area-test.csv) $h=.30$, $\eta=.95$, the prediction is .26300750. Record a quiet bit per scheduled launch. For 906 independent launches from one blinded preparation use midpoint .31542508, higher favoring alignment and lower favoring the mismatch. At most .002 adverse absolute bias per point gives one-sided Hoeffding error under either model below .01 using the margin $(.36784265-.26300750)/2-.002$. This is a two-point comparison. Data far from both require a fresh check.

Adjust overlap by a known polarization or pulse-shape rotation while retaining both modes inside the gate. Independently characterize their transmission and overlap, the single-excitation source including multiphoton contamination, the reference via vacuum scans, detector linearity, backgrounds, timing window and recovery. Include all missed and ambiguous trials in the error budget. A one-point test determines neither area nor the individual values of $\eta,h$. Different efficiencies or an unknown dark fraction can mimic a deficit. The stated directional risk assumes an independently secured systematic bound. The comparison is an ordinary quantum-optical prediction and an instrument diagnostic. No data have been taken.

## Numerical checks

Run [area.py](area.py) and [area_plot.py](area_plot.py) as in [Replay](README.md#replay). No fitted quantities or seeds. Integration grids are not trials.

* [Radial scans](area-data.csv) contract the displaced blank effect on the vacuum and two single-excitation amplitudes. At cutoff $t=C$ the missing tail is $e^{-C}(c+b(1+C))$, with $c=(1-d)(1-\eta)$ and $b=(1-d)\eta(1-h)$. Independent 48-node Legendre quadrature agrees with the finite integral to $10^{-10}$. The held-out $h=.12$ gives .88 total at unit efficiency. The [deliberately short reconstruction](area-truncation.csv) also illustrates a different error. For a completely aligned number $n$, the area seen up to 8 is the regularized lower incomplete gamma function at $n+1$. It exceeds .996 for one photon but falls to about .00372 at 16 photons. An unbounded tail cannot be certified by the scan alone.
* [Two laboratories](area-remote.csv) use the full joint amplitude for each splitter. Four separate effect products give the four bit probabilities including **both** click events. The columns A_only and B_only indicate only the named port is quiet. Each distribution sums to one and the unconditional A column stays unchanged across five remote settings including two different displacement quadratures, within $10^{-12}$. At a half split, $h=.30$, local setting zero and remote amplitude one, the joint quiet probability is .128758. The event with A quiet and B clicking contributes .371242. The unconditional sum is .5. [Radial and angular integration](area-radial.csv) evaluates the two coherent bras directly, with five angular nodes resolving the only nonconstant Fourier harmonic. At 32 radial nodes and $t\le40$ it matches the infinite-plane expression to $10^{-8}$.
* [Independent Gaussian averaging](area-heat.csv) compares the response of the displaced input with that of a randomized wave. Two real Hermite grids per setting, 2 through 56 nodes, evaluate the two differently shifted integrands. The analytic value for input $e^{-t}(c+bt)$ after heating is $e^{-t/2}[c+b(1/2+t/4)]/2$. Their ratio is $c+b$ wherever positive and the direct checks use absolute errors below $10^{-8}$. For $c=b=0$ use the deterministic blank as the comparator.

The area inference rests on the full curve and the declared family of preparations. One can reduce mismatch by shaping the local reference, resolving the orthogonal component separately or specifying the input space more narrowly. Each choice changes which apparatus is under test.

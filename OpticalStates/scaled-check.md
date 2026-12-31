# 40M · Visibility, resources and controls

[Reader](scaled.md) · [Proof](scaled-proof.md) · [Protocol](scaled-protocol.md) · [Replay](README.md#replay)

## What to measure

Use a wave simulator with a coherent two-path control, an operation multiplying the wave frequency by $a=1.1$, and a clock whose **active evolution duration** can be set coherently in each path. Use a fixed external reference. Hold one path without further relative evolution as needed for simultaneous comparison. Include this hold operation in independent calibration. The case of an always-running common clock is the failed control in the proof. Controlling a clock in this way is a significant extra operation. Cost the frequency conversion, timing, path storage and any switches that hold a generator at zero separately. There is no claim that the setup is passive.

In units of one inverse clock angular frequency, apply the scale and then run for $10\pi$ on one path. Run for $11\pi$ and then apply the scale on the other. The alternative uses the [40I response](tower.md) in an internal oscillator, on input zero with push strength $t=0.5$. Its occupation probabilities are $e^{-t}t^j/j!$. For duration difference $\tau=(a-1)s$, ordinary quantum mechanics gives
$$
z(\tau)=\sum_{j\ge0} e^{-t}\frac{t^j}{j!} e^{-ij\tau}
=\exp[t(e^{-i\tau}-1)].
$$
A classical ensemble of clocks with those same frequencies and weights gives the same normalized fringe. At $\tau=\pi$ this is $e^{-1}$ and at $2\pi$ it is one. For a known oscillator the half-turn comparison is simply parity. Counting its occupation directly is simpler if that readout is already available. This experiment is useful when the free wave would otherwise contribute an unknown phase.

## A small test of cancellation

Randomly interleave 600 launches for each of two path phases separated by a quarter turn, estimating the real and imaginary parts of a common complex fringe with outcomes $\pm1$. Record all launches. Predetermine fair assignments for missing, ambiguous and multiple records, retaining the invalid flags. The proposed null is unit visibility up to an unknown **fixed** phase. Allow 0.02 systematic bias on each mean, equivalent to 0.01 in each plus probability. Reject only when **both** plus counts are between 138 and 462 inclusive. Treat all additional scans as controls. At least one ideal component under the null has magnitude at least $1/\sqrt2$. For independent launches the size is bounded by
$$
\exp[-600(1/\sqrt2-0.02-0.54)^2/2]<0.00152.
$$
At the clock alternative both ideal component magnitudes are at most $e^{-1}$. The summed Hoeffding miss bound is $4\exp[-600(0.54-e^{-1}-0.02)^2/2]<0.00387$. See [calculations](scaled-test.csv). Phase drift between the settings invalidates the fixed phase argument unless included in the budget. No evidence was collected.

Calibrate scale, duration, holding, phase stability, path visibility on a bypass, ability to erase information about the chosen path, loss, stray light, light-induced clock evolution, detector recovery and dark signals. A loss of contrast challenges the full cancellation model only. The [broken controls](scaled-controls.csv) include environmental overlap $e^{-1}$ producing an exact false positive in a beam-only comparison. A fixed leak fails to recover at $2\pi$ while a tailored delay-dependent leak can match even that scan. A 5% scale error in the worked example reduces visibility to about 0.202. A common clock gives one even with the stored response.

At the second scale use $a^2=1.21$ with $s=\tau/(a^2-1)$ to match the same duration difference. This scalar comparison is only a diagnostic of the [operator identities](scaled-proof.md#2-operator-converse). It cannot verify them on all preparations or distinguish every nuisance model. In particular, a measurement of the generator's characteristic function is not a measurement of the change in the source reservoir.

## Independent calculation

Run [scaled.py](scaled.py) and [scaled_plot.py](scaled_plot.py) per the replay with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No stochastic draws. [The curve](scaled-curve.csv) is the ideal formula. [Propagation](scaled-data.csv) exponentiates a truncated oscillator drive and directly compares the two final beam and memory wavefunctions by quadrature. The incident angular frequency is uniform on $[0.1,3.1]$. Give component $j$ an extra input phase $0.23jx$ at frequency $x$ to test correlated amplitudes. The diagonal internal evolutions make the fringe independent of the push angle, so averaging the input phase does not change the result. A scale by $b$ multiplies the spectral amplitude at the inverse argument by $b^{-1/2}$. The two arms see the same actual scale $b$ and waits computed for $a$.

For $b=a(1+\epsilon)$ the uncompensated phase is $\mu x$ with $\mu=a\epsilon s$. Direct integration gives the additional factor $e^{1.6i\mu}\operatorname{sinc}(1.5\mu)$. The [refinement](scaled-grid.csv) includes errors 0, 0.003 and 0.08. At 18 clock levels the worst absolute complex discrepancy falls from 0.195 or less at 2 nodes to below $2.5\,10^{-9}$ at 8 and $2.4\,10^{-15}$ at 24. With 56 nodes, 3 levels leave error 0.0422 or less, 6 levels about 0.000060 and 10 levels below $9.5\,10^{-10}$. The omitted ideal Poisson tail in the table is separate from truncating the drive Hamiltonian. The full ideal comparison with 20 levels and 48 nodes, including both scales and held-out settings, agrees within $1.4\,10^{-14}$.

[Operator failures](scaled-diagnostic.csv) compare the shifted diagonal example at label zero and directly exponentiate the noncommuting two-dimensional example. At $s=2$ the latter fits the scalar fringe within $2\,10^{-15}$ while its operator group defect has norm about 1.50.

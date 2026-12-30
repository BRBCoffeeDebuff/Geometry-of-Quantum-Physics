# What would a frequency sorter report?

[Result](teeth.md) · [Proof](teeth-proof.md) · [Frozen design](teeth-protocol.md)

## Numerical checks

Use [teeth.py](teeth.py) and [teeth_plot.py](teeth_plot.py) in [the replay environment](README.md#replay). Deterministic, no sampling or fitted parameters.

* [Rank test](teeth-rank.csv) fits a real trigonometric polynomial for port zero on time lattices of step $2\pi/M$, $M=N$ times the refinement. Use all $M$ value and slope equations of each kind, without using the predicted coefficients. A least-squares cutoff of $10^{-11}$ and absolute tolerance $10^{-8}$ separate inconsistency one tick short, uniqueness through degree $M-1$ when feasible, and one free direction at $M$. Refinements 1 through 16 in powers of two, $N=2,3,4,5,8$. The calculation tests finite subspaces only. A free linear parameter need not give a passive solution.
* [Propagation](teeth-check.csv) starts with arm amplitudes, evolves phases and applies a Fourier mixing matrix. Compare the analytic edge increments with calculations using polynomial factors in the proof. Unequal post-delays preserve powers. The first lossless alternative takes $c_0=-1/N^2,c_1=1/N^2$ and all others zero. Dropping the positive correction loses power. The [figure table](teeth-data.csv) compares three ports. For 64, 256 and 1024 subdivisions per interval all resolved identities pass $10^{-8}$. Small negative deficits are floating-point roundoff. The proof treats arbitrary internal multiplicity and continuous measures.
* Raising the first arm amplitude by 20% then normalizing gives .00775 endpoint bad power for $N=3$ and .43023 at the held-out first port. The [finite list](teeth-finite.csv) from −3 through 3 uses the proof's attenuation with $a=.8$, $d=.8\Delta/14$. Its change near the center for three ports is tiny. A wider scan reveals the failure. Algebra establishes nonidentity even when rounding obscures it.

## One comparison

Use a narrow coherent source and three-port interferometers driven at steadily held tones, with beat period $2\pi/\Omega$ seconds. A calibrated two-thirds-period circuit and the stated full-period circuit agree on every integer. At $\omega_0+\Omega/2$ the port-zero powers are $4/9$ and $1/3$. Reference to incident energy and retain total loss. Establish actual paths, arm balance, receiver gain, frequency, linewidth and phase drift independently. Finite gates on pulsed carriers mix frequencies. A finite set of test tones cannot certify the ideal premise by itself.

One incident excitation with ordinary number readout has the same predicted fractions as probabilities. Include all trials, assigning missed events zero. If the aggregate bias for each specified prediction is at most .005, choose the shorter design above $7/18$ and the given alternative otherwise. For 1,000 independent bounded trials [the one-sided Hoeffding bound](teeth-test.csv) is .00603 or less under each. Use one primary test, with all other grids and cases deterministic diagnostics. An analog power meter needs its own error interval. A deviation rejects the specified calibrated transfer. No individual outcome mechanism, gravitational dual or experimental departure follows.

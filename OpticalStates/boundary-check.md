# 36D · A dedicated test and two independent counts

[Explanation](boundary.md) · [Bounds](boundary-proof.md) · [Protocol](boundary-protocol.md) · [Replay](README.md#replay)

## A measurement at one known frequency

Choose the occupation pattern containing just one excitation in harmonic 12. In the full field theory the test device changes the sign of that pattern alone. It is a hypothetical comparison channel. In the two-dimensional signal subspace used below, an ordinary $\pi$ phase shift of harmonic 12 implements its action exactly. Outside that subspace a simple phase plate also acts on other patterns. The reference-pair calculations for the selective reversal must not be attributed to that phase plate.

Supply the calibrated state
$$
 \sqrt{11/12}|0\rangle+\sqrt{1/12}|1_{12}\rangle
$$
and test the balanced plus combination of these same two states. This requires a common phase reference and a coherent analyzer of the vacuum and single-excitation alternatives, or a corresponding two-path implementation with an external reference. The physical cost of that reference is additional. The two-path version tests the calibrated two-dimensional calculation only. A phase $\phi$ predicts $p_+ =1/2+(\sqrt{11}/12)\cos\phi$. The identity gives .7763854 and the reversal gives .2236146. Erasing the relative phase gives .5. The [phase table](boundary-phase.csv) also contains the complementary ideal probability.

Use a fixed gate and all triggers. A plus fraction above .5 rejects the reversal, otherwise reject identity in this binary design. With .002 adverse absolute bias and independent trials, [31 launches](boundary-test.csv) suffice by the one-sided Hoeffding bound $\exp[-2L_{\rm trials}(\sqrt{11}/12-.002)^2]$ at .01. The sample calculation assumes a **complete** balanced analyzer with the stated calibrated rates. If only a small fraction of launches can pass a heralded test, use the actual unconditional probabilities and redo the cost. Record all missed launches, vacuum, alternate signals and timing. Independently check harmonics, mode isolation, phase, reference intensity, state imbalance, losses, dead time, window, misidentification and detector background. A phase or preparation failure can explain an intermediate rate. Only this contrast is primary. No physical data are reported.

## What a general reference sees

For the power-law pair, pattern probability at 12 is $1/[77\,\zeta(3)\,13^3]$. Its joint trace distance under the selective flip is .00443513. A thermal pair with inverse temperature parameter $b=1$ gives .00352097 and $b=.73$ gives .01411962. Their sent mean energies are about .3684, 1.1866 and 2.4435 respectively. These are deliberately separate fixed sources. Their finite examples do not compare efficiency at equal mean. No measurement can change a probability by more than the appropriate trace distance. Obtaining its value or an upper confidence limit requires further measurements or trusted information about the device.

## Numerical record

[Deterministic code](boundary.py) uses exact integers and Euler's pentagonal recurrence up to 18,000. Independent oscillator-by-oscillator enumeration agrees through 128. [Degeneracies](boundary-data.csv) track the approach of $\log P(n)/\sqrt n$ to $\pi\sqrt{2/3}$. [Thermal refinements](boundary-cutoff.csv) separately truncate the product over modes and the sum over total energies. Both log normalization and mean agree within $10^{-9}$ at 128, including the held-out $b=.73$.

[Finite bounds](boundary-bounds.csv) use the minimum over a grid of lower cutoffs and all larger upper cutoffs through 18,000. Each candidate is a valid upper bound. Exponential terms that alone would exceed one are clipped before taking the trivial bound of one. A sign-reversal example supplies a lower bound by two-dimensional singular values checked against the analytic trace distance. [Probe-independent examples](boundary-universal.csv) instead find an energy with $2/\sqrt{P(n)}\le\epsilon$ without using any assumed source tail. At natural log inverse precision 150 the lower bound times 150 is 2.459. The asymptotic value for mean one is 2.5651. These very small distances are tests of the theorem, far beyond the proposed laboratory comparison.

The proof does the limiting work. Truncating the computational search, approximating a thermal normalization and actually restricting the physical field are three separate operations.

# Checking the hidden timing record

[Guide](quietsum.md) · [Proof](quietsum-proof.md) · [Registration](quietsum-protocol.md)

With Python 3.12.14 and [pinned dependencies](README.md#replay), run `python3 -B quietsum.py` and `python3 -B quietsum_plot.py` here. [Calculation](quietsum.py) uses the [48A common-mode cost](sumwave.py). [Figure](quietsum_plot.py). Four tables and a figure reproduced byte for byte.

* [Cost brackets](quietsum-data.csv). Optimize the rigorous lower bound over integer block sizes, keeping the loss from incomplete blocks. The upper cost here counts the difference modes only. Add the separate sum-mode cost for a combined reader. At $M=64,A=1,\epsilon=.05$ the lower bound on overall cost is 170.15, while 276.37 on differences suffices to preserve the fringe. The common mode adds 56.62. At $M=65536,\epsilon=10^{-6}$ the rescaled costs for $A=1$ are .24959 and .25000 before the common correction.
* [Propagation](quietsum-check.csv). Embed the pulse in 96 bins with vacuum padding. Check the two-port orthogonal transformation, recover the contrast vector by back propagation and compute the lost position variance independently from both input covariances. Test separations 1, 3, 31, 63 and three amplitudes. The sum-mode input is orthogonal to every tested difference. Only difference components contribute to the lost quadrature used here. Integrate its conjugate phase for the uncorrected fringe, check inverse mixing and compare feedback of correct and wrong sign. Agreement within $10^{-7}$ on the analytic identities. [Unbounded totals](quietsum-large.csv) illustrate the vacuum obstruction.
* The first panel of the figure varies the phase of an ideal balanced source. The constructive upper curve in the cost plot excludes the separate cost of labeling totals. The lower curve binds all permitted readers.

## One blind laboratory comparison

Use a coherent early or late source controlling a shift of one. Keep one output and the same sum measurement, with no corrective feedback. The hidden design either leaves the differences in vacuum or prepares them with $V_Q=9.74786$, $V_P=1/(4V_Q)$. Interfere at the independently calibrated dark phase. Count every start including every total result. Characterize source imbalance, mode overlap, uncontrolled phase, displacements, loss, dark counts and absent outcomes independently. A missing source reading counts against the proposed advantage. An incoherent source would invalidate the calibration.

The ideal dark probabilities are .31606 and .02500. If the combined absolute allowance is .002, [at least four dark detections in 29 independent starts](quietsum-test.csv) reject the squeezing specification against vacuum, fewer reject the ordinary vacuum design against squeezing. Worst binomial risks .00736 and .00805. This challenges specific implementations. It does not certify an instrument on all superpositions, and no observed data are claimed.

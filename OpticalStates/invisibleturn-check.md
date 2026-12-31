# Checking the power comparisons without a common reference

[Reader](invisibleturn.md) · [Proof](invisibleturn-proof.md) · [Literature and protocol](invisibleturn-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B invisibleturn.py
OPENBLAS_NUM_THREADS=1 python3 -B invisibleturn_plot.py
~~~

[Program](invisibleturn.py) · [Figure](invisibleturn_plot.py) · [45 rows](invisibleturn-data.csv)

Seed 55522, 512 real unit inputs per row, orthogonal changes of local frame, enumeration of signs modulo global reversal through seven pairs. Reconstruct the quadratic forms from power alone, then compare modulation in three- and seventeen-position scans against the independently computed two coefficients and the maximum obtained by diagonalization. Check eigenvector saturation. Absolute tolerance $10^{-8}$. Monte Carlo means are illustrations. The exact number of allowed signs and extreme errors follow from the forms.

The chain gives one relative convention. Removing one link gives two. The reflected triangle gives none, with mean best-per-input error 0.16272 in this sample, or zero if the third pair is always empty. For the first and third pairs of the chain, the held-out ordinary and reflected analyzers give modulation zero and 0.5. Both use the same input and rotation. The first test predicts invariance only for an analyzer accepting the same phase equivalence. The second shows that an unspecified new instrument need not accept it.

## Concrete small comparison

On three pairs test all four relative signs on seven independent uniform real inputs. Use three readout links and three angles per scan. Keep arm phases, nominal powers and probe linearity independently calibrated. Fix the alternative that every common rule has some tested readout with worst amplitude at least 0.4. If each input has at least one sign passing every readout at true amplitude at most 0.004, the bound in the [proof](invisibleturn-proof.md) gives probability at most $0.44842^7<0.0037$ for this alternative. A fixed link of angle $\pi/4$ with a broken cycle satisfies the alternative. It takes only a very weak link to fall outside it.

For a practical rule add simultaneous measurement allowances to every inferred amplitude **before** testing against 0.004. Budget 0.005 failure probability for all measurement bounds and 0.005 for random inputs. For 252 bounded means, independent binary trials with $n$ repetitions each give simultaneous error $\sqrt{\log(2\cdot252/0.005)/(2n)}$ plus systematic allowances. At four million trials per mean the statistical amplitude allowance is below 0.00161 using [55U's three-angle factor](flatports-check.md). A calibrated continuous intensity meter may be preferable. Include losses, unknown signs of phase offsets, unequal quadrature response and drift. The proposed sample size is costly and the inputs must be independent of the apparatus choice.

Ordinary complex optics predicts invariance for complex-linear analyzers. Real signal processing allows the reflected alternative. A noiseless reflection of an arbitrary unknown quantum state is not being proposed. No cross-laboratory correlation or microscopic outcome is predicted here.

# What can a shortest path explain?

These programs and output tables accompany the third research note in the series. The results are theoretical calculations and synthetic tests. They contain no measured light, particle, or detector data.

## Reproduction

Open the PhaseTests directory and run the following commands. The reference run used Python 3.12.16 and NumPy 2.3.5. Assertions are active in ordinary Python runs. Running the scripts replaces the bundled results. Keep a separate copy if you want a direct comparison.

```sh
python3 -m pip install numpy==2.3.5
python3 oscillator.py
python3 links.py
python3 verify.py
```

Seeds are 92712, 44912 and 634121. NumPy is the only dependency. Use a machine with about 1 GB of available RAM. Time and final digits can differ by platform. References and proofs are in the [research note](../PhaseGeometry.pdf). See also the [comparison with prior work](../RELATED_WORK.md).

## Reproduction map

| Program and result | Test |
|---|---|
| oscillator.py — oscillator.csv | One million uniform energy-shell draws. Direct sign pairing and least adjustment choose the same parity on every draw. Includes the control tilted by 1 + 0.9(2H−1). |
| confounding.csv | Counterexample with a symmetric nonuniform energy share. The total energy in the last column is inversely proportional to the density. |
| quadratures.csv | One to four real phase coordinates per channel, with unit total energy. |
| trine.csv | Three equally spaced outputs, input aligned with the first. Direct matching always picks that port. Other entries are simulated. |
| refinement.csv | Keep squared gain 0.25 on channel 1. Share 0.75 equally among the others. Compare fixed total to independent exponential energies. The ks columns give the supremum difference between the empirical and predicted cumulative distributions. |
| links.py — pair_simulation.csv | Single comparison among four signs for a pair with local bias 0.6. The product of chord lengths is used without rescaling, so the sum of squared gains is 16. The mean squared adjustment is 1/64. |
| links.csv | Absolute errors per random frame configuration. The pair and network columns compare the real geometry with independent quantum state-vector calculations. The reverse column reverses the order of conditioning. The independent column sums over the four central outcomes and tests factorization. The compose column checks block-matrix multiplication. |
| swapping.csv | Aligned source pairs, four central outcomes, station rates and residual bias of the outer pair. A branch of zero probability has undefined bias. |
| dimension.csv | Minimum rate divided by w for a rotated dark-alignment test on the assumed d-dimensional singlet. Negative entries exclude the assumption set. |
| verify.py — moments.csv | Tests the derivative identity on page 4 for 2, 3, 4 and 7 channels and exponents 0.5, 1 and 1.7, using 350,000 draws per channel count. |
| derivatives.csv | Polynomial integration and numerical differentiation of the binary identity on page 6. The densities are proportional to [u(1−u)]^k for k = 1 through 5. The last columns are numerical grid estimates. |

## Conventions and scope

- Angles refer to unit vectors on the Bloch sphere in degrees. Linear polarizer angles are half these angles. Probabilities use fractions. Distances are dimensionless. T is the square of the adjustment, and the raw squared mismatch is a different quantity.
- The two-channel angle comparison uses projections of a single oscillator on orthogonal sum and difference directions. The normalized two-channel law uses only the energy in these directions. For several outputs the starting residuals are a uniform point on a sphere of twice the channel count. Sorting by residual radius divided by coupling is a hypothesis about what is minimized.
- The four-channel model uses extra composition assumptions. Its residuals differ from the sign ties in the two-channel version. Pages 8 and 9 of the note explain the unit conditional directions and chord gains. The earlier decision-tree numbers on page 9 come from the preceding research note, and are not used by these predictors.
- In links.py, ray, steer, pair, network and compose are geometric functions. The complex state-vector functions starting at the Pauli matrices evaluate reference probabilities separately. The pair at bias r has real coefficients √((1+r)/2) and −√((1−r)/2) on 01 and 10 before independent local rotations. The central Bell basis is the singlet transformed on one arm by the identity or each Pauli matrix. All 16 joint outcomes are compared. The first nine runs use specified strengths including limiting cases, all with random frames. Remaining strengths are uniform on [0,1].
- Within each angle sweep the same draws may be reused, so errors at adjacent angles are correlated. One million independent binary trials have a worst-case standard error of 0.05 percentage points for a single rate. Floating-point agreement tests algebraic equivalence. It cannot establish that the proposed mechanism exists.
- The local sign distribution can be independent of the remote setting even with a global choice that uses both settings. The construction does not propose a local way of performing that choice. Measuring the minimum as a clock delay would require a new coupling and independent calibration.

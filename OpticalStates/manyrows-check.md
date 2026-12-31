# 42H · Three registers and all eight records

[Reader's guide](manyrows.md) · [Theorem](manyrows-proof.md) · [Prior results and protocol](manyrows-protocol.md)

## Proposed comparison

Use independent triggered launches in one channel around carrier 10 in reciprocal clock units. The even lamp sends vacuum with probability 1/4 or the two-body reduction of the specified triple with probability 3/4. The odd lamp sends its single-body reduction with probability 3/4 or the pure triple with probability 1/4. Matching the reduced spectra, number laws and relative phases on an actual source is an open preparation problem.

Split equally three ways with vacuum ancillary inputs. The primary test sends all three outputs to broadband threshold counters. The two controls first route each output through a one-pole chamber as in [42G](fourtimes-check.md), then release. All three stop together. Each detector records one bit per launch, with efficiencies .70, .60, .65 including release if applicable, independent dark probability .001 in one coincidence gate and no cross talk. Use an external trigger. Keep every pattern, including no registration. Verify the efficiency over the full input band and gate, phase and timing drift, leakage, splitting ratios, multiphoton contamination, afterpulses, recovery and dead time. Finite gates lose tails. Bound that loss independently before treating the broadband line as full collection. The controls have their own transfer and dark calibrations.

For an ordinary lossless splitter each photon has probability $1/3$ to enter a particular arm, with multinomial counts from the single input channel. Given a triple the chance they all go to different arms is $6/27$. For rows $r,r,s$ define $P=|\langle r,r,s\mid\Psi\rangle|^2$ using the storage functionals. Use $P=1$ for broadband. The product score $Y=\prod_j(C_j-d)$ of the three bits corrected for independent dark rate $d$ has mean zero for even and

$$
 g=(1-d)^3(.70)(.60)(.65)\,P/18
$$

for odd. The factor $1/18$ includes the triple weight. The score cancels accidental coincidences in expectation. A shared noise process need not cancel.

| Instrument | Observed 111, even | Observed 111, odd | Expected score gap | Sufficient trials |
|---|---:|---:|---:|---:|
| Broadband | .000211281 | .015286821 | .015121212 | 2,122 |
| Three identical filters | .000004241 | .000004241 | 0 | Impossible |
| Third filter changed | .000005362 | .000102396 | .000097172 | 6,612,555 |

The [decision table](manyrows-test.csv) uses the [42C bound](spread-check.md#score-and-rejection-rule) with $X=d+Y/(1-d)^2\in[0,1]$. Use threshold $g/2$ on the mean score, equality for odd. Shift each predicted mean toward the other by $10^{-5}$ as a separately verified bias allowance. The smaller Bernoulli relative entropy from the transformed threshold to these adverse means gives the exponent. Each error is at most .01 at the listed sample count on independent launches. Only broadband is primary. The tuning study is exploratory, with no repeated decisions on observed data. A negative result constrains the lamp and receiver model as calibrated. The model uses quantum occupation probabilities. The classical wave transfer function is the same. Poisson or other classical counting statistics would need an additional stochastic input law.

## Full distributions and numerical controls

For a subset of detectors take $E$ equal to the sum of the corresponding effects, including efficiencies and the splitter factor $1/3$. A chamber effect is $r^*r$ and a broadband effect is identity before weighting. In sector $m$ the probability of no signals on the subset is
$\sum_{j=0}^m(-1)^j\binom mj \operatorname{Tr}(\tau_j E^{\otimes j})$. This follows by expanding the tensor power of $I-E$. Multiply by the probability of no dark events in the subset, mix sectors, and use inclusion-exclusion to obtain [all eight records](manyrows-clicks.csv). The code independently checks the triple score from the full law. For [total storage](manyrows-occupancy.csv) use unit efficiencies and expand the generating polynomial with the same moments. Tiny negative entries of order $10^{-19}$ and a nonzero score gap of order $10^{-33}$ for matched filters are floating-point residue.

* Use the triple in the [proof](manyrows-proof.md#one-counterexample-for-every-smaller-bank) with $x_i$ relative to the carrier, $\Phi=\prod_i(1-x_i^2)^8$ inside the unit cube and zero elsewhere. Use exponent three. A single coordinate sees at most six derivatives, below the order of vanishing at the boundary. Thus all integrations by parts are legitimate for this finite-smoothness seed. Each coordinate degree is at most 18. Compute the coefficients in 19 normalized Legendre modes per coordinate by tensor quadrature. Check symmetry and normalize. Replacing all derivative powers by one keeps the state symmetric but permits the residual first-degree term. [Random settings](manyrows-scan.csv) then reach triple overlap squared above .10, versus amplitudes below $2.1\times10^{-15}$ for the intended wave.
* Seed 4207. Sample 256, 1,024 and 4,096 common-time settings. Use stop in $[-10,12]$, pitch offsets in $[-1.4,1.4]$, rates in $[.12,1.5]$. Refine three starts from each by bounded L-BFGS-B using calculated overlaps only. The [example](manyrows-setting.csv) has stop 6.458, offsets .454 and −.695, both rates .12 at the box edge. Its $P=.00642621$ is a found value. The [plot](manyrows-data.csv) varies only time. [Grid refinement](manyrows-refine.csv) varies time and second pitch separately.
* [Integration checks](manyrows-grid.csv) vary the polynomial and spectral orders and propagate each mode independently with DOP853, using the Fourier transform of the Legendre modes via spherical Bessel functions. Start 26 decay times before the stop. The omitted amplitude per mode is at most $e^{-26}$ by the row norm. Underresolving the polynomial at 16 nodes produces a false common amplitude .000365. At 32 and spectral order 192, direct time propagation agrees in probability within $2.3\times10^{-14}$. Targets were $10^{-7}$. These are deterministic tests.
* [Partitions through twelve](manyrows-counts.csv) enumerate multiplicities of identical rows up to permutation. Marking the first index of each block loses no cases by symmetry. For each allowed direction the code counts surviving polynomial factors involving either unmarked variable and checks the derivative degree. This is a combinatorial cross-check on the two extreme clock designs. The proof covers larger sizes and intermediate groupings.

Run [manyrows.py](manyrows.py) and [manyrows_plot.py](manyrows_plot.py) per [Replay](README.md#replay). Nine tables and a figure reproduced byte for byte.

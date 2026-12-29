# 36F · What the one-bit advantage costs

[Physical picture](match.md) · [Proof](match-proof.md) · [Prior work and design](match-protocol.md) · [Replay](README.md#replay)

## Apparatus

The coherent design uses known spectral amplitudes. Match by displacing the return and reading a quiet detector. The displacement requires a calibrated reference. An ideal prescribed displacement need not have a finite free implementation using a weak tap from a stronger coherent beam. Account for the actual amplitude and loss before comparing hardware.

For the unrestricted design at any finite cutoff, put one excitation of harmonic $j$ through a splitter with sent probability $q_j$. The bypass has the complementary probability. The input to the two arms is $\sqrt{1-q_j}|0,1\rangle+\sqrt{q_j}|1,0\rangle$. Undo the split and test the initial ports. One relative phase gives failure $4q_j(1-q_j)t_j$. This reproduces the theorem without a vacuum-to-one phase standard at that harmonic. It uses one quantum **in total per harmonic**, plus a stable relative path. The sent cost is $\sum_{j\le K}j q_j$ and the bypass costs $K(K+1)/2$ minus that sum. The latter diverges as more modes are included. The [table](match-cutoff.csv) reports the two-path cost for the general rows only. A coherent reference uses a different implementation.

At cutoff 12 retaining the infinite optimal weights gives sent costs .402817 in the two-path design and .411807 in the coherent design. Both fall below the .5 budget. The fundamental reversal predictions are unchanged, since the other modes pass. Reoptimizing **only** for the finite band would redistribute the unused budget and gives different rates. A finite apparatus has no claim on a change outside its band.

## Primary prospective comparison

Set the reversal at the fundamental and compare the two infinite-design allocations using their first 12 modes. Reset the apparatus between independent trials. Register a failure if the joint match fails, keeping all triggers, all missed or extra registrations and the full pattern for diagnosis. Match the actual unchanged and reversed preparations separately in calibration runs. In the ideal model the two failure rates are .68728795 and .62368308, a difference of .06360487. A separately optimized source for a **known** reversal could do better. The purpose here is to check the consequence of choosing a design for every possible phase list.

With absolute adverse bias at most .002 per design, use the difference in failure fractions, unrestricted minus coherent. Above .03180244 reject equal rates. Otherwise reject the specified contrast in this binary choice. Neither law need be correct. The one-sided Hoeffding error is at most $\exp[-L(.06360487/2-.004)^2]$ with unrounded quantities. [5,958 launches per design](match-test.csv) suffice at .01 risk. This is the only primary test. The model assumes the same known reversal, ideal matched measurements and independent preparations. Separately calibrate source occupancy and bypass balance, reference phase drift, coherence of the relative paths, displacement leakage, throughput, number resolution, dark counts, loss, coincidence timing and detector recovery. In particular, a demand for perfect success on twelve return modes can be very sensitive to loss. No ideal optimality claim survives a different error model without a new comparison.

## Independent checks

[Code](match.py) uses convergent positive series for the total cost. Pull out the fundamental exactly. For $k\ge1$ the Taylor coefficients start at $1/4$ and have successive ratio $k/(k+1)$ for the coherent cost and $(k-1/2)/(k+1)$ for the general cost. The remaining harmonic sum for each term contributes $\zeta(sk-1)-1$. At 30 and 48 terms the tested costs agree to $10^{-9}$. Independent sums over retained harmonics and upper and lower bounds on the omitted tails check the allocation. For $0\le x<1$, both costs lie between $x/4$ and $x/[4(1-x)]$.

[Constants](match-data.csv) cover budgets .1, .5, 1 and 2 and exponents .4 and held-out .31. [Failure curve](match-curve.csv) shows the onset of saturation near .90866 on the .4 design. [Finite amplitude tests](match-checks.csv) use an explicit six-fold tensor and separately exponentiated truncated oscillator displacements. The held-out phase pair, opposing signs, two reversals and a dephased control are included. Numerical values on the zero-phase coherent control are floating-point roundoff. The correlated pair is a failure example with its own energy budget. No experimental statistics are inferred from the computed grid.

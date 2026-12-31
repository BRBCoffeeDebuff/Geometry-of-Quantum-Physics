# 28A · A finite-sweep test of the proposed reader

[Reader](README.md) · [Proof](proof.md) · [Frozen comparison](protocol.md) · [Numerical implementation](check.py)

## Apparatus and controls

Use a three-level intermediary and finite occupation registers with matched free energy spacing $\hbar\omega$. The target is a controlled circuit realization of the [shift Hamiltonian](proof.md#a-driven-receiver-that-conserves-the-total). A bare oscillator generally has square-root transition elements. Implement unit-amplitude exchanges by programming transitions in the joint occupation sector. The source starts full. Prepare the two receivers in $(|0,1\rangle+|1,0\rangle)/\sqrt 2$. This uses a relative phase but fixed total receiver number, without a superposition of different total free energies.

Program $p=0.70,\ X=0.70,\ T=128$ at the [Note 12 tie](../PhaseRouting/README.md). Here $T$ is dimensionless. At a coupling frequency scale $\Omega$, constant $ds/dt=\Omega/T$ gives a forward time $T/\Omega$. The two detunings are $1/2$. All settings use the same initial preparation. Choose the readout group independently. For the port group stop at the turn. For the other two groups apply phase 0 or $\pi$ to column 1, then the bare column reset. A literal full inverse is a separate zero-deposit control.

The port reader must submit one of two guesses from the final receiver occupations, with no access to the true column, an initial record correlated with the receiver preparation or the source setting. The verifier reads the column separately. Score $+1$ for a match, $-1$ for a mismatch and 0 if the column is central. A central return on a reset run scores 1 and all other outcomes 0. Repeat on fresh inputs. Add the mean port score to the difference of mean reset scores, zero phase minus opposite phase.

## Why keeping every run works

Let $b=1-q_0$. For exactly equal links and detunings $q_1=q_2=b/2$. The port term is at most $bD$, and the return difference is $b^2\operatorname{Re}c$, with $D,c$ as in the proof. In particular,
$$
 W\le bD+b^2V\le D+V\le (1+\sqrt 2)/2
$$
for any state at $L=2$ read by counts alone. This bound needs no division by estimated efficiency of transfer. If the links are imbalanced, a conservative extra allowance in the port term is $|q_1-q_2|$, from the total variation triangle inequality. The return difference is bounded by $4q_1q_2V\le b^2 V$. If control calibration cannot bound the asymmetry, the stated threshold is unwarranted.

The deliberately different positive control allows a joint, phase-sensitive operation on the receiver registers. For a left gain the two-receiver vector is $(0,1,1)/\sqrt2$ in order of increasing first count. For a right gain it is $(1,1,0)/\sqrt2$. The optimal test diagonalizes the difference of the two projectors and guesses left on its positive part. Its conditional success is $(1+\sqrt{3}/2)/2$. This can be implemented by mixing states at the same total free energy before measuring. [The two sign operators](operators.csv) specify both readouts. This control changes the permitted measurement, keeping the physical ladder fixed. The conditional numbers describe the equal-prior calculation. The actual statistic never discards central cases.

## Effect size and sensitivity

The [computed tie](sweep.csv) gives $q_0=0.00000753596$, $q_1=q_2=0.499996232$. The return probabilities are 0.749988696 and 0.249996232. An initial state with known individual occupations instead gives the phase-independent $q_0^2+q_1^2+q_2^2=0.499992464$. This same value holds for known starting counts at any allowed total in the unit-shift model. If the original offsets were prescribed classical numbers, the two endpoints at balanced links and equal common phase versus a reversed second phase would be 1 and $q_0^2$.

For the prospective design use a registration fraction 0.92 independent of group and state. Conditional on registration allow a 0.02 symmetric flip of the sign of a noncentral match or of the binary return flag. Preserve registered central port events as neutral. All missed reports count as zero. This is register readout, with no photon counting model. The common affine offset in the two reset means cancels. The combined mean is multiplied by $\eta=0.92(1-0.04)=0.8832$.

| Measurement | Expected registered score |
|---|---:|
| Count reader on the specified input | 0.883190 |
| All allowed count readers and all two-level input states, ceiling | 1.066117 |
| Coherent positive control on the same input | 1.206461 |

[All coarse outcomes including failures](readout.csv). Allocate 0.005 absolute mean error per group to all remaining systematic effects. The bound is deliberately conservative. With $n$ independent launches per group the summed squared score ranges divided by $n$ are $(4+1+1)/n$. Hoeffding gives the one-sided 1% rejection condition
$$
 \widehat W>\eta(1+\sqrt 2)/2+0.015+\sqrt{3\log(100)/n}.
$$
Writing $g=0.1403445$ for the nominal coherent-control excess over the ceiling, $n=\lceil 3(\sqrt{\log100}+\sqrt{\log20})^2/(g-0.030)^2\rceil=3704$ per group suffices for at least 95% power, conditional on the calibration bounds. The cutoff is 1.14219. Use one primary comparison for an unknown reader. The other preparations, weights, channels, detector settings and explicit positive and negative controls are diagnostics. A failure to exceed this cutoff alone does not certify count-only operation.

Check the energy levels, initial total occupation and coherence independently by spectroscopy, number readout and phase scans on calibration copies. Measure matrix elements on both initial basis states, run each arm alone, verify no column feedthrough to the reader, and measure the error matrix on known preparations. Bound drift, state-dependent registration, extra excitations, confusion with the center and off-sector transitions. Calibration failures are potential explanations of a violation. Independent calibration effort is extra. An excess would reject the conjunction of the count-only restriction, sector, apparatus and readout assumptions. The positive control is a conventional quantum circuit. It tests the measurement restriction and supplies no evidence for a new law.

## Independent propagation and failed controls

Run the [two commands in the index](README.md#reproduction-and-record). The Python code uses the same frequency program on separate models. It integrates the three-column $U$ with RK45 and the full physical occupation sector with DOP853, from the actual transitions and amplitudes. No branch is selected numerically. The second calculation applies the reset or full inverse to the composite state. [Sector occupations](sector.csv) include all register states including unoccupied ones. Norm, conservation of the free total, signs of each mean, invariance of charge statistics under reset and literal inverse are checked. For rigid shifts the maximum discrepancy in column or return probability across settings is below $1.2\times10^{-10}$ against tolerance $10^{-8}$. Largest full-inverse vector error below $1.7\times10^{-11}$.

* [Tolerance refinement](convergence.csv) keeps physical duration fixed. At relative tolerance $10^{-8}$ the forward vector still differed by $5.18\times10^{-8}$ from the production run, though the return probability already differed from the independent solver by less than $3.5\times10^{-9}$. Production used $2\times10^{-12}$ and the independent three-column solver $3\times10^{-12}$. Refining further reached a return discrepancy of about $10^{-12}$. The center remainder is a finite-time effect. At $T=8$ and 32 it is about 0.00306 and 0.00700, respectively. It need not decrease monotonically.
* **Reading the oscillator row.** In [sweep.csv](sweep.csv), D_equal_prior and coherent_equal_prior come from reports() for the unit-shift reference, even on the last row. Its propagated deposits and returns do use oscillator couplings. The [28B comparison](bright-data.csv) gives the actual distinguishabilities in the original row of the new file. They are 2/3 and √(8/9). The original table is preserved.
* The deliberately changed oscillator coupling multiplies each upward link by $\sqrt{n_i+1}$. At $T=32$ the reference return at zero phase falls from **0.73959 to 0.65877**. This real model difference remains in the table, excluded from the rigid-shift regression. At zero coupling the central state stays populated and the transfer vanishes. The near tie, strong asymmetry and imbalanced links are separate transfer tests.
* [Rule enumeration](rules.csv) checks 28,665 length, decision and weight combinations. Both end decisions are forced when the corresponding probability is positive. A tridiagonal solve for every interior rule agrees with the dense central-site result to $1.43\times10^{-14}$ or better. [Optimal profiles](curve.csv) include the limiting sine state. [Adverse inputs](probes.csv) include separated peaks, mixed states and misaligned phases. All tests are deterministic. The grids and numerical errors are unrelated to the sample-size calculation.

**Accounting.** There are two independently set detunings, one duration, the prescribed link and sweep profiles, one receiver size, a prepared relative state, the free level spacing and calibrated control phases. The receiver has $L$ amplitudes in its initial sector, or $L^2-1$ real density parameters for a general mixture. The finite comparison assumes all of that structure. The geometric bound reduces an optimization over $2^{L-1}$ interior decisions to one $L$-dimensional matrix. It does not lower the assumptions needed to produce or read a single transfer.

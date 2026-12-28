# 31A · A threshold on the marked pad with unobserved energy channels

[Plain account](pad.md) · [Screen and protocol](pad-protocol.md) · [Code](pad.py) · [Replay](README.md#replay)

## State at the boundary

Set $E_0=A_0\omega$. Energies below are in units of $E_0$, relative to the ground state. Fix one common value of the unknown oscillator step a in these units. Model the pulse by two **equal-frequency normal modes**. In the field arm require the four tests in [30Z](../Absorption/unit-proof.md) on 524,288 launches. On their simultaneous coverage event $.80<a<1.25$ and the probability of exactly one total excitation exceeds .62667914. This is the ordinary oscillator and Born framework with calibrated projections and continuous matched reference angles. A large classical carrier probability inferred solely from flags would have no such justification.

Randomly assign preparations in fixed numbers to the field test or to the receiver independently of the incident state. If effective homodyne loss is incorporated into the measured modes it must also be realized at the receiver boundary or separately bounded. Require a certified discrepancy of at most .005 in the one-excitation probability across the switch. A trace-distance bound of .005 on the complete input states at the same surface would suffice. Unverified mode-dependent losses or setting leakage can invalidate this premise.

Both receiver sites, every hidden port and both memory registers start in their ground spaces with the same energy reference on every gate. Registers can be degenerate. At the reading time the interactions between the designated subsystems vanish. Include escaped radiation and any residual field in the complete output. Require an energy-preserving capture isometry V, meaning $H_{\rm out}V=VH_{\rm in}$ in spectral form, with no unaccounted work during capture. Include phase sources, clocks and switches capable of supplying energy in the audit. Conservation of **mean** energy is insufficient. The separate powered measurement after this point is modeled by an effect on this settled state.

Let Q project onto total output energy a. Its probability exceeds

$$
s=.62667914-.005=.62167914 .
$$

This follows by intertwining energy projections through V. It does not assume a measurement of input photon number, which could destroy coherences. Hidden nonnegative contributions share the same energy budget. For a release described by a finite energy band one can instead take Q to be its total-energy interval provided the one-excitation input subspace lies in the corresponding spectral band. A known upper edge U then replaces 1.25 below. This extra spectral inclusion must be proved for the source. A finite-duration pulse need not have sharp energy.

Define commuting flag projectors $F_A,F_B$ for A alone and B alone, orthogonal to one another. Let $D_j$ denote the nonnegative energy observable on the jth pad. Define

$$
G=F_A{\bf1}_{[.90,\infty)}(D_A)+F_B{\bf1}_{[.90,\infty)}(D_B),\qquad B=I-G .
$$

By separability of the final energy sum and energy-degenerate records, G commutes with Q. The argument uses only spectral projections for the pads. It needs no discrete spectrum or unit-valued readout there. Strictly sharp total energy in an ordinary tensor product can restrict possible splittings to matched point spectra. We do not require a normalized sharp-energy state with continuously distributed divisions. Allowed fractions can be arbitrary, and the interval formulation also covers continuous bands. The assumption that all incoming excitation belongs to the two tested modes matters.

## Quantifying a false indication

For a receiver launch record both marks and their times and read both meters. Let M be the effect on the settled state for exactly one mark and a reading at least .95 at that site. Assume

$$
0\le M\le I,\qquad B M B\le b B,\qquad b=.01 .
$$

The second condition constrains the **entire** failing subspace, including states correlated with unseen outputs. It need not constrain cross terms with the passing subspace. It would follow for local calibrated pad effects tensored with the identity elsewhere, with faithful classical flags selecting the correct instrument. Write $r=\mathrm{tr}(\rho M)$ and $p=\mathrm{tr}(\rho G)$. The event M need not commute with G, so the probability below concerns the pre-readout projection G. We do not infer a joint classical probability law of M and G.

**Diagonal case.** If M commutes with G, then $r\le b(1-p)+p$ since there is no cross term. In particular invariance under independent time shifts of the pads and a classical mark readout imply this for energy thresholds, by [Marvian and Spekkens, Proposition 3](https://arxiv.org/abs/1602.08049). Symmetry under a *common* time shift alone need not do so in a degenerate total-energy subspace. An unrestricted classical noisy reading with the same uniform false response also obeys this linear bound.

**General case.** This is the single-event form of the [Landau–Pollak angle bound](pad-protocol.md). Purify the state as $\psi$, extending all effects by identity. For $p<1$ let $\phi=B\psi/\sqrt{1-p}$. Then $|\langle\phi,\psi\rangle|=\sqrt{1-p}$ and $u=\langle\phi,M\phi\rangle\le b$. Split their inner product using $M+(I-M)$ and apply Cauchy–Schwarz to the two square roots,

$$
\sqrt{1-p}\ \le\ \sqrt{ur}+\sqrt{(1-u)(1-r)} .
$$

For $r>b$ the right hand side is largest at $u=b$, as can be seen by writing each probability as a squared sine of an angle between zero and $\pi/2$. Squaring and using the complementary sine gives

$$
p\ \ge\ L(r,b)=
\left[\max\left(0,\sqrt{r(1-b)}-\sqrt{(1-r)b}\right)\right]^2 .
$$

This includes $p=1$ and is trivial for $r\le b$. It reduces to $p\ge r$ at zero false response. No dimension assumption enters. For $r>b$ this marginal bound is attained by a real two-state superposition with amplitudes $(\sqrt{1-p},\sqrt p)$ on bad and good and the projection onto $(\sqrt b,\sqrt{1-b})$. At $p=1/2,b=.01$ this gives $r=.5994987\ldots$ instead of the diagonal ceiling .505. A clock or access to both outputs could permit such coherent mixing. Energy conservation imposed only during capture cannot guarantee an insensitive reader.

**Joint bound.** For commuting Q,G we have $QG\ge Q+G-I$. Therefore at $r>.870$ the probability of the desired joint energy and mark event exceeds $s+L(.870,.01)-1=.41735560\ldots$, or $s+(.870-.01)/.99-1=.49036600\ldots$ for the diagonal case. These are [sufficient bounds](pad-bounds.csv). We do not assert joint optimality for the full instrument model. On QG the marked pad holds at least $.90/1.25=.72$ of the total. The rest, including the other pad, is below .35. If $a<.90$ the joint space would be empty, so a positive lower bound would also exclude those values under the extra energy assumptions. Neither exact capture nor a single universal action spacing follows.

## A calibration failure with no energy transfer

In a 100-dimensional degenerate low-energy space take the normalized sum u of a fixed orthonormal basis and $M=|u\rangle\langle u|$. Every basis state passes with probability .01, but u passes with certainty. Extending the measurement by identity on the desired high sector does not change the example. Even commutation with pad energy does not remove a degeneracy. A finite set of calibrations cannot certify the claimed b on an unrestricted, unknown subspace. The linear inequality uses a verified low-subspace bound too.

For a concrete narrower design assume a scalar response $Y_j=D_j+\xi_j$ in spectral statistics, independent of hidden modes, the mark and the histories at fixed pad energy. The noise need not be Gaussian for rejection. Stationarity and monotonicity ensure that a test at .90 upper-bounds all energies below it. Force each flag in turn and inject an independently known amount at or just **above** .90 into the designated pad. Charge preparation error, missing readings and any difference between normal and injected response to .0003 in pass probability. In 65,536 independent probes per side accept at most 524 readings at or above .95 on each. Under false probability .01 or greater the per-side chance of a false certification is at most $\Pr[\mathrm{Bin}(65536,.0097)\le524]<.00000252$. Under the nominal Gaussian forecast at .90, the tail is .00620967. With .0003 adverse drift the chance of failure per side is below .00000215.

This calibration requires the stated response law. Vary injected energies, heat a neighboring chamber while holding the pad cold, prepare distinct internal states at equal energy, change the flag path and record the electrical work. A null in finitely many such controls cannot establish the scalar law over arbitrary hidden modes. A genuinely general coherent meter requires independent operator bounds. These remain unverified in hardware.

## Forecast and prespecified rejection

Randomize 8,192 receiver positions among the field tests, with a stable independent source. Take one gated measurement per launch, with a predeclared coincidence window including both delayed readouts and a reset interval independently qualified for recovery. Preserve the local raw outcomes even if no pair is matched. Count an unknown as no pass and bound any resulting loss of power, bias, drift, source correlations, accidental marks and gate errors within the assumed budgets. Inspect raw local time, silence and flag frequencies against distant choices before any pairing analysis. No remote choice affects the single-site incident branch probabilities in the forecast. These are local comparisons of a single preparation, with no Bell inference.

For forecast only use a = 1, one excitation on .95 of trials and zero on .05. Use the balanced splitter and diagonal record statistics. For each occupied branch take site flag rates .995 on the occupied side and .001 on the empty side, independent across sides conditional on the branch. This reduces the quantum calculation to a classical random location because all recorded observables in this forecast are diagonal in the location. With probability .99 the corresponding pad retains the entire unit, independently of the flag noise. Otherwise a hidden output does. The second pad starts cold. Both independent meter errors are normal with standard deviation .02. The two local bits model all reports within a gate, including misses and dark signals. Extra incident photons are allowed in the bound but absent from this forecast. The [related counting comparison](../Absorption/lamps.md) quantifies their potential effect.

For a pad at energy d the pass probability is $H(d)=\Phi((d-.95)/.02)$. On the true occupied branch the right single flag has probability $.995\cdot.999$. The wrong single has probability $.005\cdot.001$. On vacuum the single rate is $2\cdot.001\cdot.999$. Consequently

$$
r_{\rm design}=.95\{.995\cdot.999[.99H(1)+.01H(0)]+.005\cdot.001H(0)\}
+.05(2\cdot.001\cdot.999)H(0)=.92905652\ldots .
$$

Exact [joint records](pad-data.csv) give silence .0546453, A only and B only .4722047 each, and doubles .0009453. Replacing every single delivery by a half on each pad leaves these four probabilities unchanged and reduces r below $2\times10^{-112}$. The control supposes a physical division of energy on each occupied trial and a separate random choice for the flags. A single quantum divided in amplitude would not entail this. With .93 retained on every occupied trial r is only .149819, even though those correct marks satisfy the physical target. **Failing the test is inconclusive about retention.**

Require all 30Z tests and at least 7,373 meter passes. With .005 possible adverse absolute shift of r, the receiver part has size at most $\Pr[\mathrm{Bin}(8192,.875)\ge7373]<9.50\times10^{-13}$ against $r\le .870$. At the design forecast the miss probability is below $1.59\times10^{-15}$ after the adverse shift. [Tails](pad-test.csv) are conditional on the error limits, a genuine trial gate and independent trials. The receiver and 30Z together have false certification probability below .003808. Including both scalar calibration tests gives below .003813, with remaining physical calibration risks additional. The coherent and diagonal expressions are simultaneous deterministic implications of the same inequalities when their assumptions hold. The separate 30V–Y designs are unnecessary here. Including them as well would give below .00560 before other calibration risks. No other variant is a rejection opportunity. The forecast is demanding for an actual detector. No independent certification of passivity, switch equivalence or calibration is reported here.

## Indistinguishable records and reproducibility

The [fixed controls](pad-data.csv) can produce an apparent success rate .93844 with an empty pad when the reader includes an energetic chamber, or with perfect payment by an external supply. In the first case the low-pad calibration is false. In the second case the retained heat is real and the total-energy premise fails.

An [additional exact diagnostic](pad-impostors.csv) makes the record laws identical. Draw the same locations, launch times and .99 retention branch as in the forecast. In the chamber device send each would-be retained unit into a chamber read in parallel with the pad. The other .01 still goes to an unmeasured output. In the battery device divert every incident unit to a hidden output and supply the would-be retained unit from a battery only in the .99 branch. Use identical mark logic, delays and noise. The complete joint distribution of location and both noiseless meter inputs is identical in all three devices. Applying the same stochastic measurement map preserves this identity. The simulator compares those laws before noise. Work and hidden heat are independently included in each balance. This is an identifiability failure even with unlimited records. It has no bearing on an apparatus in which sensing and work have actually been independently bounded.

Run pad.py and pad_plot.py as in the [replay guide](README.md#replay). The mathematical check [optimizes over two diagonal entries](pad-geometry.csv) using both positive-semidefinite constraints to limit the off-diagonal entry. It maximizes directly for each fixed population and upper bound b. All 42 cases including held-out .034 agree with the angle envelope within $10^{-12}$. [6,000 random matrix checks](pad-matrices.csv) include mixed states and nonprojective effects, seed 3101002. Energy, flag normalization, site exchange and direct Gaussian integration agree within $10^{-9}$. Tails beyond 12 standard deviations can be dropped in the integration check at this tolerance. Reported zero in an extreme Gaussian tail can reflect floating point underflow.

[Direct simulated gates](pad-sample.csv), seed 3101001, use independent flags and analog meter draws. The 8,192 and 262,144 gate checks cover eight models with five recorded rates each. All 80 estimates satisfy two-sided simultaneous 99% Hoeffding radii .02431 and .00430, respectively. Numerical refinement is separate from the proposed test and the held-out variations. No physical observations were used.

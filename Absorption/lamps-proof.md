# 30L · How local calibrations constrain all four records

[Reader example](lamps.md) · [Literature and tests fixed in advance](lamps-protocol.md) · [Earlier single-photon comparison](../PhaseRouting/FollowUp/experiments.md)

## What is given

Use a heralded excitation in two matched modes A and B,

$$
|\psi\rangle=\sqrt p\,|10\rangle+e^{i\phi}\sqrt{1-p}\,|01\rangle .
$$

Each device receives its mode and a part of a prepared apparatus. Their shared state is independent of the source and setting. Each returns a local bit within a preassigned common gate. All four pairs are allowed. No communication, setting leakage, or reset memory across launches is permitted in the trial calculations. A phase-sensitive local measurement can require a supplied phase reference. A binary flag need not count absorbed photons.

Write $d_i$ and $h_i$ for the local click probabilities on vacuum and one excitation. A vacuum click can be caused by a coherent auxiliary, a background or an electronic fault. Give the ordered signal subspace the basis $|10\rangle,|01\rangle$. The joint measurement compressed to it has four positive effects

$$
E_{11}=C,\quad E_{10}=A-C,\quad E_{01}=B-C,\quad E_{00}=I-A-B+C,
\quad A=\operatorname{diag}(h_A,d_A),\quad B=\operatorname{diag}(d_B,h_B).
$$

Here the subscripts of E denote **readout bits**. Marginalizing a complete local instrument at B leaves an effective effect at A tensored with identity at B. Its matrix element between the two basis states vanishes by orthogonality at B. The same holds for B, including with an entangled detector state. This is the [effective measurement identity in Šupić et al., Eqs. (2)–(4)](https://arxiv.org/abs/1702.04752). It applies to each unconditional timestamp bin and missed-event flag as well. An observed change in one site's unconditional distribution with the other's setting calls for checking the model. No selected subset of coincidences repairs that change.

With $a=p h_A+(1-p)d_A$, $b=p d_B+(1-p)h_B$ and $c=\langle\psi|C|\psi\rangle$, the complete record law in order neither, B only, A only, both is

$$
(1-a-b+c,\ b-c,\ a-c,\ c).
$$

If both $d_i=0$, positivity of $0\le C\le A,B$ forces both diagonal entries of C, hence all of C, to vanish. For $h_A=h_B=1$ exactly one lamp always reports. Its A probability is p. For inefficient detectors a miss remains possible. This conditional statement needs the one-excitation premise, ordinary probability rule and the two local calibrations. It does not select a particular record in one launch.

## Sharp symmetric result even with shared detector states

Set $d_A=d_B=d$, $h_A=h_B=h$ and $s=d+h$. Suppose first $0<s\le1$. The maximum eigenvalue $\lambda$ of C obeys

$$
\lambda\le\frac{2dh}{d+h}.
$$

For $dh>0$ and normalized top eigenvector v, $\lambda vv^\dagger\le C\le A,B$. Congruence by $A^{-1/2}$ gives $\lambda\langle v|A^{-1}|v\rangle\le1$ and likewise for B. Add the two inequalities. The sum of inverses is $(1/h+1/d)I$. The zero cases follow by the diagonal argument. Thus the bound holds for every normalized one-excitation input, including a mixture. If $s>1$, interchange clicks and misses on both sides. Then the probability of neither is $1-s+c$. In summary let $t=\max(0,s-1)$, and let $(u,v)=(d,h)$ for $s\le1$ or $(1-d,1-h)$ otherwise. Then

$$
t\le c\le t+\frac{2uv}{u+v}
$$

with fraction zero for $u+v=0$.

Both ends are sharp for a **balanced** input. Take its relative phase zero by convention. For $s\le1$, a shared classical switch enables both sites with probability s. Otherwise both stay silent. When enabled, let both click effects be the local projector on $(\sqrt d\,|0\rangle+\sqrt h\,|1\rangle)/\sqrt s$. The marginal calibrations are d and h. On the plus input the joint click probability is $s(2dh/s^2)$. Flipping the relative sign at one detector gives zero. Mixtures fill the interval. Complement both flags for $s>1$. This constructs the endpoints by local operations, without supposing all nonsignalling effects realizable. The extremizers use coherent local projections. A random classical enable signal by itself does not implement those projections.

## Independent devices

For a product preparation of the devices and fixed independent local readings, let $z_i$ be the local matrix element $\langle0|M_i|1\rangle$ of the click effect. Positivity of both $M_i$ and $I-M_i$ gives

$$
|z_i|\le r_i=\sqrt{\min(d_i h_i,(1-d_i)(1-h_i))}.
$$

The exact joint probability is

$$
c=p h_A d_B+(1-p)d_A h_B+
2\sqrt{p(1-p)}\operatorname{Re}(e^{i\phi} z_A^* z_B).
$$

Choosing both moduli maximal and aligning or reversing their phases attains either end. For balanced identical calibrations this is $dh\pm r^2$. The phase-insensitive formula $dh$ can fail in either direction. With unequal calibrated upper bounds $d_i\le d_*$, $h_i\le h_*$, the balanced upper bound $2d_*h_*$ remains valid. A classical particle sent to a random arm with the same conditional local diagonal response and independent devices reproduces the phase-insensitive formula. Coherent amplitudes and reference phases are extra resources.

## What joint calibration adds

Return to the full coincidence effect E, acting on vacuum through one excitation in each arm. Define $P_+,P_-,P_{00},P_{11}$ as double-click probabilities for the two balanced signs, joint vacuum and one excitation in each arm. Now the subscripts denote **input states**. For separable apparatus preparations and local operations E is a sum or limit of positive product operators. The [Tsang inequality, Eq. (21)](https://arxiv.org/abs/1108.1829) applies because the partial transpose is positive. Therefore

$$
P_+-P_-=2\operatorname{Re}E_{10,01}
\le2\sqrt{P_{00}P_{11}}\le P_{00}+P_{11}.
$$

The simpler signed inequality avoids estimating a square root near zero. This is a separability check on a measurement made with trusted probes. It is not a device-independent Bell test.

As in [entanglement-assisted interferometry](lamps-protocol.md), prepare an independent auxiliary excitation in the balanced plus state across the sites. At each site flag the local one-particle superposition $(|1,0\rangle+|0,1\rangle)/\sqrt2$ of signal and auxiliary. Reject other local occupations. For two joint flags the only contributing amplitudes have the signal and auxiliary at opposite sites. Each contributes a factor $1/(2\sqrt2)$ multiplying the corresponding signal amplitude. Thus

$$
c=\frac{1+2\sqrt{p(1-p)}\cos\phi}{8},\qquad
(P_+,P_-,P_{00},P_{11})=(1/4,0,0,0).
$$

The local click probabilities are $d=h=1/4$. No double flag on joint vacuum or on input $|11\rangle$ is possible since those preparations have total number one or three including the auxiliary. For the plus input the shared bound is saturated. A classical switch can also achieve that *one* probability at these local calibrations, yet cannot reproduce all four calibration results. Erasing the coherence of the auxiliary leaves $c=1/8$ for either sign. The extra excitation pays for a two-site record. There is no splitting of one indivisible photon in this example.

## Source defects, timing and recovery

For a preparation $(1-\epsilon)\rho+\epsilon\sigma$ any event probability changes by at most $\epsilon$ from that of $\rho$. For a coherent defect use a bound on trace distance instead. An outside-sector weight $\epsilon$ alone can cost order $\sqrt{\epsilon}$ in trace distance. For the signed test each fixed setting has only one nonzero sign, so its conditional bias is bounded by the corresponding event-probability error. Use the setting-weighted average if budgets differ. Include herald leakage, mismatched modes, incorrect phase, losses outside calibration, missed and ambiguous records, afterpulsing and time-window drift.

For [ordinary threshold detectors](lamps-counter.csv), use Fock probabilities $P_n$ in one input to a lossless splitter of power ratio $p=.7$. The unused input is vacuum. For illustration use gate width W in ns, acceptance efficiency $\eta=.8(1-e^{-W/3})$ for an exponential response, independent Poisson dark activity $d=1-e^{-10^{-6}W}$, and independent live probability l per station. A counter not ready returns zero. With $G(z)=\sum_nP_nz^n$, the probability of two clicks is

$$
l^2[1-(1-d)(G(1-p\eta)+G(1-(1-p)\eta))+(1-d)^2G(1-\eta)] .
$$

Direct binomial splitting followed by local response gives all four probabilities. For W = 10 and fully recovered detectors, the pure one-photon source gives .0000077146 both. A .03 vacuum, .96 one and .01 two mixture gives .00250711 both. The arrival hazard here is illustrative. Calibrate timing with independent known pulses and dark activity with the source blocked. Leave a gap longer than measured recovery, for example a 1 microsecond period only after verifying recovery by 990 ns for the 10 ns gate. Preserve every readiness and timestamp record including infinity for misses. If dependence persists, the independent trial calculations do not apply. Use the same gate at both sites, without an additional pairwise cut.

## Reproduction, designs and possible failures

[Code](lamps.py) represents each local effect E by a flag coupled through a block unitary with blocks $\sqrt{I-E},-\sqrt E,\sqrt E,\sqrt{I-E}$ in row order. It propagates the input and optional auxiliary through the two separate unitaries. This is a probability implementation. An energy source for a general coherent flag rotation remains to be specified. [Record table](lamps-records.csv) includes asymmetric p, dephasing, reversed phase and a deliberately communicating control that changes one marginal from zero to one. The valid unconditional marginal checks pass to $10^{-9}$. The communicating rule is excluded.

A separate optimization [table](lamps-data.csv) uses all real symmetric C, without assuming exchange symmetry. Averaging with the complex conjugate preserves the real plus objective. Linear inequalities on sampled real vectors approximate the four positivity cones from outside, adding each violating eigenvector until negative eigenvalues are below $2\times10^{-10}$ in magnitude. Feasible local constructions supply inner bounds. Endpoints agree within $10^{-6}$ including the withheld cases. Cases with a zero eigenvalue are covered analytically. Numerical rounding at probability zero is harmless.

**Test I.** Use four independent calibration samples of 65,536 gates each. For each site require at most 3,669 clicks on vacuum and at most 30,315 with one excitation. These cutoffs give one-sided Clopper–Pearson upper limits plus .001 adverse bias below .060 and .470 respectively, each using tail .0005. If any check fails do not reject. For the 8,192 test gates, the independent bound is at most $2(.060)(.470)+.003=.0594$ including bias. Reject at 600 or more double clicks. Exact binomial tails plus .002 calibration allocation give size below .002001. At the shared switch alternative the adverse double probability is .087. Subtract the four calibration failure probabilities at .051 and .451 from the test power to obtain at least .99999.

**Test II.** Randomize the four trusted probes independently and uniformly. On a double flag score +1 for plus, −1 for any other probe. Otherwise score zero. The separable mean is at most zero before bias and the entangled auxiliary gives $1/16$. For 16,384 independent launches reject at a sum of at least 512. Using adverse means .003 and .0595 and Hoeffding on $[-1,1]$ gives size below .00145 and power above .99859. Both tests together stay below the .01 family allocation. [Power table](lamps-cost.csv) includes 50,000 illustrative repetitions per case with seed 3001201. Test I simulations concern the test sample only, and Test II simulations use artificial endpoint distributions with the adverse means. The probability inequalities supply the guarantees.

A rejection would first require checking independence, probe integrity, station isolation and whether a nominally unobserved reference is shared. There is no experiment here establishing those premises.

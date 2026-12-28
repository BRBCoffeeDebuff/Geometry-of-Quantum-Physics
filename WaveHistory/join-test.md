# 27A · Independent checks and a falsifiable optical comparison

[Reader explanation](join.md) · [Proof](join-proof.md) · [Protocol](join-protocol.md) · [Simulation](join.py) · [Reproduction](README.md#reproduction)

## From a choice of optics to a decision

Use a phase-stable, narrowband, two-guide, reflection-free coupler. Hold polarization, common propagation phase convention and source spectrum fixed. Prepare unit input only in guide 1 and no field in guide 2. Keep the unused guide connected across the join. In ordinary coupled-mode optics, after removing common phase, a section has $U(a)=\exp(-ia\sigma_x)$, where $a$ is integrated coupling in radians. The matrices act on two coherent fields or on the two amplitudes of one excitation. They give the same normalized power and ideal single-excitation probabilities. For a first setting $a_i$ and second $b_j$, use $\tan a_i,\tan b_j\in\{0.4,0.8\}$ in the first quadrant, calibrated separately.

A primary reading is upper power divided by independently known incident power. Use all source launches, including low and zero transmissions. For calibrated power fractions in $[0,1]$ the inference below needs bounded independent readings. For the synthetic ideal counter version, each trial has exactly one excitation and both outputs are read perfectly, so the complement is the lower count. In the main experiment the model predicts no empty or coincident records. Physical counters with loss or other input sectors need a calibrated response model before that interpretation. No conversion from fractional classical action is made.

For matched guides the single powers are $L_i=\cos^2 a_i$ and $R_j=\cos^2 b_j$, and joined powers are $T_{ij}=\cos^2(a_i+b_j)$. Define $u_i=\tan a_i,\ v_j=\tan b_j$. Since $u_i v_j<1$,

$$
 r_{ij}=\sqrt{L_iR_j/T_{ij}}-1=\frac{u_i v_j}{1-u_i v_j}.
$$

All four are positive so each pair passes. Their determinant is positive when the two $u$ and two $v$ are distinct and ordered the same way. After removing the common factor $u_1u_2v_1v_2$ the numerator over the product of four denominators is $(u_2-u_1)(v_2-v_1)$. This contradicts the [single-amplitude requirement](join-proof.md#what-power-alone-tests-in-one-complex-mode). It is a noiseless counterexample to that model conditional on conventional wave optics.

**Controls.** In the deliberately modified apparatus multiply guide 2 by $-1$ at the join. Then $T_{ij}=\cos^2(a_i-b_j)$ and every $r$ is negative. Absorb the lower wave instead and $T_{ij}=L_iR_j$. All $r$ vanish, consistent with one surviving amplitude. Missing power equals the absorbed fraction $1-L_i$. [Both output powers and absorption](join-optics.csv) follow from matrix exponentiation. The primary test uses neither modification.

## Simultaneous intervals

For the two single settings on each side and the four pairs, take $N=400000$ independent readings **per setting**. Randomize and interleave settings. The assumed net systematic bound is $b=0.001$ per mean. At family risk 0.01 use the two-sided Hoeffding radius

$$
 \rho=b+\sqrt{\log(16/0.01)/(2N)}=0.00403681 .
$$

For measurements clipped only at the level of the confidence interval to the physical range, use lower single bounds and upper joined bounds for a lower $r$, and reverse for the upper $r$. A strictly negative upper $r$ rejects directly. Under the null truncate negative lower bounds to zero. A zero lower transmission needs an unbounded upper ratio. Multiply interval endpoints to enclose each nonnegative product. Reject when these intervals are disjoint. Reusing single readings creates dependence but the simultaneous rectangle still covers the true vector. A pass can be inconclusive since interval arithmetic enlarges the feasible set. This is one family, with no separate significance assigned to the fits and controls.

| Calculation | Diagonal product | Other product | Disjoint |
|---|---:|---:|---|
| Exact two-mode values | 0.33862 | 0.22145 | Yes |
| Intervals centered at those values | 0.29771–0.38555 | 0.20275–0.24141 | Yes |
| Simulated counts | 0.29830–0.38604 | 0.20327–0.24200 | Yes |
| Twice the radius at exact values | 0.26178–0.43987 | 0.18525–0.26270 | No |

[Counts and intervals](join-counts.csv) · [Product limits](join-test.csv). Seed 270002. The last row preserves a failure of the conservative power calculation. The preselected run rejects but its size does not guarantee disjoint intervals throughout the simultaneous uncertainty rectangle. A radius of 0.008 on exact values still separates the products. Requiring $2\rho\le0.008$ gives **409,876 launches per setting** for a fresh design. On the joint coverage event every propagated interval is then contained in that larger rectangle for the stated alternative. This sufficient number assumes the same deterministic calibration allowance.

Use independent bypass power references, balanced meter checks, guide phase scans and isolated coupling calibration. Check drift, reflections and residual upper inputs at the nominally empty port, relative delay, dispersion, connector changes, losses, source fluctuation, and detector linearity. A fractional power reading with unbounded additive noise requires different statistical bounds. Include any calibration uncertainty in a joint budget before applying the test. Preserve times and both power readings where available. A common local device has no remote input. Missing data cannot silently be dropped.

The narrow claim rejected would be **one complex wave amplitude at each cut plus the regular, local, neighbor-independent positive cost with free exit and the stated power calibration**. Keeping both physical guides is already a conventional explanation. This is a possible analogue demonstration. It is a poor reason to build an experiment to distinguish quantum mechanics from classical waves.

## Independent minimization and fits

The [script](join.py) constructs 12 examples for one, two and three complex modes using seed 270001. Each has two sections of unit length. Four cases per dimension include a right panel with zero state penalty. No simultaneous diagonalization was imposed. The largest norm of $[K^{-1},P]$ in the scan was 0.126. Hamiltonian propagation exponentiates the two first-order systems and imposes only the final zero momentum. The reconstructed identity $D^{-1}-I=K^{-1}P$ agrees within $1.4\times10^{-15}$.

A different solver samples **all** interior and terminal wave coordinates, sums midpoint costs using finite differences for the derivatives and solves the positive system for the unconstrained unknowns. It receives no compositional answer. The worst operator-norm endpoint errors over the twelve cases at 8, 16, 32 and 64 intervals per panel were $3.242\times10^{-4},8.099\times10^{-5},2.024\times10^{-5},5.061\times10^{-6}$. Every sequence decreased. [Mesh table](join-mesh.csv). These are discretization errors, distinct from power-meter uncertainty.

[Constructive fit](join-fit.csv) realizes the first three optical pairs by the frames in the proof and solves the endpoint equations directly. It predicts 0.07949649 at the fourth pair, against 0.04818560 from the two-mode calculation. The held-out label here refers to the three-pair algebraic fit. The primary decision was always the joint test on all eight rates.

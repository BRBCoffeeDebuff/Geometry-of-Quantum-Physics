# 24B · What did the source actually prepare?

[Research index](README.md) · [Prior results and design](source-protocol.md) · [Calculations](source.py) · 28 December 2026

Think of two distinguishable spins starting in opposite states, $01$. A coupling can exchange the two states. Stop halfway through that exchange. There are now two coherent alternatives, $01$ and $10$. Adjust one phase and they have equal size and opposite sign. This is the singlet. Its special feature is that two analyzers aligned in **any** direction give opposite results. Testing just the original direction would miss the role of phase.

The [previous note](contact.md) explains which joint states a sufficiently controllable pair can have. It leaves the choice of source open. Here the source uses one measured exchange pulse and one local phase. This is a reproduction of known quantum predictions from that choice of controls. It has no new detector dynamics.

## A worked case with two independent sources

Each source sends out one pair with 80% weight on $01$ and 20% on $10$, with a relative minus sign. Send one spin from each source into a four-outcome station. Keep the two remaining spins at separate laboratories. The middle station reports two bits. The second bit tells whether the input labels had even or odd parity. The first distinguishes two relative phases within that parity class.

| Middle report | Probability per report | Entanglement of the outer pair, on a scale from 0 to 1 |
|---|---:|---:|
| 00 or 10 | 0.16 each | 1 |
| 01 or 11 | 0.34 each | 0.470588 |

The first two reports leave alternatives with equal magnitude, since either way one source contributes its smaller amplitude and the other its larger one. The other reports compare two large factors with two small ones. So in 32% of all runs the outer pair is maximally entangled when sorted by the middle label. The mean concurrence, the entanglement measure used here, is 0.64. If the label is ignored the outer state is a product of its initial marginals. No local observer can detect the sorting without receiving the label.

## Source and analyzer assumptions

All calculations use distinct two-level systems, the aligned joint geometry of [24A](contact.md) and sharp projective measurements. The source is a specified isotropic exchange Hamiltonian with integrated dimensionless pulse area $\theta$ in the following convention. Write $X,Y,Z$ for Pauli matrices, $F$ for exchange and adjacent letters in a product for tensor factors.

$$
H_{\rm ex}=(XX+YY+ZZ)/2=F-I/2 .
$$

Conventional propagation gives $e^{-\mathrm i\theta H_{\rm ex}}|01\rangle$ proportional to $\cos\theta|01\rangle-\mathrm i\sin\theta|10\rangle$, since $F^2=I$. Apply $\mathrm{diag}(1,-\mathrm i)$ on the first spin. This gives

$$
|\psi_\theta\rangle=\cos\theta |01\rangle-\sin\theta |10\rangle .
$$

This calculation is also a rotation of a real pair of coefficients after absorbing the quarter-turn. The phase plate is a physical setting. Removing it at $\pi/4$ leaves $\langle ZZ\rangle=-1$ but $\langle XX\rangle=0$ instead of $-1$. The singlet at $\theta=\pi/4$ now follows without imposing a target conditional state or rotational invariance of the source. We did assume the exchange coupling and an initially oriented product.

For $0\le\theta\le\pi/2$ put $c=\sin 2\theta$, $r=\cos 2\theta$. The local vectors are $r\hat z$ and $-r\hat z$. Multiplying the Pauli matrices gives the correlation matrix $M=\mathrm{diag}(-c,-c,-1)$. For local unit directions $a,b$ and signs $s,t$,

$$
P(s,t|a,b)=\tfrac14(1+sra_z-trb_z+st\,a^t M b).
$$

At the singlet $r=0$, $M=-I$. The unit circle $r^2+c^2=1$ explains why larger bias gives less transverse contrast for this pure family. For a mixture of the two alternatives without coherence the same bias can have zero transverse contrast. The two numbers then no longer describe the same circle.

### Bell and contextuality checks

Set $A_0=Z,A_1=X$, $B_{0,1}=-(Z\pm cX)/\sqrt{1+c^2}$. For the CHSH combination $E_{00}+E_{01}+E_{10}-E_{11}$ substitution gives $2\sqrt{1+c^2}$. A setting-independent shared seed with independent local responses has absolute value at most 2 by grouping $A_0(B_0+B_1)+A_1(B_0-B_1)$ for deterministic signs, then averaging. Random local responses can be included in the seed. A global minimizing rule fed both settings abandons that local factorization. Agreement with these outcomes supplies no Bell-local explanation.

For one pair also use the Peres–Mermin square

$$
\begin{pmatrix}
XI&IX&XX\\
IY&YI&YY\\
XY&YX&ZZ
\end{pmatrix}.
$$

Each row or column consists of commuting observables. The products are $+I$ except for the final column's $-I$. A single preassigned sign for each entry must yield positive total product across all six contexts since every entry occurs twice. The signed score with the last column subtracted is at most 4, while the operator score is 6 for any state. [All 512 assignments](square.csv) were checked. This rules out that deterministic, context-independent assignment. Imperfect measurements need operational equivalence checks and a different noncontextuality analysis, as discussed by [Krishna et al.](source-protocol.md).

### Deriving the swapping records

Let the two independent sources act on AB and CD at pulse areas $\theta,\phi$. The matrix of amplitudes for one pair is

$$
S_\theta=\begin{pmatrix}0&\cos\theta\\-\sin\theta&0\end{pmatrix}.
$$

The joint amplitude on $a,b,c,d$ is the product $(S_\theta)_{ab}(S_\phi)_{cd}$. Apply a controlled flip from B to C and a Hadamard on B, then read both in the computational basis. The amplitude of report $uv$ given input $bc$ is

$$
(B_{uv})_{bc}=2^{-1/2}(-1)^{ub}\mathbf1_{b\oplus c=v}.
$$

The unnormalized outer matrix is therefore $L_{uv}=S_\theta B_{uv} S_\phi$ by summing the two inner indices. The joint probability with arbitrary outer projectors $P,R$ is the squared norm of $(P\otimes R)\mathrm{vec}(L_{uv})$ in row order. The middle probability is $p_{uv}=\|L_{uv}\|_F^2$. For positive probability the normalized pure-state concurrence is $2|\det L_{uv}|/p_{uv}$. Determinants multiply, so

$$
p_{uv}C_{uv}=\frac{\sin(2\theta)\sin(2\phi)}4,\qquad
\sum_{u,v}p_{uv}C_{uv}=\sin(2\theta)\sin(2\phi).
$$

A zero-probability branch has zero contribution and no assigned conditional state. Summing the four unnormalized outer projectors cancels the station by unitarity and gives $S_\theta S_\theta^\dagger\otimes S_\phi^t\bar S_\phi$. This is the straightforward standard derivation. The simulation checks it against a 16-component evolution with no conditional states in the input.

### An all-trial network comparison

Let $q=\sin(2\phi)$. At the two outer laboratories use $A_x,D_z=\cos\alpha\, Z+(-1)^{x\ {\rm or}\ z}\sin\alpha\,X$ with the respective local setting bit. Choose $\tan\alpha=\sqrt{cq}$. Write $B_0=(-1)^v$ and $B_1=(-1)^u$ for the simultaneous $ZZ$ and $XX$ station signs. With independent uniformly assigned settings define

$$
I=\tfrac14\sum_{xz}\langle A_x B_0 D_z\rangle,\qquad
J=\tfrac14\sum_{xz}(-1)^{x+z}\langle A_x B_1 D_z\rangle .
$$

Here $J$ is the conventional name for a measured contrast, unrelated to the quarter-turn operation. The independent-source local bound is $\sqrt{|I|}+\sqrt{|J|}\le1$. Indeed with independent hidden variables for the two sources, the absolute value of $I$ is bounded by the product of the two expected absolute half-sums of outer responses. For $J$ use half-differences. Each wing's absolute half-sum plus absolute half-difference is at most one for responses in $[-1,1]$. Cauchy–Schwarz gives the stated bound, even allowing a joint central response to both source variables.

By independence of the prepared quantum pairs, $I=\cos^2\alpha$ and $J=cq\sin^2\alpha$. Thus the score is $\sqrt{1+cq}$. Keep missing outputs as zero-valued responses. If each station independently reports with probability $\eta$, independent also of setting and outcome, both contrasts scale by $\eta^3$ and the score by $\eta^{3/2}$. The bound on local models does not require fair sampling with this scoring rule. The **prediction** of that scaling does require the stated thinning model.

| Contacts | Ideal score | 95% independent reporting per station |
|---|---:|---:|
| Two singlets | 1.41421 | 1.30948 |
| Two 80/20 pairs | 1.28062 | 1.18579 |
| Unequal pulses 0.22 and 0.67 | 1.18939 | 1.10131 |
| Weak first pulse 0.0005 and second pulse 0.71 | 1.00049 | 0.92640 |
| First pulse off | 1 | 0.92595 |

Lack of a violation in the weak case does not establish local dynamics. The independent-source assumption must be defended separately. A common setting-dependent controller, shared drifting source clock or selected coincidences can invalidate the inference.

**Prospective precision.** In the primary two-singlet case use 20,000 independent scheduled launches total, each with fresh independent fair settings. Use the mean of each signed product including zeros, with the setting sign included in the second score. Simultaneous 99% radii on the two means are $\sqrt{2\log(400)/20000}<0.0245$ since the range is $[-1,1]$. With an additional independently bounded 0.010 systematic allowance per mean, reject the independent-source local model only if $\sqrt{\max(0,|\widehat I|-0.0345)}+\sqrt{\max(0,|\widehat J|-0.0345)}>1$. The expected diluted contrasts are both 0.4286875, giving a projected lower score above 1.25. This is a design calculation with one primary statistic, not experimental evidence. Establish source and setting independence, screen communication and memory, calibrate pulse area, phase, station labels, leakage, reporting rates and clock windows separately. Use a fixed launch identifier with missing records retained. A gate circuit housed under one controller checks arithmetic but cannot establish Bell separation. A four-outcome spin analyzer is assumed here. A photonic counter implementation would need its own efficiency, background, multipair and timing model.

### Unconditional local records

For arbitrary sign-dependent local kernels $K_A(r|s,x)$ including timestamp, energy bin, loss and late arrivals, let the remote and station readouts likewise sum to one including failures. Summing over those records leaves $\sum_s K_A(r|s,x)P_A(s|x)$, independent of the distant setting, since the remote quantum effects sum to identity. This also applies after a local gate that keeps late events as a separate flag. A table of selected coincidences cannot substitute for this calculation.

In [the audit](local.csv), the detector has a 5% miss probability and otherwise records a sign, time 1 or 2 in arbitrary units, and a low or high energy bin. Given positive or negative sign the early probabilities are 0.7 or 0.3, and the low-bin probabilities are 0.8 or 0.25. Conditional on the sign the two marks are independent. The gate closes at 1.5. The primary network contrast uses all reported records, including late records. These artificial kernels test accounting. They provide no physical clock or discrete energy law. Adding 0.1 to the early probability when the remote setting is 1 leaves sign frequencies intact but changes the unconditional missed-gate probability by **−0.095**. Reject that rule as a separated local detector. The [finite-sweep audit](remote.md) tests an actual proposed dynamics instead of an inserted time tag.

## What changed and what remains open

[Original design fed278b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/fed278b4f0ea1fec3a9763d7e193adc370cdd3ea) · [Pair and CHSH checks](pairs.csv) · [All middle results](branches.csv) · [Joint probabilities](joint.csv) · [Scores](network.csv) · [Local records](local.csv)

The 130 source and axis tests agreed to within $1.34\times10^{-15}$. The first computation of the switched-off source gave a false score of 1.0000000037252903. The residual in $J$ was $1.39\times10^{-17}$ and the square root magnified it. Accurate summation of the signed terms restored zero and passed the original $10^{-10}$ tolerance. Both scores are retained. No violation is inferred by rounding a value near one.

The geometry offers a compact circle for the bias and contrast and the same two-by-two contraction as ordinary wave mechanics. Per link it supplies one controllable exchange angle plus a phase and known input axes. A generic pure pair would require six real parameters. The two-source construction also requires preparation independence, a calibrated four-outcome joint analyzer and a readout rule. A centralized classical wave with 16 independently accessible modes can reproduce a joint amplitude calculation but has no demonstrated separation into independent local records. The calculation predicts nothing beyond conventional quantum mechanics. The physical selection of a particular record remains open.

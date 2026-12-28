# 25E · How many ways must we turn one input?

28 December 2026 · [Research record](README.md) · [Literature and frozen tests](exchange-protocol.md) · [The rotation sign](spin.md)

Send one particle from each side into a device that divides a wave equally between two exits. Sometimes the two particles leave together. Sometimes one leaves each way. Can counting these **splits** reveal whether we have bosons or fermions?

With identical independent inputs, bosons leave together and fermions split. The familiar drop in two-detector coincidences is the Hong–Ou–Mandel dip. But the input can itself carry a sign when its internal states are exchanged. This can reverse the result completely. Even an ideal dip by itself cannot decide which sign came from the particles.

**There is a way to decide if we can control the entire internal state space.** Suppose there are just two internal modes. Choose one of three settings on the second input at random. Leave the modes alone, interchange them, or flip the sign of just one. Count splits across all trials. Even with unknown entanglement between the inputs the mean split probability is at most **one third for bosons** and at least **two thirds for fermions**. The source must have the same preparation distribution regardless of the later choice.

![One setting can be ambiguous, three separate the two statistics with two controlled modes, and using fewer controls in higher dimensions can cost precision](exchange.png)

Two settings cannot guarantee the distinction. With four we can do even better. Add the combination of the interchange and the sign flip. Now the expected split probabilities are exactly 1/4 and 3/4.

**The general result.** For $d$ internal modes, the least number of fixed one-input unitary settings that can always distinguish the signs from ideal split probabilities is

$$
\boxed{2d-1}.
$$

This counts different settings, not the number of particles needed to estimate their probabilities. There is a substantial practical catch. With eight modes our example using 15 settings gives a guaranteed probability gap of only about $2.3\times10^{-12}$. A full set of 64 settings guarantees a gap of 0.125. The mathematical minimum can be a poor experiment.

An even bigger limitation is an uncontrolled degree of freedom. With just one extra binary label in each path, prepared together in an antisymmetric state, **every visible split and bunching test in this model can give the opposite answer**. Rotating polarization alone does not count as controlling a photon's spectrum, arrival time and transverse shape. This is a test of an assumed preparation and exchange law together. It cannot independently establish the statistics of light.

## What is prior and what is being tested?

The signed exchange formula, its reversal by an internal state, and the average over a uniformly random input are [established results](exchange-protocol.md). Our question concerns a fixed unknown input. A known matrix-space theorem gives the lower setting count. Li, Wang and Duan already attain the related dimension with an operator having positive definite partial transpose. Their adjustable vectors need not implement physical unitaries. The construction below imposes that additional restriction and uses equal weights. Priority of the constrained statement remains open.

## Technical appendix

### 1. A two-exit experiment

The sign $\sigma=+1$ selects symmetric total states and $\sigma=-1$ antisymmetric ones. Assume a single species in three dimensions, one particle in each of the orthogonal input paths, a known common internal space $\mathbb C^d$ and no inaccessible labels. Use an arbitrary internal density matrix $\rho$ on the two **path-indexed** factors. It need not have either swap symmetry by itself. For pure coefficients $c_{ij}$ with squared norm one, the two-slot wave is

$$
 \sum_{ij}c_{ij}\frac{|L,i\rangle|R,j\rangle+\sigma|R,j\rangle|L,i\rangle}{\sqrt2}.
$$

Apply $U$ in the right input only, then the same lossless splitter to every internal state, with transmission amplitude $\sqrt T$ and reflection $i\sqrt{1-T}$. Let $F$ exchange the two internal factors and define

$$
 F_U=(I\otimes U^\dagger)F(I\otimes U)=(U\otimes U^\dagger)F,\qquad
 w_U=\mathrm{Tr}(\rho F_U).
$$

The outgoing amplitude with slots ordered left then right is proportional to $T c' -\sigma(1-T)c'^t$, where $c'=cU^t$. Sum over both slot orders and extend by linearity. The full path-count probabilities are

$$
 P_{11}=T^2+(1-T)^2-2T(1-T)\sigma w_U,\quad
 P_{20}=P_{02}=T(1-T)(1+\sigma w_U).
$$

They sum to one and are unchanged on relabeling the slots. At balance $C_U=P_{11}=(1-\sigma w_U)/2$. This is the conventional destructive swap comparison. For independent pure modes $x,y$, $w_U=|\langle x|Uy\rangle|^2$. A distinguishable-particle model without coherence gives $C=1/2$. A classical balanced mixer with equal incident powers, common mode and uniform relative phase $\phi$ gives output powers proportional to $1\pm\sin\phi$, so the normalized intensity product averages to $1/2$ compared to 1 for orthogonal modes. That is a different measurement from two particles per trial. Classical powers require an instrument model to predict count records.

For fermions $P_{20}$ can be positive when the output path contains *different* internal states. The amplitude of two copies of any complete one-particle state is zero by antisymmetry. This reconciles the apparent bunching with exclusion.

### 2. Necessity, even if every individual setting is recorded

For any $n$ chosen unitaries $U_j$, suppose some nonzero $y$ has $\mathrm{span}\{U_j y\}\ne\mathbb C^d$. Pick a unit vector $x$ perpendicular to that span and normalize $y$. This fixed product input gives exactly $C_{U_j}=1/2$ at all settings under both signs. The full output distribution agrees. No use of the separate probabilities can resolve this case.

Thus the complex span of the $U_j$ must be transitive. [Davidson, Marcoux and Radjavi Thm. 1.2](https://arxiv.org/pdf/0706.2449) gives minimum dimension $2d-1$. To recall the reason, the conditions $z^t U_j y=0$ are $n$ hyperplanes on the projective variety of product tensors in $\mathbb{CP}^{d^2-1}$. It has dimension $2(d-1)$, the dimension of two independent projective vectors. The projective dimension theorem over the complex numbers guarantees a common point if $n\le2d-2$. Take $x=\bar z$ after normalization. This establishes necessity for fixed settings, even for nonlinear processing of their exact probabilities. It counts distinct allowed relative rotations. A continuous random choice counts as infinitely many settings.

### 3. Sufficiency by a fixed mixer and phase shifts

Define $M=\sum_j p_j F_{U_j}$ with setting probabilities $p_j$. If its least eigenvalue $g$ is strictly positive, every input gives

$$
 \overline C_+\le(1-g)/2,\qquad \overline C_-\ge(1+g)/2 .
$$

For this mean statistic equality on each side is attained on a ground eigenvector of $M$. Each $F_U$ is the partial transpose on the second factor of $|U\rangle\!\rangle\langle\!\langle U|$, where the unnormalized coefficient matrix of the ket is $U$. In indices $(i,j),(k,l)$ the entry is $U_{il}\overline{U_{kj}}$. Thus we seek a positive definite partial transpose from exactly $2d-1$ equal-weight unitary matrices. We now give them.

Use indices $0,\ldots,d-1$. Let $S$ have ones immediately below the diagonal and negative ones immediately above it, zero elsewhere. Take

$$
 V=e^{tS},\quad m=2d-1,\quad
 D_s=\mathrm{diag}_{a=0}^{d-1}(e^{2\pi i s a/m}),\quad U_s=D_s V D_s,\quad 0\le s<m .
$$

$t$ is a dimensionless mixing parameter, independent of propagation time. $V$ is real orthogonal. Use each setting with weight $1/m$. The two diagonal masks have the **same** phase slope. Averaging the matrix elements above kills every term unless $i+l=k+j$, since both sums lie between 0 and $m-1$. Thus $M$ breaks into blocks labeled by $r=i-j=k-l$. For $r\ge0$ its entries are

$$
 M^{(r)}_{jl}=V_{j+r,l}V_{l+r,j},\qquad 0\le j,l<d-r .
$$

For negative $r$ interchange the role of rows and columns in the factors, equivalent to replacing $t$ by $-t$. To prove strict positivity, take small positive $t$. The unique shortest sequence of nearest-neighbor steps from $b$ to $a$ in the exponential series gives $V_{ab}=t^{a-b}/(a-b)!+O(t^{a-b+2})$ for $a\ge b$. Above the diagonal use transposition and $-t$. Hence, for each fixed $r\ge0$,

$$
 \lim_{t\to0}t^{-2r} M^{(r)}_{jl}=
 \begin{cases}
 1/[(r+j-l)!(r+l-j)!],& |j-l|\le r,\\
 0,& |j-l|>r .
 \end{cases}
$$

The same limit applies at $-r$ with the same scaling. The matrix on the right has as entries the Fourier coefficients at $j-l$ of $(2+2\cos\theta)^r/(2r)!$, by the binomial expansion. Its quadratic form integrates that nonnegative weight times the squared modulus of a nonzero finite polynomial on the circle. The weight is positive almost everywhere, so the integral is strictly positive. Consequently each scaled finite block is positive definite for sufficiently small $t>0$. There are only finitely many blocks for each $d$, so a single $t$ works simultaneously. This proves the upper count. For $d=1$ one setting already suffices.

The short sequence in the exponential series is useful for establishing the sign of a limit. It does not identify a trajectory taken by a particle. Continuity also does not provide a dimension-independent useful margin.

### 4. Exact low-dimensional examples and precision

For $d=2$ use $I,X,Z$. The swap is $I-2|\psi^-\rangle\langle\psi^-|$ and the settings take its singlet to three orthogonal Bell vectors. The mean is $1/3$ on those vectors and 1 on the fourth. For example, an incident singlet of the internal path labels gives bosonic split rates $1,0,0$. The first test alone would have suggested fermions. The average is exactly $1/3$.

For $d=3$ the above $V$ at $t=\arccos(3/5)/\sqrt2$ is

$$
 V=\tfrac15\begin{pmatrix}4&-2\sqrt2&1\\2\sqrt2&3&-2\sqrt2\\1&2\sqrt2&4\end{pmatrix}.
$$

At $|r|=2$ the block is $1/25$, at $|r|=1$ its eigenvalues are $5/25,11/25$, and the central block has $1/25,15/25,1$. Five settings give a margin of $1/25$.

**Larger menus.** Using all $d^2$ cyclic shifts and diagonal Fourier phases with equal weights gives $M=I/d$ by the single-system depolarizing average. This reaches the largest possible margin since $\mathrm{Tr}(M)=d$. In fact for any $n$-setting probability mixture and $d>1$,

$$
 g\le\frac{n-d}{n(d-1)} .
$$

Indeed $\mathrm{Tr}(M^2)=\sum_{ij}p_i p_j|\mathrm{Tr}(U_i^\dagger U_j)|^2\ge d^2/n$. Every eigenvalue $x\in[g,1]$ satisfies $x^2\le (1+g)x-g$. Summation gives $\mathrm{Tr}(M^2)\le(1+g)d-gd^2$, as claimed. Three qubit settings attain that bound. We do not claim the best possible gap for five or more minimal settings in higher dimensions.

### 5. What a hidden label can erase

Suppose each input has a further label untouched by every $U_s$ and summed over at readout. The swap now factors into visible and hidden swaps. Append the hidden singlet $(|01\rangle-|10\rangle)/\sqrt2$ independently of the visible state. Its swap eigenvalue is $-1$. Replacing $\sigma$ by $-\sigma$ while adding this singlet leaves every displayed path-count probability unchanged, **setting by setting**, at any splitter ratio. This is the two-particle case of [Shchesnovich, Table I](https://arxiv.org/pdf/1412.0279). No number of additional visible rotations can resolve it. It survives any identical stochastic processing of these counts. Measurements resolving the hidden labels are outside this equivalence.

For the full $d^2$ average the measured mean now gives just $\sigma\langle F_{\rm hidden}\rangle/d$ for $1-2\bar C$, even with correlations between visible and hidden variables. A lower bound on the hidden swap expectation is a physical input. Independence with identical pure hidden modes gives one, while uncorrelated mixed modes give nonnegative overlap which can vanish.

## Attempts to disprove the result

[Simulation](exchange.py) · [All designs](exchange-designs.csv) · [Small-angle limits](exchange-limit.csv) · [High-precision check](exchange-margins.csv) · [Explicit particle propagation](exchange-outputs.csv) · [Hidden control](exchange-hidden.csv)

The code forms two-slot waves with the required symmetry, applies a path-controlled internal unitary and an ordinary splitter to both slots, then sums squared amplitudes over the unresolved modes. It also calculates the signed swap formula independently. With 32 random pure states per dimension, product states, mixtures and least-eigenvalue inputs for $d=2,3,4$, the largest error including a common basis change and the hidden singlet was below $2.4\times10^{-15}$. At splitter transmission 0.58 the sign is measured around the distinguishable baseline 0.5128. The symmetric contrast is reduced by $4T(1-T)=0.9744$. The explicit fermion wave retained zero equal-slot occupation.

The full complex matrix eigenvalues agreed with real high-precision block calculations within $1.8\times10^{-15}$ in absolute value. This small error can still reverse the sign. At $d=8,t=0.1$ the double-precision calculation gives about $-1.36\times10^{-15}$ and the 65-digit calculation gives $+3.93\times10^{-22}$. At zero coupling the true least eigenvalue is zero throughout and tiny negative numerical values are artifacts. By contrast $t=0.8$ gives a genuinely negative minimum in every dimension tested, so the proposed **uniform mean** fails for that choice. These are numerical checks, with the existence proof independent of the computations. Removing one setting from the minimal sets also removed strict positivity. The plot uses the explicit qubit and three-mode examples, then $t=0.5$ for the rest. It describes the chosen constructions only.

**Proposed experiment.** Calibrate a lossless balanced mixer and a complete two-mode internal basis, then independently verify the $I,X,Z$ transformations, input number, balance, mode leakage and detector bias. Randomly choose one of the three settings uniformly after preparation. Keep every trial. Register two left, split, two right, and unresolved records separately. Count a split only if confirmed. Unknown misses and false reports must be included in the bias budget, with no renormalization. Require all sources of absolute systematic error on the mean together to be at most 0.01. If the full internal space cannot be bounded, test only the joint model of source, operations and readout.

For 400 independent trials, Hoeffding's inequality gives two-sided 95% half-width $\sqrt{\log(40)/(2\cdot400)}+0.01<0.078$ including that allowance. Use one confidence event. Exclude the symmetric model if the lower endpoint exceeds $1/3$ and the antisymmetric model if the upper endpoint is below $2/3$. Excluding both would signal a failed premise. The remaining settings and simulations are diagnostics. This trial budget presumes a known two-particle sector and sufficiently accurate readout. It cannot be transferred directly to real photon counters. The four-setting case trades one more transformation for a larger separation and no dependence of the mean on the controlled state.

**Assessment.** The ordinary calculation uses an unknown $d^2$-dimensional internal density matrix with up to $d^4-1$ real parameters and a sign. The control geometry can eliminate the need to reconstruct this matrix to infer the sign. The experiment still needs a known mode space, calibrated operations, exchange symmetry and quantum or equivalent count readout. The minimal count is a mathematical efficiency result within that model. It gives no prediction for why Nature pairs a given spin with its observed statistics.

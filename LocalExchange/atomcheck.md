# 72Y · How much can a thermal atom miss?

[Index](README.md) · [Prior work and test design](atomcheck-protocol.md) · [Program](atomcheck.py) · [Data](atomcheck-data.csv) · [Controls](atomcheck-controls.csv) · [Hidden peaks](atomcheck-hiding.csv) · [Trials](atomcheck-trials.csv) · [Replay](README.md#replay)

**One bad step in a ladder can disappear from a measurement.** Let an atom trade one excitation with a wave. A pulse can make the atom and the wave exchange places and then return exactly where they started. If the only mistake in the energy ladder occurs at this step, the work meter reads zero. Repeat that pulse a million times and the mistake remains invisible.

Try a fresh pulse strength each time. In our first example the expected cost rises from zero to .04060 times the thermal energy. The harder question is what a small cost rules out when we have no idea where the mistake might be. Under the assumptions below it limits how far the **entire joint state** can be from a thermal wave independent of its hidden surroundings. The bound applies even when energy eigenstates mix different clock readings.

![A fixed pulse misses the first energy step. Two fixed pulses become insensitive to a population at high occupation while a random pulse still detects it.](atomcheck.png)

The second graph concerns a different mistake. The wrong distribution piles up far above the ground. The two fixed pulses have no common perfectly hidden step, yet their sensitivity can fall arbitrarily close to zero. The continuous test keeps working.

## What the laboratory would have to do

Prepare the wave and its inaccessible surroundings in equilibrium at a measured temperature. Independently prepare a two-level reference at that same temperature. Give the reference the proposed physical gap $s/\beta$, where $\beta=1/(k_{\rm B}T_{\rm bath})$ and $s=\beta a\omega>0$ for the trial action a and clock frequency $\omega$. With the coupling off at each end, apply one controlled exchange per preparation. Draw its dimensionless area t from a normal distribution of mean zero and variance one. A negative sign is a phase reversal. The absolute value alone works for the measured work because the thermal reference is diagonal and its phase flip changes the sign of t.

Measure the total energy change of system **and** reference, including the effect of hidden interactions. For an isolated cycle this is work done on the pair. Actuator dissipation outside the pair must be independently removed. Count all preparations. A change in the atom's excitation alone is insufficient. In the [hidden switch](onepush.md) control it averages to zero, but the mean work in thermal units is .54340. Conventional quantum mechanics predicts both numbers.

This is a proposed experiment. The proof assumes a calibrated unitary in the control frame, even when the physical energy is mistuned. A passive resonant device whose actual interaction depends on that mistuning requires a separate calibration. An atomic reference, an equilibrium preparation and the single-excitation matrix elements are substantial extra physics. The test does not create a fundamental action scale.

## Statement

Use the usual oscillator number basis tensored with an arbitrary spectator space R. The unknown energy H on both has a faithful density operator $\rho=e^{-\beta H}/Z$. Assume finite initial and averaged final energy. Neither additivity of H nor stationarity under a separate clock is required. Assume the initial joint state
$$
 \Gamma=\rho\otimes\gamma,\qquad \gamma=g\,\mathrm{diag}(1,q^2),
 \qquad q=e^{-s/2},\quad g=(1+q^2)^{-1}.
$$
For each $n\ge1$ the Jaynes–Cummings unitary acts as $\cos(t\sqrt n)I-i\sin(t\sqrt n)\sigma_x$ on $|n,g\rangle, |n-1,e\rangle$, leaving the spectator alone. Here the ket label g denotes the ground state. Leave the vacuum with a ground-state reference unchanged. A finite ladder leaves the unmatched top state unchanged too.

Write $w=\beta\,\mathbb E W$ for mean total work in thermal units and $\tau_s$ for normalized weights $e^{-sn}$ on the oscillator. Then **there is a spectator state $\eta$** such that
$$
 \boxed{\quad
 \left(\tfrac12\|\rho-\tau_s\otimes\eta\|_1\right)^2
 \le C_s w,\qquad
 C_s=\frac{1+e^{-s}}{(1-e^{-2})(1-e^{-s/2})^2}.
 \quad}
$$
The constant is independent of cutoff and spectator size. This compares probabilities for every measurement on the prepared system, including its hidden part. It controls neither the worst eigenvalue of H nor the work variance. At $s=1$, $C_s=10.2183$. Certifying trace distance at most .1 by this bound needs an **upper** confidence limit on w below .000979 approximately. The .005 bias budget used for discrimination below cannot do this.

At exactly zero work, taking the Gibbs logarithm yields $H=(s/\beta)N+H_R$ with tensor identities implicit, including an arbitrary reference offset in $H_R$. The converse follows by conservation on each exchange pair. [Zero dissipation and invariant states are established results](atomcheck-protocol.md). The quantitative statement here uses the random pulse to control all levels together.

## Proof

**1. Work controls the change of a square root.** In the eigenbasis of the uncoupled total energy let $p_i$ denote the Gibbs weights of $\Gamma$. Averaged squared amplitudes $M_{ji}=\mathbb E |(U_t)_{ji}|^2$ are symmetric since $U_{-t}=U_t^\dagger$ and the area law is symmetric. Total work is measured with the same uncoupled Hamiltonian at both ends. Symmetrizing gives
$$
 w=\tfrac12\sum_{i,j} M_{ji}(p_i-p_j)\log(p_i/p_j)
 \ge 2\,\mathbb E\|[U_t,\sqrt\Gamma]\|_2^2.
$$
Here $\|\cdot\|_2$ is the Hilbert–Schmidt norm. The scalar inequality follows from $(x-y)\log(x/y)\ge4(\sqrt x-\sqrt y)^2$, by Cauchy–Schwarz applied to the integral of $u^{-1/2}$ between the endpoints. Lower bounded energies and the finite means justify the symmetrization.

Put $A=\sqrt\rho$ and $S_t|n\rangle=\sin(t\sqrt n)|n-1\rangle$, with zero at the bottom. The two off-diagonal atom blocks of the commutator have equal squared norm $g\|S_t A-q A S_t\|_2^2$. Dropping the two nonnegative diagonal contributions gives
$$
 w\ge4g\,\mathbb E\|S_t A-q A S_t\|_2^2 .
$$

**2. Control every diagonal of the matrix.** Write $A_{mn}$ for operator blocks on R, zero when an index is negative. Set $h_n=\sin(t\sqrt n)$ and
$$
 v_n=\mathbb E h_n^2=(1-e^{-2n})/2.
$$
The crucial facts are $v_1>0$ and $v_m\ge v_n$ for $m\ge n$. For $m\ge1$ and $0\le n\le m$ define
$$
 r_{mn}^2=\mathbb E\|h_m A_{mn}-q h_n A_{m-1,n-1}\|_2^2.
$$
These are distinct blocks at positions $(m-1,n)$ of the preceding difference. On the main diagonal put $d_{nn}=\|A_{nn}-q^n A_{00}\|_2$. Then $d_{00}=0$ and
$d_{nn}\le q d_{n-1,n-1}+r_{nn}/\sqrt{v_1}$ by using the identical sine on the two terms. Below the diagonal put $d_{mn}=\|A_{mn}\|_2$. The triangle inequality in the space of square-integrable random blocks gives
$$
 d_{mn}\le q\sqrt{v_n/v_m}\,d_{m-1,n-1}+r_{mn}/\sqrt{v_m}
 \le q d_{m-1,n-1}+r_{mn}/\sqrt{v_1},
$$
where the predecessor is zero at $n=0$. No independence between the sines is needed.

On each diagonal, iteration convolves the errors with $1,q,q^2,\ldots$ of sum $1/(1-q)$. The triangle inequality for shifted square-summable sequences bounds the norm by that sum times the error norm. Reflect the lower half using Hermiticity, overcounting the diagonal by at most two. Thus
$$
 \left\| A-\sum_n q^n|n\rangle\langle n|\otimes A_{00}\right\|_2^2
 \le\frac{2\sum_{m\ge1,\,0\le n\le m}r_{mn}^2}{v_1(1-q)^2}
 \le C_s w.
$$
The reasoning uses only square-summable blocks. It applies to a finite truncated ladder and to a full oscillator.

**3. Convert the bound to a state.** Orthogonally project A onto the Hilbert–Schmidt subspace $\sqrt{\tau_s}\otimes B$. The closest projection is $P A=\sqrt{\tau_s}\otimes B_*$ where $B_*=\sum_n\sqrt{(\tau_s)_{nn}} A_{nn}$ is positive and nonzero. Its squared error $1-\|P A\|_2^2$ is at most the preceding bound. Vectorize A and $P A/\|P A\|_2$ as purifications. Their inner product is $\|P A\|_2$. Partial trace cannot increase their trace distance. This proves the claim for $\eta=B_*^2/\operatorname{Tr} B_*^2$.

For finitely many oscillator factors with individually selectable exchanges, apply the argument to each using all others as spectators on fresh copies of the **same** preparation. The projections $P_j$ commute. The squared error of their product is at most $\sum_j C_{s_j}w_j$ by orthogonal decomposition. The projected spectator block is again positive. This costs one selectable coupling per tested direction, including independent directions at equal frequency. [72X](manycolors.md) explains why one fixed displacement cannot separate those.

## Why any finite list can fail

A single area $\pi$ closes the first link. Take $s=1$ and energies in thermal units $E_n=n+.8\,\mathbf1_{n>0}$. Higher links have exactly the right gap. Even an infinite sample gives zero work at $\pi$. With the random pulse, only the first pair contributes and
$$
 w=.8\,v_1\,\frac{e^{-1}(1-e^{-.8})}
 {(1+e^{-1})(1+e^{-.8}/(e-1))}=.04060418\ldots .
$$

A stronger failure holds for **any fixed finite menu** of areas $t_l$, even with no shared trapped level. Choose integers $k\to\infty$ such that all $k t_l/\pi$ approach integers simultaneously. Partition the unit cube into equal small boxes and apply the pigeonhole principle to successive multiples modulo one. Unbounded denominators follow as boxes shrink, unless there is an exact common denominator, whose multiples then work.

Let $M=k^2$ and choose a faithful Gibbs state with dimensionless energy $|n-M|$ at $s=1$. Its distance from the target approaches one, by considering $n>M/2$. For any fixed integer j, $\sqrt{M+j}-k\to0$, so all the exchange probabilities near this peak approach zero. The work per exchange has magnitude at most two. Population tails around the peak are bounded uniformly by geometric tails. Truncate those tails first and then take the limit. Every menu work mean tends to zero. A fixed state-independent guarantee tending to zero with the menu readings is impossible without further constraints. This example permits an energy decreasing up to M and arbitrarily high clock occupation.

The [high-level check](atomcheck-hiding.csv) uses $\pi,\pi\sqrt2$ with equal probability. They have no common closed edge for $n\ge1$. Take successive Pell denominators for $\sqrt2$. At $M=32{,}959{,}081$ the work is about $1.08\times10^{-7}$, while Gaussian averaging gives .46212. For this law only the lower half of the peak contributes. The omitted sum beyond 64 edges is below $4e^{-64}$. The displayed distance rounds to one.

A finite sample drawn afresh from a continuous distribution estimates a population average for a fixed system independent of those draws. Publishing a finite menu ahead of time as the **entire distribution** changes the theorem. A digital approximation needs a bandwidth or tail check, verified physical randomness, or a new estimate. An upper confidence bound on the population work also needs genuine control of the sampling tails.

## Independent checks and limits

The [matrix calculation](atomcheck-controls.csv) diagonalizes the coupling and averages the resulting phase differences. It checks a direct matrix exponential at .83, Gauss–Hermite integration from 16 to 128 nodes, and [separate transition sums](atomcheck-data.csv) at 12, 24 and 48 levels. Cutoff 48 and order 128 pass the $10^{-7}$ work test. A rotation of .19 radians between $|2j,0\rangle$ and $|2j+1,1\rangle$ in a ladder with spectator cost $\log3$ violates clock stationarity. It gives .03125 work and trace distance .09646 to the constructed product state. All matrix bounds pass at $10^{-9}$. These finite controls do not prove the infinite-dimensional estimate.

For the primary comparison use independent two-time energy readouts with Gaussian difference noise of standard deviation .1 in thermal units. Reject the specified common ladder above mean .02030209, allowing total bias .005. Before measurements, calibrate both temperatures, the reference gap, contact area distribution and its independence, the generator on occupied levels, endpoint isolation, losses and all missing events. The simulated work variance plus .01 gives the model-specific Chebyshev bound $V/[n(.02030209-.005)^2]$. At 500,000 launches the two risks are at most .000086 and .000802. At least 400,785 suffice for both under these assumptions. The 5,000 pilot is insufficient. The [simulated samples](atomcheck-trials.csv) use seed 72025 and meet the registered tolerance. No secondary control selected the threshold. A null result challenges the specified step defect at that sensitivity. It cannot establish the exact energy law. For these two simple alternatives even the atom alone has different mean excitation. The hidden switch is the reason to retain a joint meter for the broader claim.

Reproduce with `python3 -B LocalExchange/atomcheck.py` in the [recorded environment](README.md#replay). This is a conditional proof, a counterexample and simulated calibration. A continuous wave coupled to a classical detector has no binary atom or projective energies until a detector law is supplied. The ordinary quantum model is still shorter as a predictive account. The geometric gain is a state-distance bound from one random exchange and a reason why sampling only fixed rotations can be misleading.

# Definite total energy, relational timing and a leakage term

[Reader](commonclock.md) · [Checks](commonclock-check.md) · [Literature and protocol](commonclock-protocol.md)

### Change the boundary of the measurement

Take two light paths $a$ and nine energies $j=0,\ldots,8$ above a positive offset, in units $\hbar\Omega$. Use the same level spacing for a nine-level reference. For the normalized [53P table](gateclock-target.csv), prepare
$$|\Psi\rangle=\sum_{aj}x_{aj}|a,j\rangle|N-j\rangle,\qquad N=8.$$
Both input energies can be definite, $j_{\rm in}=4$ and drive level 4. Any two unit vectors within one energy sector can be connected by a sector unitary. Here a real Householder reflection on the normalized difference suffices. The column of amplitudes is **programmed** in that unitary. The existence construction does not select the amplitudes or specify a local interaction.

Every marginal clock time and light time density is uniform. In particular tracing over the drive leaves the light block diagonal in frequency. Spectra agree with the target. A time filter on path two alone gives $P/2$ for each of the three sinusoidal gates. Now allow the drive and meter to be coupled. The canonical joint phase-difference measurement uses the two phase amplitudes $e^{-ij\theta}$ and $e^{-ih\phi}$ with normalized angular measures. The joint amplitude in path $a$ is
$$e^{-iN\phi}\sum_j x_{aj}e^{-ij(\theta-\phi)}.$$
Consequently **every** time gate on the difference gives the target record after integrating the unused common angle, including path-resolved results after static path rotations. More generally let $V_N|a,j\rangle=|a,j,N-j\rangle$. The lifted effects $V_N F V_N^\dagger$ recover the entire finite measurement table on this sector, commute with total energy and can be completed by a separate outcome elsewhere. These are established [relational constructions](commonclock-protocol.md). There is no necessity of a final boundary condition or a second physical time dimension.

The [53Q width test](dualclock-proof.md) assumed the drive was **unavailable** for timing readout. On the same optical marginal with a separate uncorrelated phase standard the reference only averages common phase rotations, so the interval constraint on each optical part survives. Quantitatively suppose that marginal already satisfies the narrow-window hypothesis. Let $T=\frac12\|\rho_{LR}-\rho_L\otimes\rho_R\|_1$ for the light and reader just before the trusted relative gate. Replacing the joint state by the product changes any gate acceptance by at most $T$ and leaves the spectral score unchanged. Thus $\Delta\le T$ for this model. Even the .001437 target margin in 53Q needs isolation on that scale or additional structure. A bound on readout correlations alone cannot establish the required light marginal if the reader drove the preparation.

### What a joint measurement can certify

Now allow any state $\rho$ on these subsystems. Use the **unnormalized** data from the total-energy sector $N$. Its weight is $1-\epsilon$. On path two let
$$C_r^N=\Re\sum_{j=0}^{8-r}\langle 2,j,N-j|\rho|2,j+r,N-j-r\rangle.$$
This is the cosine moment with score zero for every other sector and for path one. Total energy and relative phase commute in the sense of a joint measurement. In each sector the phase-difference effect is the outer product of the corresponding Fourier vector integrated over the requested phases. Summing over sectors gives the phase-difference measurement. We use the negativity $\mathcal N=(\|\rho^{T_R}\|_1-1)/2$ of the original premeasurement state.

For **any subset** $A\subseteq\{1,\ldots,8\}$,
$$
\boxed{\mathcal N(\rho)\ \ge\ \sum_{r\in A}|C_r^N|-\epsilon/2.}
$$
Indeed after partial transpose each summand becomes an entry between $|2,j,N-j-r\rangle$ and $|2,j+r,N-j\rangle$. The two endpoints of a pair have total energies $N-r$ and $N+r$. Every pair over every positive $r$ in the test is disjoint from all the others. Project on a unit equal-amplitude difference in each such two-space, choosing the sign to subtract its absolute real coherence. The sum of projectors is at most identity. Its negative expectation on the partial transpose is at most the sum of all negative eigenvalue magnitudes. This gives the stated bound by the triangle inequality and the fact that the sum of all paired populations is at most $\epsilon$. Resolving the actual paired populations can reduce that penalty. This is a specialization of partial-transpose witnessing. It does not require a pure state or global stationarity.

If only global cosine moments $C_r$ and the off-sector weight are recorded separately, every omitted sector contributes at most its weight to each moment. The weaker bound is $\sum_{r\in A}|C_r|-(|A|+1/2)\epsilon$. This conclusion uses no conditioning. If the clock is inaccessible neither version follows from timing on the light alone.

### A counterexample fixing the penalty

Put all the light in path two. Use the product $(|0\rangle+|1\rangle)(|8\rangle-|7\rangle)/2$ and randomize the common phase by averaging total time translations. The state remains separable as a mixture of product states. Yet $C_1^8=-1/4$ and $\epsilon=1/2$. The bound is exactly zero. The coefficient $1/2$ cannot be decreased universally. Inferring entanglement from the kept sector alone would attribute to the original state a property that a joint projection can create.

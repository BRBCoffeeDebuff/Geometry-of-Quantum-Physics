# When does a returning wave transfer the same action on every cycle?

Research note 11 · 26 December 2026 · [Earlier model](../ActionTransfer/README.md) · [Tests](check.py) · [Data](results.csv)

**The shared phase rule does not force equal transfers. A restriction on how the phase enters the interaction can.** Suppose the relative phase appears as a single factor $e^{i\delta}$ on a transition and its complex conjugate on the reverse transition. Other mixing independent of $\delta$ is allowed. If the intermediary returns to its starting polarization for every offset, the transfer in this model is the same integer multiple of its initial action $N$ on every run.

The word *every* matters. With rapid reversals of the phase dependence, the intermediary can return almost perfectly while the transfer varies by 40% on either side of the mean in the limit. With one fixed direction and bounded integrated coupling, we prove that the variation must disappear as the return becomes uniformly perfect.

![At equal integrated coupling, two sequences both reduce the fraction left outside the initial ray. The largest error in normalized action approaches 0.4 with alternating direction and decreases toward zero with fixed direction.](return.png)

Here a direction specifies **which matrix entry carries the positive phase exponent**. Both directions of physical propagation are always present in the Hermitian interaction. The two plotted sequences use different pulses. Section 5 explains why no fixed-direction sequence with bounded integrated coupling can have the limiting behavior of the orange curve.

## 1. What was already known

We checked the proposed inference against prior work before running the tests. The search covered coupled oscillators, index theory for quantum walks, exact cyclic pumps, complex growth of evolution operators, ensemble control and product formulas. We looked separately for a bound on the transfer at a **single** phase and for its stability under approximate return.

| Prior work | What it already establishes or motivates |
|---|---|
| [Ashwin, Bick and Burylko, §1](https://doi.org/10.3389/fams.2016.00007), [Gour and Spekkens, §III](https://arxiv.org/pdf/0711.0043#page=13) | Phase differences allow general periodic couplings. A continuous one-dimensional representation of the circle has a single integer harmonic. These are different assumptions. |
| [Gross, Nesme, Vogts and Werner, proof of Prop. 5](https://arxiv.org/pdf/0910.3675#page=17) | A Laurent polynomial with a Laurent polynomial inverse is a monomial. This settles the case of a finite Fourier **output** of modulus one. |
| [Malikis and Cheianov, Eqs. 13–14](https://arxiv.org/pdf/2104.02751#page=8) | In a cyclic pump the integrated current can be a winding. A winding alone leaves the local phase derivative undetermined. Their Bloch eigenvector may depend on momentum. |
| [Joye, Prop. 4.1](https://arxiv.org/pdf/math-ph/0608059#page=11), [Fagella and Martí-Pete, Prop. 4.5](https://doi.org/10.3934/dcds.2017134) | These supply close mathematical precedents for subexponential growth with analytic nilpotent generators and for the form of zero-free finite-order functions on the punctured plane. We give an elementary proof for the assumptions below. |
| [Beauchard, Coron and Rouchon](https://arxiv.org/abs/0903.2720), [Haah, §5](https://arxiv.org/pdf/1806.10236) | Exact and approximate simultaneous control can differ. Product sequences can approximate a nonlinear phase. |
| [Childs et al., §3.1](https://arxiv.org/pdf/1912.08854#page=15), [Childs and Wiebe, Lemma 1](https://arxiv.org/pdf/1211.4945#page=2) | Both the Lie–Trotter average and the commutator construction used in the stress tests are established techniques. |

**What passed the screen for testing.** We found no direct statement combining the instantaneous coupling restriction, exact return of a fixed ray, the spectral-radius bound in §3, and the distinction in §5 between fixed and alternating directions at bounded integrated coupling. The arguments use standard methods. This is a candidate synthesis with no claim of publication priority. We did not simulate the shared-symmetry argument again.

## 2. Where the earlier phase argument stops

In [note 06](../IndependentSources/README.md), the two local quarter-turns agree on the shared subspace. If $x$ and $y$ were simply rotations of the two factors there, their product would act as $e^{(x+y)J}$. Redistributing the angles at fixed sum would be invisible. That observation supplies no nonzero exchange law.

In [note 10](../ActionTransfer/README.md), $x,y$ are physical oscillator angles with conjugate actions. The interaction can see $\delta=y-x$. Even imposing invariance of the relative coupling under a simultaneous shift of both angles allows every periodic function of $\delta$. The clock controlling the pulse envelope is a separate dependence on $x$. A shared complex structure only says that each map commutes with multiplication by $i$. It does not relate maps at distinct offsets. The scalar interaction in note 10 already obeys that condition and gives a transfer proportional to $1+0.4\cos\delta$.

One could demand that shifting the initial phase multiply the final amplitude by a factor independent of the initial phase. That would make the factor a character of the circle, putting the desired conclusion into the endpoint rule. Instead we restrict the instantaneous interaction and let the equations determine the return phase.

## 3. A sufficient condition on the interaction

Use the Hamiltonian of note 10 with equal bare frequencies in dimensionless time, positive reservoir actions, coupling off at both endpoints, and a finite number of classical intermediary amplitudes $c$. Let $t=x$ during the cycle. The relative phase is constant during each run because $h$ is independent of the reservoir actions. For the normalized intermediary $u=c/\sqrt N$, $N=c^\dagger c>0$, the measured quantity is

$$
i\dot u=h(t,\delta)u,\qquad
q(\delta)=\frac{\Delta I_B}{N}
=-\int_0^T u^\dagger \partial_\delta h\,u\,dt
=\operatorname{Im}(u_f^\dagger\partial_\delta u_f).
$$

The last identity follows by differentiating $u^\dagger\partial_\delta u$ in time. The initial unit vector $v$ is the same at every offset. With exact ray return $u_f=r(\delta)v$, $r=e^{i\gamma}$, this gives $q=\gamma'$. A ray records the polarization and discards the common phase. Returning the full vector with phase unchanged for every offset would give zero transfer.

**Claim.** Write $z=e^{i\delta}$. Suppose the only phase harmonics of the instantaneous generator are

$$
h(t,z)=D(t)+z A(t)+z^{-1}A(t)^\dagger,\qquad D=D^\dagger .
$$

Use a single prescribed finite-duration protocol with finite-dimensional matrices, continuous on finitely many pieces with one-sided limits. Assume exact return of the same ray for all offsets. Write $\rho(A)$ for the largest absolute value of an eigenvalue of $A$. Then for some integer $m$, real $\gamma_0$ and complex $\beta$,

$$
r(z)=e^{i\gamma_0}z^m\exp(\beta z-\overline{\beta}/z),
\qquad
q(\delta)=m+2\operatorname{Re}(\beta e^{i\delta}),
$$

$$
\boxed{\max_\delta |q(\delta)-m|=2|\beta|
\ \leq\ 2\int_0^T \rho(A(t))\,dt .}
$$

In particular, if $A(t)$ is nilpotent at each instant, all its eigenvalues vanish. **Every completed cycle then transfers $mN$**, even when the matrices at different times do not commute. An example is $A=a(t)|2\rangle\langle1|$. The coefficient $A$ is nilpotent, while the full interaction is Hermitian. The condition concerns the sum of all positive first-harmonic terms present at a given time. Two individually nilpotent terms can sum to a matrix with nonzero eigenvalues.

The constant is sharp. After a winding-one cycle, apply a unit-area pulse with integrated generator $\eta\cos\delta\,Z$ on $v=(1,0)^T$, where $Z=\operatorname{diag}(1,-1)$ and $\eta>0$. This keeps the ray, gives $q=1+\eta\sin\delta$ and contributes exactly $\eta$ to the right-hand side for a nonnegative envelope. The winding-one cycle used below has zero spectral-radius contribution.

## 4. Why a condition on the input controls the output

The finite Fourier result from §1 cannot be applied directly. For instance, take $X$ to exchange the two components and $S_+(z)$ to have entries $z$ below and $1/z$ above the diagonal. A pulse generated by $dX+aS_+$ with positive real $d,a$ has diagonal amplitude

$$
\cos\sqrt{d^2+a^2+2ad\cos\delta}.
$$

This generally has infinitely many Fourier coefficients even though the input has only the first harmonic.

**Step 1. Extend the angle.** Let $U(z)$ be the final evolution matrix. Continue $z$ away from the unit circle using the displayed formula for $h$, with $A^\dagger$ held fixed. The integral series for the propagator converges locally uniformly on $\mathbb C\setminus\{0\}$. Both $U$ and its inverse are holomorphic there. On the unit circle $(I-vv^\dagger)U(z)v=0$. The identity theorem extends this to the punctured plane. Thus $r=v^\dagger Uv$ is holomorphic and never zero, since $U$ is invertible. Also $U^{-1}v=r^{-1}v$.

Remove the integer winding $m$ of $r$ around zero. The logarithmic derivative of $r/z^m$ now has zero period around the puncture, so $r=z^m e^g$ for a single-valued holomorphic $g$. Expand $g=\sum_{j\in\mathbb Z} b_j z^j$. On the unit circle $\operatorname{Re}g=0$, hence $b_0=i\gamma_0$ and $b_{-j}=-\overline{b_j}$.

**Step 2. Bound the growth using eigenvalues.** All matrix norms below are Euclidean operator norms. For each $\epsilon>0$ there is a finite time partition with a constant invertible matrix $S$ on each piece satisfying

$$
\|S A(t) S^{-1}\|\le \rho(A(t))+\epsilon.
$$

At any chosen time, scale the off-diagonal entries of its Jordan form toward zero by a diagonal similarity. Choose the resulting norm within $\epsilon/2$ of the spectral radius. Continuity of the spectral radius and of the transformed norm gives a neighborhood using the same $S$. Compactness gives a finite subordinate partition on each continuous piece. Values at isolated jumps do not affect the evolution.

For $|z|=R\ge1$ use this basis on each piece. The norm contribution of $zA$ is at most $R(\rho(A)+\epsilon)$. The remaining terms are bounded independently of $R$ for that partition. The changes of basis cost finitely many fixed norm factors. The differential norm estimate, applied in both time directions, yields

$$
\log\max\{\|U(z)\|,\|U(z)^{-1}\|\}
\le R\left(\int_0^T \rho(A(t))\,dt+\epsilon T\right)+C_\epsilon .
$$

The constant may depend strongly on the protocol and on $\epsilon$. First take $R$ large and only then send $\epsilon$ to zero. The estimate controls both signs of $\log |r|$, hence also $|\operatorname{Re}g|$ with an extra $|m|\log R$.

**Step 3. Eliminate the higher harmonics.** At radius $R$, the $j$th Fourier coefficient of $\operatorname{Re}g(Re^{i\theta})$ for $j>0$ is

$$
\frac{b_j}{2}(R^j-R^{-j}).
$$

The growth bound is at most linear in $R$, so every $b_j$ with $j\ge2$ vanishes. With only $\beta=b_1$ left, the largest absolute real part on the circle of radius $R$ is exactly $|\beta|(R-R^{-1})$. Divide by $R$ and take the limits just described. This proves the bound. Differentiating the return phase on the unit circle gives the claimed transfer.

## 5. What survives an imperfect return?

Use two components, $v=(1,0)^T$ and write the final vector as $(a_f,b_f)^T$. Define the maximum fraction of action left outside the starting ray, and the integrated coupling, by

$$
\ell=\max_\delta |b_f(\delta)|^2,\qquad
L=\int_0^T (\|D(t)\|+\|A(t)\|)\,dt .
$$

When $\ell<1$, $a_f$ never vanishes and its winding $m$ is well defined. In general $q$ involves **both** amplitudes. Neither the derivative of the first component's phase alone nor the winding alone gives the measured transfer.

### Fixed direction and bounded integrated coupling

Suppose every protocol in a sequence uses $A(t)=a(t)|2\rangle\langle1|$ in the same basis, with arbitrary phase-independent Hermitian $D(t)$, and $L$ stays bounded. Then

$$
\ell_j\to0 \quad\Longrightarrow\quad
\max_\delta |q_j(\delta)-m_j|\to0 .
$$

The integers may differ between protocols. This is a uniform limiting statement with no finite-error rate asserted.

**Proof.** At $|z|=R\ge1$ use $S=\operatorname{diag}(R^{1/4},R^{-1/4})$. In $ShS^{-1}$ the three terms are bounded by $\sqrt R\|D\|$, $\sqrt R\|A\|$ and $R^{-1/2}\|A\|$, respectively. At radius $1/R$ use $S^{-1}$ instead. Undoing the similarity gives on both circles

$$
\log\max\{\|U\|,\|U^{-1}\|\}\le \tfrac12\log R+2L\sqrt R .
$$

This bound is uniform over the sequence. Montel's theorem applied entry by entry gives a locally uniformly converging subsequence from any subsequence, for both matrices and inverses. Their limits are inverses and unitary on the circle. Complex derivatives converge on compact sets by Cauchy's formula. As leakage tends to zero the limiting matrix returns the starting ray exactly. Steps 1 and 3 of §4 with the sublinear growth bound force its return amplitude to be a monomial. Thus on this subsequence $q_j$ converges uniformly to its integer winding. The windings of $a_f$ eventually agree with that integer by uniform convergence to a unit-modulus function. Any subsequence violating the asserted convergence would give a contradiction.

### Reversing the phase dependence can defeat stability

Write $X,Y,Z$ for the standard Pauli matrices used here as generators of classical rotations, and put

$$
S_\pm=\cos\delta\,X\ \pm\ \sin\delta\,Y,\qquad R_M(s)=e^{-is M}.
$$

Start each protocol with $B=R_X(\pi/2)R_{S_+}(\pi/2)$, which maps $v$ to $-zv$. Matrix products act from right to left. Set $\eta=0.4$ and $F=R_Y(\pi/4)$ so $Fv$ is the eigenvector of $X$ with eigenvalue $+1$. For $h=\eta/(2n)$ use

$$
U_n=F^\dagger [R_{S_-}(h)R_{S_+}(h)]^n F B.
$$

Each pulse has a nilpotent positive first-harmonic matrix or zero. The Lie–Trotter formula gives a middle product tending to $\exp(-i\eta\cos\delta\,X)$. Consequently

$$
U_n v\to -z e^{-i\eta\cos\delta}v,\qquad
\ell_n\to0,\qquad q_n\to 1+\eta\sin\delta.
$$

The product convergence holds uniformly on compact annuli by the matrix exponential expansion, hence also for derivatives on the circle. The integrated coupling is always $3\pi/2+\eta$. The switching rate grows without bound at fixed duration. The effective sum has a nonnilpotent positive harmonic. The partition constants of §4 need not be uniform when the number of pieces grows. Each finite sequence has imperfect return somewhere, so there is no conflict with the exact theorem.

### Removing the bound on integrated coupling

A separate way to defeat stability keeps one direction throughout. Use the group commutator

$$
C(h)=R_X(h) R_{S_+}(h) R_X(-h) R_{S_+}(-h)
=I-2ih^2\sin\delta\,Z+O(h^3).
$$

For $U_n=C(h)^n B$ and $h=\sqrt{\eta/(2n)}$, the middle evolution tends to $\exp(-i\eta\sin\delta\,Z)$ and $q_n\to1-\eta\cos\delta$, even though $\ell_n\to0$. The expansion is again uniform on compact annuli. Here $L=\pi+4nh$ grows as $\sqrt n$. For an equal-budget control we instead take $h=(\pi/2+\eta)/(4n)$. This matches the alternating sequence's $L$ and makes the commutator contribution tend to zero. The equal-budget comparison holds $L$ fixed and allows different pulse counts and peak strengths.

## 6. Numerical checks

[Run the script](check.py) from the repository root with Python 3.12 and the NumPy version in [requirements.txt](../requirements.txt). The plot is optional and uses Matplotlib 3.10.8.

~~~sh
python3 PhaseLinearity/check.py
python3 PhaseLinearity/plot.py
~~~

The test uses nonoverlapping pulses. Any smooth nonnegative unit-area envelope on its own time interval gives the same pulse evolution when time is reparametrized by accumulated area $s$. For each integrated generator $H$ the code evaluates the torque operator

$$
G=-\int_0^1 e^{isH}(\partial_\delta H)e^{-isH}\,ds
$$

by integrating the sine and cosine terms exactly. For successive pulses 1 then 2 it uses $G_{12}=G_1+U_1^\dagger G_2 U_1$. This calculation uses the force during the interaction. A separate check differentiates both final amplitudes on a uniform periodic grid using a Fourier transform. Across all 23 protocols and both grids, the largest discrepancy was below $7.0\times10^{-12}$.

**Exact return.** To test overlapping phase-dependent and phase-independent mixing, the script uses two rotations $P,T$ with different axes in the $X,Y$ plane. Each anticommutes with $Z$ at the level of its generator. Therefore the sequence $PT R_Z(\pi/2)TP$ equals $-iZ$. The fourth Fourier coefficient of the first pulse’s diagonal amplitude has magnitude greater than $10^{-4}$. We combine this refocusing sequence with the forward and reversed swaps to test $m=-1,0,1,2$. The largest absolute transfer error was below $5\times10^{-15}$ on the fine grid. The diagonal control in §3 achieved the predicted deviation of 0.4. These are engineered examples. The proof in §4 covers all protocols satisfying its hypotheses.

**Approximate return.** At 1,024 repetitions using 4,096 starting phases, the winding of the first component was one in all three cases.

| Sequence | Integrated coupling $L$ | Maximum leaked fraction | Minimum transfer $q$ | Maximum transfer $q$ |
|---|---:|---:|---:|---:|
| Alternating direction | 5.1124 | $1.49\times10^{-9}$ | 0.60000001 | 1.39999999 |
| Fixed direction, matched budget | 5.1124 | $1.23\times10^{-13}$ | 0.99952587 | 1.00047413 |
| Fixed direction, growing budget | 60.3849 | $7.06\times10^{-5}$ | 0.60018227 | 1.39997396 |

[Full results](results.csv) report sampled extrema. Repeating at 1,024 and 4,096 phases changed the reported extrema and means by less than $10^{-5}$. Finite grids cannot certify an identity over the circle. In the CSV, `n` indexes the winding in the echo rows and counts repetitions in the three convergence families. The target is the exact curve for each exact case and the indicated limiting curve for each convergence family. The spectral-radius bound concerns exact return only.

## 7. What this explains

The calculation identifies a mechanism that can make a fixed preparation transfer the same amount across an entire continuum of starting phases. The interaction needs a special phase dependence and must bring the intermediary back to the same ray across that continuum. We have not derived either condition from spacetime geometry, a shortest-path principle or the shared phase rule. Exact return is a property to verify for a forward evolution. No final boundary condition is imposed to pick a trajectory.

The example allows a continuous action during the interaction, does not select a particular winding, and leaves $N$ arbitrary. Doubling the initial field amplitude quadruples the transferred action. Even the strongest result here therefore supplies no universal nonzero quantum of action. The stability result is qualitative and says nothing about a tolerance at a specified finite error. The rapid switching limits do not assume a fixed bandwidth. These are mathematical results and synthetic tests of a classical Hamiltonian, with no claim of experimental confirmation.

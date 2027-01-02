# 69I · Can an octave tell us what a mark weighs?

[Index](README.md) · [Prior work and test design](octavesign-protocol.md) · [Program](octavesign.py) · [Data](octavesign-data.csv) · [Redesign](octavesign-redesign.md) · [Rare tails](octavesign-rare.csv) · [Checks](octavesign-checks.csv) · [Grid](octavesign-grid.csv) · [Reference](octavesign-reference.csv) · [Trials](octavesign-trials.csv) · [Replay](README.md#replay)

**Can we tell that one wave always carries the same energy without weighing it?** Here is a conditional way to do that. Compare two alternatives with the same total phase rate. One has one high-frequency excitation, the other two separate excitations at half the frequency. Prepare the alternatives with a plus or minus sign and ask an energy-conserving reader to say which sign it received.

If the reader is **always right**, the total conserved energy must have exactly the same distribution on the two alternatives. If doubling frequency doubles the distribution of an individual payment, and the two low payments are independent copies, the low payment must be constant. The value of that constant is still free. A single comparison does not link all colors. [26M](../Fields/energy.md) already established the averaging argument. The change here is how the phase is read and what a nearly perfect answer guarantees.

![Doubling an exponential share differs from adding two. A rare tail survives nearly perfect phase recovery](octavesign.png)

There is a sharp limit. **Nearly perfect phase recovery permits arbitrarily large energy variance**, even with the mean fixed. A bounded reading can still give a useful guarantee.

## What has to be physical

Treat the time evolution generator, measured in radians per second, separately from a proposed conserved quantity in joules. The rate of both alternatives is $2\omega$. Ordinary quantum mechanics identifies energy with the generator times $\hbar$, after fixing the zero. Then the alternatives already have equal sharp energy and an ideal balanced readout can distinguish the signs. To test a broader model let a nonnegative conserved observable have additional structure inside this equal-rate space. That requires degrees of freedom beyond a single one-dimensional phase eigenspace.

Use orthogonal branch labels A and B that commute with the conserved quantity. Write $|a\rangle,|b\rangle$ for normalized alternatives in these labels. The two inputs are $(|a\rangle\pm |b\rangle)/\sqrt2$ with equal prior. Only the relative sign changes. No record of the choice goes to the reader. The reader's effects must commute with the total conserved observable, including any accessible references. The pulse source may prepare a mixed state by an unobserved purification with the same sign operation. The energy distributions on A and B are P and Q.

For each energy sector e the allowed difference of the two density matrices is the off-diagonal pair
$|a_e\rangle\langle b_e|+|b_e\rangle\langle a_e|$. Its nonzero eigenvalues are $\pm\sqrt{P_e Q_e}$. Consequently, for sign success S,
$$
 2S-1\le F(P,Q)=\int\sqrt{dP\,dQ}.
$$
Here F is the unsquared classical fidelity. The integral uses densities relative to $P+Q$. For continuous spectra apply the same two-vector calculation to each fiber of the spectral representation. Giving the reader a purifying system with trivial ledger can only improve success. Pure states with full access to the relevant fibers attain equality by measuring symmetric and antisymmetric combinations of the normalized sector directions. This is closely related to [energy-preserving alignment, Theorem 3](octavesign-protocol.md).

A noisy calorimeter output is not automatically a conserved observable. External work, a phase reference carrying its own energy coherence, hidden branches, or an input bit printed on another mode can all invalidate an inference about the signal alone. Matching the expectation of energy is insufficient. A conventional classical wave mixer can read a relative phase with a stable reference and a nonlinear interaction. The sign alone cannot verify the energy accounting or rule out that explanation.

## A guarantee without a tail model

Let X be the finite nonnegative low payment, $Q_0$ the law of $X_1+X_2$ for independent copies. Choose $t>0$ in inverse joules. Only one scalar octave calibration is needed,
$$
 \left|\mathbb E_P e^{-tE}-\mathbb E e^{-2tX}\right|\le\eta.
$$
Let $d(P,Q)=\|\sqrt{dP}-\sqrt{dQ}\|_2$ with respect to any common dominating measure and allow $d(Q,Q_0)\le\delta$. These two allowances must come from independent evidence. Set $h=2\sqrt{1-S}+\delta$. Then
$$
 \boxed{\operatorname{Var}(e^{-tX})\le
 \min\{1/4,(\sqrt2 h+\sqrt{3h^2+\eta})^2\}.}
$$
In particular $\eta=\delta=0$ gives an upper bound proportional to the actual sign failure probability. At zero failure the exponential is one-to-one, so X is constant. The scalar check alone does not fix every high alternative in the absence of sign agreement.

**Proof.** Write $Y=e^{-tX}$ with mean m and variance v. For $f(E)=e^{-tE}$ the independent sum gives mean $m^2$ and variance $2m^2v+v^2\le2v$, since $\mathbb EY^2\le1$. The difference of score means under P and $Q_0$ is at least $v-\eta$. Expand the density of P as the square of the root of $Q_0$ plus the root difference. By the sign bound and the triangle inequality the norm of that difference is at most h. Subtract $m^2$ from f and apply Cauchy to the linear term. Since $|f-m^2|\le1$, the quadratic term costs at most $h^2$. Thus $v\le\eta+2h\sqrt{2v}+h^2$. Solve the quadratic in $\sqrt v$. The universal quarter bound follows from the unit range.

For example with exact calibration, one failure per ten thousand implies bounded score variance at most .00396. If there are fractions a and b below $E_1$ and above $E_2>E_1$, their product times $(e^{-tE_1}-e^{-tE_2})^2$ cannot exceed that bound. This follows by comparing two independent samples of Y. No normalization by an unmeasured mean is necessary.

## Counterexamples

* For probability r let $X=1+1/r$ and otherwise 1. Then $\mathbb EX=2$ and $\operatorname{Var}X=(1-r)/r$. Take P to be the law of $2X$ and $Q=Q_0$. The large common peak alone contributes $(1-r)^{3/2}$ to F. Optimal success tends to one while raw variance diverges. See the [tail table](octavesign-rare.csv).
* Drop independence. Two identical copies of one stochastic value give total $2X$ whatever the spread. Drop scaling. A high mark with law $Q_0$ passes the sign test even with broad independent low marks. Matching means has not fixed the scale check. With both failures removed but signed unbounded prices permitted, a centered Cauchy variable also agrees with the average of two copies by its characteristic function $e^{-|t|}$.
* Supply a coherent reference. Even disjoint sharp payments separated by one step permit success $(1+\cos(\pi/(L+1)))/2$ after adding an L-level sine reference and measuring total sectors. See [reference control](octavesign-reference.csv). The conserved quantity of the combined apparatus is different from the tested signal.

## Discarded design and replacement

An exponential low payment of mean one gives high density $e^{-E/2}/2$ under doubling versus $E e^{-E}$ under independent addition. The affinity is .9648016727, so the ideal maximum correct rate is .9824008364. The initial cutoff 9,850 out of 10,000 had false rejection probability **.333** with allowable favorable bias .002. It failed. The [replacement registered before simulation](octavesign-redesign.md) uses a fresh 20,000 independent trials and rejects this specific null at 19,780 correct or more. At the adverse null rate .9844008364 the binomial tail is below $2\times10^{-8}$. For a calibrated sharp reader of accuracy .995 with adverse .002 bias, missed separation is below $2\times10^{-10}$. The two directional risks were each allocated .0005. This is not a confidence bound on the variance from those particular counts.

Randomize signs independently, keep all trials including incomplete conversion and count missed reports as wrong. Check equal preparations apart from the phase, absence of external pumps during readout, losses, dark reports, clock leakage, low-branch correlations and the scale relation independently. A genuine sign-setting leak makes the test invalid. The comparison is a proposed controlled analogue. A null result does not diagnose which of the assumptions failed.

Sector diagonalization on 400 random laws agrees to $10^{-9}$. Independent adaptive and midpoint integrals agree to $10^{-5}$ at 32,768 cells. Seed 69009, 50,000 batches per case within five standard errors. Nothing here determines the joule scale, forces the required states to exist or derives a detector click.

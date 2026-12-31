# 33F · From a local thermal gap check to a deadline

[Physical reading](arrival.md) · [Prior work](arrival-protocol.md) · [Local criterion](local-proof.md)

## Assumptions and exact obstruction

Take finite-dimensional site factors, a fixed Hamiltonian $H$, initial state $\rho$, and $U(t)=\exp(-itH/\alpha)$ for a supplied positive action $\alpha$. A local trace-preserving intervention has Kraus operators $T_b$ supported on the source, $\sum_b T_b^\dagger T_b=I$. There is no subsequent feedback, change of generator, or further source-dependent operation. The receiver effect $0\le B\le I$ acts on disjoint sites. For the exact result let $\rho$ be arbitrary.

Suppose $[H,T_b]=d_b T_b$ for every branch with possibly different real shifts. Then $U T_b U^\dagger=e^{-it d_b/\alpha} T_b$. The channel commutes with evolution because the phases cancel branch by branch. Consequently

$$
\sum_b\operatorname{Tr}(B U T_b\rho T_b^\dagger U^\dagger)
=\operatorname{Tr}\left(\sum_b T_b^\dagger B T_b\,U\rho U^\dagger\right)
=\operatorname{Tr}(B U\rho U^\dagger).
$$

The last equality uses locality and the complete channel. Coherent superpositions of alternatives of different shifts in one Kraus operator generally fail the premise. This is a direct application of [time-translation covariance](arrival-protocol.md). For a stationary input even a single fixed-gap successful branch has stationary normalized output, although its initial conditional receiver statistics may differ from those of the input. That is a change in the selected ensemble. The complete-channel identity is the communication test.

A global Gibbs preparation with a certified interaction region gives one way to establish the commutator premise from [33E](local-proof.md). The premise concerns the **operation used at launch**. A final measurement's spacing or the isolated energy of the local site is a different property.

## A finite mismatch and a finite time

Now assume $\rho=e^{-\beta H}/Z$ with $\beta>0$. Work on one nonzero branch $T$ of success probability $p=\operatorname{Tr}(T^\dagger T\rho)$. Write $d$ for its proposed shift, $u_{ji}=E_j-E_i-d$, $c=e^{-\beta d}$ and $\tau=|t|/\alpha$ in inverse energy. Use the normalized transition weights $\mu_{ji}=\rho_i|T_{ji}|^2/p$. These also result from projective energy measurements before and after the filter on a separate calibration run. They describe the distribution of transitions, not an energy measurement performed in the time-dependent experiment.

The normalized post-operation state $\sigma=T\rho T^\dagger/p$ has a purification represented by the matrix $T\sqrt{\rho}/\sqrt p$ with the Hilbert–Schmidt norm. An evolved purification is $U T U^\dagger\sqrt{\rho}/\sqrt p$, since $\rho$ is stationary. Choose a common compensating phase $e^{itd/\alpha}$ for it. Partial trace contracts trace distance, and for unit vectors that distance is no greater than their Euclidean separation. Thus

$$
D(\sigma,U\sigma U^\dagger)^2
\le\sum_{ji}\mu_{ji}\,4\sin^2(u_{ji}\tau/2),\qquad D(\sigma,\xi)=\tfrac12\|\sigma-\xi\|_1 .
$$

Using $4\sin^2(x/2)\le x^2$ gives the usual linear bound on distance by $\tau\sqrt{\mathbb E_\mu u^2}$. The rms energy residual is also $\|([H,T]-dT)\sqrt{\rho}\|_2/\sqrt p$. The comparison below is useful when the spread is unknown and only a local thermal calibration is available.

For real $u\ne0$, $u(1-e^{-\beta u})\ge |u|(1-e^{-\beta|u|})$. The inequality $e^x-1\ge x$ gives $1/(1-e^{-x})\le1+1/x$ for $x>0$. Use $4\sin^2(y/2)\le\min(y^2,4)\le2|y|$ on the first term and the quadratic estimate on the second. This yields

$$
4\sin^2(u\tau/2)\le(2\tau+\tau^2/\beta)\,u(1-e^{-\beta u}).
$$

Both sides vanish at zero. Assume $T$ and $Y=[H,T]-dT$ are supported on $R$ as in 33E. For $W_R=\|\rho_R T_R-cT_R\rho_R\|_2^2$ the [local trace identity](local-proof.md) now gives

$$
D(\sigma,U\sigma U^\dagger)
\le\min\left(1,
\sqrt{\frac{(2\tau+\tau^2/\beta)\,\|Y_R\|_2\sqrt{W_R}}{c p}}\right).
$$

No exterior energy range enters this estimate. A numerical upper bound on $\|Y_R\|_2$ is needed, for example from independent limits on the interaction strengths. The expression inside the outer square root is dimensionless. It can be very loose, with a fourth-root dependence on the measured squared error.

For the complete intervention write $\Delta_B(t)$ for the receiver probability difference from no intervention. It starts at zero by locality. The no-intervention Gibbs state is stationary. Applying the last inequality to each branch and using Cauchy–Schwarz on the branch sum gives

$$
|\Delta_B(t)|\le\sum_b p_b D(\sigma_b,U\sigma_b U^\dagger)
\le \min\left(1,\sqrt{(2\tau+\tau^2/\beta)
\sum_b e^{\beta d_b}\|Y_{b,R}\|_2\sqrt{W_{b,R}}}\right).
$$

This version needs no division by a small branch probability. It covers negative shifts as well. A monitor that merges branches must still certify all terms of a suitable physical decomposition. This is a time and energy limitation, without a dependence on the source-receiver separation. It is not a relativistic speed limit.

## Three-spin calculation

Let $n_j=|1\rangle\langle1|_j$, $T_j=|1\rangle\langle0|_j$ and use

$$
H=\sum_{j=0}^2 n_j+g\sum_{j=0}^1(T_j T_{j+1}^\dagger+T_j^\dagger T_{j+1}),\qquad
T_b\in\{T_0,T_0^\dagger\}.
$$

The energy unit is the isolated gap, $\alpha=1$, $\beta=\log4$. Each local flip preserves its isolated step, but $[H,T_0]-T_0=gZ_0 T_1$ with $Z_0=I-2n_0$. Its two-site Hilbert–Schmidt norm is $\sqrt2|g|$. The conjugate has the same norm. The full evolution conserves total excitation number between intervention and readout.

In the one-excitation space the hopping matrix is the three-vertex path adjacency matrix times $g$. Its eigenvalues are $0,\pm\sqrt2 g$. At $t_*=\pi/(\sqrt2 |g|)$ its evolution reflects the path up to a scalar phase, as in [Christandl et al., Eq. (8)](arrival-protocol.md). The two-excitation space is the same path for the hole. Zero and three excitations are fixed up to phases. It follows exactly that $U(t_*)^\dagger n_2 U(t_*)=n_0$ on the entire space. By reflection symmetry the initial two end means are equal to $p_0$. The unconditional flip replaces the first mean by $1-p_0$, so the change at the receiver is $1-2p_0$. As $g\to0$, $p_0\to1/5$ while $t_*\to\infty$. At any fixed time the change tends to zero by continuity. This disproves a bound tending uniformly to zero in the mismatch **over all times**.

The [numerical time series](arrival-data.csv) checks matrix exponentiation, spectral evolution, trace distances, branch chord estimates, rms bounds and local bounds on 121 time points for each of four link strengths and a held-out nonuniform chain with complex hopping. [Branch scores](arrival-check.csv) include the fraction whose absolute energy error exceeds .01. [Mirror times](arrival-times.csv) check the analytic end occupations separately. All comparisons use $10^{-10}$ tolerance. The first integration used a real accumulator for complex motion and was corrected. At the transfer time roundoff placed a computed probability just outside [0,1]. The sampler now checks agreement with the exact branch probabilities one and zero and uses those exact values.

## Calibration and controls

The [budget](arrival-budget.csv) uses the final bound above. For planning only, set the nominal score estimates equal to their theoretical values. For each branch add .0005 total bias and a one-sided Hoeffding radius $\|(1,c^2,-2c)\|\sqrt{2\log(2/.001)/2^{22}}$. This is a simultaneous .001 sampling budget for **two** three-batch calibrations. For the lowering branch $c=4$, so its weighted error is substantial. The norm of $Y_R$ is assumed independently bounded at the model value. With the Hamiltonian already known exactly, the analytic or rms calculation is simpler. No confidence interval on real data has been obtained.

The [receiver test](arrival-test.csv) at $g=.3$ uses 4,096 independent preparations in each arm. Record both source outcomes, all times, every operation failure and the final occupation. The model channel has no extra failure, so physical failures, missed labels and readout bias must together fit .02 per rate with all trials retained. Under zero difference the Hoeffding false alarm bound at a positive threshold .20 is $e^{-4096(.16)^2}$. With predicted rise .58383 the miss bound is $e^{-4096(.58383-.24)^2}$. The table gives base-ten logarithms. The test is a positive control under nonzero coupling, where the sharp-gap hypothesis is already false. The sampled sweeps are independent of the deterministic time grid.

[Broken controls](arrival-broken.csv) isolate two premises. With the links off the thermal source has true steps ±1. Switch the links on after the operation and the rise at $t_*$ is .60. Switching changes the energy generator. Alternatively add an isolated flag spin, certify the branch raising that flag, and on its complementary excited projection apply a spin flip to the first site of the coupled chain. The two operators form a complete local instrument. Success occurs with probability .8 with exactly unit energy change. The other .2 of attempts still give an unconditional receiver change of .11677. This invalidates any no-signal conclusion based on the favored branch alone.

The fixed $H$, action scale, global thermal preparation, linear evolution and record rule were supplied. The theorem does not say that time evolution or Born sampling follows from an energy gap. It limits one attempt to make an exact launch payment do the work of propagation.

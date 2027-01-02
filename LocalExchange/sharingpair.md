# 84K · Which two meters share the transfer?

[Index](README.md) · [Prior work and test design](sharingpair-protocol.md) · [Program](sharingpair.py) · [Data](sharingpair-data.csv) · [Pairs](sharingpair-trials.csv) · [Adaptive solver](sharingpair-ode.csv) · [Step checks](sharingpair-mesh.csv) · [Replay](README.md#replay)

**Read all the meters and circle the two largest deposits.** In the 60/30/10 experiment the three pairs should occur in the proportions **6 to 2 to 1** among clear splits as the sweep gets slow. No access to the hidden frequencies is needed. The last two branches, the weakest pair, still get about one split in nine.

Here a clear split means the largest port received at most 75% of the initial action and the runner-up received at least 20%. Record the center and every other reading, including cases outside those cuts. The calculation below shows that the original many-port sweep has this limit. A rule that instantly hands everything to the winning branch would give no such records.

![The sharing fraction falls with sweep duration. The three observed pair fractions approach values predicted by products of the nominal weights, with appreciable grid uncertainty.](sharingpair.png)

A short explanation for the numbers is to multiply the two shares. The products are 0.18, 0.06 and 0.03. [The close-pair geometry](twolow.md) supplies those factors. The surprise is that the other oscillators affect every pair by the same factor in the limit. That step needs a proof because the third frequency can itself be nearly equal.

## Observed numbers

The [independent implementation](sharingpair.py) evolves every branch and the center together. It classifies only the outputs. Here are all 16,384 quadrature inputs for each duration of the original three-port sweep.

| Duration | Largest port at most .75 | Clear split | Pair 12 | Pair 13 | Pair 23 | Three reach .20 inside cap | Mean center |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 128 | 2012 | 1970 | 1303 | 445 | 222 | 51 | $6.11\,10^{-7}$ |
| 512 | 651 | 647 | 425 | 145 | 77 | 5 | $1.10\,10^{-9}$ |
| 2048 | 225 | 225 | 146 | 52 | 27 | 0 | $4.25\,10^{-12}$ |

The three-way column is included in the pair counts, with the two largest selected. The 42 capped cases outside the split at 128 illustrate another possibility beyond central retention. More than one small port can share the remainder. The maximum center was below .00017 in that run. At 512 a separate four-port 50/25/15/10 test gives 872 clear splits, including 39 for the last two labels. The leading estimate for those two was 38.69. A missing last link gives **zero** of the last two pairs in the three-port control.

## Statement with no unknown fitted constant

Take fixed $m\ge3$, fixed positive $p_i$ summing to one, uniform simplex $X$, and the lossless [Note 12](../PhaseRouting/README.md) dynamics with constant rotor offsets removed. Set $t_i=X_i/p_i$, $f(a)=a/(1+a)$, $d_i=f(t_i)$. Use the stated center sweep $a_0(s)=-.2+1.4s^2(3-2s)$, links $.40\sin^r(\pi s)/\sqrt m$ with $r=2$ or $1$, and center input. Physical fractions are $q_i=|U_{i0}|^2$, including $q_0$ for the center. Use deterministic label order at an exact tie in the readout. Put
$$
 n=2r,\quad \epsilon=T^{-n/(n+1)},\quad
 A(a)=\frac{.32\pi^n}{m(1.2-f(a))},
$$
$$
 B=(m-1)(m-2)\int_0^1(1-a)^{m-3}(1+a)^2 A(a)^{1/(n+1)}\,da.
$$
Let $k_*$ be the binary limiting positive crossing of [Notes 14](../PhaseRouting/FollowUp/edge.md) and [17](../PhaseRouting/FollowUp/boundary.md), bracketed by 1.37125 and 1.37175 for $r=2$, or .83310 and .83360 for $r=1$. Equivalently take half the Lebesgue length of the capped set in that dimensionless two-state profile. This second definition needs no computer-aided uniqueness result.

**For each unordered pair**, let $E_{ij}$ be the event that it gives the two largest output fractions and passes the clear-split cuts. Then
$$
 \Pr(E_{ij})=2 p_i p_j k_* B\,\epsilon+o(\epsilon),\qquad
 \Pr(\max_{i\ge1}q_i\le .75)=(1-\sum p_i^2)k_* B\,\epsilon+o(\epsilon).
$$
The cap without a clear split, the cap with a third substantial deposit, and the cap with any fixed positive minimum central retention all have mass $o(\epsilon)$, where the latter two claims refer to any fixed positive threshold. Thus the limiting conditional fractions are $2p_i p_j/(1-\sum p_i^2)$. Marginal fractions above are the primary predictions. This result is for fixed dimension and gains, with no joint limit as a gain vanishes. The binary case has a different integration measure and was proved separately.

## 1. A gap estimate that survives arbitrary upper degeneracies

Sort the leaf frequencies **in the proof only** as $d_{(1)}\le d_{(2)}\le\cdots$. Write $D=d_{(2)}-d_{(1)}$, $u=1-s$, $\rho=D+u^n$. The ordered full eigenvalues start at $\lambda_1,\lambda_2$. For $u$ small, uniformly over the simplex,
$$
 c\rho\le \lambda_2-\lambda_1\le C\rho .
$$

At the endpoint the center is separated from **all** leaves by at least .2. For sufficiently small $u$, project the leaf axes onto the lower $m$-dimensional spectral space and orthonormalize with the inverse square root of their Gram matrix. Add a normalized high vector toward the center. This is a smooth real orthogonal frame with bounded first two derivatives, by a fixed spectral contour and compactness. Reflection of the center reverses the sign of all links and leaves the low matrix in this frame unchanged. Consequently the low block $K$ differs from $\operatorname{diag}(d_i)$ by $O(u^n)$, its first derivative is $O(u^{n-1})$ and its second is $O(u^{n-2})$. This follows by factoring out the square of the common link from the smooth even dependence. At zero link the low block is independent of the center frequency.

Eigenvalue perturbation gives both the upper bound and a lower bound $D-Cu^n$. [Interlacing](sharingpair-protocol.md) also gives $\lambda_2\ge d_{(1)}$. Restricting to the center and the first leaf gives $\lambda_1\le d_{(1)}-c_1 u^n$ by the smaller root of that two-by-two matrix. Combining the two lower bounds proves the estimate. The constants can depend on $m$. Away from this endpoint the ground state is simple by the nonzero star links in the interior and the separated initial center. Compactness gives a uniform positive gap there. No gap **among** the excited levels is needed.

## 2. Where a cap is possible

For the low ground projection use a circle about its eigenvalue of radius half the gap at the point of differentiation. Hold that circle fixed locally. Resolvent differentiation bounds the first derivative by $C\|K'\|/\rho$ and the second by $C(\|K''\|/\rho+\|K'\|^2/\rho^2)$. The reduced inverse has norm at most $C/\rho$ and derivative at most $C\|K'\|/\rho^2$ in the low frame. For the latter, integrate the resolvent divided by the spectral parameter minus the ground eigenvalue on the same circle, using $|\lambda_1'|\le\|K'\|$. The separated upper block and moving frame give bounded terms and at most an extra $C/\rho$ in the inverse derivative.

Thus for a parallel real ground vector $g$ and full reduced inverse $R$ of $h-\lambda_1$,
$$
 \|g'\|\lesssim 1+u^{n-1}/\rho,\quad
 \|g''\|\lesssim 1+u^{n-2}/\rho,\quad
 \|R'\|\lesssim 1/\rho+u^{n-1}/\rho^2 .
$$
Here $u^n\le\rho$. Insert $g+iRg'/T$ times the dynamical phase into $i\partial_s/T-h$. The first-order term cancels. Unitarity bounds the distance to the tracked vector by the two boundary norms of $Rg'$ plus the integral of $\|(Rg')'\|$, all divided by $T$. The endpoint integral is bounded by a constant times $\int(1/\rho+u^{n-2}/\rho^2)\,du$. Scaling $u=D^{1/n}v$ gives
$$
 \mathrm{error}\le (C/T)(1+D^{-(n+1)/n}).
$$
Stopping at $u_*>0$ gives $(C/T)(1+u_*^{-(n+1)})$ even at $D=0$. These are the estimates in the [binary argument](../PhaseRouting/FollowUp/edge.md) with the missing many-level uniformity supplied above.

For $D>K_0\epsilon$ choose a fixed $K_0$ large enough that the final state is within a small distance of the winning leaf for all large $T$. Its fraction then exceeds .75. Hence every capped record lies in a bounded scaled gap interval, even with simultaneous near ties above it.

## 3. The last part of the sweep

Fix the first two identities $i,j$, their first score $a\in(0,1)$ and a normalized point in the interior of the remaining simplex from [84J](twolow.md). Take $D=\epsilon A(a)^{1/(n+1)}k$, $k\ge0$ fixed. In the limit every other leaf is strictly higher, including for $m=3$ where the sole remainder is fixed. Their separations need not be uniform over the integral.

For this fixed configuration project onto the final **two** low axes as above. At equality the antisymmetric combination is exactly dark. The symmetric one couples to the center with strength $\sqrt{2/m}\,.40\sin^r(\pi s)$. Second order in the link lowers its frequency by the square of this strength divided by $1.2-f(a)$ to leading order. Indeed the perturbation takes the symmetric vector entirely to the center at zero link, so other leaves contribute no second-order term. Smooth Taylor expansion in the separated projection, even in the link, gives after subtracting the mean,
$$
 K_2=-D\sigma_x/2-A(a)u^n P_B+O(u^{n+2}+D u^n)
$$
in bright and dark coordinates $B=(i+j)/\sqrt2$, $D_{\rm dark}=(i-j)/\sqrt2$, where labels stand for unit axes and $P_B$ projects onto $B$. The remainder uses $2n\ge n+2$ and the center's quadratic endpoint. Its constants here may depend on the other separations.

Set $y=(A(a)T)^{1/(n+1)}u$. Stop at $y=L$ first. The tracking bound there is $O(1/T+L^{-(n+1)})$ and the instantaneous low vector tends to bright within $O(k/L^n)$ as $L$ grows. Over the last interval the frame derivative has integrated norm $O(L T^{-1/(n+1)})$ at fixed configuration. Dropping it by Duhamel does not require bounding any fast phase, since the uncoupled blocks are unitary. On $[0,L]$ the scaled low generator converges to
$$
 i\partial_y v=(y^nP_B+k\sigma_x/2)v
$$
traversed from $L$ to zero. The sign of $k$ reverses if the dark vector is reversed and leaves the larger port unchanged. First take $T$ large and then $L$ large. [The binary limit proof](../PhaseRouting/FollowUp/edge.md) gives the endpoint profile and a measure-zero threshold set. All other populations, including the center, tend to zero. Inside the limiting cap both winning fractions reach at least .25, leaving margin for the .20 cut.

## 4. Integrate without discarding close triples

For each ordered pair use the joint density in [84J](twolow.md). Change from score difference $v$ to frequency difference $D$ and then to $k$. The Jacobian divided by $\epsilon$ tends to $(1+a)^2 A(a)^{1/(n+1)}$. It is bounded on the common scaled support by the explicit inverse in 84J. The remaining density is bounded, with limit $(m-1)(m-2)p_i p_j(1-a)^{m-3}$. Use the normalized residual simplex as a fixed integration domain, and zero outside the feasible range. Almost every such configuration is covered by Step 3. The common support bound of Step 2 provides domination, so even configurations with very small third spacing have been counted. Dominated convergence gives $p_i p_j B k_*$ for this order. Exchange $i,j$ and sum. The same argument with a third-deposit or central constraint gives zero leading coefficient. There is no need to assume away a three-way degeneracy.

## Checks, limits and comparison

[Run locally](README.md#replay) with scrambled Sobol seeds 8414 and 8415. Sort uniform cuts to sample the simplex. A five-stage symmetric composition advances the clock with the diagonal flow, integrating the center frequency exactly on each substep and rotating the common bright mode separately. It omits a final pure phase, irrelevant to the reported fractions. It calls neither the old solver nor a winner. [DOP853](sharingpair-ode.csv) directly integrates the full complex vector at relative tolerance $2\times10^{-11}$ and absolute tolerance $10^{-13}$ on three probes per design. Maximum checked discrepancy below $7.55\times10^{-7}$. [Halving the step](sharingpair-mesh.csv) from 1.25 to .625 on the 96 rows closest to the cuts per design changes no cap or pair assignments there. Largest population change below $9.81\times10^{-5}$. Norm errors below $10^{-12}$ in those main tables. These are spot checks.

The nested 4,096, 8,192 and 16,384 point caps at 2048 are 1.416%, 1.343% and 1.373%. The leading estimate is 1.285%. Grid uncertainty and finite-time terms both matter. The [table brackets](sharingpair-data.csv) propagate **only** the certified binary crossing range through the leading formula, with ordinary floating-point quadrature. They are neither finite-time bounds nor confidence intervals. The broken control retains the nominal predictions for comparison. Changing the taper changes the exponent from $4/5$ to $2/3$. Input counts are quadrature points.

In a laboratory, record each normalized action gain and center population without thresholding the electronics. Use externally calibrated $N$, offsets, link profile, detunings and duration. Report all denominators and uncertain classifications. Ordinary coupled classical waves give these same trajectories. A single excitation in the corresponding passive quantum network gives the same populations as **probabilities**. Ideal number counters on one such excitation give at most one occupied output per run. There is no rule in this model turning the classical split into coincident photons. A finite sweep needs a separate error budget before using the limit as a rejection test.

**What changed.** The binary calculation now predicts a label distribution for genuine sharing in any fixed finite star. A single pair product is simpler than a separate fit for every branch. The frequency law and random preparation remain inputs, and $N$ still scales continuously. Next isolate the rate of three or more substantial deposits.

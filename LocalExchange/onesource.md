# 84Q · One source can serve as its own reference

[Index](README.md) · [Prior work and test design](onesource-protocol.md) · [Program](onesource.py) · [Data](onesource-data.csv) · [Cutoff failures](onesource-checks.csv) · [Precision](onesource-trials.csv) · [Replay](README.md#replay)

**Use the same lamp for the reference.** Bypass the changing network and send both launches to the same known logical path, still shuffling the paths before the detectors. The same uncertain chance of actually producing a photon pair then enters both measurements. It cancels in a direct comparison.

There is a price. We need an independent bound on how often a nonempty pair of pulses contains extra photons. We tried removing even that information by measuring three brightnesses. The mathematics works with a strict two-photon cutoff. The estimate is so sensitive to noise and calibration that the simpler comparison wins for the proposed experiment.

![Extrapolation cancels the discrepancy for sources limited to two photons per window. The sampling allowance for that method exceeds the useful signal.](onesource.png)

## A test without a pure reference

Keep the [blind permutations, centered score and four paths](rewired.md). The two input numbers may be correlated with each other. Require their joint distribution to be independent of the program and identical in all arms. Use number-diagonal preparations in the same incident mode per window. At one photon in each launch require matched mode, timing and reader response in the bypass. Include dephasing or path-diagonal detection as before. Let $D=.51653798$ be the ideal difference in probability of equal logical paths for the [finite program](repeatgate-settings.csv). Put $c=4D/3=.68871731$.

Let $A$ be mean centered score under repeated programming minus its mean under fresh programming. Let $R$ be mean centered score with the same source bypassing the network to a fixed path twice. The primary comparison is
$$
 |A-cR|\le (2+|c|)\beta,\quad
 \beta=\Pr(n_1\ge1,n_2\ge1,\ (n_1,n_2)\ne(1,1)).
$$
Empty windows give zero *expected* centered score by independent random assignment, including when the reader adds marks, provided it has no side information about the empty path's permutation. The one-one sector contributes $\Gamma D$ to the difference and $3\Gamma/4$ to the reference conditional means, so its contribution cancels exactly. Each other nonempty sector contributes at most $2+|c|$ by the score range. This proof uses no cutoff on the number of photons. With no independent bound on $\beta$ the test can be uninformative.

The [.06/.93/.01 example](repeatgate.md) would give $\beta=.0187$ for independent launches. An experimental bound must come from separate source characterization, including any correlations. With $N$ independent pairs in each arm the three sample means have a joint linear contrast in ranges of lengths $2,2,2|c|$ before averaging. At 95% coverage reject the calibrated common-response model when
$$
 |\widehat A-c\widehat R|>(2+|c|)\beta_{\max}
 +\sqrt{2(2+c^2)\log(40)/N}+b .
$$
Here $b$ is a certified total allowance for residual contrast error, including imperfect switching, different timing in the bypass, calibration of $D$ and drift across blocks. Treat $b$ and $\beta_{\max}$ as fixed external bounds, allocating confidence separately if measured. For 4,096 pairs in each of three arms, $b=.02$ and $\beta_{\max}=.0187$, the threshold is .13704. The illustrative reader gives $A=.263166$ and $cR=.263142$. Zero contrast **and** zero reference can also pass this consistency test. Establish useful sensitivity from the reference level independently before interpreting a null.

## An exact extrapolation that fails the precision test

Now drop knowledge of number weights but require at most two photons in each input. Before each arm use common intensity transmission $t$ in the two launches with independent loss per photon. The unobserved loss outputs cannot communicate with the reader. Neither the source nor the reader may change with attenuation except through transmitted occupations. The [binomial thinning calculation](onesource-protocol.md) gives a polynomial of degree at most four for each score. Terms with vacuum on either side vanish after averaging. The coefficient of $t^2$ comes only from one transmitted photon per launch since the probability of one survivor from $n$ is $nt+O(t^2)$. Consequently
$$
 [t^2]A(t)=E(n_1n_2)\Gamma D,\qquad
 [t^2]R(t)=E(n_1n_2)\Gamma\,3/4.
$$
Their difference after weighting by $c$ is zero. For either function $F$, $F(t)/t^2$ has degree at most two, so Lagrange interpolation at $1/4,1/2,1$ gives
$$
 [t^2]F=\tfrac{128}{3} F(1/4)-8F(1/2)+\tfrac13 F(1).
$$
The absolute weights sum to 51. Even a uniform .02 bound per contrast permits 1.02 systematic error in the coefficient. Independent sampling at each setting multiplies the direct statistical allowance by the Euclidean norm of those weights. With 4,096 pairs per arm **per setting**, the statistical allowance rises from .06676 to 2.898. The [precision table](onesource-trials.csv) gives 3,440,261 pairs per arm per setting to reach .1 in this conservative design. We did not optimize the settings or allocation. Retire this particular design for the current precision budget.

## Checks and counterexamples

Use [the replay](README.md#replay) after 84O. The program averages the independent detector example of 84O over all physical assignments. For fixed logical path probability $q_i$, incident number $n$ and detector $d$ the expected hit is $1-(1-d_{\rm dark})(1-t\eta_d q_i)^n$. Average over the four detectors and center the vector. Independent windows conditional on the numbers and program allow multiplication of the means **in this numerical example**. The preceding proofs permit arbitrary joint reader behavior under the blindness and stability assumptions.

The [coefficient checks](onesource-checks.csv) agree to $10^{-9}$ for the nominal, two-photon-rich, perfectly correlated and single-photon cases. A deterministic three-photon input in each window gives 2.59152 in place of the true 2.66659 coefficient. A mean-one Poisson source truncated and renormalized at 12 also fails the exact identity. These coefficients are extrapolated derivatives divided by two and may exceed one. A small apparent contrast discrepancy alone need not validate a cutoff.

**End-to-end assessment.** The reference comparison removes a source-purity assumption. It tests consistency between implemented optical paths and an observed correlation. It neither derives the probabilities for a single excitation nor establishes why the photon has a fixed action. Ordinary optics with the same source and reader already predicts the tables. Next separate the conventional calibration result from a candidate mechanism for a single irreversible record.

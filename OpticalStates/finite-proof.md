# 37F · A finite-depth test for every reported energy effect

[First picture](finite.md) · [Originality screen](finite-protocol.md) · [Checks and instrument](finite-check.md)

## Assumptions and observable

Use the optical state, calibration, phase randomization and fixed meter measure of [37E](steps-proof.md#premises). The detector can return any nonnegative real energy $Y$ or a separate failure flag. No moment of the reading is required. Keep the meter, modes, timing and gate unchanged. Protect the setting choice from side channels. The incident family must be the specified phase mixtures in known pre-loss coordinates. Every input occupation has positive preparation weight. One physical depth $h>0$ is enough.

For $n$ in the number basis define $K_n=\sum_j\omega_j n_j$, where $\omega_j$ are positive angular frequencies. At the two depths the occupation laws $p_0,p_h$ are products of Poisson laws with means $\lambda_j$ and $\lambda_j e^{-2h\omega_j}$. Set

$$
Z_h=\exp\left(\sum_j\lambda_j(e^{-2h\omega_j}-1)\right),\qquad
T_n=e^{-2hK_n}.
$$

Here $h$ is in seconds, $K_n$ is inverse seconds and $Z_h,T_n$ are dimensionless. The same formula defines $Z_{2h}$ from known source settings. No third preparation is needed. For candidate action $b>0$ in joule seconds assign a recorded score $U=e^{-2hY/b}$ and use $U=-1$ on any missing or invalid outcome. A genuine zero-energy reading has $U=1$.

## Test and proof

Measure the mean of $U^2$ at zero depth and the mean of $U$ at depth $h$. Compute

$$
\boxed{D_h=\mathbb E_0 U^2-2 Z_h\mathbb E_h U+Z_{2h}\ge0 .} \tag{1}
$$

**Equality is equivalent to the full spectral energy probability law** $E(A)=\sum_{n:\ bK_n\in A}|n\rangle\langle n|$ without missing outcomes, on the represented mode space.

Indeed the likelihood ratio of the two occupation lists satisfies $Z_h p_h(n)=p_0(n)T_n$. The conditional law in either list is the same $\nu_n(A)=\langle n|E(A)|n\rangle$. Therefore

$$
D_h=\sum_n p_0(n)\int (U(y)-T_n)^2\,\nu_n(dy). \tag{2}
$$

This is the [standard least-squares density-ratio identity](finite-protocol.md) with a fixed energy readout function. It uses only two marginal experiments. There is no pairing of individual launches or assertion that a coherent pulse possesses a hidden occupation. Each $T_n>0$. If the sum vanishes, then $U(y)=T_n$ almost surely in every row, excluding the flag and forcing the unique real reading $bK_n$ by strict monotonicity. Conversely those readings give zero. For every event the effect and its complement are positive. Each number vector has diagonal entry zero or one, hence lies in the kernel of that effect or its complement. This proves the operator identity even for phase-sensitive candidate meters and degenerate energies. In particular it applies to superpositions.

One fixed meter that passes exactly at two different positive candidate scales must give both values on an occupied single-excitation row, which is impossible. This is identifiability **relative to** the supplied mode frequencies, occupation calibration and energy standard. It is no calculation of a numerical universal constant. The argument neither assumes a finite resolution grid nor produces a rule for which record becomes permanent.

## A finite-precision statement

For a tolerance $d>0$ in energy, a reading at distance at least $d$ from the correct energy incurs squared score error at least

$$
\delta_n^2=T_n^2(1-e^{-2hd/b})^2.
$$

This includes a flag. The smaller score change is for an upward displacement. Thus a mistake on occupation $n$ has probability at most $D_h/(p_0(n)\delta_n^2)$, clipped at one. In particular a flag contributes at least its unfiltered probability to (2).

For any finite occupation set $A$ choose disjoint windows of radius $d$ for its distinct energies. Keep an outside bin. If $p_*=\min_{n\in A}p_0(n)$ and $K_*=\max_{n\in A}K_n$, put

$$
\eta_A=\min\left(1,
\frac{\sqrt{D_h/p_*}\ e^{2hK_*}}{1-e^{-2hd/b}}\right).
$$

The total variation error of this binned readout for any state supported on $A$ is at most $\eta_A$. Indeed the sum of the row mistake probabilities over $A$ is at most the square of the unclipped expression. For any union of bins, the squared norm of the difference of the actual effect and the ideal projector on each basis vector is at most the corresponding mistake probability by $0\le E^2\le E$. Use the column norm bound as in [37E](steps-proof.md#finite-precision). The square root matters. A small rotation of two measurement vectors can change errors from quadratic on the calibration rows to linear on a superposition.

For a general state of mean occupation at most $B$ and $A$ all occupations of total at most $N$, the tail has weight at most $B/(N+1)$. The comparison with the normalized projected state costs at most $\sqrt{B/(N+1)}$ in trace distance by projecting a purification. Both actual and ideal laws can change, giving the conservative bound $\min(1,\eta_A+2\sqrt{B/(N+1)})$ whenever the tail estimate is below one. An unbounded input domain has no uniform error guarantee. Changing one sufficiently rare row by a full energy step costs arbitrarily little in (2).

## Limits and failures

* At $h=0$ the score is constant on real readings. At very large depth the scores collapse toward zero for excited levels. Exact injectivity at finite positive $h$ says little about resolution in either limit.
* If some $\lambda_j=0$, untested occupations may change freely. Common-phase randomization can leave hidden coherent directions as in the [37E example](steps-check.md). Independent phases or a separate proof of the diagonal preparation are needed.
* If the meter receives the preparation setting separately, it need not have the same $\nu_n$ on both runs. The statistic can even be negative. A significantly negative estimate flags a broken premise or calibration. Sampling fluctuations can also give negative estimates.
* Two different occupations with the same energy have the same $T_n$. The theorem gives the total energy law only. A nondestructive number measurement and a fully absorbing detector can have the same energy effects. A reservoir balance and the physical origin of a single event are distinct questions.

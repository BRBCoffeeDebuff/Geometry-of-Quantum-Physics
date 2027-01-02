# 59K · Sharp movement from a declaration and an independent test

[Reader](labelaudit.md) · [Checks](labelaudit-check.md) · [Literature and protocol](labelaudit-protocol.md)

### Observable and certificate

Let $m\ge3$, $u=\mathbf1/\sqrt m$, $T=1-1/m$. Let $\rho$ denote the conditional wave state given the full available meter report before any test. Set $x=\operatorname{diag}\rho$ and $Q=E\|x-\mathbf1/m\|^2$. The code mapping the report to an announcement must be fixed before the experiment. Include its random seed in the conditioning if used. Write $a$ for the probability of naming a path, $e_A$ for the joint probability of naming a path and failing that path projection, and $e_U$ for announcing an unchanged wave and failing the projection on $u$. These are unconditional rates per launch. With $b=1-e_A/a$ when $a>0$,
$$
aT-2e_A\ \le\ \frac{a}{T}(b-1/m)^2
\ \le\ Q\ \le\ aT+2e_U .
$$
Use zero for the middle lower bound if $a=0$. A deceptive predictor with below-chance success can still be informative.

For an announcement $i$ take the scalar product of $x-\mathbf1/m$ with $e_i-\mathbf1/m$ and use Cauchy–Schwarz. Average the resulting square over declarations and use Jensen to get the middle bound. Its expansion adds $e_A^2/(aT)$ to the first bound. The pointwise price is at most $T$. On unchanged reports the total variation of the diagonal from uniform is at most $\sqrt{1-u^\dagger\rho u}$, by contractivity under measurement and the pure-target trace distance bound. This also follows by decomposing into pure waves and using concavity of the square root. The squared Euclidean price is at most twice squared total variation by separating positive and negative entries. This proves the upper bound for arbitrary mixtures, including extra information in the full reports. It does not require a known conditional diagonal to run the experiment.

### A further optical setting gives an exact feasibility test

On an independent random branch measure the total loss $D$ outside $u$ on all launches, without using the declaration. Define
$$
F_+(b)=\frac{(\sqrt b+\sqrt{(m-1)(1-b)})^2}{m},\qquad
F_-(b)=\frac{\max(0,\sqrt b-\sqrt{(m-1)(1-b)})^2}{m}.
$$
Then
$$
e_U+a(1-F_+(b))\le D\le e_U+a(1-F_-(b)).
$$
To see this, permute each named coordinate to the first position and average the named states. The resulting matrix has first diagonal $b$ and the same mean fidelity with $u$. In a Gram factorization the remaining $m-1$ vectors have total squared length $1-b$, so their sum has norm at most $\sqrt{(m-1)(1-b)}$. Apply both triangle bounds to its sum with the first vector. A named branch of probability zero simply drops out.

The movement lower bound is attained for **every** point in the allowed interval. On a named report give its coordinate share $b$ and each other coordinate $(1-b)/(m-1)$. Aligned amplitudes reach the upper fidelity. For the lower use opposite signs when the first amplitude dominates. Otherwise rotate the equal minor amplitudes so their sum cancels the first. Two or more equal phasors can realize every length from zero to their total length by continuity between a regular polygon and alignment. Mix the two constructions in the desired proportions. All these named rows saturate Cauchy and Jensen simultaneously. On an unchanged report use a mixture of $u$ and a nonconstant Fourier mode with the required miss fraction. Its diagonal is uniform so its price is zero. Include all coordinate permutations and conjugates equally. This yields a uniform mean diagonal and real identical off-diagonal entries. Use the [diagonal realization](pricegap-proof.md) including hidden components. Thus even specifying the entire symmetric mean output at the allowed $D$ does not improve the lower bound. This sufficiency concerns aggregate counts, without fitting a more detailed report histogram.

### Failure cases

With three paths the [exclusion device](shortlist.md) can name a surviving path on every launch but succeeds only half the time. An intact declaration on that state fails with probability $1/3$. An unread projective measurement followed by an intact declaration has uniform diagonal and zero estimated movement yet fails with probability $2/3$. Random phases alone can also fail the intact test with unchanged shares. When both joint errors vanish, positivity forces each reported conditional state to be exactly its declared pure target. This conclusion concerns the state available for inspection. It does not prove that the measurement preserved an older wave or that the record persists.

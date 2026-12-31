# An invariant receiver can align two adjacent coherences simultaneously

[Reader](clockfuel.md) · [Checks](clockfuel-check.md) · [Literature and protocol](clockfuel-protocol.md)

Use [51Z](sixclock-proof.md), angles and scoring unchanged. Write $Q=\operatorname{diag}(0,1,2)$ and $c=(x,y,z)=(3,\sqrt6,1)/4$. The independent reference has state $\sigma$ and nonnegative generator $R$. The receiver has only effects commuting with the spectral projections of $Q+R$ (tensor identities suppressed). For discrete totals the allowed finite POVMs can be implemented by taking square roots of effects into a degenerate pointer and extending the resulting isometry on the blank input within each sector. Extra blank copies can ensure a unitary extension. We price the reference alone.

### Integer orders, including gaps and multiplicities

Write $\sigma_{a,b}=P_a\sigma P_b$ in the reference decomposition and
$$
V=\sum_{a\ge0}\|\sigma_{a,a+1}\|_1\le\sum_a\sqrt{p_a p_{a+1}}\le 1,\qquad p_a=\mathrm{Tr}\,\sigma_{a,a}.
$$
Factor through $\sqrt\sigma$ and use Hilbert–Schmidt Cauchy–Schwarz. Equality to one is impossible for a normalized one-sided ladder by the equality conditions on successive square roots. A stationary reference has $V=0$.

Pinch the joint state into total sectors. Its first positive Fourier coefficient $H$ consists of the blocks $c_{j+1}c_j\sigma_{k-j-1,k-j}$ from signal order $j$ to $j+1$ within total $k$. Distinct blocks have orthogonal domains and orthogonal ranges. Thus $\|H\|_1=y(x+z)V$. For any POVM $M_i$,
$$
\sum_i|\mathrm{Tr}\,M_i H|\le\|H\|_1.
$$
Indeed, align the complex terms with phases. The resulting phase-weighted sum of effects is a compression of a diagonal unitary via the isometry with entries $\sqrt{M_i}$. Apply the sign average and the triangle chord of 51Z. The two **gains over chance** are at most
$$
g_s=V\sqrt6/6,\qquad g_c=V\sqrt2/4 .
$$

Both bounds are sharp. In each total sector take isometries $U_j$ from the occupied order spaces into a large auxiliary space. Require $U_j^\dagger U_{j+1}=C_j$, the adjoint polar partial isometry of the corresponding block of $H$. This makes the trace pairing nonnegative and maximal. Each requirement can be met in turn by extending
$$
U_{j+1}=U_j C_j+W_j(I-C_j^\dagger C_j)^{1/2}
$$
with $W_j$ a fresh isometry orthogonal to all earlier ranges. Missing links require no alignment. For each center $\phi$ take the effect with blocks $e^{i(j-l)\phi}U_j^\dagger U_l/L$. It is positive by the Gram construction. The $L=3$ equally spaced centers for the chosen switch, or the $L=6$ ordered chord directions for a common record, sum the effects to identity. Each first coefficient is $e^{-i\phi}\|H\|_1/L$ after summing over totals. No second harmonic is priced. A third alignment constraint around a cycle would need a separate argument.

### Which references suffice?

With identical references the switched gain is larger exactly for $V>0$. Against the ideal common receiver it must have $V>v_*=\sqrt3/2$. For fixed probabilities a single vector with amplitudes $\sqrt{p_a}$ attains the visibility bound. On $d$ consecutive levels this is the Rayleigh problem for the tridiagonal $C$ with off-diagonals $1/2$ and zero diagonal. Its top vector is proportional to $\sin(\pi(a+1)/(d+1))$ by direct substitution and positivity. Thus $V_{\max}=\cos(\pi/(d+1))$. Five levels tie, six exceed. The [qubit apparatus optimization](clockfuel-protocol.md) already contains this spectral problem.

For arbitrary spectrum in an interval of width $W$, subtract the lower edge. Commutation with the total implies commutation with $\lfloor Q+R\rfloor=Q+\lfloor R\rfloor$. Relaxing to this integer problem gives $d=\lfloor W\rfloor+1$. This is sharp over spectra by choosing the integer ladder. The same relaxation under a mean bound works since $\lfloor R\rfloor\le R$. It can be very loose at a *specified* spectrum, for instance if all gaps exceed one.

### Mean in place of width

Let $N=\operatorname{diag}(0,1,\ldots)$ on the reference ladder. The least mean to meet the threshold equals
$$
\sup_{t\ge0}\left\{\lambda_{\min}(N-t C)+t v_*\right\}.
$$
The expression bounds the mean from below by the Rayleigh principle. The operator has compact resolvent by bounded perturbation. For $t>0$ a ground vector can be taken nonnegative by replacing entries by moduli, then strictly positive by the recurrence. The initial entry fixes the solution up to scale. The isolated simple eigenvalue therefore varies differentiably, with derivative $-\langle C\rangle$. The ground visibility increases continuously from zero to one. Monotonicity follows by comparing minimizers at two multipliers. Equality would force a common eigenvector of $N$ and $C$, impossible. The limit follows by comparison with each fixed finite sine vector as $t$ grows. Thus the ground vector at visibility $v_*$ attains the bound. Strict improvement has the same infimum by continuity, without a minimizer at that infimum.

In a truncation of length $n$, let $\lambda_n$ be the least eigenvalue. The omitted tail is bounded below by $n-t$. Whenever $b=n-t-\lambda_n>0$, eliminate the tail at the true ground energy by the Schur complement. The resulting subtraction from the final diagonal is at most $t^2/(4b)$. The smallest eigenvalue after this larger subtraction is a lower bound. Any normalized finite vector above threshold gives an upper bound on the required mean. The recurrence also admits the square-summable solution $r_a\propto J_{a-\lambda}(t)$, with $J_{-1-\lambda}(t)=0$ for the lower boundary.

# Rational certificate for the binary comparison

[Reader](clocktest.md) · [Checks](clocktest-check.md) · [Literature and protocol](clocktest-protocol.md)

Use [51P](clockarc-proof.md) with $t=37637/10000$. The goal is a reliable supporting line, independent of any floating-point eigensolver. [clockcertificate.py](clockcertificate.py) contains 256 integers, obtained by rounding a finite trial wave at this penalty after scaling by $10^{10}$. Only those integers matter for the proof. Normalize them by their Euclidean norm to obtain $c$.

**Finite block.** Write $A$ for the truncation of $H_t$ to $n=256$ orders with $\pi$ replaced in the denominator of off-diagonals by $P=3.1415926535$. Their numerators are exact integer signs times $t/(j-k)$ apart from the common denominator $P$. Check $P<\pi<U=P+10^{-10}$ by Machin's identity and the alternating arctangent bounds. Since $\|T_W-I/2\|\le1/2$, the operator error is at most $\gamma=t(U/P-1)/2$. Let $R=\langle A\rangle_c$ and $V=\|(A-R)c\|^2$. Both are rational.

The second eigenvalue of the true finite block is at least one by shift interlacing and positivity. Hence for $A$ it is at least $1-\gamma>R$. Temple's lower bound on the true lowest finite eigenvalue is
$$
L=R-\frac{V}{1-\gamma-R}-\gamma.
$$
Indeed for $A$ the product $(A-\lambda_0(A))(A-(1-\gamma))$ is nonnegative. Evaluate at $c$ and subtract the perturbation allowance. For any unit vector perpendicular to $c$ in the low block, its true Rayleigh quotient is at least $2L+1-R-\gamma$ by the two-dimensional trace bound. Its coupling to $c$ is at most $u=\sqrt V+\gamma$.

**All omitted orders.** In the [51P tail argument](clockarc-check.md), use this trial vector in place of an exact eigenvector. Put $g=2L+1-2R$, $h=n-R+\gamma$, and $v=tq$ with $q$ from that argument. Subtract $R-\gamma$ from the quadratic form. The low perpendicular and high norms have quadratic matrix with diagonal $g,h$ and off-diagonal $-t/2$. The linear couplings to the trial component have magnitudes at most $u,v$. The matrix is positive definite by the checks. Completing the two squares and using the trial coefficient at most one gives
$$
\lambda(t)\ge R-\gamma-\frac{hu^2+tuv+gv^2}{gh-t^2/4}=:\ell.
$$
Square roots are bounded by integer square roots rounded in the safe direction. The program verifies
$$
0.1044<(\ell-1/2)/t\le e_*(1/2)\le(R+\gamma-\langle N\rangle_c)/t<0.1045
$$
and $\langle N\rangle_c\le1/2$. The upper bound uses the actual normalized trial and canonical phase measurement.

**Discretization without smooth decision rules.** The ideal finite window has $K$ complete cycles. Snap the disclosed offset in a half cycle to the midpoint of one of $M$ equal cells. Given the continuous disclosure, a decoder can snap it and use any discrete strategy with the same sign labels. To compare to the fully discrete experiment the input state also moves by $d$, uniform on $[-\pi/(2M),\pi/(2M)]$. For the same free preparation (purified if necessary), the trace distance between the two states is at most their vector distance, whose square is $2\langle1-\cos(Gd)\rangle\le2B|d|$. Thus a fixed measurement and any sorting of the resulting records can gain on average at most $\frac23\sqrt{B\pi/M}$. No uniform continuity of the decoder is needed. At a single cell an aligned measurement can in fact be perfect.

Combining [51Q, Eq. 2](foldclock-proof.md) at $B\le1/2$ with this inequality and the assumed advantage $\epsilon$ from other imperfections gives
$$
e_{\rm trial}\ge\frac{\ell-1/2}{t}-\frac1{\sqrt{Kt}}-\frac23\sqrt{\frac{\pi}{2M}}-\epsilon.
$$
The preset values give a bound above 0.08185 and hence the conservative 0.08 test.

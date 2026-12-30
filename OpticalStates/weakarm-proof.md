# A signless incidence bound for local count errors

[Reader](weakarm.md) · [Checks](weakarm-check.md) · [Literature and protocol](weakarm-protocol.md)

### Observable and claim

Let $m\ge3$, $\psi=\sum_i a_i|i\rangle$, $a_i=\sqrt{p_i}>0$, $\sum p_i=1$ in the one-excitation input space. Output records are local nonnegative integer counts, including binary flags. They come from fixed independent local operations on the signal and a shared state independent of the signal. There is no later coordination. Dilate all local instruments to unitaries with blanks and purify the common state to $\chi$. A spectator purification need never interact. Use bounded counts or finite local systems for this proof. Pull the commuting local count observables back to the enlarged input space as $T_i$, and set $H=\sum_iT_i-I$. Define

$$
\epsilon=\|H|\psi,\chi\rangle\|^2=E_\psi[(N-1)^2],\quad
u_i=\sqrt{p_i/(1-p_i)},\quad
\mu=\lambda_{\min}(I+uu^T-\mathrm{diag}(u_i^2)).
$$

For **any** other incident state $\rho$ supported on the same one-excitation space, including reductions of externally entangled probes,

$$
P_\rho(N\ne1)\le E_\rho[(N-1)^2]\le
\frac{2/\mu-1}{\min_i p_i}\,\epsilon .
$$

The symbol $N$ here is the sum of the count records. It is unrelated to the continuous classical action of Note 12. No assumption that the measured count is conserved is used.

### Proof

Write $C_i=\langle1|T_i|0\rangle$ on the local auxiliary systems, with the local bra and ket referring to **incoming** modes. Put $c_i=C_i\chi$. Project $H|\psi,\chi\rangle$ onto the orthogonal input patterns with exactly two occupied sites in the enlarged input representation. Their total squared norm is

$$
A=\sum_{i<j}\|a_jc_i+a_ic_j\|^2\le\epsilon .
$$

Set $B=\sum_i(1-p_i)\|c_i\|^2$. In variables $\sqrt{1-p_i}\,c_i$, $A$ has precisely the matrix in the definition of $\mu$. Its null condition would require all $c_i/a_i$ to be pairwise negatives. A triangle forces all zero, giving $0<\mu\le1$ and $A\ge\mu B$.

The crucial additional step controls **all** errors, including vacuum. Define the incoherent average $D=\sum_i p_i\|H|i,\chi\rangle\|^2$. For $i\ne j$ only $2T_i T_j$ in $H^2$ can connect $|j\rangle$ to $|i\rangle$. Its expectation between those inputs is $2\langle\chi|C_i C_j^\dagger|\chi\rangle=2\langle c_j,c_i\rangle$ because the two factors act at different sites. Thus

$$
\epsilon=D+2(A-B),\qquad D\le(2/\mu-1)\epsilon .
$$

Finally for amplitudes $x_i$ of norm one, Cauchy–Schwarz bounds $\|\sum_i x_i H|i,\chi\rangle\|^2$ by $D\sum_i |x_i|^2/p_i$. Convexity covers mixtures. The probability bound follows because integer totals outside one give at least unit score. The projected double occupations in the argument are a mathematical decomposition on the input side. The actual experimental observable is just the reported total.

### Conditions and limiting cases

For equal weights $\mu=(m-2)/(m-1)$ and the multiplier is $m^2/(m-2)$. It is nine for three sites and eight for four. For 60/30/10 the multiplier is about 105.826. For two arms $\mu=0$ and [54W](armexchange.md) gives an actual failure. With a present but faint third arm the multiplier can be large. No optimality is asserted.

If one instead knows the pure **signal** test of [54X](thirdport-proof.md) fails with probability $\delta$ and the records count its binary occupations, $\epsilon\le(m-1)^2\delta$ by the spectral bound on the orthogonal complement. The count test itself is often stronger for this purpose. Perfect count calibration gives no coherent guarantee. For example local dephasing preserves the counts while destroying the reference wave. Classical mixtures of incident arms also transfer an all-success calibration by positivity, but coherent cancellations make that argument invalid here. A central reader allowed to compare the inputs can preserve $\psi$ and send an orthogonal state into vacuum, defeating the theorem.

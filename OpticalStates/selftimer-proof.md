# 59Q · A launch bound for autonomous first-event instruments

[Reader](selftimer.md) · [Checks](selftimer-check.md) · [Literature and protocol](selftimer-protocol.md)

### Model and observable

On each of $m$ equally likely paths let the common finite meter start in a unit vector $\chi$. Until an exact absorbing path report its state on path $i$ is $y_i(t)=S_i(t)\chi$ with
$$
S_i(t)=e^{-tK_i},\qquad K_i=D_i/2+iH_i,\qquad H_i,D_i\ge0 .
$$
$H_i$ is in angular frequency units above a known floor. Scalar shifts leave path-conditioned event laws unchanged. Use the actual relative phases for the interruption. $D_i$ gives the sum of squared jump operators. There are no other channels during waiting. The standard instrument is diagonal on the arm, with unresolved vector $y_i$ and outgoing jump amplitude $\sqrt{D_i}y_i$ carrying a distinguishable path. For any vector $x$,
$$
-\partial_t\|S_i(t)x\|^2=\|\sqrt{D_i}S_i(t)x\|^2 .
$$
Thus the map to future jump amplitudes over any interval starting now has norm at most one, including for differences of initial vectors. A shared purified mixture is allowed. Put $g_i=\|\sqrt{D_i}y_i\|^2$, $\bar g=m^{-1}\sum g_i$ and
$$
V=\frac1{2m}\sum_i\int_0^L|g_i-\bar g|,\qquad
M=\frac1m\sum_i\langle\chi,(H_i+D_i/2)\chi\rangle .
$$
The probability per launch of no report and a failed projection on the original equal wave is $e_U(t)=m^{-1}\sum\|y_i\|^2-\|m^{-1}\sum y_i\|^2$. Use $\eta=L^{-1}\int_0^L e_U(t)\,dt$. By [59L](firstlabel-proof.md) the primitives of $f_i=(g_i-\bar g)/m$ from zero have half-summed absolute integrals at most $A\le L\sqrt\eta$. This also follows from trace distance on the normalized silent state, followed by the path measurement. Silence is retained in both laws.

### A short-time estimate without a norm bound

Suppress the path index and set $P=D/2$, $M_x=\langle x,(H+P)x\rangle$. For $u>0$ put $z=(I+uK)^{-1}x$, $w=x-z$. Invertibility follows by accretivity. Test $w+uKw=uKx$ against $w$, adding real and imaginary parts. Cauchy–Schwarz for the two positive forms gives
$$
\|w\|^2+uM_w\le \sqrt2\,u\sqrt{M_w M_x},\qquad
\|w\|^2\le u M_x/2 .
$$
For $z$, integration of the contraction derivative bounds its displacement by $u\|Kz\|=\|w\|$. For $w$ use $2\|w\|$. Thus $\delta_i(u)=\|(I-S_i(u))\chi\|\le3\sqrt{u M_{\chi,i}/2}$. This argument needs neither a bound on the largest level nor a commutator condition.

### From short increments to a whole experiment

Extend $g_i$ by zero before launch. On $[u,L]$ compare the later event amplitudes with the earlier ones by starting the same meter at $S_i(u)\chi$ and at $\chi$. Their integrated squared difference is at most $\delta_i(u)^2$. The $L^1$ difference of intensities is at most $2\delta_i(u)$ by Cauchy–Schwarz. The first interval costs at most $1-\|S_i(u)\chi\|^2\le2\delta_i(u)$ even if $u>L$. After centering, half the summed translation cost for $f_i$ is at most the mean of $4\delta_i(u)$.

Average over **past** shifts $0\le u\le h$. By differencing the primitives on $[0,L]$ the smoothed cost is at most $2A/h$. No terminal extension is used. Jensen over paths and integration over shifts give
$$
V\le\inf_{h>0}\{2L\sqrt\eta/h+4\sqrt{2Mh}\}
=3(16ML)^{1/3}\eta^{1/6}.
$$
$ML$ is dimensionless. The prefactor is conservative. A common branch-independent scalar rate gives $V=0$. Vanishing $M$ leaves no events.

### The power cannot improve

Let $L=1$, $\omega=2\pi n$, $a=1/\sqrt n$, $c=\sqrt{1-a^2}$, $\chi=(c,a)$ and $0<\nu<\gamma$. On signs $s=\pm1$ take
$$
D_s=\begin{pmatrix}\gamma&s\nu\\s\nu&\gamma\end{pmatrix},\qquad
H_s=\tfrac\nu2 I+\begin{pmatrix}0&-is\nu/2\\is\nu/2&\omega\end{pmatrix}.
$$
Both are positive by the diagonal and determinant tests. $M=(\gamma+\nu)/2+\omega a^2$. Coherent and dissipative off-diagonals cancel in the lower entry of $K_s$, the [known directional coupling](selftimer-protocol.md). With $U=(1-e^{-i\omega t})/(i\omega)$ the silent vectors are
$$
y_s=e^{-(\gamma+i\nu)t/2}(c-s\nu aU,\ a e^{-i\omega t}).
$$
Hence $e_U=\nu^2a^2 e^{-\gamma t}|U|^2$. The survival difference is $-4c\nu a e^{-\gamma t}\sin(\omega t)/\omega$, zero at the finish. Differentiation and averaging yield
$$
\omega^2\eta/a^2\to2\nu^2 J,\qquad
V/(ac)\to 2\nu J/\pi,\qquad J=(1-e^{-\gamma})/\gamma .
$$
This gives the sixth root at bounded $M$. Holding $a=1/2$ instead loses the energy budget and retains nonvanishing discrepancy. With $H=0$ and scalar rates $k,2k$ on the two arms, the densities cross at $\log(2)/k$. Direct integration gives $V\to1/8$ and $k\eta\to1/24$ as $k\to\infty$. Thus dropping either term in the launch constraint can fail. The result assumes a time-homogeneous generator and a full accounting of survival.

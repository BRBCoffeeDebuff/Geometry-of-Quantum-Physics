# A visible separating inequality from four positive matrices

[Reader](crossingtrial.md) · [Registration](crossingtrial-protocol.md) · [Checks](crossingtrial-check.md)

Use input order $+Z,-Z,+X,-X$, with the [50O sign experiment](oneslot-proof.md). Write $H=Y\otimes Y$. Let
$$v_1=(1,0,0,6),\quad v_2=(0,1,-1,0),\quad
v_{3,4}=(1,\pm3,\pm3,-13)$$
with matched signs. Regard them as columns. Define $B_i=v_iv_i^T/|v_i^T H v_i|$. Each is positive, and $\operatorname{tr}(B_iH)$ is $-1,-1,1,1$ respectively. Expand $B_i$ in Pauli products. Odd-$Y$ coefficients vanish by reality. The $YY$ terms cancel in the **sum** of expectations because for one channel $\rho_1+\rho_2=\rho_3+\rho_4$.

With $P$ ranging over the eight nonidentity strings in $\{I,X,Z\}^2$, set
$$c=\tfrac14\sum_i\operatorname{tr} B_i,\quad b_{iP}=\tfrac14\operatorname{tr}(B_i P),\quad L=\sum_{iP}|b_{iP}|.$$
The observable
$$W=c+\sum_{iP}b_{iP}E_i[P]=\sum_i\operatorname{tr}(B_i\rho_i)\ge0$$
requires no reconstruction of unobserved matrix elements. Trust in the four preparations, measurement operators, fixed channel and absence of input-label leakage is required. The earlier angular projection assumption outside these two measurement axes is unnecessary for this falsification.

For the mathematical right-angle rates $c\simeq3.15720$, $L\simeq12.16098$, $W\simeq-0.0747451$. The [22 nonzero terms](crossingtrial-draw.csv) have probabilities $|b_{iP}|/L$. Mark a complete trial when the measured product equals the sign of $b_{iP}$. Its mean mark probability is
$$p=\tfrac12+(W-c)/(2L).$$
The null lower bound $p_0=(1-c/L)/2$ is sufficient, with no claim of tightness. Counting invalid records as marked only raises the score under loss interpreted as erasure. If loss changes the reports themselves it must be included in calibration. This is one fixed linear consequence of the [crossing criterion](crossing-proof.md), not a test of every possible chord.

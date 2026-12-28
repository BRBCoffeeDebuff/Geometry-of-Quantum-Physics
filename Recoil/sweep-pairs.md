# 28J · The pair test we retired

[Finding](sweep.md) · [Notation and stronger theorem](sweep-proof.md) · [Original comparison](sweep-protocol.md)

We tried to infer how much phase at least one pair must reveal if the joint test scores positively. That calculation succeeded. We later found that the joint test itself could never score positively with these pulses. The simpler result removes the reason to perform the pair inference on this apparatus.

## Necessary conditions

Use the four history amplitudes $u=pb,w_1=qd,w_2=pe,v=qh$ just before the third pulse as in the [proof](sweep-proof.md). In the following formulas let

$$
a=|uj|,\quad z=|vk|,\quad R=|r|,\quad H=|l|,
\quad m=\sqrt{(|w_1|^2+|w_2|^2)/2}.
$$

The trace distances of pairs 13 and 23 from their versions with the last sign randomized are the moduli of

$$
P_1=X_1\bar A+D\bar Y_1,\quad P_2=X_2\bar A+D\bar Y_2.
$$

Only those exchange coherences change. For each pair the matrix for that change has off-diagonal block equal to the scalar times the one-label density matrix with trace one, by the [common isometry](train.md). Thus even resolving the labels gives exactly the stated distances. Write $M=\max(|P_1|,|P_2|)$.

The score satisfies

$$
S\le -m^2-L_a a^2-L_z z^2+\sqrt3 m(Ra+Hz),\quad
L_a=1/4+|c|^2/(2|j|^2),\quad L_z=1/4+|n|^2/(2|k|^2).
$$

Indeed the first cross term costs at most $|w_1w_2|/2\le m^2/2$ against $-3m^2/2$. The last cross terms use $|w_1|+|w_2|\le2m$. If $j$ or k is zero retain the corresponding original penalties instead of dividing. If either $Ra$ or $Hz$ is zero, one contribution vanishes and $S\le\sqrt3 M$ directly. Otherwise the reverse triangle inequality for the vector $(P_1,P_2)$ gives $M\ge m|Ra-Hz|$.

If $L_a/R^2+L_z/H^2\ge3$, then $L_a a^2+L_z z^2\ge3\min(Ra,Hz)^2$. Completing a square gives $S\le\sqrt3 M$. Thus the only remaining last durations satisfy

$$
3R^2 H^2-1/4-\tfrac12(H^2|c/j|^2+R^2|n/k|^2)>0.
$$

Using [integer cell bounds](sweep_bounds.py) this requires $8.5625\le C\le12.984375$. For all surviving cells $r,k<0$, $2/3<Q_C=|kl/(rj)|<2$, and $H_C=l\bar j$ obeys $\mathrm{Re}\,H_C>|\mathrm{Im}\,H_C|$. For the tail $C\ge64$ even the positive term is below $3(15/64)^2<1/4$.

## Why exact hiding fails and how to allow a small signal

For $P_1=0$ with nonzero contributions the amplitude ratio requires $P_B=|bd/(eh)|=Q_C$. At the second duration the [enclosures](sweep-bounds.csv) put B in $[2.75,4.0625]$, where $bd>0$ and $H_B=h\bar e$ obeys the same strict cone inequality. Multiplying $P_1$ by j after removing the common $q\bar p$ leaves

$$
bdr|j|^2+k H_B\overline{H_C}.
$$

The two terms have negative real parts since $\mathrm{Re}(H_B\overline{H_C})>0$. Cancellation is impossible.

More generally the same signs hold in all second-duration cells compatible with $1/5\le P_B\le 6$. In the tail the ratio is below 1/5. In the compatible region the two summands in $P_1$ form an acute angle. Outside it their modulus ratio $P_B/Q_C$ is below 1/3 or above 3. In either case $|P_1|\ge U/2$, where

$$
U=|w_1|Ra+|w_2|Hz,\quad V=|w_2|Ra+|w_1|Hz .
$$

A vanishing summand satisfies this bound directly. The products of the two summand moduli agree for both pairs. Hence $V^2\le |P_2|^2+U^2\le5M^2$. Before bounding the positive cross terms by $\sqrt3 m(Ra+Hz)$ they were at most $\sqrt3(U+V)/2$. Also $m^2+(a^2+z^2)/4\ge m\sqrt{a^2+z^2}\ge (U+V)/2$. It follows that $S\le(\sqrt3-1)(2+\sqrt5)M/2<\sqrt3 M$ for positive M, with the non-strict bound at zero. Combining cases gives $S\le\sqrt3 M$ everywhere.

## Cost and decision

Measure S and the real and imaginary exchange quadratures on each pair, giving five means with range contained in $[-1,1]$. Quadratures return twice the real or imaginary coherence. Put $G=S-\sqrt3 M$. In the maximum norm on the five measured means the Lipschitz constant of G is at most $L=1+\sqrt{3/2}$. For common response .8832 and independent calibration allowance .010 per mean, reject above $L(.010+\sqrt{2\log(900)/n})$ in the raw readings. Nine one-sided tails give size .01. To see a hypothetical violation as large as the resonant benchmark .11498294 at 95% power, replace the second error term in the power calculation by $L\sqrt{2\log(180)/n}$ and include the bias on both sides. The [calculation](sweep.py) gives 72,616 independent triples per reading, or 363,080 in all. This is a discarded design, separate from the single-score proposal. The [stronger ceiling](sweep-proof.md) means the pair data only make this test more demanding.

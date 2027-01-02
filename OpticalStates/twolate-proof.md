# 58O · An exact cost for two calibrated labels

[Reader](twolate.md) · [Checks](twolate-check.md) · [Literature and protocol](twolate-protocol.md)

Take a physical share $0\le Z\le1$, $p=E Z$, $F=E[Z(1-Z)]$. First report $X$ has conditional yes probability $a+cZ$. After seeing it a controller may change the amount to $Z'$. The conditional yes rate of $Y$ given $(Z,X,Z')$ may differ from $b+dZ'$. Both nominal affine laws map the interval to itself with $c,d>0$. Price these two liberties separately by

$$
A=E|Z'-Z|,\qquad B=E|P(Y=1\mid Z,X,Z')-b-dZ'|.
$$

$A$ is in units of the prepared action and $B$ is a probability. Any exchange requires another store. The bookkeeping concerns the present reserve and leaves the early record fixed.

Write $U$ for the resulting table and $P_0$ for two independent labels conditional on unchanged $Z$. The reference $Q$ uses a common Bernoulli occupation with mean $p$. It is also the two-probe quantum law from amplitudes $(\sqrt{1-p},e^{i\phi}\sqrt p)$ with diagonal square-root likelihood operators, no intervening mixing and the Born rule. The two squared components add. For either occupation the two label likelihoods multiply.

Only the mixed term of the product changes on replacing $E Z^2$ by $p$. With rows and columns ordered no, yes,

$$
Q-P_0=cdF\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

Condition on $(Z,X,Z')$ and compare the second bit with a fresh draw on $Z$. Averaging gives total variation at most $dA+B$. An average error $\alpha$ of the first response adds at most $\alpha$ by the same comparison with a fresh second bit. Thus for exact first calibration,

$$
\mathrm{TV}(U,Q)\ \ge\ Q(X=Y)-U(X=Y)\ \ge\ 2cdF-dA-B.
$$

A certified small discrepancy therefore limits $F$, which in turn bounds the mass on $[\epsilon,1-\epsilon]$ above by $F/[\epsilon(1-\epsilon)]$. A precise mean alone gives no such test.

### Sharpness for budgets

For first-label likelihood $l_i(z)$ set $r_i=z l_i(1)/l_i(z)$ on positive-probability branches. This is the posterior if $z$ were the chance of full occupation. Direct multiplication gives $l_i(z)(r_i-z)=\pm c z(1-z)$. Hence $E[r_X\mid Z]=Z$ and $E|r_X-Z|=2cF$.

Take $t,s\ge0$ with $t+s\le1$. Move to $Z'=Z+t(r_X-Z)$ and use the second response at $Z'+s(r_X-Z)$. Interpolation stays in the interval. At $s+t=1$ it gives exactly $Q$ by conditioning the binary model first at fixed $z$, then averaging. In general the table is $(1-t-s)P_0+(t+s)Q$ with $A=2ctF$ and $B=2cdsF$. This attains the positive part of the bound for any upper budgets, leaving surplus unused. Zero slopes or zero $F$ need no move.

If the response saturates at 0.2 and 0.8 of the load range, even fresh probes at these two fractional loads can have precisely the endpoint laws. Straight-line interior calibration is essential.

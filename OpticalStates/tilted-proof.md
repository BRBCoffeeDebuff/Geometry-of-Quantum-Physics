# The exact compatibility interval for the six angles

[Reader](tilted.md) · [Checks](tilted-check.md) · [Literature and protocol](tilted-protocol.md)

Write $z=e^{i\theta}$ at the sixth roots of unity. Use the [specified mode](tilted-protocol.md) and two photons, so the amplitude vector is $v(\theta)^{\otimes2}$. The five angular powers $-2$ through 2 occupy orthogonal number sectors of the signal difference. Their squared weights, from two independent increments of probabilities $(1-h)/4,1/2,(1+h)/4$, are
$$p=\left(\frac{(1-h)^2}{16},\frac{1-h}{4},\frac{3-h^2}{8},\frac{1+h}{4},\frac{(1+h)^2}{16}\right).$$
The reference carries half the mean action, the other two paths the rest. Every real pairwise distance of the normalized field vectors is independent of $h$, since the real signal inner product is $\cos(\theta-\phi)$. Quantum overlaps can depend on $h$.

### Which angular weights can be measured perfectly?

Refine a measurement into rows and write each amplitude as $z^{-2}P(z)$ with $\deg P\le4$. By completeness the squared coefficient magnitudes, summed over rows, equal $p$ entrywise. Each perfect row has at least one zero per antipodal pair. Of the eight choices of three zeros, six are consecutive triples on the hexagon and two are alternating. Rotation does not affect coefficient magnitudes. Up to rotation each row therefore has one of the forms
$$P=(z^3-2z^2+2z-1)(x+yz),\qquad
P=(z^3-1)(x+yz).$$
Conversely a list of such rows matching the five squared weights suffices. Add all six rotations of every row, dividing amplitudes by $\sqrt6$. The sum over rotations cancels every off-diagonal coefficient product since distinct frequencies differ by less than six. Normalizing columns of positive weight gives an isometry on the occupied span. Each rotated row still has an allowed set of dark endpoints. Thus the problem reduces exactly to matching five weights.

Put $\alpha=p_{-2},\beta=p_2$ and
$$a=(p_{-1}-\beta)/4,\qquad b=(p_1-\alpha)/4,\qquad T=a+b=p_0/4>0.$$
Here $T$ is a coefficient sum, unrelated to a sweep duration. For the first type of row the coefficient list is $(-x,2x-y,-2x+2y,x-2y,y)$. The second type cancels in the differences defining $a,b$. Hence over just the first rows
$$a=\sum\Re[\bar x(x-y)],\quad b=\sum\Re[\bar y(y-x)],\quad T=\sum|x-y|^2.$$
Cauchy–Schwarz requires $a^2\le\alpha T,\ b^2\le\beta T$. Conversely use a single first-type seed with $x=a/\sqrt T,y=-b/\sqrt T$. The remaining endpoint weights are $\alpha-a^2/T$ and $\beta-b^2/T$. Supply them separately with two second-type seeds, one with only $x$ and one with only $y$. This meets all five weights, proving sufficiency including equality.

### The critical imbalance

Take $0\le h\le1$ by interchanging the two paths. Then $64a=3-6h-h^2$, $64b=3+6h-h^2$. Multiplying the left slack $\alpha T-a^2$ by 4096 gives
$$-(1+h)(9h^3-13h^2+27h-15).$$
For the other slack replace $h$ by $-h$ and obtain a nonnegative quantity. The cubic is strictly increasing since $27h^2-26h+27>0$. Its unique zero in $[0,1]$ is $h_*=0.671788761546\ldots$. Two photons suffice iff $|h|\le h_*$. One photon has too few zeros for three axes. Three always suffice by measuring one copy per axis, with the product measurement compressed as in [50Z](howmany-proof.md). A fixed passive network with vacuum auxiliaries on a single occupied mode is excluded from perfect operation for every finite count by the same note.

### Quantitative failure certificate

For any real $r$ the functional $W(p)=\alpha-2ra+r^2(a+b)$ is nonnegative on each perfect row's squared coefficients by the same sum of squares. Choose $r=a/T$ on the target, or reflect for $h<0$. Write $D$ for the diagonal matrix of this linear functional. When $W(p)<0$ the uniform sign error $e$ of any scheme obeys
$$e\ge\frac{W(p)^2}{8\|D\|_{\rm op}^2}.$$
Indeed, for each amplitude coefficient vector $c$ project onto the null space of evaluation at the three wrong roots for its reported sign list. Call the result $c'$. The normalized six-point Fourier matrix with one column removed and these three rows retained has row Gram identity minus an outer product of squared norm $1/2$. Hence $\sum\|c-c'\|^2\le2e$ over records. Since $\sum\|c\|^2=1$, the summed quadratic forms change by at most $2\|D\|_{\rm op}\sqrt{2e}$ by Cauchy–Schwarz. The projected sum is nonnegative. This bound is conservative and does not require optimizing noisy decision rules.

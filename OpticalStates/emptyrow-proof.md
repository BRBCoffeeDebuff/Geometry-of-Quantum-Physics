# Only the vacancy row is needed at a saturated return

[Picture](emptyrow.md) · [Prior work and protocol](emptyrow-protocol.md) · [Checks](emptyrow-check.md)

## A real probability geometry

Normalize the surviving branch of one successful preparation. As in [37P](quarter-proof.md), take a real inner-product space with vectors $W(z)$ for calibrated waves and $\langle W(z),W(w)\rangle=e^{-|z-w|^2}$. An unknown preparation $S$ has norm at most one, and the probability of passing a wave test is $\langle S,W(z)\rangle$. This premise includes ordinary mixtures of unit vectors. It is not inferred from the wave table alone.

Use one complex mode for now. There is a convenient coordinate map for its closed wave span. Write
$$
 |z\rangle=e^{-|z|^2/2}\sum_{n\ge0}\frac{z^n}{\sqrt{n!}}|n\rangle,\qquad
 W(z)\longleftrightarrow |z\rangle\langle z| .
$$
The trace inner products agree. The wave projectors span the Hermitian Hilbert–Schmidt space densely over the reals. Indeed a perpendicular Hermitian $H$ would have
$$
 e^{|z|^2}\langle z|H|z\rangle
 =\sum_{i,j} H_{ij}\bar z^i z^j/\sqrt{i!j!}=0 .
$$
The series converges absolutely on compact sets of the independent complex variables by Cauchy–Schwarz. The Taylor coefficients in $z,\bar z$ vanish. Thus the visible part of $S$ has a Hermitian coordinate $H$ of Hilbert–Schmidt norm at most one. We have imposed **no** operator positivity, trace normalization or microscopic photon ontology by this change of coordinates. A hidden perpendicular component of $S$ remains possible.

Fix input $f$ of strength $t=|f|^2>0$. Write $p=e^{-t}$ and $q=1-p$. Assume $H_{00}=0$ and $\langle f|H|f\rangle=q$. This is the [46A saturation datum](keepwave-proof.md) **conditional on the occupied flag**. It is not necessarily a maximum under the weaker assumptions of this note.

## A false table

Take zero entries outside levels $0,1,2$ and put
$$
 H=\begin{pmatrix}
 0&0&\sqrt2/3\\
 0&2/3&0\\
 \sqrt2/3&0&1/3
 \end{pmatrix}.
$$
It has eigenvalues $2/3,2/3,-1/3$, trace and squared norm one. Its match at $z=\sqrt u e^{i\phi}$ is
$$
 e^{-u}\left(\frac43 u\cos^2\phi+\frac16 u^2\right).
$$
This is nonnegative, at most one by Cauchy–Schwarz and integrates to one against $d^2z/\pi$. The wave vectors, the blank and this single additional unit vector have valid pairwise probabilities and a positive semidefinite Gram matrix. So do its phase rotations since mutual returns are $(5+4\cos2\phi)/9$ for phase difference $\phi$. A normalized convex state set for these tests can be built by taking their mixtures. Even a binary occupied effect on these mixtures can use one minus the blank test. We claim no physical filter map on the entire set.

For real $f=\sqrt t$, equality with $q$ requires
$$
 e^t-1=\frac43 t+\frac16 t^2.
$$
Subtract the right side and divide by $t$. The result starts at $-1/3$, has positive linear coefficient $1/3$ and positive higher coefficients, so there is one positive root $t\simeq .7027753352454$. The table assigns $q$ to $-f$ as well. The intended normalized output gives $p^2 q$ there. Three coordinates are economical. At support $0,1$, zero vacuum and nonnegative wave tests kill $H_{01}$ by testing both signs of an arbitrarily weak probe. Then $\langle f|H|f\rangle\le t e^{-t}<q$.

## A sufficient set of consistency checks

Add independent copies. Assume the following event law on copies of the normalized output, using only the selected events below. In the visible coordinates a product has table $H\otimes H$, a calibrated passive network mixes amplitudes by its usual unitary matrix and an exact occupation pattern has the diagonal weight in the corresponding basis. Extra inputs are blank. No other diagonal tests on arbitrary superpositions are required. These are assumptions about actual operations. They follow, for example, if product preparations and the networks act isometrically on the matched wave span as on wave calibrations and the chosen counting tests are represented there. The coordinate isometry by itself does not guarantee these hypotheses.

For $n\ge2$ send the copies into the first two inputs of an $n$-port, filling the others with blank. Use columns $1/\sqrt n$ and $-e^{2\pi i j/n}/\sqrt n$ for $j=0,\ldots,n-1$. They are orthonormal. Retrodicting the amplitude for exactly one count per output gives the polynomial
$$
 n^{-n/2}\prod_{j=0}^{n-1}(a-e^{2\pi i j/n}b)=n^{-n/2}(a^n-b^n).
$$
This is [Sun et al.'s NOON projection](emptyrow-protocol.md). Acting on normalized number inputs gives coefficient $\sqrt{n!/n^n}$ on $|n,0\rangle$ and its negative on $|0,n\rangle$. No other input pattern contributes by total count and the polynomial. Thus
$$
 P_n=\alpha_n(H_{00}H_{nn}-|H_{0n}|^2),\qquad
 \alpha_n=\frac{2 n!}{n^n}.
$$
For $n=1$ use one in the difference port and zero in the sum port of a balanced mixer, with $\alpha_1=1$. Alternatively nonnegative wave tests near the blank give $H_{01}=0$. The event on two launches both independently flagged has unconditioned probability $h^2P_n$ when the flag rate is $h$. Absent or correlated copies do not establish this factorization.

The false table gives $P_2=-2/9$. Requiring **only** $P_n\ge0$ for each order and $H_{00}=0$ eliminates every $H_{0n}$. This is much weaker algebraically than testing every principal minor. Let $v=(|f\rangle-\sqrt p |0\rangle)/\sqrt q$. The self match becomes $q\langle v|H|v\rangle=q$. Hence $H=|v\rangle\langle v|$ by equality of the Hilbert–Schmidt pairing with a unit vector. No norm is left for any unobserved coordinate. This recovers the complete ideal answer of 46A. For a multimode wave $f$, choose the first mode along $f$ and demand blank guards on the other modes. Only the compression with all other modes in vacuum enters the calculation. Equality of its norm with one again leaves no room elsewhere. The guards and mode rotation must be physically calibrated.

## Finite reach and errors

Suppose the first $N$ vacuum couplings vanish exactly. Write $V=|v\rangle\langle v|$, $\Delta=\|S-V\|$ including hidden components and $a=\langle S,V\rangle$. Then $\Delta^2\le2(1-a)$, and the squared norm of the remaining off-diagonal vacuum row **and column** is at most $1-a^2$. The squared norm of the components of $W(f)$ in those slots is $2p\tau_N$, with $\tau_N=\sum_{j>N}e^{-t}t^j/j!$. Consequently $q(1-a)\le\sqrt{2p\tau_N}\sqrt{1-a^2}$. Solving gives
$$
 \Delta\le\frac{2r}{\sqrt{1+r^2}},\qquad r=\frac{\sqrt{2p\tau_N}}{q}.
$$
This bounds absolute error of every unit test, capped at one for probabilities. At unit strength, order 6 suffices for .02476 and order 8 for .00288 under exact hypotheses. The implementation factor $\alpha_n$ decays exponentially, so a small analytic tail need not mean good experimental precision.

More generally let $0\le H_{00}\le b$, self match at least $q-\epsilon$, and allow $P_n\ge-\delta_n$ for the represented event, including calibration errors. Since $H_{nn}\le1$,
$$
 |H_{0n}|\le \sqrt{b+\delta_n/\alpha_n},\qquad
 E=\epsilon+pb+2\sqrt p\sum_{n=1}^N|\langle n|f\rangle|\sqrt{b+\delta_n/\alpha_n}.
$$
Bound the omitted row and column by $\Delta$ because $V$ vanishes there. Then $q\Delta^2/2\le E+\sqrt{2p\tau_N}\Delta$, so $\Delta\le r+\sqrt{r^2+2E/q}$. These are sufficient allowances, with uncertainties evaluated for normalized outputs. They fail to be useful for some weak or contaminated inputs. Small flag rates amplify errors in conversion from joint rates. No finite list certifies all devices for every input.

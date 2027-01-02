# 60I · Preload one step to compare two prices

[Index](README.md) · [Prior work and test design](cross-protocol.md) · [Program](cross.py) · [Data](cross-data.csv) · [Controls](cross-tests.csv) · [Replay](README.md#replay)

The usual run starts with a full source and an empty receiver. It tests two exchanges in order. What if we start the same source with the receiver already one step up? Now the **first** source drop can pay for the **second** receiver rise. That one extra link ties the two prices together if the total meter reading really is conserved.

![The two contacts agree on an empty launch but disagree with a preloaded receiver](cross.png)

## What is already known

Keep the separate clock and conserved meter of [60H](carrier.md), assuming stationary, additive, projective readings. Write $F$ for the nonzero forward part at positive frequency $\omega$. If $F=A\otimes B$ and $[Q_S+Q_R,F]=0$ on the entire product, then

$$
[Q_S,A]=-dA,\qquad [Q_R,B]=dB
$$

for a single real $d$. This follows from the [known symmetry-resolved decomposition](cross-protocol.md) or by equating $[Q_S,A]\otimes B=-A\otimes[Q_R,B]$. Equality of nonzero products forces proportional factors, and a local matrix element makes $d$ real. If either commutator vanishes, both vanish and $d=0$. For a self-adjoint contact $F+F^\dagger$, stationarity of each meter under its clock allows the two opposite frequencies of the commutator to be separated. Rank here means the minimal number of products in the **forward** operator.

In any simultaneous local meter and clock basis, sort the coefficient matrix by source loss and receiver gain. Only matched blocks can be nonzero, so the number of distinct active increments is at most the operator Schmidt rank. One positive increment gives an exact step per net forward transfer, regardless of intervening reversals. Indeed $Q_R-(d/\omega)K_R$ commutes with the contact and free generators. This conclusion applies to sharp starting labels and a measured net clock change. It does not assert a sequence of unobserved quantum jumps.

## A weaker condition

Make one vertex per source drop and one per receiver rise between specified local basis states. Draw an edge when the corresponding product transition has nonzero amplitude. Equality of the two changes holds on every edge, so one connected component among active vertices is enough for one price. Connectedness is sufficient. Other constraints can equate disconnected prices too. This is a graph of **transitions** in a fixed resolved basis. If degeneracies are unresolved, the criterion requires more evidence.

For a concrete test take levels $0,1,2$ on each side with clock frequencies $0,\omega,2\omega$. Rows are source drops $2\to1,1\to0$ and columns are receiver rises $0\to1,1\to2$. Take the coefficient matrix in coupling units to be one of

$$
\frac1{\sqrt2}\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
\frac1{\sqrt2}\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
\frac1{\sqrt2}\begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

The initial pair $(2,0)$ only uses the two diagonal coefficients. Every device reaches $(0,2)$ with probability $\sin^4(t/2)$ at dimensionless time $t$. The preloaded input $(2,1)$ occupies a two-state block with $(1,2)$. Its transition probability is $\sin^2(|C_{12}|t)$ with one-based matrix indices. The middle matrix has rank two and is connected. It forces both increments equal. The last permits two distinct increments $1,5/8$, or two equal ones. Null response cannot by itself prove unequal prices.

**Necessary scope.** With the unequal charges and the middle matrix, the entire ordinary launch still conserves its total. The preloaded sector changes that total by $3/8$ in magnitude on transfer. Thus the extra transition test must be coupled to a conservation check on its own sector. A small matrix element $10^{-4}/\sqrt2$ yields a probability below $5\,10^{-8}$ through time $\pi$ and almost hides a fixed mismatch. Algebraic connectivity can be a poor finite-precision criterion.

## Independent checks and measurement

[Controls](cross-tests.csv) compare full nine-state exponentiation with the three-state and two-state formulas at 97 times. The largest probability discrepancy is below $10^{-15}$, including held-out complex phases. The independent transition constraint nullspace has dimensions one, one and two. Singular values after rearranging the tensor give product ranks one, two and two. The broken unequal meter and the weak edge are retained.

In a programmed device calibrate both local label readouts independently. Preload $(2,1)$ and stop at $t=\pi/\sqrt2$. The connected example transfers with unit probability and the separate one never does. With 40 independent trials and a calibrated 0.05 bound on total preparation, timing and readout error, classify at half, leaving ties or adverse missing assignments unresolved. The wrong-side Hoeffding risk is at most $e^{-16.2}$ under either ideal model. Record joint meter sums too. A transfer only certifies a link under the specified two-state isolation. Extra routes or external work invalidate the inference.

This is simpler than fitting every coupling. It uses the ordinary two-level quantum solution or classical mode intensities. It still presumes sharp, additive readings and conservation across preparations. The actual value of $d$, even its positivity, and the equality of $d/\omega$ across colors are separate questions.

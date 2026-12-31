# Recovering a gain instrument from one unchanged marginal

[Reader](quietneighbor.md) · [Checks](quietneighbor-check.md) · [Literature](quietneighbor-protocol.md)

## Hypotheses and theorem

An occupied plane is the range of an orthonormal two-column matrix $V$ in four complex modes. Write $P=VV^\dagger$. A meter on row $i$ reads $p=P_{ii}$. It chooses one of finitely many distinct positive squared gains $\lambda_y$ with probabilities $\pi_y(p)$, scales that row by $\sqrt{\lambda_y}$ and keeps the resulting plane. The same continuous probability functions on $[0,1]$ apply to every tested port, with at least one nonconstant. The conditional law given the whole past uses only the current local reading. No other memory, coupling or evolution intervenes. These are assumptions about both the controls and the geometry.

For every initial plane, compare measuring port 2 directly with measuring it after port 1 while ignoring the port 1 result. Require equality of **all** port 2 report probabilities. This single family of temporal nondisturbance conditions holds if and only if
$$
 \pi_y(p)=a_y(1-p+\lambda_y p),\qquad
 a_y\ge0,\qquad \sum a_y=\sum \lambda_y a_y=1.
$$
Here and below the stated nonconstancy excludes the trivial unit-gain case. Neither unbiasedness nor affinity is assumed. The statement also holds in larger ranks when both the occupied space and its complement have dimension at least two, by embedding the four-mode construction.

## Vary the shared component

Let $p=P_{11},q=P_{22}$ be interior. Write $D_y=1-p+\lambda_y p$ and $X_y=\lambda_y p/D_y-p$. The new projection is
$$
 P'=TV(V^\dagger T^2V)^{-1}V^\dagger T,
$$
where $T$ scales row 1. The rank-one inverse formula yields
$$
 P'_{11}=p+X_y,\quad P'_{22}=q-\frac{(\lambda_y-1)|P_{12}|^2}{D_y}=q-hX_y,\qquad
 h=\frac{|P_{12}|^2}{p(1-p)} .
$$
Here $0\le h\le1$ because $\sum_{j\ne1}|P_{1j}|^2=p-p^2$. Fix **both** initial readings. Every sufficiently small nonnegative $h$ can be prepared. Indeed the two-by-two block $C$ with diagonal $p,q$ and real off-diagonal $\sqrt{hp(1-p)}$ satisfies $0\le C\le I$ when $hp(1-p)\le\min(pq,(1-p)(1-q))$. Stack the two square roots of $C$ and $I-C$ vertically to obtain $V$. The allowed range contains a uniform neighborhood of zero for $q$ on any compact interior interval at fixed $p$. This step is unavailable for a single occupied direction.

## Why the probabilities must be straight lines

For each report function $f=\pi_z$, the hypothesis reads
$$
 \sum_y\pi_y(p) f(q-hX_y)=f(q). \tag{1}
$$
Fix any interior $p$. Choose a nonconstant $f$ and $0<u<v<1$ with $f(u)\ne f(v)$. Integrate (1) from $u$ to $v$, divide the difference by $h$ and send $h\downarrow0$. For a shift $-hX_y$ the boundary contribution is $X_y(f(u)-f(v))$ by continuity. Thus $E_p X=0$. This already proves the [fairness premise](fairplane-proof.md) at every $p$, including the fixed endpoints. No derivative of a report probability was used.

Some interior $p_*$ has $E_{p_*}X^2>0$, since otherwise only a single unit-gain label could ever occur. At that $p_*$ multiply (1) by an arbitrary smooth test function $\phi$ of compact support in the open interval and integrate over $q$. Change variables so the shifts act on $\phi$ instead of $f$. Taylor expansion has zero first term after subtraction and zero linear term by fairness. Divide by $h^2$ and pass to the limit to get
$$
 0=\tfrac12 E_{p_*}X^2\int f(q)\phi''(q)\,dq .
$$
The expansion is uniform on a compact interval because the shifts are bounded. Therefore $f''=0$ in distributions. Equivalently every interior smoothing by a narrow smooth kernel is linear plus constant on its domain, and continuity gives the same statement for $f$. Extend by continuity to the endpoints. This proves affinity of every report. [58J](gainlaw-proof.md) now gives the claimed formula by the rational identity, since the gains are distinct. For sufficiency that formula makes $E_p X=0$, and affinity inserted in (1) finishes the proof.

## What else follows

For a string of reports with fixed queried rows, successive probabilities multiply to the product of the corresponding $a_y$ times the final Gram determinant of the cumulatively scaled starting frame. The determinant ratios telescope by [58I](fairplane-proof.md). The row scalings commute, so the complete joint report law is independent of query order with the labels attached to their ports. This is a consequence beyond the assumed one marginal. It need not hold when the second choice depends on the first label.

The multiplier for the expected $\sqrt{p(1-p)}$ at each query of that row is $\sum_y a_y\sqrt{\lambda_y}<1$ by strict concavity and normalization. Thus fixed complete rounds converge to the squared-volume law by the same tail argument as 58I. In the usual fermion representation the diagonal operators have amplitudes $\sqrt{a_y}$ and $\sqrt{\lambda_y a_y}$ on absence and presence. This standard comparator is shorter if measurement operators are already supplied. The gain options and the empty-port frequencies are still instrument parameters.

A state-independent coin passes the marginal test trivially but can have nonzero power drift. Changing the probabilities only at the two endpoints also evades interior tests without endpoint continuity. For finite positive gains an interior reading stays interior because an invertible diagonal map preserves both containment and exclusion of a coordinate axis. At an endpoint changing that port's gain does not change the plane. Restricted to $h=0$ the comparison says nothing. The proof uses an entire preparation family and says nothing about exact identification from finitely many settings. Conditioning on a particular first outcome would change the question. Joint normalization changes the plane globally, so locality of the formula for the sign probability does not give a Bell-local dynamics.

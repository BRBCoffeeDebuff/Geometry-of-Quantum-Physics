# Two scalar returns constrain a bounded energy measurement

[Picture](twoecho.md) · [Prior work](twoecho-protocol.md) · [Numerical tests](twoecho-check.md)

## 1. Apparatus and exact claim

An isometry $V$ embeds a two-path signal with fixed energy $E>0$ and a fixed pure ready state into the whole capture space. Write $A=V|0\rangle$, $B=V|1\rangle$ for orthonormal images of the **path** labels. Neither input is vacuum. Let $P=(A+B)/\sqrt2$. At a chosen instant let $X=H_M/E$ denote the energy fraction on the meter, with spectral support in $[0,1]$ for the whole plane. A [closed account](splitloss-proof.md) with empty nonnegative sinks suffices. All operators may be restricted to the spectral subspace for that interval. The complementary energy can include other sinks unless a two-body capture has been established.

Apply the relative gate $U=e^{i\pi X}$ and undo the capture by its exact unitary inverse on the full space. The same phase rotation follows from delaying the meter alone by magnitude $\pi b/E$ in calibrated units with the appropriate sign. Uniform evolution of a fixed total energy gives no relative gate. The measured return to the complete initial state for an encoded input $v$ is
$$
 r(v)=|\langle v|U|v\rangle|^2 .
$$
An optical measurement alone implements this if return to the optical input forces the rest to be in the unique initial state, for example by exact energy conservation and a unique zero-energy ancillary space. A degenerate blank can hide other records. The return and the stored-energy tests refer to alternative experimental runs. The inverse can erase the deposit.

If $r(A)=1$ and $r(P)=0$, then up to exchanging the endpoint labels
$$
 XA=0,\quad XB=B,\qquad
 \mu_{aA+b'B}=|a|^2\delta_0+|b'|^2\delta_1,\quad |a|^2+|b'|^2=1 .
$$
The forward membership of a stored state in an endpoint energy eigenspace is stronger than reproducing a mean.

**Proof.** The imaginary part of the dark amplitude is the integral of $\sin(\pi x)\ge0$. It vanishes only with support at the endpoints. The real part gives equal weights there. This is the familiar bounded-speed equality. The bright amplitude has modulus one, forcing a single phase by equality in the triangle inequality. Phase is injective on this interval, hence $A$ has one definite energy. Since $|\langle A|P\rangle|^2=1/2$ it must be an endpoint. The projection of $P$ there already has squared norm $1/2$ and component $A/\sqrt2$. Its orthogonal remainder there is zero. The opposite endpoint therefore contains $B/\sqrt2$. The result for all inputs follows by linearity and the Born rule. Conversely these endpoint assignments give the two returns, and no absolute orientation follows because replacing $X$ by $I-X$ conjugates every return amplitude up to sign.

## 2. Finite precision for every input

Suppose $1-r(A)\le e$ and $r(P)\le d$. Write $C=\cos(\pi X)$, $S=\sin(\pi X)$ and $L=2(\sqrt e+\sqrt d)$. Use subscripts for matrix elements in the plane. Since $U$ is unitary,
$$
 |U_{AB}|,|U_{BA}|\le\sqrt e,\qquad
 |T|=|U_{AA}+U_{BB}|\le L
$$
by expanding $2U_{PP}$. The positive compression of $S$ has trace $\Im T\le L$. Thus every unit vector in the plane has
$$
 \Pr_v(\delta\le X\le1-\delta)\le \min(1,L/\sin(\pi\delta)),\qquad 0<\delta\le1/2.
$$

For $e+L^2<1$ orient the endpoints so $C_{AA}>0$, allowed since $|C_{AA}|\ge\sqrt{1-e-L^2}$. Put $h=(1-\sqrt{1-e-L^2})/2$. Define $W_1$ as the minimum average absolute distance over couplings of two scalar laws. Uniformly on the unit plane,
$$
 W_1(\mu_{aA+b'B}, |a|^2\delta_0+|b'|^2\delta_1)
 \le h+L\sqrt{1/4+1/\pi^2}+\sqrt e/2.
$$
One may always cap the bound at one or use one if the orientation condition fails. This controls all predictions averaged against functions whose slope in absolute value is at most one, including the mean energy fraction.

**Proof.** For $0\le x\le1$,
$$
 x\le(1-\cos\pi x)/2+\sin(\pi x)/\pi .
$$
The difference of right and left sides is zero at both ends. Its derivative is $\sin(\pi x/2)[\pi\cos(\pi x/2)-2\sin(\pi x/2)]$, changing sign just once. Use this and its reflection to bound the two diagonal errors
$$
 \langle X\rangle_A\le h+S_{AA}/\pi,\qquad
 \langle I-X\rangle_B\le h+\Re T/2+S_{BB}/\pi .
$$
Both are at most $h+|T|\sqrt{1/4+1/\pi^2}$ since $S$ is positive.

For any real 1-Lipschitz function $f$ on the interval, each diagonal error against its assigned endpoint is bounded by the corresponding mean distance. The off-diagonal obeys
$$
 |\langle A|f(X)|B\rangle|^2\le {\rm Var}_A(f(X))
 \le (1-|U_{AA}|^2)/4 .
$$
For the second inequality take two independent draws $x,y$ from $\mu_A$. Use $|f(x)-f(y)|\le|x-y|\le|e^{i\pi x}-e^{i\pi y}|/2$ by concavity of the chord on the half circle. Half the expected squared difference is the variance. Thus the off-diagonal contribution is at most $\sqrt e/2$ since $2|a b'|\le1$. Take the supremum over $f$. On the line this is $W_1$ by integrating the difference of cumulative distributions against $-f'$ and choosing its sign, with the same absolute integral attained by coupling equal quantiles.

## 3. Sharp order and failures

* Let $X$ on the plane be $\mathrm{diag}(0,1-q)$. Then $e=0$, $d=\sin^2(\pi q/2)$ and the mean error on $B$ is $q$. No finite error threshold forces an exact atom at 1.
* In the endpoint energy basis take $A=(\cos q,i\sin q)$ and $B=(i\sin q,\cos q)$. Then $d=0$, $e=\sin^2(2q)$, and the worst mean deviation is the operator norm of the difference of two rank-one projections, $|\sin q|$. The square-root order cannot be improved uniformly in either error. The constants above need not be optimal.
* Drop the cap. Fractions .5 and 1.5 have opposite phases and reproduce both returns. Drop correct inversion. With $X=.5I$ and a spurious relative sign on the second path after retrieval, the same bright and dark readings result. Drop calibration. A path-dependent sign unrelated to physical energy also works.
* A bright test alone allows $X=.5I$. A dark test alone permits a three-dimensional realization where $P$ is equally supported on the two endpoints but $(A-B)/\sqrt2$ is entirely at .5. The dark output can leave the input plane.
* Irreversible removal of the incident phase can destroy the hypothesis. A channel that measures the paths and outputs only their classical populations gives the same state on both balanced signs. With faithful path retrieval and the phase acting only as a relative sign on those labels, a balanced input then has return probability $1/2$ rather than zero. Conversely an untrusted device with input or setting information can fake a test by report alone.

## 4. Simplicity

A classical reversible two-mode system with a relative phase also shows perfect bright and dark **field intensities**. In that picture the squared amplitudes can describe simultaneous power in both paths on each launch. They do not establish a distribution of local energy eigenvalues. The quantum conclusion relies on the calibrated operator $X$ and the Born rule. The steering phases determine which input components are tested, but no optical signal alone fixes the joule-second scale $b$.

# A sharp concentration bound from one relative time translation

[Picture](averageclock.md) · [Literature and design](averageclock-protocol.md) · [Checks](averageclock-check.md)

## 1. Scope and exact conclusion

Let $H\ge0$ be a stationary self-adjoint energy, $E>0$ an independently specified reference energy and $X=H/E$. Expectations refer to the spectral probability law of $X$ in the prepared state, with no restriction on degeneracy or an upper level. Assume
$$
 \mathbb E X\le1+\delta,\qquad \delta\ge0.
$$
Give one arm of a balanced reference the controlled unitary $\exp(iqX)$ and the other the scalar $\exp(iq)$. This requires a calibrated relative time $q b/E$ if the action scale is $b$, including control of the zero of energy. The dark-output probability is the complement of the [single rodeo filter](averageclock-protocol.md)
$$
 p_q=\mathbb E\sin^2(q(X-1)/2).
$$
Trace out the energy system after interference to get this formula. It holds also for a mixture of classical phases given the same phase law and normalized intensity readout.

For $0<q<2\pi$ the nonnegative zeros are $1+2\pi n/q$ for integers $n\ge0$. Hence $p_q=0$ and $\delta=0$ force $X=1$ almost surely. This uses neither a spectral gap nor a variance bound. It says no such perfect state exists if one is outside the point spectrum. For $\delta>0$ even exact zero allows mean absolute error up to $\delta$, attained by mixing one with a sufficiently high zero. A full turn admits zero energy too. Negative energies would similarly allow lower aliases.

A bypass has content. Ordinary survival probability $|\mathbb E e^{iqX}|^2$ is one for **any** single energy. Even with exact mean one it is one on a suitable mixture of $0$ and $2\pi/q$. Multiplying the whole device by a scalar phase is invisible in an optical channel. A common delay with no coherent reference does not implement this test.

## 2. The sharp lower envelope

Fix an alternative $\mathbb E|X-1|\ge D$ with $\delta<D<2+\delta$. Put $a=(D-\delta)/2\in(0,1)$, $f_q(u)=\sin^2(qu/2)$ on $[0,1]$. Let $F_q$ be its largest convex minorant. Then
$$
 \boxed{\inf p_q=F_q(a),\quad 0<q\le2\pi.}
$$
The answer is unchanged if the mean equals $1+\delta$. If $D\le\delta$ the infimum with the mean cap is zero. The upper endpoint $2+\delta$ is unreachable since $|X-1|\le X+1$ with strict inequality whenever $X>0$.

Write $U=(1-X)_+$. Then $2\mathbb E U=\mathbb E|X-1|+1-\mathbb E X\ge 2a$. Since $F_q$ is nonnegative with value zero at zero, it is nondecreasing. Discard the excess-energy contributions to the probability and use Jensen to get $p_q\ge F_q(\mathbb E U)\ge F_q(a)$.

For sharpness put mass $w=(D+\delta)/[2(M-1)]$ on an invisible level $M=1+2\pi n/q$. On the remaining mass take $X=1-U$ with conditional mean shortfall $a/(1-w)$ and expected cost $F_q(a/(1-w))$. The one- or two-point construction below works for sufficiently large $n$. The total mean is $1+\delta$ and the absolute error is $D$. As $n$ increases the failure tends to $F_q(a)$. Thus a positive tail of vanishing mass matters to a **mean** test, even though its optical weight disappears. This is an infimum over admissible spectra. Additional known level restrictions may improve the bound.

## 3. Computing the curve

For $q\le\pi/2$, $F_q=f_q$. For $q=2\pi$, $F_q=0$. Otherwise find $s\in(0,\pi/(2q))$ by
$$
 f_q(1)=f_q(s)+(1-s)f'_q(s).
$$
The right side increases strictly up to the first inflection. At zero it is zero and at the inflection it exceeds $f_q(1)$ because the derivative reaches its strict maximum there. The tangent segment lies below the curve up to the endpoint. Indeed the derivative first rises above the slope and then crosses it only once on the remaining interval, staying below thereafter. Thus
$$
 F_q(a)=
 \begin{cases}
 f_q(a),&a\le s,\\
 [(1-a) f_q(s)+(a-s) f_q(1)]/(1-s),&a>s .
 \end{cases}
$$
No convex minorant can exceed that chord. Use a fixed shortfall on the first piece or a mixture of shortfalls $s,1$ on the second. In particular when $q=\pi/2$, $p_q\ge\sin^2(\pi a/4)$, so $\mathbb E|X-1|\le\delta+(8/\pi)\arcsin\sqrt{p_q}$.

## 4. Best single duration for this dark-output decision

At a fixed $0<a<1$ the maximum is inside $(\pi,2\pi)$ on the chord part. Before $\pi$ the individual costs increase, and on a direct-contact part $qa\le\pi/2$ so its derivative is positive. On the chord the motion of $s$ cancels by tangency. The sign of the derivative is the sign of
$$
 (1-a)s\sin(qs)+(a-s)\sin q .
$$
There is one zero. To see this put $z=qs$ and $t=q-z$. Tangency gives $\cos z-\cos q=t\sin z$. For $q>\pi$ differentiation gives $dz/dq=(\sin q-\sin z)/(t\cos z)<0$. Thus $s$ decreases and $t$ increases. Also
$$
 -\sin q/\sin z=1-t\cot(t/2),
$$
by expanding the tangency relation. The right side increases strictly for $0<t<2\pi$ since $t>\sin t$. The stationary condition is
$$
 \frac a{1-a}=\frac{s}{1-s}\left(1+\frac{\sin z}{-\sin q}\right).
$$
The right side decreases from infinity to zero and equality requires $s<a$. This proves uniqueness. The duration optimizes **one fixed dark-port setting**, with no charge for elapsed time and a common bound on absolute probability error.

## 5. Limits

No finite positive tolerance certifies exact support or even finite variance. At $1\pm h$ with equal weights, the target atom is absent but the miss probability tends to zero. In the sharpness sequence the second moment diverges at fixed positive $D$. Mixtures over these high levels can also have infinite second moment. Independently justifying a mean cap on an unbounded source takes more than a finite stable-looking sample. A calibration protocol that excludes rare high energy by assumption must declare that additional input.

The conclusion is about a prepared spectral law. Application to [moving storage](during-proof.md) requires invariance of the energy sector under the actual interventions and nonnegative accounting of the parts. Exact preparation alone makes no statement about how much energy a later drive can supply.

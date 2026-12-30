# 44U · An exact delay budget for orthogonal outputs

[Explanation](twodelays.md) · [Source comparison](twodelays-protocol.md) · [Numerical audit](twodelays-check.md)

## Claim

In the convention $e^{-i\omega t_{\rm lab}}$, one delay $\tau$ gives $z=e^{it}$ with $t=(\omega-\omega_0)\tau$. Fold the carrier phase into fixed mixers. Let $h$ be one vector-valued transmission column analytic on a neighborhood of the closed disk, contractive there on $|z|\le1$. This includes finite causal paths and stable rational feedback. We require no degree bound. At $s=+1,-1$ suppose the outputs $u=h(1)$ and $v=h(-1)$ have unit norm, including all ports needed for that normalization. Write
$$
 d_s=\Re[h(s)^\dagger s h'(s)],\qquad h_0(z)=\tfrac12[(1+z)u+(1-z)v].
$$
At a perfectly routed output the group delay is $\tau d_s$, as follows by differentiating the phase of $h(s)^\dagger h(e^{it})$ at that frequency. In a normalized column it is the diagonal Wigner–Smith expectation in units of $\tau$. All paths must be referenced to the same known planes.

**Identity.** With brackets denoting uniform averaging of the full phase circle and $z=e^{it}$,
$$
 \boxed{d_++d_- -\tfrac12\|u-v\|^2 =
 \left\langle\frac{\|h(z)-h_0(z)\|^2+1-\|h(z)\|^2}{\sin^2 t}\right\rangle .} \tag{1}
$$

For orthogonal outputs the baseline is one. Equality forces $h=h_0$ everywhere and no missing power. Conversely this column is lossless when $u,v$ are orthogonal. It has only two taps, $(u+v)/2$ and $(u-v)/2$, orthogonal and of equal squared norm $1/2$. If a projector accepts $u$ and rejects $v$, its power fraction at equality is $|1+z|^2/4$. Unknown constant phases of the endpoint vectors cancel. A nonorthogonal pair need not allow equality, since $h_0$ need not have unit norm around the circle.

## Direct proof

For $s=\pm1$ let $q_s(z)=(h(z)-h(s))/(z-s)$, removing the apparent pole. Then
$$
 d_s=\left\langle\|q_s\|^2+
 \frac{1-\|h\|^2}{|z-s|^2}\right\rangle .
$$
Indeed the numerator after combination is $2[1-\Re(h(s)^\dagger h(z))]$. Apply the Poisson formula to $1-\Re(h(s)^\dagger h(rs))$, divide by $1-r$ and let $r\uparrow1$. The boundary numerator is smooth and vanishes quadratically at its minimum, giving a bounded dominating integrand for $r\ge1/2$. This is the endpoint version of a [local Dirichlet identity](twodelays-protocol.md).

The cross term satisfies
$$
 \Re\langle q_+^\dagger q_-\rangle=\|u-v\|^2/4.
$$
To verify it multiply the quotients. The denominator is $(\bar z-1)(z+1)=-2i\sin t$. The real part of the quotient is
$$
 \frac{\Im[(u-v)^\dagger h(z)-u^\dagger v]}{2\sin t}.
$$
Take symmetric principal values for individual terms. The combined quotient is regular. Constant and cosine terms integrate to zero against $1/\sin t$. The average of $\sin(nt)/\sin t$ is one for positive odd $n$ and zero for positive even $n$. For $h=\sum_{n\ge0}h_n z^n$ the odd coefficients sum to $(u-v)/2$. The analytic continuation ensures convergence including derivatives. This is where the nonnegative delays enter.

Subtract the cross terms from the two squared norms. Since $q_+-q_-=2(h-h_0)/(z^2-1)$ and $|z-1|^{-2}+|z+1|^{-2}=1/\sin^2 t$, the result is (1). In a lossless circuit the squared norm of each quotient is also the sum over $k\ge0$ of squared norms of the coherent tails $\sum_{n>k}s^{n-1-k}h_n$ by Parseval. The clock result is a comparison of two such tails. These generally differ from the incoherent impulse mean $\sum n\|h_n\|^2$.

## A shorter argument for finite networks

In a unitary realization write $(h(z),w(z))=U(1,z w(z))$, with internal step amplitudes $w$. Conservation of inner products gives
$$
 1-h(s)^\dagger h(z)=(1-\bar s z)w(s)^\dagger w(z).
$$
Take a limit at $z=s$ to obtain $d_s=\|w(s)\|^2$. Equivalently this measures the stored energy per incoming power divided by $\tau$ in calibrated delay lines. For orthogonal endpoints $w(1)^\dagger w(-1)=1/2$. Hence $d_++d_-=1+\|w(1)-w(-1)\|^2$. At equality the internal states coincide. Linearly combine the two endpoint equations with weights $(1+z)/2,(1-z)/2$. The common internal state solves the same circuit at every $z$, and the output is $h_0(z)$. This proof is the [boundary Pick relation](twodelays-protocol.md) for a single input.

Cauchy–Schwarz also gives $d_+d_-\ge1/4$. Minimizing the **product** does not suffice. Insert the unit-modulus arm $\phi=(z-b)/(1-bz)$ with real $|b|<1$ in place of $z$ in $h_0$. The delays are $\tfrac12(1+b)/(1-b)$ and its reciprocal ratio times $1/2$. Their product is always $1/4$, while the sum exceeds one for $b\ne0$ and the powers change. A common extra delay multiplying both outputs by $z$ increases the sum by two without changing any powers. Subtracting a time reference that introduces an advance invalidates the hypothesis.

## What the excess buys

For perfect orthogonal endpoints put $\Delta=d_++d_--1$. Equation (1) bounds the mean squared vector error by $\Delta$. For a port projector $\Pi$ let $p=\|\Pi h\|^2$ and $p_0=\|\Pi h_0\|^2$. Then $|p-p_0|$ is at most the distance between normalized columns, after appending any missing power in an unmeasured component. Indeed projective probability differences are bounded by $\sqrt{1-|\langle a,b\rangle|^2}\le\|a-b\|$ for unit vectors, by diagonalizing the rank-two difference of projectors. Hence
$$
 \left\langle (p-p_0)^2/\sin^2 t\right\rangle\le\Delta,\qquad
 |2\langle\cos t\,(p-p_0)\rangle|\le\sqrt{\Delta/2}.
$$
The latter follows from $\langle\sin^2t\cos^2t\rangle=1/8$. A single frequency can still fail. Replace $z$ in $h_0$ by $z(c+z^6)/(1+cz^6)$ with $c=(6-\epsilon)/(6+\epsilon)$. At both endpoints the delay is $(1+\epsilon)/2$. At $t=\pi/6$ the factor is $-z$ for every $\epsilon>0$. No fixed pointwise tolerance there follows without a further resource constraint.

For endpoint leakage at most $e<1$ let $u',v'$ be normalized projections of the unit endpoint vectors onto the designated orthogonal output subspaces. The absolute overlap of $u,v$ is at most $2\sqrt e+e$ by expanding good and bad parts. Therefore the right side of (1) is at most $D=d_++d_--1+2\sqrt e+e$. Replacing $u,v$ by $u',v'$ in $h_0$ costs at most $b=\sqrt{2-2\sqrt{1-e}}$ in root mean square by orthogonality of the scalar interpolation functions on the circle. Add the missing-power component to the actual column and a zero component to the ideal one. The triangle inequality and Cauchy–Schwarz now give
$$
 |2\langle\cos t\,(p-(1+\cos t)/2)\rangle|\le\sqrt{D/2}+\sqrt2\,b .
$$
In the first term compare amplitudes in (1) with the weight $|\sin t|$, and use the unweighted bound for the second. The endpoint derivatives must refer to the entire normalized column. Without independent bounds on hidden delayed channels a small endpoint leakage alone does not determine these derivatives.

## Scope

This result concerns a passive linear transmission geometry. Group delay is a phase derivative and the time unit is supplied by the apparatus. Minimizing the sum is an extra premise about the design. Real devices can take longer. An arbitrary scanned knob, an unknown time offset, broadband dispersion between delay lines or a nonlinear readout can break the comparison. The argument predicts classical powers. Interpreting them as probabilities for one excitation assumes conventional quantum measurement or an independently justified conversion.

# The time interval needed to resolve two frequencies

[Reader version](lastwave.md) · [Earlier lossless speed argument, §2](halftime-proof.md) · [Literature](lastwave-protocol.md)

## Assumptions and bound

Use detuning $x=(\omega-\omega_0)/\Omega$ with $\Omega>0$ an angular frequency, reference the earliest allowed arrival, and write $u=\Omega t$. An impulse response is a finite complex vector measure $K$ on $[0,B]$. Its transform $h(x)=\int e^{ixu}dK(u)$ is a single driven column with $\|h(x)\|\le1$ on the entire real line. A common delay changes neither power nor span. Absolute flight time also includes the calibrated front delay.

Let $P$ be an orthogonal port projection, $p=\|Ph\|^2$, with **incident** power as denominator. All missing flux counts against that port. The real contrast $C=2p-1$ has magnitude at most one. By multiplying the finite integrals, all its Fourier frequencies are differences of times and lie in $[-B,B]$. The constant adds only frequency zero. Thus $d(x)=\arccos C(x)$ satisfies the sharp Bernstein bound

$$
|d(x)-d(y)|\le B |x-y|.
$$

Suppose $p(-1)\ge1-e$, $p(1)\le e$, $0\le e\le1/2$. Put $\alpha=2\arcsin\sqrt e$. Then

$$
B\ge\pi/2-\alpha,\qquad
\max(0,\pi-\alpha-B(1-x))\le d(x)\le
\min(\pi,\alpha+B(1+x)),\quad -1\le x\le1.
$$

These follow from the distances to the two endpoints. Use $(1+\cos d)/2$ in decreasing order to bound power. At the minimum span both edges agree. Two taps with relative phase $\alpha+B(x+1)$ and amplitudes $(1\pm e^{i(\alpha+B(x+1))})/2$ attain it. The cosine contrast then holds on the whole line by real analyticity. For $e=0$ the minimum span in seconds is $\pi/(\omega_+-\omega_-)$ and $p=(1-\sin(\pi x/2))/2$. Bounds with slack are outer limits. Arbitrary angle curves between them need not come from circuits.

## Why the angular inequality holds

For a real trigonometric polynomial $f$ of degree $n>0$ bounded strictly below one in absolute value, compare with a cosine of frequency $n$ matching its value and direction at a proposed violation of $|f'|\le n\sqrt{1-f^2}$. At the $2n$ successive maxima and minima the difference has strictly alternating signs. In the interval containing the violation, the steeper crossing has the opposite orientation from the crossing required by those signs. There are at least three zeros there. This exceeds the $2n$ total allowed by the polynomial after multiplication by $e^{in\theta}$. Integrate the derivative of $\arccos f$, then remove strictness by scaling. Constants are immediate.

For a bounded real finite-measure transform $f$ supported in frequency on $[-b,b]$, form

$$
f_L(x)=\sum_{k\in\mathbb Z} f(x+kL)
\left(\frac{\sin(\pi(x/L+k))}{\pi(x/L+k)}\right)^2 .
$$

The weights are nonnegative and sum to one. Indeed the Fourier coefficients of their periodization are the samples of the triangle $(1-|\xi|)_+$ at integers, from convolution of two unit rectangles. The series converges locally uniformly. Unfolding its Fourier integrals gives a polynomial in $2\pi x/L$ of degree at most $(b+2\pi/L)L/(2\pi)$, by convolution with the same triangle rescaled to frequency radius $2\pi/L$. Its angular speed as a function of $x$ is at most $b+2\pi/L$. Take $L\to\infty$ pointwise using the weight at $k=0$. This gives the stated inequality including points of perfect transmission. This is a special-case proof of a classical bound.

## Rigidity of the wave

Now also require perfect collection in the other port at $+1$. At $B=\pi/2$ center the column in time by $g(x)=e^{-iBx/2}h(x)$. The vectors $a=g(-1), b=g(1)$ are orthogonal unit vectors. Apply the preceding inequality to $\operatorname{Re}(a^\dagger g)$ with frequency radius $B/2$. Its angle goes from zero to $\pi/2$ across a distance of two. The same saturation argument applied from the right for $b$ forces the two real projections to be $\cos\theta,\sin\theta$ with $\theta=B(x+1)/2$. Their squares exhaust the available norm. Thus

$$
h(x)=e^{iBx/2}(a\cos\theta+b\sin\theta).
$$

This identity extends analytically. Only delays zero and $B$ occur, by uniqueness of Fourier transforms of finite measures. There is no remaining loss or hidden wave component in that column. The power argument alone permits the second port to be absent, for example by discarding it after the sorter. No claim about undriven columns follows.

## Which small tails are harmless?

If the total variation of the impulse outside the designated interval is at most $\eta$, truncate to the interval and divide the truncated response by $1+\eta$. The new column is contractive and differs from the old by at most $2\eta$ in norm at every frequency. The port powers thus differ by at most $4\eta$. Use the compact bound with $e+4\eta$ if at most $1/2$, then widen its power limits by $4\eta$ and clip. Larger errors may give only the trivial limits.

Small integrated **squared** tail amplitude does not suffice. In the two-tap device multiply the delayed arm by

$$
\phi_\epsilon(x)=\frac{x+1/2-i\epsilon}{x+1/2+i\epsilon}.
$$

It has unit modulus and impulse $\delta_0-2\epsilon e^{-\epsilon u+iu/2}\,du$ for $u\ge0$. Beyond the late tap the vector density has norm $\sqrt2\epsilon e^{-\epsilon(u-B)}$. Its squared integral in these units is $\epsilon$ and its integral is $\sqrt2$. Endpoint errors vanish as $\epsilon\to0$. At $x=-1/2$ the multiplier is always $-1$, exchanging the two powers. The steady-tone and shrinking-linewidth limits do not commute. A finite-band probe averages this feature. The squared integral here excludes the ideal delta taps and is not the total energy of a physical pulse.
